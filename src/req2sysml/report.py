"""Human-readable per-run report."""

from __future__ import annotations

from .schemas import RunState


def run_report(state: RunState) -> str:
    u = state.usage_totals()
    v0, v = state.initial_validation, state.validation
    cost = "unknown" if u["cost_usd"] is None else f"${u['cost_usd']:.4f}"
    lines = [
        f"# Req2SysML run `{state.run_id}`", "",
        f"- Strategy: **{state.strategy}**",
        f"- LLM: `{state.config.get('llm_resolved', {}).get('provider')}` / "
        f"`{state.config.get('llm_resolved', {}).get('model')}`",
        f"- Document: `{state.document.name if state.document else '?'}`",
        f"- Final stage: `{state.stage}`; elapsed {state.elapsed_s:.1f} s",
        f"- LLM calls: {u['llm_calls']} (repair calls: {u['repair_calls']}); tokens in/out: "
        f"{u['input_tokens'] + u['cache_read_tokens'] + u['cache_write_tokens']}/{u['output_tokens']}; "
        f"cost: {cost}",
        "",
        "## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)", "",
        "| | Initial model | Final model |", "|---|---|---|",
    ]
    if v0 and v:
        c0, c1 = v0.error_counts(), v.error_counts()
        lines += [
            f"| Valid (no errors) | {v0.valid} | {v.valid} |",
            f"| Syntax errors | {c0['syntax']} | {c1['syntax']} |",
            f"| Unresolved references | {c0['unresolved_reference']} | {c1['unresolved_reference']} |",
            f"| Other semantic errors | {c0['semantic']} | {c1['semantic']} |",
            f"| Warnings | {len(v0.warnings)} | {len(v.warnings)} |",
        ]
    lines += ["", f"Repair attempts: {state.repair_count}; stop reason: `{state.repair_stop_reason}`", ""]
    if len(state.repair_attempts) > 1:
        lines += ["| Iteration | Valid | Errors | Unchanged | Lost IDs |", "|---|---|---|---|---|"]
        for a in state.repair_attempts:
            lines.append(f"| {a.iteration} | {a.valid} | {a.error_count} | {a.unchanged_from_previous} | "
                         f"{', '.join(a.lost_requirement_ids) or '-'} |")
        lines.append("")
    if v and v.errors:
        lines += ["### Unresolved parser errors", ""] + [f"- {d.render()}" for d in v.errors[:30]] + [""]
    if state.requirements:
        n = len(state.requirements.requirements)
        nf = sum(1 for r in state.requirements.requirements if r.type == "functional")
        amb = sum(1 for r in state.requirements.requirements if r.ambiguity)
        inferred = sum(1 for r in state.requirements.requirements if r.inferred_notes)
        lines += ["## 2. Requirements", "", f"- Extracted: {n} ({nf} functional, {n - nf} non-functional)",
                  f"- With ambiguity indicators: {amb}", f"- With inferred (not extracted) content: {inferred}", ""]
    if state.traceability:
        t = state.traceability
        lines += ["## 3. Traceability (parsed semantic model)", "",
                  f"- Requirement elements present: {t.requirement_element_coverage:.0%}",
                  f"- Satisfaction coverage: {t.satisfaction_coverage:.0%}",
                  f"- Verification coverage: {t.verification_coverage:.0%}",
                  f"- Issues: {len(t.issues)} (see traceability_matrix.md)", "", f"> {t.note}", ""]
    if state.architecture and state.architecture.assumptions:
        lines += ["## 4. Assumptions and inferred design decisions", ""]
        lines += [f"- {a}" for a in state.architecture.assumptions] + [""]
    if state.errors:
        lines += ["## Errors", ""] + [f"- {e}" for e in state.errors] + [""]
    return "\n".join(lines)
