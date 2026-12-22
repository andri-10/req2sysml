"""Provider-independent LLM interface."""

from __future__ import annotations

import time
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Literal


class LLMError(RuntimeError):
    """Raised when a provider call fails after retries."""


@dataclass
class Message:
    role: Literal["user", "assistant"]
    content: str


@dataclass
class LLMResponse:
    text: str
    model: str
    provider: str
    input_tokens: int = 0
    output_tokens: int = 0
    cache_read_tokens: int = 0
    cache_write_tokens: int = 0
    cost_usd: float | None = None
    latency_s: float = 0.0
    raw: dict[str, Any] = field(default_factory=dict)


class LLMClient(ABC):
    provider: str = "abstract"

    def __init__(self, model: str, *, temperature: float | None = 0.0, max_tokens: int = 16000,
                 timeout_s: float = 900.0, max_retries: int = 2,
                 input_price_per_mtok: float | None = None, output_price_per_mtok: float | None = None) -> None:
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.timeout_s = timeout_s
        self.max_retries = max_retries
        self.input_price_per_mtok = input_price_per_mtok
        self.output_price_per_mtok = output_price_per_mtok

    @abstractmethod
    def _complete(self, system: str, messages: list[Message]) -> LLMResponse: ...

    def complete(self, system: str, messages: list[Message] | str) -> LLMResponse:
        if isinstance(messages, str):
            messages = [Message("user", messages)]
        last: Exception | None = None
        for attempt in range(self.max_retries + 1):
            start = time.perf_counter()
            try:
                resp = self._complete(system, messages)
                resp.latency_s = resp.latency_s or (time.perf_counter() - start)
                if resp.cost_usd is None:
                    resp.cost_usd = self._estimate_cost(resp)
                return resp
            except LLMError as exc:  # provider-level failure
                last = exc
            except Exception as exc:  # network etc.
                last = exc
            if attempt < self.max_retries:
                time.sleep(min(30.0, 2.0 * (2**attempt)))
        raise LLMError(f"{self.provider}:{self.model} failed after {self.max_retries + 1} attempts: {last}")

    def _estimate_cost(self, resp: LLMResponse) -> float | None:
        from .pricing import estimate_cost

        return estimate_cost(
            self.model, resp.input_tokens, resp.output_tokens, resp.cache_read_tokens, resp.cache_write_tokens,
            self.input_price_per_mtok, self.output_price_per_mtok,
        )

    def describe(self) -> dict[str, Any]:
        return {"provider": self.provider, "model": self.model, "temperature": self.temperature,
                "max_tokens": self.max_tokens}
