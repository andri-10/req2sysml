"""Stage 6: parser-driven autonomous repair loop.

validate -> (errors?) -> LLM targeted fix -> save -> validate ... until the
model is valid, the attempt budget is exhausted, or the loop is unproductive
(identical output, or the identical error set repeated `patience` times).
Every model version and its diagnostics are persisted by the caller-supplied
``persist`` callback.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

from ..llm import LLMClient, LLMResponse, extract_code_block
from ..prompting import guide_text, number_lines, render
from ..schemas import RepairAttempt, ValidationResult
from ..validation.base import Validator

MAX_DIAGNOSTICS_IN_PROMPT = 40


def requirement_ids_in_model(result: ValidationResult | None, text: str) -> set[str]:
    """IDs present as requirement short names. Uses the parsed model when available."""
    ids: set[str] = set()
    if result is not None and result.model is not None:
        ids |= {r.short_name for r in result.model.requirements if r.short_name}
    if not ids or (result is not None and not result.syntax_ok):
        # When parsing failed the semantic model is partial; fall back to a lexical scan of the
        # short-name markers. This is bookkeeping only, never used to decide validity.
        import re

        ids |= set(re.findall(r"<'([^'\n]+)'>", text))
    return ids


def format_diagnostics(result: ValidationResult, limit: int = MAX_DIAGNOSTICS_IN_PROMPT) -> str:
    errs = result.errors
    lines = [d.render() for d in errs[:limit]]
    if len(errs) > limit:
        lines.append(f"... and {len(errs) - limit} more errors")
    return "\n".join(lines) if lines else "(no errors)"


@dataclass
class RepairOutcome:
    model: str
    validation: ValidationResult
    attempts: list[RepairAttempt] = field(default_factory=list)
    stop_reason: str = "valid"
    repairs_used: int = 0


class RepairLoop:
    def __init__(self, client: LLMClient, validator: Validator, max_repairs: int = 5, patience: int = 2,
                 on_response: Callable[[str, LLMResponse], None] | None = None,
                 persist: Callable[[int, str, ValidationResult], tuple[str | None, str | None]] | None = None,
                 required_ids: list[str] | None = None, syntax_guide: bool = True) -> None:
        self.guide = guide_text(syntax_guide)
        self.client = client
        self.validator = validator
        self.max_repairs = max_repairs
        self.patience = patience
        self.on_response = on_response
        self.persist = persist
        self.required_ids = required_ids or []

    def _record(self, iteration: int, model: str, result: ValidationResult, prev_model: str | None) -> RepairAttempt:
        paths = self.persist(iteration, model, result) if self.persist else (None, None)
        present = requirement_ids_in_model(result, model)
        lost = [rid for rid in self.required_ids if rid not in present]
        return RepairAttempt(
            iteration=iteration, model_path=paths[0], diagnostics_path=paths[1], valid=result.valid,
            error_count=len(result.errors), error_signatures=sorted({d.signature() for d in result.errors}),
            unchanged_from_previous=prev_model is not None and prev_model.strip() == model.strip(),
            lost_requirement_ids=lost,
        )

    def run(self, model: str, initial: ValidationResult | None = None) -> RepairOutcome:
        result = initial or self.validator.validate_text(model)
        attempts = [self._record(0, model, result, None)]
        if result.valid:
            return RepairOutcome(model, result, attempts, "valid", 0)
        if self.max_repairs == 0:
            return RepairOutcome(model, result, attempts, "repair_disabled", 0)

        best_model, best_result = model, result
        repeat = 0
        history: list[str] = []
        for i in range(1, self.max_repairs + 1):
            prompt = render(
                "repair_user", attempt=i, max_attempts=self.max_repairs, diagnostics=format_diagnostics(result),
                history=("\n## Previous attempts\n" + "\n".join(history) + "\n") if history else "",
                required_ids=", ".join(self.required_ids) or "(all IDs currently in the model)",
                numbered_model=number_lines(model),
            )
            try:
                resp = self.client.complete(render("repair_system", guide=self.guide), prompt)
            except Exception as exc:  # LLM failure ends the loop honestly
                attempts[-1].note = f"repair call failed: {exc}"
                return RepairOutcome(best_model, best_result, attempts, "llm_error", i - 1)
            if self.on_response:
                self.on_response("repair", resp)
            new_model = extract_code_block(resp.text)
            new_result = self.validator.validate_text(new_model)
            attempt = self._record(i, new_model, new_result, model)
            attempts.append(attempt)
            history.append(f"- attempt {i}: {len(result.errors)} -> {len(new_result.errors)} errors")
            if attempt.lost_requirement_ids:
                attempt.note = f"repair dropped requirement IDs: {', '.join(attempt.lost_requirement_ids)}"
            if new_result.valid:
                return RepairOutcome(new_model, new_result, attempts, "valid", i)
            if attempt.unchanged_from_previous:
                return RepairOutcome(best_model, best_result, attempts, "unchanged_output", i)
            same = set(attempt.error_signatures) == set(attempts[-2].error_signatures)
            repeat = repeat + 1 if same else 0
            # Keep the version with the fewest errors as the fallback result.
            if len(new_result.errors) <= len(best_result.errors):
                best_model, best_result = new_model, new_result
            model, result = new_model, new_result
            if repeat >= self.patience:
                return RepairOutcome(best_model, best_result, attempts, "repeated_errors", i)
        return RepairOutcome(best_model, best_result, attempts, "max_repairs_reached", self.max_repairs)
