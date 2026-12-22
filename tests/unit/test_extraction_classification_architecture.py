import json

from req2sysml.architecture import ArchitectureGenerator, check_architecture
from req2sysml.classification import RequirementClassifier, heuristic_type
from req2sysml.extraction import RequirementExtractor
from req2sysml.ingestion import load_text
from req2sysml.llm.mock import MockLLMClient
from req2sysml.schemas import Requirement, RequirementSet

DOC = load_text("# Spec\n\n## Reqs\n\n- **R-1**: The pump shall start within 2 s.\n"
                "- The display shall show the flow.\n", name="d.md")


def _extraction(**overrides):
    reqs = [
        {"id": "R-1", "id_from_source": True, "block": "B1", "original_text": "The pump shall start within 2 s.",
         "normalized_text": "The pump shall start within 2 s.", "type": "non-functional", "subtype": "performance",
         "constraints": [{"parameter": "start time", "operator": "<=", "value": "2", "unit": "s"},
                         {"parameter": "noise", "operator": "<=", "value": "40", "unit": "dB"}]},
        {"id": "REQ-99", "id_from_source": True, "original_text": "The display shall show the flow.",
         "normalized_text": "The display shall show the flow.", "type": "functional"},
    ]
    reqs[0].update(overrides)
    return json.dumps({"requirements": reqs, "notes": []})


def test_extraction_keeps_location_and_flags_inventions():
    client = MockLLMClient({"extract": [_extraction()]})
    rs = RequirementExtractor(client).extract(DOC)
    r1, r2 = rs.requirements
    assert r1.id == "R-1" and r1.location.section == "Reqs" and r1.location.line_start == 5
    c_ok, c_invented = r1.constraints
    assert c_ok.verified_in_source is True
    assert c_invented.verified_in_source is False
    assert any("not found verbatim" in n for n in r1.inferred_notes)
    # REQ-99 does not occur in the source -> replaced by a generated ID
    assert r2.id_from_source is False and r2.id == "R-002"


def test_extraction_deduplicates_ids():
    client = MockLLMClient({"extract": [_extraction(id="REQ-99")]})
    rs = RequirementExtractor(client).extract(DOC)
    assert len(set(rs.ids())) == 2


def test_heuristic_classifier():
    assert heuristic_type("The system shall respond within 2 seconds")[1].value == "performance"
    assert heuristic_type("Data shall be encrypted")[1].value == "security"
    assert heuristic_type("The robot shall pick parts")[0].value == "functional"


def _reqs():
    return RequirementSet(document="d", requirements=[
        Requirement(id="A", original_text="a", normalized_text="a", type="functional"),
        Requirement(id="B", original_text="b", normalized_text="b", type="functional")])


def test_llm_classifier_overrides_and_keeps_missing():
    client = MockLLMClient({"classify": [json.dumps({"classifications": [
        {"id": "A", "type": "non-functional", "subtype": "Security"}]})]})
    rs = RequirementClassifier(client).classify(_reqs())
    a, b = rs.requirements
    assert a.type == "non-functional" and a.subtype == "security"
    assert b.type == "functional" and b.inferred_notes


def test_architecture_completion_and_consistency():
    arch_json = json.dumps({"system_name": "my system", "components": [
        {"name": "pump unit", "usage_name": "Pump Unit"}, {"name": "Idle", "usage_name": "idle"}],
        "allocations": [{"requirement_id": "A", "components": ["pumpUnit"]},
                        {"requirement_id": "Z", "components": ["ghost"]}],
        "verifications": [{"name": "t", "requirement_ids": ["A"]}]})
    arch = ArchitectureGenerator(MockLLMClient({"architecture": [arch_json]})).generate(_reqs())
    assert arch.system_name == "MySystem" and arch.components[0].name == "PumpUnit"
    assert {a.requirement_id for a in arch.allocations} >= {"A", "B"}
    assert any(v.name == "residualVerification" for v in arch.verifications)
    findings = check_architecture(arch, _reqs())
    assert any("unknown requirement Z" in f for f in findings)
    assert any("unknown component ghost" in f for f in findings)
