import pytest

from req2sysml.llm import complete_json, extract_code_block, extract_json
from req2sysml.llm.mock import MockLLMClient
from req2sysml.schemas import Architecture, Diagnostic, Requirement, ValidationResult


def test_requirement_type_coercion():
    r = Requirement(id="R1", original_text="x", normalized_text="x", type="NFR", subtype="Speed")
    assert r.type == "non-functional"
    assert r.subtype == "other"
    r2 = Requirement(id="R2", original_text="x", normalized_text="x", type="Functional", subtype="none")
    assert r2.type == "functional" and r2.subtype is None


def test_numeric_attribute_values_are_coerced():
    a = Architecture.model_validate({"system_name": "S", "components": [
        {"name": "A", "usage_name": "a", "attributes": [{"name": "t", "value": 10, "unit": "s"}]}]})
    assert a.components[0].attributes[0].value == "10"


def test_validation_result_counts():
    vr = ValidationResult(validator="x", valid=False, syntax_ok=False, diagnostics=[
        Diagnostic(severity="error", category="syntax", message="a"),
        Diagnostic(severity="error", category="unresolved_reference", message="b"),
        Diagnostic(severity="warning", category="semantic", message="c")])
    assert vr.error_counts()["syntax"] == 1 and vr.error_counts()["unresolved_reference"] == 1
    assert len(vr.warnings) == 1 and "valid=False" in vr.summary()


def test_extract_json_and_code():
    assert extract_json('noise ```json\n{"a": 1}\n``` tail') == {"a": 1}
    assert extract_json('Sure: {"a": [1, 2]} done') == {"a": [1, 2]}
    with pytest.raises(ValueError):
        extract_json("no json here")
    assert extract_code_block("x\n```sysml\npackage P;\n```\n") == "package P;\n"
    assert extract_code_block("```sysml\npackage P {\n") == "package P {\n"  # truncated fence
    assert extract_code_block("```sysml\na\n```\n```sysml\nlonger b\n```") == "longer b\n"


def test_complete_json_self_corrects():
    client = MockLLMClient({"default": ['{"system_name": 5}', '{"system_name": "Ok"}']})
    out = complete_json(client, "[stage:default]", "p", Architecture)
    assert out.system_name == "Ok"
    assert len(client.calls) == 2 and "could not be parsed" in client.calls[1][1]
