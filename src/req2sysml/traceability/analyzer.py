"""Stage 7: traceability analysis on the parser's semantic model.

Inputs are the extracted requirements (what *should* be traced) and the
semantic model exported by the SysML v2 Pilot Implementation (what *is*
traced, with name resolution done by the real parser). Coverage counts
well-formed, resolved links; semantic correctness of a link is assessed
separately against reference annotations in :mod:`req2sysml.evaluation`.
"""

from __future__ import annotations

from collections import defaultdict

from ..schemas import (
    ParsedRequirement,
    RequirementSet,
    TraceabilityReport,
    TraceIssue,
    TraceRow,
    TraceStatus,
    ValidationResult,
)

# Element kinds that can legitimately satisfy a requirement (structural/behavioural features).
STRUCTURAL_KINDS = {
    "PartUsage", "PortUsage", "ItemUsage", "ConnectionUsage", "InterfaceUsage", "FlowUsage",
    "ActionUsage", "StateUsage", "UseCaseUsage", "OccurrenceUsage", "AllocationUsage", "ReferenceUsage",
    "PerformActionUsage", "ExhibitStateUsage", "SuccessionFlowUsage",
}


def _short(qn: str | None) -> str:
    if not qn:
        return "?"
    parts = qn.split("::")
    return "::".join(parts[1:]) if len(parts) > 1 else qn


