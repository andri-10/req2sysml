"""Integration with the OMG SysML v2 Pilot Implementation.

The Pilot Implementation (https://github.com/Systems-Modeling/SysML-v2-Pilot-Implementation,
EPL-2.0) is the reference implementation of the SysML v2 textual notation. Its
Jupyter kernel release ships a self-contained ``jupyter-sysml-kernel-*-all.jar``
with the Xtext parser, the validator and the standard model library.

Req2SysML compiles a small Java bridge (``java/src/Req2SysMLBridge.java``)
against that jar and keeps it running as a JSON-lines server so the ~3 s
library load happens once per process. Every validation result returned here
comes from the real parser; if it cannot run, :class:`ValidatorUnavailable`
is raised.
"""

from __future__ import annotations

import hashlib
import json
import logging
import os
import shutil
import subprocess
import threading
import urllib.request
import zipfile
from pathlib import Path

from ..config import ValidatorConfig
from ..resources import java_src_dir
from ..schemas import Diagnostic, DiagnosticCategory, SemanticModel, ValidationResult
from .base import Validator, ValidatorUnavailable

log = logging.getLogger(__name__)

# Official release assets and their SHA-256 (verified when downloaded by Req2SysML).
KNOWN_RELEASES: dict[str, dict[str, str]] = {
    "0.64.0": {
        "release": "2026-10",
        "url": "https://github.com/Systems-Modeling/SysML-v2-Pilot-Implementation/releases/download/"
               "2026-10/jupyter-sysml-kernel-0.64.0.zip",
        "sha256": "f6d1a50d1446396c8a1c060d84a448fbb498f178ceea99d7e232a50354afa7ac",
    },
}


class PilotToolchain:
    """Filesystem layout + installation of the pilot implementation."""

    def __init__(self, cfg: ValidatorConfig | None = None) -> None:
        self.cfg = cfg or ValidatorConfig()
        self.home = Path(os.path.expanduser(self.cfg.home))
        self.version = self.cfg.pilot_version

    @property
    def kernel_dir(self) -> Path:
        return self.home / "kernel" / "sysml"

    @property
    def jar(self) -> Path:
        return self.kernel_dir / f"jupyter-sysml-kernel-{self.version}-all.jar"

    @property
    def library(self) -> Path:
        return self.kernel_dir / "sysml.library"

    @property
    def bridge_source(self) -> Path:
        return java_src_dir() / "Req2SysMLBridge.java"

    def bridge_classes(self) -> Path:
        digest = hashlib.sha256(self.bridge_source.read_bytes()).hexdigest()[:12]
        return self.home / f"bridge-{digest}"

    def is_installed(self) -> bool:
        return self.jar.exists() and self.library.exists()

    def install(self, force: bool = False) -> Path:
        """Download and unpack the official kernel release (checksum-verified)."""
        if self.is_installed() and not force:
            return self.jar
        info = KNOWN_RELEASES.get(self.version)
        if not info:
            raise ValidatorUnavailable(
                f"No known download for pilot version {self.version}; install it manually into {self.home}")
        self.home.mkdir(parents=True, exist_ok=True)
        zpath = self.home / "kernel.zip"
        log.info("Downloading SysML v2 Pilot Implementation %s from %s", self.version, info["url"])
        with urllib.request.urlopen(info["url"], timeout=600) as resp, open(zpath, "wb") as fh:  # noqa: S310
            shutil.copyfileobj(resp, fh)
        digest = hashlib.sha256(zpath.read_bytes()).hexdigest()
        if digest != info["sha256"]:
            zpath.unlink(missing_ok=True)
            raise ValidatorUnavailable(f"Checksum mismatch for {info['url']}: {digest}")
        with zipfile.ZipFile(zpath) as zf:
            for member in zf.namelist():  # guard against path traversal
                target = (self.home / "kernel" / member).resolve()
                if not str(target).startswith(str((self.home / "kernel").resolve())):
                    raise ValidatorUnavailable(f"Refusing to extract suspicious member {member}")
            zf.extractall(self.home / "kernel")
        if not self.is_installed():
            raise ValidatorUnavailable(f"Kernel archive did not contain {self.jar.name}")
        return self.jar

    def compile_bridge(self) -> Path:
        out = self.bridge_classes()
        if (out / "Req2SysMLBridge.class").exists():
            return out
        if not self.is_installed():
            raise ValidatorUnavailable(
                f"SysML v2 Pilot Implementation not found at {self.home}. Run `req2sysml setup-parser`.")
        javac = shutil.which(self.cfg.javac)
        if not javac:
            raise ValidatorUnavailable("javac (JDK 21+) is required to build the parser bridge")
        tmp = out.with_name(out.name + ".tmp")
        shutil.rmtree(tmp, ignore_errors=True)
        tmp.mkdir(parents=True)
        proc = subprocess.run([javac, "-nowarn", "-cp", str(self.jar), "-d", str(tmp), str(self.bridge_source)],
                              capture_output=True, text=True)
        if proc.returncode != 0:
            raise ValidatorUnavailable(f"Failed to compile Req2SysMLBridge:\n{proc.stderr}")
        shutil.rmtree(out, ignore_errors=True)
        tmp.rename(out)
        return out

    def command(self, *args: str) -> list[str]:
        java = shutil.which(self.cfg.java)
        if not java:
            raise ValidatorUnavailable("Java 21+ is required to run the SysML v2 Pilot Implementation")
        classes = self.compile_bridge()
        cp = os.pathsep.join([str(self.jar), str(classes)])
        return [java, *self.cfg.jvm_args, "-cp", cp, "Req2SysMLBridge", "--library", str(self.library), *args]


