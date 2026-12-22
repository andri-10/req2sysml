"""Validator interface. Implementations MUST use a real SysML v2 parser."""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from ..schemas import ValidationResult


class ValidatorUnavailable(RuntimeError):
    """The real parser cannot be run (missing Java, kernel jar, ...).

    Req2SysML never falls back to regex or LLM 'validation'; callers must
    surface this blocker instead of reporting a fabricated result.
    """


class Validator(ABC):
    name: str = "abstract"

    @abstractmethod
    def validate_text(self, text: str, source_id: str | None = None) -> ValidationResult: ...

    def validate_file(self, path: str | Path) -> ValidationResult:
        p = Path(path)
        return self.validate_text(p.read_text(encoding="utf-8"), source_id=str(p))

    def close(self) -> None:  # noqa: B027 - optional hook, default no-op
        return None

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
