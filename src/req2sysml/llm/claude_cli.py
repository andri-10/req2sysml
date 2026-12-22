"""Claude Code CLI provider (``claude -p``) used as a plain completion endpoint.

The CLI is invoked headless with all tools disabled, no session persistence
and a replacement system prompt, from an empty temporary working directory so
that no project context leaks into the prompt. The CLI reports real token
usage and the cost it computed, which are recorded verbatim.

Note: the CLI does not expose temperature or max-token controls, so outputs are
non-deterministic; this is documented as a threat to validity.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile

from .base import LLMClient, LLMError, LLMResponse, Message

MODEL_ALIASES = {"haiku": "haiku", "sonnet": "sonnet", "opus": "opus"}


class ClaudeCLIClient(LLMClient):
    provider = "claude-cli"

    def __init__(self, model: str, executable: str | None = None, **kw) -> None:
        super().__init__(model, **kw)
        self.executable = executable or os.environ.get("REQ2SYSML_CLAUDE_BIN") or shutil.which("claude")
        if not self.executable:
            raise LLMError("The 'claude' CLI was not found on PATH (set REQ2SYSML_CLAUDE_BIN)")

    def _complete(self, system: str, messages: list[Message]) -> LLMResponse:
        if len(messages) == 1:
            prompt = messages[0].content
        else:  # flatten multi-turn conversations into a transcript
            prompt = "\n\n".join(f"<{m.role}>\n{m.content}\n</{m.role}>" for m in messages)
        cmd = [
            self.executable, "-p", "--model", self.model, "--output-format", "json",
            "--tools", "", "--no-session-persistence", "--disable-slash-commands",
            "--strict-mcp-config", "--setting-sources", "", "--system-prompt", system,
        ]
        env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE_CODE_SESSION")}
        with tempfile.TemporaryDirectory(prefix="req2sysml-cli-") as cwd:
            try:
                proc = subprocess.run(cmd, input=prompt, capture_output=True, text=True, cwd=cwd, env=env,
                                      timeout=self.timeout_s)
            except subprocess.TimeoutExpired as exc:
                raise LLMError(f"claude CLI timed out after {self.timeout_s}s") from exc
        try:
            data = json.loads(proc.stdout)
        except json.JSONDecodeError as exc:
            raise LLMError(f"claude CLI returned non-JSON output (rc={proc.returncode}): "
                           f"{proc.stdout[:300]} {proc.stderr[:300]}") from exc
        if data.get("is_error") or data.get("subtype") not in (None, "success"):
            raise LLMError(f"claude CLI error: {str(data.get('result'))[:500]}")
        usage = data.get("usage") or {}
        model_usage = data.get("modelUsage") or {}
        resolved = next(iter(model_usage), self.model)
        return LLMResponse(
            text=data.get("result") or "", model=resolved, provider=self.provider,
            input_tokens=usage.get("input_tokens", 0) or 0, output_tokens=usage.get("output_tokens", 0) or 0,
            cache_read_tokens=usage.get("cache_read_input_tokens", 0) or 0,
            cache_write_tokens=usage.get("cache_creation_input_tokens", 0) or 0,
            cost_usd=data.get("total_cost_usd"), latency_s=(data.get("duration_ms") or 0) / 1000.0,
            raw={k: data.get(k) for k in ("session_id", "duration_api_ms", "stop_reason", "num_turns")},
        )