def analyze_traceability(reqs: RequirementSet, result: ValidationResult | None) -> TraceabilityReport:
    rows: list[TraceRow] = []
    issues: list[TraceIssue] = []
    if result is None or result.model is None:
        for r in reqs.requirements:
            rows.append(TraceRow(requirement_id=r.id, requirement_text=r.normalized_text,
                                 classification=_classification(r.type, r.subtype),
                                 issues=["model could not be parsed"]))
        issues.append(TraceIssue(kind="model_not_parsed", detail="no semantic model available from the parser"))
        return TraceabilityReport(analysis_basis="unavailable", rows=rows, issues=issues,
                                  n_requirements=len(reqs.requirements))

    model = result.model
    usages: dict[str, list[ParsedRequirement]] = defaultdict(list)
    for pr in model.requirements:
        if pr.role == "usage" and pr.short_name:
            usages[pr.short_name].append(pr)
    expected = set(reqs.ids())

    # duplicates / invalid IDs
    for rid, prs in usages.items():
        if len(prs) > 1:
            issues.append(TraceIssue(kind="duplicate_requirement", requirement_id=rid,
                                     detail=f"{len(prs)} requirement usages carry ID {rid}: "
                                            + ", ".join(_short(p.qualified_name) for p in prs)))
        if rid not in expected:
            issues.append(TraceIssue(kind="invalid_requirement_id", requirement_id=rid,
                                     detail=f"model requirement {_short(prs[0].qualified_name)} has ID {rid} "
                                            "that is not among the extracted requirements"))
    for pr in model.requirements:
        if pr.role == "usage" and not pr.short_name and pr.qualified_name and pr.qualified_name.count("::") <= 1:
            issues.append(TraceIssue(kind="invalid_requirement_id",
                                     detail=f"top-level requirement {_short(pr.qualified_name)} has no ID"))

    # relationship well-formedness
    sat_by_req: dict[str, list[str]] = defaultdict(list)
    for s in model.satisfy:
        where = f"line {s.line}" if s.line else "?"
        if s.declares_new_requirement:
            issues.append(TraceIssue(kind="satisfy_declares_new_requirement",
                                     detail=f"{where}: '{s.source_text}' declares a new requirement instead of "
                                            "referencing an existing one"))
            continue
        if not s.requirement_resolved or not s.requirement:
            issues.append(TraceIssue(kind="dangling_satisfy", detail=f"{where}: '{s.source_text}' does not "
                                                                    "resolve to a requirement"))
            continue
        if not s.satisfied_by_resolved or not s.satisfied_by:
            issues.append(TraceIssue(kind="satisfied_by_nonexistent_element", requirement_id=s.requirement_req_id,
                                     detail=f"{where}: '{s.source_text}' has no resolvable satisfying element"))
            continue
        if s.satisfied_by_kind not in STRUCTURAL_KINDS:
            issues.append(TraceIssue(kind="satisfied_by_non_structural_element", requirement_id=s.requirement_req_id,
                                     detail=f"{where}: satisfied by {s.satisfied_by_kind} "
                                            f"{_short(s.satisfied_by)}"))
            continue
        sat_by_req[s.requirement].append(_short(s.satisfied_by))

    ver_by_req: dict[str, list[str]] = defaultdict(list)
    for v in model.verify:
        where = f"line {v.line}" if v.line else "?"
        if not v.requirement_resolved or not v.requirement:
            issues.append(TraceIssue(kind="dangling_verify", detail=f"{where}: verify '{v.source_text}' does not "
                                                                   "resolve to a requirement"))
            continue
        if not v.verification_case:
            issues.append(TraceIssue(kind="dangling_verify", requirement_id=v.requirement_req_id,
                                     detail=f"{where}: verify of {_short(v.requirement)} outside a verification case"))
            continue
        ver_by_req[v.requirement].append(_short(v.verification_case))

    n_sat = n_ver = n_elem = 0
    for r in reqs.requirements:
        row = TraceRow(requirement_id=r.id, requirement_text=r.normalized_text,
                       classification=_classification(r.type, r.subtype))
        if r.ambiguity:
            # a link to a vague requirement is still a link; make the weakness visible in the RTM
            row.issues.append("ambiguous source requirement: " + "; ".join(r.ambiguity))
            issues.append(TraceIssue(kind="ambiguous_requirement", requirement_id=r.id, detail="; ".join(r.ambiguity)))
        prs = usages.get(r.id, [])
        if not prs:
            row.issues.append("no requirement element with this ID in the model")
            issues.append(TraceIssue(kind="missing_requirement_element", requirement_id=r.id,
                                     detail=f"requirement {r.id} is not represented in the model"))
            row.satisfaction_status = row.verification_status = TraceStatus.MISSING
            issues.append(TraceIssue(kind="unsatisfied_requirement", requirement_id=r.id, detail="no satisfy link"))
            issues.append(TraceIssue(kind="unverified_requirement", requirement_id=r.id, detail="no verify link"))
            rows.append(row)
            continue
        n_elem += 1
        row.model_element = ", ".join(_short(p.qualified_name) for p in prs)
        qns = {p.qualified_name for p in prs}
        sat = sorted({x for q in qns for x in sat_by_req.get(q, [])})
        ver = sorted({x for q in qns for x in ver_by_req.get(q, [])})
        row.satisfied_by, row.verified_by = sat, ver
        row.satisfaction_status = TraceStatus.LINKED if sat else TraceStatus.MISSING
        row.verification_status = TraceStatus.LINKED if ver else TraceStatus.MISSING
        if sat:
            n_sat += 1
        else:
            row.issues.append("unsatisfied")
            issues.append(TraceIssue(kind="unsatisfied_requirement", requirement_id=r.id,
                                     detail="no resolved satisfy relationship"))
        if ver:
            n_ver += 1
        else:
            row.issues.append("unverified")
            issues.append(TraceIssue(kind="unverified_requirement", requirement_id=r.id,
                                     detail="no verification case verifies this requirement"))
        if len(prs) > 1:
            row.issues.append("duplicate requirement elements")
        rows.append(row)

    # attach dangling-link issues to rows when they name a requirement
    by_id = {row.requirement_id: row for row in rows}
    for iss in issues:
        if iss.kind in {"dangling_satisfy", "satisfied_by_nonexistent_element", "satisfied_by_non_structural_element"} \
                and iss.requirement_id in by_id:
            by_id[iss.requirement_id].issues.append(iss.kind.replace("_", " "))

    n = len(reqs.requirements) or 1
    return TraceabilityReport(
        rows=rows, issues=issues, n_requirements=len(reqs.requirements),
        satisfaction_coverage=n_sat / n, verification_coverage=n_ver / n, requirement_element_coverage=n_elem / n,
    )


def _classification(t: str, st: str | None) -> str:
    return f"{t} ({st})" if st else str(t)
