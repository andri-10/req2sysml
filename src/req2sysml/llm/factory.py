"""Create an LLM client from configuration."""

from __future__ import annotations

from ..config import LLMConfig
from .base import LLMClient, LLMError


def create_client(cfg: LLMConfig) -> LLMClient:
    common = dict(temperature=cfg.temperature, max_tokens=cfg.max_tokens, timeout_s=cfg.timeout_s,
                  max_retries=cfg.max_retries, input_price_per_mtok=cfg.input_price_per_mtok,
                  output_price_per_mtok=cfg.output_price_per_mtok)
    if cfg.provider == "anthropic":
        from .anthropic_client import AnthropicClient

        return AnthropicClient(cfg.model, base_url=cfg.base_url, **common)
    if cfg.provider == "openai":
        from .openai_client import OpenAIClient

        return OpenAIClient(cfg.model, base_url=cfg.base_url, **common)
    if cfg.provider == "claude-cli":
        from .claude_cli import ClaudeCLIClient

        return ClaudeCLIClient(cfg.model, **common)
    if cfg.provider == "mock":
        import json
        import os
        from pathlib import Path

        from .mock import MockLLMClient

        script = None
        if os.environ.get("REQ2SYSML_MOCK_SCRIPT"):
            # JSON object {stage: [response, ...]} - deterministic offline runs (tests, CI demo)
            script = json.loads(Path(os.environ["REQ2SYSML_MOCK_SCRIPT"]).read_text(encoding="utf-8"))
        return MockLLMClient(script=script, model=cfg.model)
    raise LLMError(f"Unknown LLM provider: {cfg.provider}")
