"""Metrics for one generated model against a frozen reference annotation.

All link metrics are computed from the semantic model exported by the real SysML v2
parser. Two views are reported (see docs/methodology.md):
  * strict: a model that fails validation contributes **no** links (its recall terms are 0)
  * as-parsed: links in the parser's (possibly partial) semantic model are used even if the
    model has errors; reported for diagnosis only.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field

from ..schemas import RequirementSet, ValidationResult
from ..traceability import STRUCTURAL_KINDS, analyze_traceability
from .dataset import Reference
from .matching import map_satisfier_all, match_requirements


def prf(tp: int, n_pred: int, n_ref: int) -> tuple[float | None, float | None, float | None]:
    p = tp / n_pred if n_pred else None
    r = tp / n_ref if n_ref else None
    if p is None or r is None:
        f = None if (p is None and r is None) else 0.0
    else:
        f = 2 * p * r / (p + r) if (p + r) else 0.0
    return p, r, f


@dataclass
class LinkCounts:
    pred_pairs: int = 0
    correct_pairs: int = 0
    ref_reqs: int = 0
    ref_reqs_hit: int = 0          # reference requirements with >=1 correct link
    ref_reqs_any: int = 0          # reference requirements with >=1 link (existence)
    unmapped_targets: int = 0      # links whose target could not be mapped to a reference component
    n_all_ref: int = 0             # denominator for coverage (all reference requirements)

    @property
    def precision(self) -> float | None:
        return self.correct_pairs / self.pred_pairs if self.pred_pairs else None

    @property
    def recall(self) -> float | None:
        return self.ref_reqs_hit / self.ref_reqs if self.ref_reqs else None

    @property
    def f1(self) -> float | None:
        p, r = self.precision, self.recall
        if p is None or r is None:
            return None if r is None else 0.0
        return 2 * p * r / (p + r) if p + r else 0.0

    @property
    def coverage(self) -> float | None:
        denom = self.n_all_ref or self.ref_reqs
        return self.ref_reqs_any / denom if denom else None


@dataclass
class CaseScore:
    case_id: str
    valid: bool
    syntax_ok: bool
    n_errors: int
    n_syntax_errors: int
    n_unresolved: int
    n_semantic_errors: int
    # extraction / classification
    n_pred_requirements: int
    n_ref_requirements: int
    n_matched_requirements: int
    extraction_precision: float | None
    extraction_recall: float | None
    extraction_f1: float | None
    classification_accuracy: float | None
    subtype_accuracy: float | None
    n_model_requirements: int
    missing_requirements: int           # reference requirements without a requirement element in the model
    # traceability (strict and as-parsed)
    sat: dict = field(default_factory=dict)
    ver: dict = field(default_factory=dict)
    sat_parsed: dict = field(default_factory=dict)
    ver_parsed: dict = field(default_factory=dict)
    dangling_references: int = 0
    incorrect_satisfy: int = 0
    satisfaction_coverage_extracted: float | None = None
    verification_coverage_extracted: float | None = None

    def flat(self) -> dict:
        d = asdict(self)
        for prefix in ("sat", "ver", "sat_parsed", "ver_parsed"):
            for k, v in d.pop(prefix).items():
                d[f"{prefix}_{k}"] = v
        return d


def _link_dict(c: LinkCounts) -> dict:
    return {"precision": c.precision, "recall": c.recall, "f1": c.f1, "coverage": c.coverage,
            "pred_pairs": c.pred_pairs, "correct_pairs": c.correct_pairs, "ref_reqs": c.ref_reqs,
            "ref_reqs_hit": c.ref_reqs_hit, "ref_reqs_any": c.ref_reqs_any, "n_all_ref": c.n_all_ref,
            "unmapped_targets": c.unmapped_targets}


def _model_req_mapping(result: ValidationResult | None, predicted: RequirementSet, ref: Reference) -> dict[str, str]:
    """Map model requirement qualified names -> reference requirement IDs."""
    if result is None or result.model is None:
        return {}
    pred_map = match_requirements([(r.id, r.original_text) for r in predicted.requirements], ref.requirements)
    out: dict[str, str] = {}
    leftovers: list[tuple[str, str]] = []
    for mr in result.model.requirements:
        if mr.role != "usage" or not mr.qualified_name:
            continue
        if mr.short_name and mr.short_name in pred_map:
            out[mr.qualified_name] = pred_map[mr.short_name]
        else:
            leftovers.append((mr.short_name or mr.qualified_name, " ".join(mr.documentation) or (mr.name or ""),
                              mr.qualified_name))  # type: ignore[arg-type]
    if leftovers:
        used = set(out.values())
        remaining_ref = [r for r in ref.requirements if r.id not in used]
        m2 = match_requirements([(x[0], x[1]) for x in leftovers], remaining_ref)
        for key, _, qn in leftovers:  # type: ignore[misc]
            if key in m2:
                out[qn] = m2[key]
    return out


def _links(result: ValidationResult | None, qn_to_ref: dict[str, str], ref: Reference) -> tuple[LinkCounts, LinkCounts, int]:
    sat = LinkCounts(ref_reqs=len(ref.requirements), n_all_ref=len(ref.requirements))
    ver = LinkCounts(ref_reqs=sum(1 for r in ref.requirements if r.verifiable), n_all_ref=len(ref.requirements))
    incorrect = 0
    if result is None or result.model is None:
        return sat, ver, incorrect
    rb = ref.by_id()
    pairs: set[tuple[str, str]] = set()
    for s in result.model.satisfy:
        if s.declares_new_requirement or not s.requirement_resolved or not s.satisfied_by_resolved:
            continue
        if s.satisfied_by_kind not in STRUCTURAL_KINDS:
            continue
        rid = qn_to_ref.get(s.requirement or "", f"UNMATCHED:{s.requirement}")
        keys = map_satisfier_all(s.satisfied_by or "", s.satisfied_by_types, ref.components)
        # on a tied shared alias, credit the link if any tied component is acceptable
        ok = [k for k in keys if rid in rb and k in rb[rid].satisfied_by]
        comp = ok[0] if ok else (keys[0] if keys else None)
        if comp is None:
            sat.unmapped_targets += 1
        pairs.add((rid, comp or f"UNMAPPED:{s.satisfied_by}"))
    sat.pred_pairs = len(pairs)
    hit: set[str] = set()
    anyl: set[str] = set()
    for rid, comp in pairs:
        if rid in rb:
            anyl.add(rid)
            if comp in rb[rid].satisfied_by:
                sat.correct_pairs += 1
                hit.add(rid)
                continue
        incorrect += 1
    sat.ref_reqs_hit, sat.ref_reqs_any = len(hit), len(anyl)

    verified: set[str] = set()
    for v in result.model.verify:
        if not v.requirement_resolved or not v.verification_case:
            continue
        verified.add(qn_to_ref.get(v.requirement or "", f"UNMATCHED:{v.requirement}"))
    verifiable = {r.id for r in ref.requirements if r.verifiable}
    ver.pred_pairs = len(verified)
    ver.correct_pairs = len(verified & verifiable)
    ver.ref_reqs_hit = ver.correct_pairs
    ver.ref_reqs_any = len(verified & set(rb))
    return sat, ver, incorrect


def score_model(case_id: str, ref: Reference, predicted: RequirementSet, result: ValidationResult | None,
                classified: bool = True) -> CaseScore:
    # --- extraction
    pred_pairs = [(r.id, r.original_text) for r in predicted.requirements]
    mapping = match_requirements(pred_pairs, ref.requirements)
    n_match = len(mapping)
    ep, er, ef = prf(n_match, len(pred_pairs), len(ref.requirements))
    rb = ref.by_id()
    pb = predicted.by_id()
    cls_acc = sub_acc = None
    if classified and n_match:
        same = sum(1 for pid, rid in mapping.items() if pb[pid].type == rb[rid].type)
        cls_acc = same / n_match
        nfr = [(pid, rid) for pid, rid in mapping.items()
               if pb[pid].type == "non-functional" and rb[rid].type == "non-functional" and rb[rid].subtype]
        if nfr:
            sub_acc = sum(1 for pid, rid in nfr if pb[pid].subtype == rb[rid].subtype) / len(nfr)

    # --- traceability
    qn_to_ref = _model_req_mapping(result, predicted, ref)
    sat_p, ver_p, incorrect = _links(result, qn_to_ref, ref)
    valid = bool(result and result.valid)
    if valid:
        sat_s, ver_s = sat_p, ver_p
    else:
        sat_s = LinkCounts(ref_reqs=sat_p.ref_reqs, n_all_ref=sat_p.n_all_ref)
        ver_s = LinkCounts(ref_reqs=ver_p.ref_reqs, n_all_ref=ver_p.n_all_ref)
    present = set(qn_to_ref.values())
    missing = sum(1 for r in ref.requirements if r.id not in present)
    trace = analyze_traceability(predicted, result)
    dangling = sum(1 for i in trace.issues if i.kind in {"dangling_satisfy", "dangling_verify",
                                                          "satisfied_by_nonexistent_element",
                                                          "satisfy_declares_new_requirement"})
    counts = result.error_counts() if result else {"syntax": 0, "unresolved_reference": 0, "semantic": 0}
    return CaseScore(
        case_id=case_id, valid=valid, syntax_ok=bool(result and result.syntax_ok),
        n_errors=len(result.errors) if result else 0, n_syntax_errors=counts["syntax"],
        n_unresolved=counts["unresolved_reference"], n_semantic_errors=counts["semantic"],
        n_pred_requirements=len(pred_pairs), n_ref_requirements=len(ref.requirements),
        n_matched_requirements=n_match, extraction_precision=ep, extraction_recall=er, extraction_f1=ef,
        classification_accuracy=cls_acc, subtype_accuracy=sub_acc,
        n_model_requirements=len([r for r in (result.model.requirements if result and result.model else [])
                                  if r.role == "usage" and r.short_name]),
        missing_requirements=missing,
        sat=_link_dict(sat_s), ver=_link_dict(ver_s), sat_parsed=_link_dict(sat_p), ver_parsed=_link_dict(ver_p),
        dangling_references=dangling, incorrect_satisfy=incorrect,
        satisfaction_coverage_extracted=trace.satisfaction_coverage if trace.analysis_basis != "unavailable" else 0.0,
        verification_coverage_extracted=trace.verification_coverage if trace.analysis_basis != "unavailable" else 0.0,
    )
