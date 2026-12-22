"""MCP server: tools are registered and the validation/traceability tools call the real parser."""

import asyncio
import json
from pathlib import Path

import pytest

pytest.importorskip("mcp")
pytestmark = pytest.mark.parser
ROOT = Path(__file__).parents[2]


def _call(name, args):
    from req2sysml.mcp_server import mcp

    res = asyncio.run(mcp.call_tool(name, args))
    # SDK versions differ in the return shape; find the JSON text payload
    items = res if isinstance(res, list | tuple) else getattr(res, "content", [res])
    for it in items:
        for x in (it if isinstance(it, list | tuple) else [it]):
            text = getattr(x, "text", None)
            if text:
                return json.loads(text)
            if isinstance(x, dict):
                return x
    raise AssertionError(f"no payload in {res!r}")


def test_tools_registered():
    from req2sysml.mcp_server import mcp

    tools = asyncio.run(mcp.list_tools())
    names = {t.name for t in (tools.tools if hasattr(tools, "tools") else tools)}
    assert {"extract_requirements", "generate_sysml_model", "validate_sysml_model", "repair_sysml_model",
            "check_traceability", "run_complete_pipeline"} <= names


def test_validate_and_trace_tools(validator):
    text = (ROOT / "tests/fixtures/smart_classroom/model_valid.sysml").read_text()
    out = _call("validate_sysml_model", {"model_text": text})
    assert out["valid"] is True
    bad = _call("validate_sysml_model", {"model_text": "package P { part a : Missing; }"})
    assert bad["valid"] is False and bad["diagnostics"]
    reqs = json.dumps({"document": "d", "requirements": [
        {"id": "SC-F01", "original_text": "x", "normalized_text": "x", "type": "functional"}]})
    tr = _call("check_traceability", {"model_text": text, "requirements_json": reqs})
    assert tr["satisfaction_coverage"] == 1.0
