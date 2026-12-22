"""Locate bundled resources (prompts, Java bridge, configs) in a checkout or a wheel."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

_PKG = Path(__file__).resolve().parent


def _first_existing(*candidates: Path) -> Path:
    for c in candidates:
        if c.exists():
            return c
    return candidates[0]


@lru_cache
def repo_root() -> Path | None:
    root = _PKG.parent.parent
    return root if (root / "pyproject.toml").exists() else None


def prompts_dir() -> Path:
    root = repo_root()
    return _first_existing(*(p for p in [root / "prompts" if root else None, _PKG / "_prompts"] if p))


def java_src_dir() -> Path:
    root = repo_root()
    return _first_existing(*(p for p in [root / "java" / "src" if root else None, _PKG / "_java"] if p))


def configs_dir() -> Path:
    root = repo_root()
    return _first_existing(*(p for p in [root / "configs" if root else None, _PKG / "_configs"] if p))


def load_prompt(name: str) -> str:
    path = prompts_dir() / f"{name}.md"
    return path.read_text(encoding="utf-8")
