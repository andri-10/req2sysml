"""MCP server exposing Req2SysML as tools for MCP-compatible AI assistants.

Run:  req2sysml-mcp            (stdio transport)
      req2sysml-mcp --http     (streamable HTTP on 127.0.0.1:8000)

The tools are thin wrappers around the same services the CLI uses; no business
logic is duplicated here. Validation always uses the real SysML v2 parser.
"""

from __future__ import annotations

import json
import sys
import threading
from pathlib import Path
from typing import Any

from .agent import run_pipeline
from .architecture import ArchitectureGenerator
from .classification import RequirementClassifier
from .config import load_settings
from .extraction import RequirementExtractor
from .generation import SysMLGenerator
from .ingestion import load_document, load_text
from .llm import create_client
from .repair import RepairLoop
from .schemas import Architecture, RequirementSet
from .traceability import analyze_traceability
from .validation import PilotValidator

try:  # MCP Python SDK >= 2
    from mcp.server.mcpserver import MCPServer as _Server
except ImportError:  # pragma: no cover - MCP Python SDK 1.x
    from mcp.server.fastmcp import FastMCP as _Server  # type: ignore[no-redef]

INSTRUCTIONS = (
    "Req2SysML converts natural-language requirements into SysML v2 textual models, validates them with the "
    "OMG SysML v2 Pilot Implementation (a real parser), repairs them from parser diagnostics, and analyses "
    "requirements traceability. Validation results are never produced by an LLM."
)

mcp = _Server("req2sysml", instructions=INSTRUCTIONS)
_validator: PilotValidator | None = None
_lock = threading.Lock()


def _settings(provider: str | None = None, model: str | None = None):
    return load_settings().with_overrides(**{"llm.provider": provider, "llm.model": model})


def _get_validator() -> PilotValidator:
    global _validator
    with _lock:
        if _validator is None:
            _validator = PilotValidator(load_settings().validator)
        return _validator


def _load_requirements(requirements_json: str) -> RequirementSet:
    data = json.loads(requirements_json)
    if isinstance(data, list):
        data = {"document": "requirements", "requirements": data}
    return RequirementSet.model_validate(data)


@mcp.tool()
def extract_requirements(document_path: str | None = None, document_text: str | None = None,
                         provider: str | None = None, model: str | None = None) -> dict[str, Any]:
    """Extract and classify requirements from a document file (txt/md/pdf/docx) or raw Markdown text.

    Returns the requirement set (IDs, original/normalized text, type, subtype, location, constraints,
    ambiguity indicators, inferred notes)."""
    if not document_path and not document_text:
        raise ValueError("provide document_path or document_text")
    s = _settings(provider, model)
    client = create_client(s.llm)
    doc = load_document(document_path) if document_path else load_text(document_text or "", name="input.md")
    reqs = RequirementExtractor(client).extract(doc)
    if s.pipeline.separate_classification:
        reqs = RequirementClassifier(client).classify(reqs)
    return reqs.model_dump(mode="json")


@mcp.tool()
def generate_sysml_model(requirements_json: str, architecture_json: str | None = None,
                         provider: str | None = None, model: str | None = None) -> dict[str, Any]:
    """Generate a SysML v2 model from a requirement set (JSON from extract_requirements).

    If no architecture is given, one is generated first. Returns the model text and the architecture."""
    s = _settings(provider, model)
    client = create_client(s.llm)
    reqs = _load_requirements(requirements_json)
    arch = (Architecture.model_validate_json(architecture_json) if architecture_json
            else ArchitectureGenerator(client).generate(reqs))
    text = SysMLGenerator(client).generate(reqs, arch)
    return {"model": text, "architecture": arch.model_dump(mode="json")}


@mcp.tool()
def validate_sysml_model(model_text: str, include_semantic_model: bool = False) -> dict[str, Any]:
    """Validate SysML v2 text with the OMG SysML v2 Pilot Implementation.

    Returns validity, syntax status and diagnostics (severity, category, message, line, column)."""
    result = _get_validator().validate_text(model_text)
    return result.model_dump(mode="json", exclude=None if include_semantic_model else {"model"})


@mcp.tool()
def repair_sysml_model(model_text: str, max_repairs: int = 5, required_ids: list[str] | None = None,
                       provider: str | None = None, model: str | None = None) -> dict[str, Any]:
    """Run the parser-driven repair loop on a SysML v2 model.

    Returns the best model found, its validation result, every attempt and the stop reason."""
    s = _settings(provider, model)
    loop = RepairLoop(create_client(s.llm), _get_validator(), max_repairs=max_repairs,
                      patience=s.pipeline.repeated_error_patience, required_ids=required_ids or [])
    out = loop.run(model_text)
    return {"model": out.model, "valid": out.validation.valid, "stop_reason": out.stop_reason,
            "repairs_used": out.repairs_used,
            "diagnostics": [d.model_dump(mode="json") for d in out.validation.diagnostics],
            "attempts": [a.model_dump(mode="json") for a in out.attempts]}


@mcp.tool()
def check_traceability(model_text: str, requirements_json: str) -> dict[str, Any]:
    """Check satisfaction/verification traceability of a model against a requirement set.

    Uses the parser's semantic model. Coverage measures link existence, not semantic correctness."""
    result = _get_validator().validate_text(model_text)
    report = analyze_traceability(_load_requirements(requirements_json), result)
    return {"validation_summary": result.summary(), **report.model_dump(mode="json")}


@mcp.tool()
def run_complete_pipeline(document_path: str, output_dir: str, strategy: str = "agentic", max_repairs: int = 5,
                          provider: str | None = None, model: str | None = None) -> dict[str, Any]:
    """Run the full Req2SysML pipeline on a document and write all artefacts to output_dir.

    strategy: single-shot | pipeline | agentic. Returns a run summary with paths."""
    s = _settings(provider, model).with_overrides(**{"pipeline.max_repairs": max_repairs})
    state = run_pipeline(document_path, output_dir, s, strategy=strategy, validator=_get_validator())
    out = Path(output_dir)
    return {
        "stage": state.stage, "errors": state.errors, "model_file": str(out / "model.sysml"),
        "report": str(out / "report.md"), "traceability_matrix": str(out / "traceability_matrix.md"),
        "initial_valid": state.initial_validation.valid if state.initial_validation else None,
        "final_valid": state.validation.valid if state.validation else None, "repairs": state.repair_count,
        "repair_stop_reason": state.repair_stop_reason,
        "satisfaction_coverage": state.traceability.satisfaction_coverage if state.traceability else None,
        "verification_coverage": state.traceability.verification_coverage if state.traceability else None,
        "usage": state.usage_totals(),
    }


def main() -> None:
    if "--http" in sys.argv:
        mcp.run(transport="streamable-http")
    else:
        mcp.run()


if __name__ == "__main__":  # pragma: no cover
    main()
