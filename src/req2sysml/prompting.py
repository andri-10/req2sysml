"""Prompt rendering. Templates live in /prompts and use $placeholders."""

from __future__ import annotations

from functools import lru_cache
from string import Template

from .resources import load_prompt, prompts_dir


@lru_cache
def sysml_guide() -> str:
    example = (prompts_dir() / "_syntax_example.sysml").read_text(encoding="utf-8").strip()
    return Template(load_prompt("sysml_guide")).safe_substitute(example=example)


def render(name: str, **values: object) -> str:
    values.setdefault("guide", sysml_guide())
    return Template(load_prompt(name)).safe_substitute({k: str(v) for k, v in values.items()})


def number_lines(text: str) -> str:
    return "\n".join(f"{i:4d} | {line}" for i, line in enumerate(text.splitlines(), start=1))
