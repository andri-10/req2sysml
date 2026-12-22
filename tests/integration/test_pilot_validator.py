"""Integration tests against the real OMG SysML v2 Pilot Implementation."""

from pathlib import Path

import pytest

pytestmark = pytest.mark.parser
ROOT = Path(__file__).parents[2]


def test_valid_reference_example(validator):
    r = validator.validate_file(ROOT / "prompts" / "_syntax_example.sysml")
    assert r.valid and r.syntax_ok and not r.errors
    sat = {(s.requirement, s.satisfied_by) for s in r.model.satisfy}
    assert ("ThermostatModel::measureTemperature", "ThermostatModel::Thermostat::sensor") in sat
    assert {v.requirement_req_id for v in r.model.verify} == {"REQ-001", "REQ-002", "REQ-003"}
    assert {x.short_name for x in r.model.requirements if x.role == "usage"} == {"REQ-001", "REQ-002", "REQ-003"}


def test_syntax_error_has_position(validator):
    r = validator.validate_text("package P {\n  part def A {\n    attribute x : Real\n  }\n}\n")
    assert not r.valid and not r.syntax_ok
    e = r.errors[0]
    assert e.category == "syntax" and e.line == 3 and e.column is not None


def test_unresolved_reference_and_semantic_errors(validator):
    r = validator.validate_text("package P {\n part def A;\n part a : B;\n requirement r1;\n satisfy r2 by a;\n}\n")
    cats = [d.category for d in r.errors]
    assert "unresolved_reference" in cats and r.syntax_ok and not r.valid
    assert any("Couldn't resolve reference to Type 'B'" in d.message for d in r.errors)
    dangling = [s for s in r.model.satisfy if not s.requirement_resolved]
    assert dangling


def test_sysml_v1_notation_is_rejected(validator):
    r = validator.validate_text("package V1 {\n  <<block>> Foo {}\n}\n")
    assert not r.valid and not r.syntax_ok


def test_satisfy_requirement_keyword_declares_new_requirement(validator):
    r = validator.validate_text("package P { part def A; part a : A; requirement <'R1'> r1;"
                                " satisfy requirement r1 by a; }")
    assert any(s.declares_new_requirement for s in r.model.satisfy)


def test_unit_symbols(validator):
    ok = validator.validate_text("package P { private import ISQ::*; private import SI::*; "
                                 "attribute a : DurationValue = 2 [s]; attribute b : DurationValue = 1 [min]; }")
    bad = validator.validate_text("package P { private import ISQ::*; private import SI::*; "
                                  "attribute a : DurationValue = 2 [ms]; }")
    assert ok.valid and not bad.valid


def test_bridge_restarts_after_close(validator):
    validator.close()
    assert validator.validate_text("package P;").valid


def test_known_broken_and_valid_fixture(validator):
    d = ROOT / "tests" / "fixtures" / "smart_classroom"
    good, bad = validator.validate_file(d / "model_valid.sysml"), validator.validate_file(d / "model_broken.sysml")
    assert good.valid
    c = bad.error_counts()
    assert c["syntax"] >= 1 and c["unresolved_reference"] == 2


def test_architecture_model_of_req2sysml_is_valid(validator):
    r = validator.validate_file(ROOT / "docs" / "architecture.sysml")
    assert r.valid, [d.render() for d in r.errors]
