"""OpenAI-compatible Chat Completions provider.

Works with the OpenAI API (OPENAI_API_KEY) and with local OpenAI-compatible
servers such as Ollama (base_url http://localhost:11434/v1), vLLM or LM Studio.
"""

from __future__ import annotations

import os

from .base import LLMClient, LLMError, LLMResponse, Message


class OpenAIClient(LLMClient):
    provider = "openai"

    def __init__(self, model: str, base_url: str | None = None, **kw) -> None:
        super().__init__(model, **kw)
        try:
            import openai
        except ImportError as exc:  # pragma: no cover - optional dependency
            raise LLMError("Install the 'openai' extra: pip install 'req2sysml[openai]'") from exc
        key = os.environ.get("OPENAI_API_KEY")
        if not key and not base_url:
            raise LLMError("OPENAI_API_KEY is not set (or configure llm.base_url for a local server)")
        self._client = openai.OpenAI(api_key=key or "local", base_url=base_url, timeout=self.timeout_s,
                                     max_retries=0)

    def _complete(self, system: str, messages: list[Message]) -> LLMResponse:
        msgs = [{"role": "system", "content": system}] + [{"role": m.role, "content": m.content} for m in messages]
        kwargs = dict(model=self.model, messages=msgs, max_completion_tokens=self.max_tokens)
        if self.temperature is not None:
            kwargs["temperature"] = self.temperature
        resp = self._client.chat.completions.create(**kwargs)
        u = resp.usage
        cached = getattr(getattr(u, "prompt_tokens_details", None), "cached_tokens", 0) or 0 if u else 0
        return LLMResponse(
            text=resp.choices[0].message.content or "", model=resp.model, provider=self.provider,
            input_tokens=(u.prompt_tokens - cached) if u else 0, output_tokens=u.completion_tokens if u else 0,
            cache_read_tokens=cached,
        )
