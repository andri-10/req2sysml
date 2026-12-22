"""Anthropic Messages API provider (requires ANTHROPIC_API_KEY)."""

from __future__ import annotations

import os

from .base import LLMClient, LLMError, LLMResponse, Message


class AnthropicClient(LLMClient):
    provider = "anthropic"

    def __init__(self, model: str, base_url: str | None = None, **kw) -> None:
        super().__init__(model, **kw)
        try:
            import anthropic
        except ImportError as exc:  # pragma: no cover - optional dependency
            raise LLMError("Install the 'anthropic' extra: pip install 'req2sysml[anthropic]'") from exc
        if not os.environ.get("ANTHROPIC_API_KEY"):
            raise LLMError("ANTHROPIC_API_KEY is not set (see .env.example)")
        self._client = anthropic.Anthropic(base_url=base_url, timeout=self.timeout_s, max_retries=0)

    def _complete(self, system: str, messages: list[Message]) -> LLMResponse:
        kwargs = dict(model=self.model, system=system, max_tokens=self.max_tokens,
                      messages=[{"role": m.role, "content": m.content} for m in messages])
        if self.temperature is not None:
            kwargs["temperature"] = self.temperature
        # Stream to avoid HTTP timeouts on long generations.
        with self._client.messages.stream(**kwargs) as stream:
            msg = stream.get_final_message()
        text = "".join(getattr(b, "text", "") for b in msg.content)
        u = msg.usage
        return LLMResponse(
            text=text, model=msg.model, provider=self.provider,
            input_tokens=u.input_tokens or 0, output_tokens=u.output_tokens or 0,
            cache_read_tokens=getattr(u, "cache_read_input_tokens", 0) or 0,
            cache_write_tokens=getattr(u, "cache_creation_input_tokens", 0) or 0,
        )
