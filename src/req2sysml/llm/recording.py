"""LLM client wrapper that persists every prompt/response and usage record."""

from __future__ import annotations

from pathlib import Path

from ..schemas import LLMCallRecord
from .base import LLMClient, LLMResponse, Message
from .mock import MockLLMClient


class RecordingClient(LLMClient):
    def __init__(self, inner: LLMClient, log_dir: Path | None, records: list[LLMCallRecord]) -> None:
        super().__init__(inner.model, temperature=inner.temperature, max_tokens=inner.max_tokens,
                         timeout_s=inner.timeout_s, max_retries=0)
        self.inner = inner
        self.provider = inner.provider
        self.log_dir = log_dir
        self.records = records

    def _complete(self, system: str, messages: list[Message]) -> LLMResponse:  # pragma: no cover - unused
        raise NotImplementedError

    def complete(self, system: str, messages: list[Message] | str) -> LLMResponse:
        if isinstance(messages, str):
            messages = [Message("user", messages)]
        stage = MockLLMClient.stage_of(system)
        n = len(self.records) + 1
        prompt_path = response_path = None
        if self.log_dir is not None:
            self.log_dir.mkdir(parents=True, exist_ok=True)
            prompt_path = self.log_dir / f"{n:02d}_{stage}.prompt.md"
            body = [f"# SYSTEM\n\n{system}\n"] + [f"# {m.role.upper()}\n\n{m.content}\n" for m in messages]
            prompt_path.write_text("\n".join(body), encoding="utf-8")
        try:
            resp = self.inner.complete(system, messages)
        except Exception as exc:
            self.records.append(LLMCallRecord(stage=stage, provider=self.inner.provider, model=self.inner.model,
                                              prompt_path=str(prompt_path) if prompt_path else None,
                                              error=str(exc)[:1000]))
            raise
        if self.log_dir is not None:
            response_path = self.log_dir / f"{n:02d}_{stage}.response.md"
            response_path.write_text(resp.text, encoding="utf-8")
        self.records.append(LLMCallRecord(
            stage=stage, provider=resp.provider, model=resp.model, input_tokens=resp.input_tokens,
            output_tokens=resp.output_tokens, cache_read_tokens=resp.cache_read_tokens,
            cache_write_tokens=resp.cache_write_tokens, cost_usd=resp.cost_usd, latency_s=resp.latency_s,
            prompt_path=str(prompt_path) if prompt_path else None,
            response_path=str(response_path) if response_path else None,
        ))
        return resp
