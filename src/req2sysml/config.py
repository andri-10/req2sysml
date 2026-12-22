"""Configuration: YAML files + environment variables (never secrets in files)."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Literal

import yaml
from dotenv import load_dotenv
from pydantic import BaseModel, Field

from .resources import configs_dir

Strategy = Literal["single-shot", "pipeline", "agentic"]
STRATEGY_ALIASES = {
    "a": "single-shot", "single": "single-shot", "singleshot": "single-shot", "baseline": "single-shot",
    "b": "pipeline", "structured": "pipeline", "no-repair": "pipeline",
    "c": "agentic", "repair": "agentic", "agent": "agentic",
}


def normalize_strategy(value: str) -> str:
    v = value.strip().lower()
    return STRATEGY_ALIASES.get(v, v)


class LLMConfig(BaseModel):
    provider: Literal["mock", "anthropic", "openai", "claude-cli"] = "claude-cli"
    model: str = "claude-haiku-5-5"
    temperature: float | None = 0.0
    max_tokens: int = 16000
    timeout_s: float = 900.0
    base_url: str | None = None
    max_retries: int = 2
    # Optional explicit prices (USD per 1M tokens) for providers that do not report cost.
    input_price_per_mtok: float | None = None
    output_price_per_mtok: float | None = None


class PipelineConfig(BaseModel):
    strategy: Strategy = "agentic"
    max_repairs: int = Field(default=5, ge=0)
    separate_classification: bool = True
    # Stop when the identical error set appears this many times in a row.
    repeated_error_patience: int = Field(default=2, ge=1)
    max_document_chars: int = 60000
    # Ablation switch: include the validated SysML v2 syntax guide in generation/repair prompts.
    syntax_guide: bool = True


class ValidatorConfig(BaseModel):
    kind: Literal["pilot"] = "pilot"
    pilot_version: str = "0.64.0"
    pilot_release: str = "2026-10"
    home: str = "~/.cache/req2sysml/pilot-0.64.0"
    java: str = "java"
    javac: str = "javac"
    timeout_s: float = 120.0
    jvm_args: list[str] = Field(default_factory=lambda: ["-Xmx2g"])


class Settings(BaseModel):
    llm: LLMConfig = Field(default_factory=LLMConfig)
    pipeline: PipelineConfig = Field(default_factory=PipelineConfig)
    validator: ValidatorConfig = Field(default_factory=ValidatorConfig)
    output_dir: str = "outputs"
    log_level: str = "INFO"

    def with_overrides(self, **kw: Any) -> Settings:
        data = self.model_dump()
        for dotted, value in kw.items():
            if value is None:
                continue
            section, _, key = dotted.partition(".")
            if key:
                data[section][key] = value
            else:
                data[section] = value
        return Settings.model_validate(data)


def _deep_merge(base: dict[str, Any], extra: dict[str, Any]) -> dict[str, Any]:
    out = dict(base)
    for k, v in extra.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def load_settings(path: str | Path | None = None) -> Settings:
    """Load defaults, then an optional YAML file, then environment overrides."""
    load_dotenv(override=False)
    data: dict[str, Any] = {}
    default = configs_dir() / "default.yaml"
    if default.exists():
        data = yaml.safe_load(default.read_text()) or {}
    if path:
        extra = yaml.safe_load(Path(path).read_text()) or {}
        # experiment configs keep pipeline settings under "defaults"
        extra = {k: v for k, v in extra.items() if k in {"llm", "pipeline", "validator", "output_dir", "log_level"}}
        data = _deep_merge(data, extra)
    env = os.environ
    if env.get("REQ2SYSML_PROVIDER"):
        data.setdefault("llm", {})["provider"] = env["REQ2SYSML_PROVIDER"]
    if env.get("REQ2SYSML_MODEL"):
        data.setdefault("llm", {})["model"] = env["REQ2SYSML_MODEL"]
    if env.get("REQ2SYSML_BASE_URL"):
        data.setdefault("llm", {})["base_url"] = env["REQ2SYSML_BASE_URL"]
    if env.get("REQ2SYSML_PILOT_HOME"):
        data.setdefault("validator", {})["home"] = env["REQ2SYSML_PILOT_HOME"]
    if env.get("REQ2SYSML_LOG_LEVEL"):
        data["log_level"] = env["REQ2SYSML_LOG_LEVEL"]
    return Settings.model_validate(data)
