"""Stage 3: requirement-driven architecture generation + consistency checks."""

from __future__ import annotations

import json
import re
from collections.abc import Callable

from ..llm import LLMClient, LLMResponse, complete_json
from ..prompting import render
from ..schemas import AllocationSpec, Architecture, RequirementSet, VerificationSpec

_IDENT = re.compile(r"[^A-Za-z0-9_]")


def _ident(name: str, upper: bool) -> str:
    parts = [p for p in re.split(r"[^A-Za-z0-9]+", name) if p]
    if not parts:
        return "Unnamed" if upper else "unnamed"
    s = "".join(p[:1].upper() + p[1:] for p in parts)
    s = s if upper else s[:1].lower() + s[1:]
    if s[0].isdigit():
        s = ("N" if upper else "n") + s
    return _IDENT.sub("", s)


def check_architecture(arch: Architecture, reqs: RequirementSet) -> list[str]:
    """Return consistency findings (also appended to the architecture assumptions log)."""
    findings: list[str] = []
    names = arch.component_names()
    ids = set(reqs.ids())
    allocated = {a.requirement_id for a in arch.allocations}
    verified = {rid for v in arch.verifications for rid in v.requirement_ids}
    for rid in sorted(ids - allocated):
        findings.append(f"requirement {rid} is not allocated to any component")
    for rid in sorted(ids - verified):
        findings.append(f"requirement {rid} has no verification entry")
    for a in arch.allocations:
        if a.requirement_id not in ids:
            findings.append(f"allocation references unknown requirement {a.requirement_id}")
        for c in a.components:
            if c not in names:
                findings.append(f"allocation of {a.requirement_id} references unknown component {c}")
    for c in arch.components:
        if c.parent and c.parent not in names:
            findings.append(f"component {c.usage_name} has unknown parent {c.parent}")
    used = {c for a in arch.allocations for c in a.components}
    for c in arch.components:
        if not c.external and c.usage_name not in used and not any(
                x.parent == c.usage_name for x in arch.components):
            findings.append(f"component {c.usage_name} satisfies no requirement (possibly unnecessary)")
    return findings


def _sanitize(data: object) -> object:
    if isinstance(data, dict):
        data["system_name"] = _ident(str(data.get("system_name", "System")), upper=True)
        for c in data.get("components", []) or []:
            c["name"] = _ident(str(c.get("name", "")), upper=True)
            c["usage_name"] = _ident(str(c.get("usage_name") or c.get("name", "")), upper=False)
    return data


class ArchitectureGenerator:
    def __init__(self, client: LLMClient, on_response: Callable[[str, LLMResponse], None] | None = None) -> None:
        self.client = client
        self.on_response = on_response

    def generate(self, reqs: RequirementSet) -> Architecture:
        payload = [{"id": r.id, "text": r.normalized_text, "type": r.type, "subtype": r.subtype,
                    "constraints": [c.model_dump(exclude_none=True) for c in r.constraints]}
                   for r in reqs.requirements]
        arch = complete_json(
            self.client, render("architecture_system"),
            render("architecture_user", requirements=json.dumps(payload, indent=1)), Architecture,
            on_response=(lambda r: self.on_response("architecture", r)) if self.on_response else None,
            postprocess=_sanitize,
        )
        # Deterministic completion: never silently drop a requirement.
        ids = reqs.ids()
        allocated = {a.requirement_id for a in arch.allocations}
        internal = [c.usage_name for c in arch.components if not c.external]
        for rid in ids:
            if rid not in allocated and internal:
                arch.allocations.append(AllocationSpec(requirement_id=rid, components=[internal[0]],
                                                       rationale="auto-allocated: missing in LLM output"))
                arch.assumptions.append(f"{rid} was not allocated by the model; allocated to {internal[0]} "
                                        "by default (review needed)")
        verified = {rid for v in arch.verifications for rid in v.requirement_ids}
        missing = [rid for rid in ids if rid not in verified]
        if missing:
            arch.verifications.append(VerificationSpec(name="residualVerification", requirement_ids=missing,
                                                       description="auto-added: missing in LLM output"))
            arch.assumptions.append(f"verification added by default for {', '.join(missing)} (review needed)")
        for finding in check_architecture(arch, reqs):
            arch.assumptions.append(f"[consistency] {finding}")
        return arch
