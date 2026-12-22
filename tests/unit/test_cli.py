import json
from pathlib import Path

from typer.testing import CliRunner

from req2sysml.cli import app

runner = CliRunner()
ROOT = Path(__file__).parents[2]


def test_version():
    r = runner.invoke(app, ["version"])
    assert r.exit_code == 0 and "req2sysml" in r.stdout


def test_help_lists_commands():
    r = runner.invoke(app, ["--help"])
    for cmd in ("generate", "validate", "trace", "benchmark", "report", "setup-parser"):
        assert cmd in r.stdout


def test_generate_reports_missing_document():
    r = runner.invoke(app, ["generate", "does-not-exist.md"])
    assert r.exit_code != 0


def test_extract_with_scripted_mock(tmp_path, monkeypatch, sc_fixtures):
    script = tmp_path / "script.json"
    script.write_text(json.dumps({"extract": [sc_fixtures["extract"]], "classify": [sc_fixtures["classify"]]}))
    monkeypatch.setenv("REQ2SYSML_MOCK_SCRIPT", str(script))
    out = tmp_path / "reqs.json"
    r = runner.invoke(app, ["extract", str(ROOT / "examples/smart_classroom/requirements.md"), "-p", "mock", "-o", str(out)])
    assert r.exit_code == 0, r.output
    data = json.loads(out.read_text())
    assert len(data["requirements"]) == 18
