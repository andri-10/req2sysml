"""End-to-end Smart Classroom test: mocked LLM (recorded real responses), REAL parser.

The first generated model contains three realistic errors; the agent must detect them with
the SysML v2 Pilot Implementation, run the repair loop, obtain a valid model and produce a
complete traceability matrix.
"""

import json
from pathlib import Path

import pytest

from req2sysml.agent import Req2SysMLAgent
from req2sysml.config import Settings
from req2sysml.llm.mock import MockLLMClient

pytestmark = pytest.mark.parser
ROOT = Path(__file__).parents[2]


def fence(s):
    return f"```sysml\n{s}```"


@pytest.mark.parametrize("strategy", ["agentic", "pipeline"])
def test_smart_classroom_end_to_end(tmp_path, validator, sc_fixtures, strategy):
    client = MockLLMClient({
        "extract": [sc_fixtures["extract"]], "classify": [sc_fixtures["classify"]],
        "architecture": [sc_fixtures["architecture"]], "generate": [fence(sc_fixtures["model_broken"])],
        "repair": [fence(sc_fixtures["model_valid"])],
    })
    settings = Settings()
    agent = Req2SysMLAgent(settings, client=client, validator=validator)
    state = agent.run(ROOT / "examples" / "smart_classroom" / "requirements.md", tmp_path, strategy=strategy)
    assert state.stage == "done", state.errors
    assert len(state.requirements.requirements) == 18
    assert not state.initial_validation.valid
    assert (tmp_path / "models" / "model_v0.sysml").exists()
    assert (tmp_path / "models" / "model_v0.diagnostics.json").exists()
    if strategy == "agentic":
        assert state.validation.valid and state.repair_count == 1 and state.repair_stop_reason == "valid"
        assert (tmp_path / "models" / "model_v1.sysml").exists()
        assert state.traceability.satisfaction_coverage == 1.0
        assert state.traceability.verification_coverage == 1.0
        rtm = json.loads((tmp_path / "traceability_matrix.json").read_text())
        assert {r["requirement_id"] for r in rtm["rows"]} >= {"SC-F01", "SC-N08"}
        assert [c.stage for c in state.llm_calls] == ["extract", "classify", "architecture", "generate", "repair"]
    else:
        assert not state.validation.valid and state.repair_count == 0
        assert "Unresolved parser errors" in (tmp_path / "report.md").read_text()
    for f in ("state.json", "requirements.json", "architecture.json", "model.sysml", "validation.json",
              "traceability_matrix.csv", "traceability_matrix.md", "report.md"):
        assert (tmp_path / f).exists(), f
    assert len(list((tmp_path / "llm").glob("*.prompt.md"))) == len(state.llm_calls)


def test_cli_generate_with_scripted_mock(tmp_path, monkeypatch, sc_fixtures, validator):
    from typer.testing import CliRunner

    from req2sysml.cli import app

    script = tmp_path / "script.json"
    script.write_text(json.dumps({
        "extract": [sc_fixtures["extract"]], "classify": [sc_fixtures["classify"]],
        "architecture": [sc_fixtures["architecture"]], "generate": [fence(sc_fixtures["model_broken"])],
        "repair": [fence(sc_fixtures["model_valid"])]}))
    monkeypatch.setenv("REQ2SYSML_MOCK_SCRIPT", str(script))
    out = tmp_path / "run"
    r = CliRunner().invoke(app, ["generate", str(ROOT / "examples/smart_classroom/requirements.md"), "-o", str(out),
                                 "-p", "mock", "--json"])
    assert r.exit_code == 0, r.output
    summary = json.loads(r.stdout[r.stdout.index("{"):])
    assert summary["initial_valid"] is False and summary["final_valid"] is True and summary["repairs"] == 1
    r2 = CliRunner().invoke(app, ["validate", str(out / "model.sysml")])
    assert r2.exit_code == 0
    r3 = CliRunner().invoke(app, ["trace", str(out / "model.sysml"), "-r", str(out / "requirements.json"),
                                  "-o", str(tmp_path / "trace")])
    assert r3.exit_code == 0 and (tmp_path / "trace" / "traceability_matrix.csv").exists()


def test_single_shot_recovers_requirements_from_model(tmp_path, validator, sc_fixtures):
    client = MockLLMClient({"single_shot": [fence(sc_fixtures["model_valid"])]})
    state = Req2SysMLAgent(Settings(), client=client, validator=validator).run(
        ROOT / "examples" / "smart_classroom" / "requirements.md", tmp_path, strategy="single-shot")
    assert state.stage == "done" and state.validation.valid
    assert len(state.requirements.requirements) == 18
    assert state.traceability.satisfaction_coverage == 1.0
