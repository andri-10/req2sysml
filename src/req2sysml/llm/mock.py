"""Deterministic scripted LLM used by unit tests and CI (no network, no cost)."""

from __future__ import annotations

from collections.abc import Callable

from .base import LLMClient, LLMError, LLMResponse, Message

Responder = Callable[[str, list[Message]], str]


class MockLLMClient(LLMClient):
    """Returns scripted responses.

    ``script`` maps a stage tag (found in the system prompt as ``[stage:<tag>]``)
    to either a list of responses (consumed in order) or a callable.
    """

    provider = "mock"

    def __init__(self, script: dict[str, list[str] | Responder] | None = None, model: str = "mock-model",
                 **kw) -> None:
        kw.setdefault("max_retries", 0)
        super().__init__(model, **kw)
        self.script = script or {}
        self.calls: list[tuple[str, str]] = []

    @staticmethod
    def stage_of(system: str) -> str:
        marker = "[stage:"
        i = system.find(marker)
        if i < 0:
            return "default"
        return system[i + len(marker): system.index("]", i)]

    def _complete(self, system: str, messages: list[Message]) -> LLMResponse:
        stage = self.stage_of(system)
        self.calls.append((stage, messages[-1].content))
        entry = self.script.get(stage, self.script.get("default"))
        if entry is None:
            raise LLMError(f"MockLLMClient has no scripted response for stage '{stage}'")
        if callable(entry):
            text = entry(system, messages)
        else:
            if not entry:
                raise LLMError(f"MockLLMClient ran out of scripted responses for stage '{stage}'")
            text = entry.pop(0) if len(entry) > 1 else entry[0]
        n_in = sum(len(m.content) for m in messages) // 4 + len(system) // 4
        return LLMResponse(text=text, model=self.model, provider=self.provider, input_tokens=n_in,
                           output_tokens=len(text) // 4, cost_usd=0.0)
