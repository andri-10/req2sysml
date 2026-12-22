"""Reproducible benchmark runner.

For every (model configuration x case x repetition) the runner executes the configured
strategies. With ``paired_pipeline: true`` (default) strategy B (pipeline without repair) is
not sampled separately: it is evaluated on the *initial* model of the strategy C run
(``models/model_v0.sysml``), which is exactly the B pipeline output. This paired design
isolates the effect of the repair loop from sampling noise. Set ``paired_pipeline: false``
to run B independently.
"""

from __future__ import annotations

import hashlib
import json
import platform
import subprocess
import sys
import time
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import yaml

from .. import __version__
from ..agent import Req2SysMLAgent
from ..config import load_settings, normalize_strategy
from ..resources import prompts_dir, repo_root
from ..validation import PilotValidator
from .dataset import load_cases


def _git_commit() -> str | None:
    root = repo_root()
    if not root:
        return None
    try:
        out = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True, timeout=10)
        dirty = subprocess.run(["git", "status", "--porcelain", "--", "src", "prompts", "java", "configs"], cwd=root,
                               capture_output=True, text=True, timeout=10).stdout.strip()
        return out.stdout.strip() + ("-dirty" if dirty else "")
    except Exception:
        return None


def prompt_hashes() -> dict[str, str]:
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest()[:16] for p in sorted(prompts_dir().iterdir())
            if p.is_file()}


def run_dir_for(out: Path, label: str, case_id: str, rep: int, strategy: str) -> Path:
    return out / label / case_id / f"rep{rep}" / strategy


def load_experiment(config_path: str | Path) -> dict[str, Any]:
    return yaml.safe_load(Path(config_path).read_text())


def run_benchmark(dataset: str | Path, config_path: str | Path, output_dir: str | Path | None = None,
                  split: str | None = None, case_filter: list[str] | None = None, resume: bool = True,
                  workers: int | None = None, progress: Callable[[str], None] | None = None,
                  client_factory: Callable[[dict], Any] | None = None) -> Path:
    exp = load_experiment(config_path)
    log = progress or print
    out = Path(output_dir or exp.get("output_dir", "results/runs"))
    out.mkdir(parents=True, exist_ok=True)
    split = split or exp.get("split", "test")
    cases = load_cases(dataset, split=split, ids=case_filter or exp.get("cases"))
    strategies = [normalize_strategy(s) for s in exp.get("strategies", ["single-shot", "pipeline", "agentic"])]
    paired = exp.get("paired_pipeline", True)
    run_strategies = [s for s in strategies if not (paired and s == "pipeline" and "agentic" in strategies)]
    base = load_settings(config_path)
    validator = PilotValidator(base.validator)

    meta = {
        "experiment": exp.get("name", "experiment"), "started": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "req2sysml_version": __version__, "git_commit": _git_commit(), "python": sys.version.split()[0],
        "platform": platform.platform(), "validator": validator.name, "validator_version": validator.version,
        "dataset": str(dataset), "split": split, "cases": [c.id for c in cases], "strategies": strategies,
        "paired_pipeline": paired, "models": exp.get("models"), "pipeline": base.pipeline.model_dump(),
        "repetitions": exp.get("repetitions", 1), "prompt_sha256": prompt_hashes(), "config": exp,
    }
    (out / f"experiment_{time.strftime('%Y%m%d-%H%M%S')}.json").write_text(json.dumps(meta, indent=2))

    tasks = []
    for m in exp["models"]:
        reps = m.get("repetitions", exp.get("repetitions", 1))
        for rep in range(1, reps + 1):
            for case in cases:
                for strat in run_strategies:
                    rd = run_dir_for(out, m["label"], case.id, rep, strat)
                    if resume and (rd / "state.json").exists():
                        st = json.loads((rd / "state.json").read_text())
                        if st.get("stage") == "done":
                            continue
                    tasks.append((m, rep, case, strat, rd))
    log(f"{len(tasks)} runs to execute ({len(cases)} cases, strategies={run_strategies}, paired={paired})")

    def execute(task):
        m, rep, case, strat, rd = task
        settings = base.with_overrides(**{"llm.provider": m.get("provider"), "llm.model": m["model"],
                                          "llm.base_url": m.get("base_url"), "pipeline.strategy": strat,
                                          "pipeline.syntax_guide": m.get("syntax_guide")})
        client = client_factory(m) if client_factory else None
        agent = Req2SysMLAgent(settings, client=client, validator=validator, progress=lambda *_: None)
        t0 = time.perf_counter()
        st = agent.run(case.document, rd, strategy=strat, run_id=f"{m['label']}/{case.id}/rep{rep}/{strat}")
        return (f"{m['label']:<12} {case.id:<26} rep{rep} {strat:<11} stage={st.stage} "
                f"valid0={st.initial_validation.valid if st.initial_validation else None} "
                f"valid={st.validation.valid if st.validation else None} repairs={st.repair_count} "
                f"cost={st.usage_totals()['cost_usd']} {time.perf_counter() - t0:.0f}s")

    n_workers = workers or exp.get("workers", 1)
    try:
        with ThreadPoolExecutor(max_workers=n_workers) as pool:
            futures = [pool.submit(execute, t) for t in tasks]
            for i, f in enumerate(as_completed(futures), start=1):
                try:
                    log(f"[{i}/{len(tasks)}] {f.result()}")
                except Exception as exc:  # pragma: no cover - logged, run dir keeps state
                    log(f"[{i}/{len(tasks)}] run crashed: {exc}")
    finally:
        validator.close()
    return out