def _to_result(raw: dict, version: str) -> ValidationResult:
    diags = []
    for d in raw.get("diagnostics") or []:
        try:
            cat = DiagnosticCategory(d.get("category", "semantic"))
        except ValueError:
            cat = DiagnosticCategory.SEMANTIC
        diags.append(Diagnostic(
            severity=d.get("severity", "error") if d.get("severity") in ("error", "warning", "info", "ignore")
            else "error",
            category=cat, message=d.get("message") or "", line=d.get("line"), column=d.get("column"),
            end_line=d.get("end_line"), end_column=d.get("end_column"), code=d.get("code"),
        ))
    if raw.get("exception"):
        diags.append(Diagnostic(severity="error", category=DiagnosticCategory.INTERNAL,
                                message=f"Parser exception: {raw['exception']}"))
    model = SemanticModel.model_validate(raw["model"]) if raw.get("model") else None
    syntax_ok = not any(d.category == DiagnosticCategory.SYNTAX and d.severity == "error" for d in diags) \
        and not raw.get("exception")
    return ValidationResult(
        validator="sysml-v2-pilot-implementation", validator_version=version, valid=bool(raw.get("valid")),
        syntax_ok=syntax_ok, diagnostics=diags, model=model, exception=raw.get("exception"),
        elapsed_ms=raw.get("elapsed_ms"),
    )


class PilotValidator(Validator):
    """Persistent JSON-lines client for the Java bridge."""

    name = "sysml-v2-pilot-implementation"

    def __init__(self, cfg: ValidatorConfig | None = None, auto_install: bool = False) -> None:
        self.toolchain = PilotToolchain(cfg)
        self.cfg = self.toolchain.cfg
        if auto_install and not self.toolchain.is_installed():
            self.toolchain.install()
        self._proc: subprocess.Popen[str] | None = None
        self._lock = threading.Lock()
        self._counter = 0
        self.library_load_ms: float | None = None

    @property
    def version(self) -> str:
        return self.toolchain.version

    def _start(self) -> None:
        cmd = self.toolchain.command("--server")
        log.debug("Starting parser bridge: %s", " ".join(cmd))
        self._proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                      stderr=subprocess.DEVNULL, text=True, encoding="utf-8", bufsize=1)
        line = self._readline(timeout=max(self.cfg.timeout_s, 180))
        try:
            ready = json.loads(line)
        except (json.JSONDecodeError, TypeError) as exc:
            self.close()
            raise ValidatorUnavailable(f"Parser bridge failed to start: {line!r}") from exc
        self.library_load_ms = ready.get("library_load_ms")

    def _readline(self, timeout: float) -> str | None:
        assert self._proc and self._proc.stdout
        result: list[str | None] = [None]

        def reader() -> None:
            result[0] = self._proc.stdout.readline()  # type: ignore[union-attr]

        t = threading.Thread(target=reader, daemon=True)
        t.start()
        t.join(timeout)
        if t.is_alive():
            self.close()
            raise TimeoutError(f"SysML parser did not answer within {timeout}s")
        return result[0]

    def validate_text(self, text: str, source_id: str | None = None) -> ValidationResult:
        with self._lock:
            for attempt in range(2):
                try:
                    if self._proc is None or self._proc.poll() is not None:
                        self._start()
                    self._counter += 1
                    req = json.dumps({"id": source_id or f"model-{self._counter}", "text": text})
                    assert self._proc and self._proc.stdin
                    self._proc.stdin.write(req + "\n")
                    self._proc.stdin.flush()
                    line = self._readline(timeout=self.cfg.timeout_s)
                    if not line:
                        raise RuntimeError("parser bridge closed its output")
                    return _to_result(json.loads(line), self.version)
                except ValidatorUnavailable:
                    raise
                except TimeoutError as exc:
                    return ValidationResult(
                        validator=self.name, validator_version=self.version, valid=False, syntax_ok=False,
                        diagnostics=[Diagnostic(severity="error", category=DiagnosticCategory.INTERNAL,
                                                message=str(exc))], exception=str(exc))
                except (OSError, RuntimeError, json.JSONDecodeError) as exc:
                    self.close()
                    if attempt == 1:
                        raise ValidatorUnavailable(f"SysML parser bridge failed: {exc}") from exc
        raise ValidatorUnavailable("unreachable")

    def close(self) -> None:
        if self._proc is not None:
            try:
                if self._proc.stdin:
                    self._proc.stdin.close()
                self._proc.terminate()
                self._proc.wait(timeout=5)
            except Exception:  # pragma: no cover
                self._proc.kill()
            self._proc = None


def validate_files_once(paths: list[str], cfg: ValidatorConfig | None = None) -> list[ValidationResult]:
    """Validate files with a short-lived bridge process (used by the CLI)."""
    with PilotValidator(cfg) as v:
        return [v.validate_file(p) for p in paths]
