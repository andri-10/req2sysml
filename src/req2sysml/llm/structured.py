"""Structured (schema-validated) output on top of free-text LLM completions.

Provider-native JSON modes differ widely, so Req2SysML asks for a JSON object
that matches a JSON Schema, extracts it, validates it with Pydantic, and on
failure sends the validation error back for a bounded number of corrections.
"""

from __future__ import annotations

import json
import re
from collections.abc import Callable
from typing import TypeVar

from pydantic import BaseModel, ValidationError

from .base import LLMClient, LLMError, LLMResponse, Message

T = TypeVar("T", bound=BaseModel)

_FENCE = re.compile(r"```(?P<lang>[A-Za-z0-9_+-]*)[ \t]*\n(?P<body>.*?)```", re.S)


def extract_json(text: str) -> object:
    """Extract the first JSON object/array from a model response."""
    for m in _FENCE.finditer(text):
        if m.group("lang").lower() in ("json", ""):
            try:
                return json.loads(m.group("body"))
            except json.JSONDecodeError:
                continue
    start = min((i for i in (text.find("{"), text.find("[")) if i >= 0), default=-1)
    if start < 0:
        raise ValueError("no JSON object found in response")
    decoder = json.JSONDecoder()
    obj, _ = decoder.raw_decode(text[start:])
    return obj


def extract_code_block(text: str, languages: tuple[str, ...] = ("sysml", "sysmlv2", "kerml", "")) -> str:
    """Extract the SysML code from a response (largest fenced block of an accepted language)."""
    blocks = [m.group("body") for m in _FENCE.finditer(text) if m.group("lang").lower() in languages]
    if blocks:
        return max(blocks, key=len).strip() + "\n"
    # unterminated fence (truncated output)
    m = re.search(r"```(?:sysml|sysmlv2)?[ \t]*\n(.*)$", text, re.S)
    if m:
        return m.group(1).strip() + "\n"
    return text.strip() + "\n"


def complete_json(client: LLMClient, system: str, prompt: str, schema: type[T], *,
                  max_corrections: int = 2, on_response: Callable[[LLMResponse], None] | None = None,
                  postprocess: Callable[[object], object] | None = None) -> T:
    messages = [Message("user", prompt)]
    last_error = ""
    for _ in range(max_corrections + 1):
        resp = client.complete(system, messages)
        if on_response:
            on_response(resp)
        try:
            data = extract_json(resp.text)
            if postprocess:
                data = postprocess(data)
            return schema.model_validate(data)
        except (ValueError, ValidationError) as exc:
            last_error = str(exc)[:4000]
            messages = messages + [
                Message("assistant", resp.text),
                Message("user", "Your previous answer could not be parsed or did not match the required JSON "
                                f"schema. Error:\n{last_error}\n\nReturn ONLY the corrected JSON object."),
            ]
    raise LLMError(f"structured output failed schema validation: {last_error}")
