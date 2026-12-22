from req2sysml.schemas import (
    ParsedRequirement,
    ParsedSatisfy,
    ParsedVerify,
    Requirement,
    RequirementSet,
    SemanticModel,
    ValidationResult,
)
from req2sysml.traceability import analyze_traceability, export_matrix


def _reqs(*ids):
    return RequirementSet(document="d", requirements=[
        Requirement(id=i, original_text=i, normalized_text=f"text {i}", type="functional") for i in ids])


def _result(model):
    return ValidationResult(validator="t", valid=True, syntax_ok=True, model=model)


def model():
    return SemanticModel(
        requirements=[
            ParsedRequirement(role="usage", short_name="R1", qualified_name="P::r1"),
            ParsedRequirement(role="usage", short_name="R2", qualified_name="P::r2"),
            ParsedRequirement(role="usage", short_name="R2", qualified_name="P::r2b"),
            ParsedRequirement(role="usage", short_name="X9", qualified_name="P::x9"),
        ],
        satisfy=[
            ParsedSatisfy(requirement="P::r1", requirement_resolved=True, satisfied_by="P::S::a",
                          satisfied_by_kind="PartUsage", satisfied_by_resolved=True),
            ParsedSatisfy(requirement="P::r2", requirement_resolved=True, satisfied_by="P::S::attr",
                          satisfied_by_kind="AttributeUsage", satisfied_by_resolved=True, requirement_req_id="R2"),
            ParsedSatisfy(requirement=None, requirement_resolved=False, source_text="satisfy ghost by a;"),
            ParsedSatisfy(declares_new_requirement=True, source_text="satisfy requirement r3 by a;"),
        ],
        verify=[ParsedVerify(verification_case="P::t1", requirement="P::r1", requirement_resolved=True),
                ParsedVerify(verification_case=None, requirement="P::r2", requirement_resolved=True)],
    )


def test_coverage_and_issue_detection(tmp_path):
    rep = analyze_traceability(_reqs("R1", "R2", "R3"), _result(model()))
    rows = {r.requirement_id: r for r in rep.rows}
    assert rows["R1"].satisfaction_status == "linked" and rows["R1"].verified_by == ["t1"]
    assert rows["R2"].satisfaction_status == "missing"
    assert rows["R3"].issues[0].startswith("no requirement element")
    assert abs(rep.satisfaction_coverage - 1 / 3) < 1e-9 and abs(rep.verification_coverage - 1 / 3) < 1e-9
    kinds = {i.kind for i in rep.issues}
    assert {"duplicate_requirement", "invalid_requirement_id", "dangling_satisfy", "dangling_verify",
            "satisfied_by_non_structural_element", "satisfy_declares_new_requirement",
            "missing_requirement_element", "unsatisfied_requirement", "unverified_requirement"} <= kinds
    paths = export_matrix(rep, tmp_path)
    assert paths["csv"].read_text().startswith("Requirement ID,Requirement text")
    assert "Satisfaction coverage: 33%" in paths["md"].read_text()


def test_unparsed_model_is_reported_not_guessed():
    rep = analyze_traceability(_reqs("R1"), None)
    assert rep.analysis_basis == "unavailable" and rep.satisfaction_coverage == 0
    assert rep.issues[0].kind == "model_not_parsed"


def test_ambiguous_requirements_are_reported_in_the_matrix():
    from req2sysml.schemas import Requirement, RequirementSet, SemanticModel, ValidationResult
    from req2sysml.traceability import analyze_traceability

    reqs = RequirementSet(document="d", requirements=[
        Requirement(id="R-1", original_text="The system should be easy to maintain.",
                    normalized_text="The system should be easy to maintain.", type="non-functional",
                    subtype="maintainability", ambiguity=["no measurable criterion"])])
    result = ValidationResult(validator="test", valid=True, syntax_ok=True, model=SemanticModel())
    report = analyze_traceability(reqs, result)
    assert any(i.kind == "ambiguous_requirement" and i.requirement_id == "R-1" for i in report.issues)
    assert any("ambiguous" in x for x in report.rows[0].issues)
