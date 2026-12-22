"""Pydantic data model shared by every pipeline stage.

The schemas deliberately separate information *extracted* from the source
document from information *inferred* by the model (design decisions,
assumptions), so that downstream reports can keep the two apart.
"""

from __future__ import annotations

from datetime import UTC, datetime
from enum import StrEnum
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

# --------------------------------------------------------------------------- ingestion


class SourceLocation(BaseModel):
    """Where a piece of text came from in the original document."""

    document: str | None = None
    page: int | None = None
    section: str | None = None
    line_start: int | None = None
    line_end: int | None = None


class DocumentBlock(BaseModel):
    """A paragraph/list item of the source document with its location."""

    text: str
    location: SourceLocation
    candidate_id: str | None = Field(
        default=None, description="Requirement identifier found verbatim in the text, e.g. 'REQ-012'."
    )


class SourceDocument(BaseModel):
    path: str | None = None
    name: str
    format: Literal["text", "markdown", "pdf", "docx"]
    text: str
    blocks: list[DocumentBlock] = Field(default_factory=list)
    page_count: int | None = None
    sha256: str | None = None

    def numbered_text(self) -> str:
        """Return the document as location-annotated blocks for prompting."""
        lines: list[str] = []
        for i, block in enumerate(self.blocks, start=1):
            loc = block.location
            tags = []
            if loc.page is not None:
                tags.append(f"page {loc.page}")
            if loc.section:
                tags.append(f"section '{loc.section}'")
            if loc.line_start is not None:
                tags.append(f"line {loc.line_start}")
            lines.append(f"[B{i} | {', '.join(tags) or 'n/a'}] {block.text}")
        return "\n".join(lines)


# ------------------------------------------------------------------------ requirements


class RequirementType(StrEnum):
    FUNCTIONAL = "functional"
    NON_FUNCTIONAL = "non-functional"


class NFRSubtype(StrEnum):
    PERFORMANCE = "performance"
    SECURITY = "security"
    USABILITY = "usability"
    RELIABILITY = "reliability"
    AVAILABILITY = "availability"
    SAFETY = "safety"
    MAINTAINABILITY = "maintainability"
    PORTABILITY = "portability"
    INTEROPERABILITY = "interoperability"
    COMPLIANCE = "compliance"
    ENVIRONMENTAL = "environmental"
    PHYSICAL = "physical"
    PRIVACY = "privacy"
    OTHER = "other"


def _num_to_str(v: Any) -> Any:
    if isinstance(v, bool):
        return str(v).lower()
    if isinstance(v, int | float):
        return f"{v:g}" if isinstance(v, float) else str(v)
    return v


class Constraint(BaseModel):
    """A measurable constraint stated in the source text."""

    @field_validator("value", "unit", "operator", mode="before")
    @classmethod
    def _coerce(cls, v: Any) -> Any:
        return _num_to_str(v)

    parameter: str = Field(description="What is constrained, e.g. 'response time'.")
    operator: str | None = Field(default=None, description="e.g. '<=', '>=', '=', 'within'.")
    value: str | None = Field(default=None, description="Value exactly as stated in the source, e.g. '2'.")
    unit: str | None = Field(default=None, description="Unit exactly as stated, e.g. 's', '%'.")
    source_quote: str | None = Field(
        default=None, description="Verbatim fragment of the source that states this constraint."
    )
    verified_in_source: bool | None = Field(
        default=None, description="Set by Req2SysML: True if value/quote was found verbatim in the source."
    )


class Requirement(BaseModel):
    model_config = ConfigDict(use_enum_values=True)

    id: str = Field(description="Requirement identifier; original ID if present in the source.")
    id_from_source: bool = Field(
        default=False, description="True if the ID appears in the source; False if assigned by Req2SysML."
    )
    original_text: str = Field(description="Requirement text as it appears in the source.")
    normalized_text: str = Field(description="Normalized 'The system shall ...' statement.")
    type: RequirementType
    subtype: NFRSubtype | None = None
    location: SourceLocation = Field(default_factory=SourceLocation)
    constraints: list[Constraint] = Field(default_factory=list)
    acceptance_criteria: list[str] = Field(
        default_factory=list, description="Acceptance criteria explicitly stated in the source."
    )
    ambiguity: list[str] = Field(
        default_factory=list, description="Ambiguity/uncertainty indicators (vague terms, missing values)."
    )
    confidence: float | None = Field(default=None, ge=0.0, le=1.0)
    inferred_notes: list[str] = Field(
        default_factory=list, description="Anything inferred rather than extracted; never silently merged."
    )

    @field_validator("subtype", mode="before")
    @classmethod
    def _coerce_subtype(cls, v: Any) -> Any:
        if v in (None, "", "none", "null", "n/a"):
            return None
        if isinstance(v, str):
            v = v.strip().lower()
            if v not in {s.value for s in NFRSubtype}:
                return NFRSubtype.OTHER.value
        return v

    @field_validator("type", mode="before")
    @classmethod
    def _coerce_type(cls, v: Any) -> Any:
        if isinstance(v, str):
            s = v.strip().lower().replace("_", "-").replace(" ", "-")
            if s in {"nfr", "nonfunctional", "non-functional", "quality", "non-functional-requirement"}:
                return RequirementType.NON_FUNCTIONAL.value
            if s in {"fr", "functional", "functional-requirement"}:
                return RequirementType.FUNCTIONAL.value
        return v


class RequirementSet(BaseModel):
    document: str
    requirements: list[Requirement] = Field(default_factory=list)
    notes: list[str] = Field(default_factory=list)

    def ids(self) -> list[str]:
        return [r.id for r in self.requirements]

    def by_id(self) -> dict[str, Requirement]:
        return {r.id: r for r in self.requirements}


# ------------------------------------------------------------------------ architecture


class PortSpec(BaseModel):
    name: str
    port_type: str = Field(description="Name of the port definition.")
    direction: Literal["in", "out", "inout"] | None = None
    items: list[str] = Field(default_factory=list, description="Items/data flowing through the port.")


class AttributeSpec(BaseModel):
    @field_validator("value", "unit", mode="before")
    @classmethod
    def _coerce(cls, v: Any) -> Any:
        return _num_to_str(v)

    name: str
    type: str = Field(default="Real", description="ScalarValues type or ISQ quantity, e.g. 'Real', 'ISQ::TimeValue'.")
    value: str | None = None
    unit: str | None = None
    source_requirement: str | None = None


class ComponentSpec(BaseModel):
    name: str = Field(description="UpperCamelCase part definition name.")
    usage_name: str = Field(description="lowerCamelCase part usage name inside the system.")
    description: str = ""
    parent: str | None = Field(default=None, description="usage_name of the parent part; None = direct child of system.")
    ports: list[PortSpec] = Field(default_factory=list)
    attributes: list[AttributeSpec] = Field(default_factory=list)
    multiplicity: str | None = None
    external: bool = Field(default=False, description="True for actors/external systems outside the boundary.")


class ConnectionSpec(BaseModel):
    name: str | None = None
    source: str = Field(description="'<usage>.<port>' of the source end.")
    target: str = Field(description="'<usage>.<port>' of the target end.")
    interface: str | None = Field(default=None, description="Interface definition name, if any.")
    description: str = ""


class AllocationSpec(BaseModel):
    requirement_id: str
    components: list[str] = Field(description="usage_names of components that satisfy the requirement.")
    rationale: str = ""


class VerificationSpec(BaseModel):
    name: str = Field(description="lowerCamelCase verification case usage name.")
    requirement_ids: list[str]
    method: Literal["test", "analysis", "inspection", "demonstration"] = "test"
    description: str = ""


class Architecture(BaseModel):
    system_name: str = Field(description="UpperCamelCase name of the system of interest.")
    description: str = ""
    boundary: list[str] = Field(default_factory=list, description="Statements of what is inside/outside the system.")
    components: list[ComponentSpec] = Field(default_factory=list)
    port_types: list[str] = Field(default_factory=list)
    interfaces: list[str] = Field(default_factory=list)
    connections: list[ConnectionSpec] = Field(default_factory=list)
    allocations: list[AllocationSpec] = Field(default_factory=list)
    verifications: list[VerificationSpec] = Field(default_factory=list)
    assumptions: list[str] = Field(default_factory=list, description="Design decisions NOT stated in the source.")

    def component_names(self) -> set[str]:
        return {c.usage_name for c in self.components}


# -------------------------------------------------------------------------- validation


class DiagnosticCategory(StrEnum):
    SYNTAX = "syntax"
    UNRESOLVED_REFERENCE = "unresolved_reference"
    SEMANTIC = "semantic"
    INTERNAL = "internal"


class Diagnostic(BaseModel):
    severity: Literal["error", "warning", "info", "ignore"] = "error"
    category: DiagnosticCategory = DiagnosticCategory.SEMANTIC
    message: str
    line: int | None = None
    column: int | None = None
    end_line: int | None = None
    end_column: int | None = None
    code: str | None = None

    def signature(self) -> str:
        """Stable identity used to detect repeated errors across repair attempts."""
        return f"{self.category}|{self.message}"

    def render(self) -> str:
        pos = f"{self.line}:{self.column}" if self.line is not None else "?"
        return f"[{self.severity.upper()} {self.category}] line {pos}: {self.message}"


class ParsedRequirement(BaseModel):
    role: str
    name: str | None = None
    short_name: str | None = None
    qualified_name: str | None = None
    req_id: str | None = None
    definition: str | None = None
    documentation: list[str] = Field(default_factory=list)
    line: int | None = None


class ParsedSatisfy(BaseModel):
    requirement: str | None = None
    requirement_req_id: str | None = None
    requirement_resolved: bool = False
    declares_new_requirement: bool = False
    satisfied_by: str | None = None
    satisfied_by_kind: str | None = None
    satisfied_by_types: list[str] = Field(default_factory=list)
    satisfied_by_resolved: bool = False
    owner: str | None = None
    source_text: str | None = None
    line: int | None = None


class ParsedVerify(BaseModel):
    verification_case: str | None = None
    verification_case_kind: str | None = None
    requirement: str | None = None
    requirement_req_id: str | None = None
    requirement_resolved: bool = False
    source_text: str | None = None
    line: int | None = None


class ParsedElement(BaseModel):
    kind: str
    name: str | None = None
    short_name: str | None = None
    qualified_name: str | None = None
    owner: str | None = None
    types: list[str] = Field(default_factory=list)
    line: int | None = None


class SemanticModel(BaseModel):
    """Projection of the parser's semantic model needed for traceability."""

    elements: list[ParsedElement] = Field(default_factory=list)
    requirements: list[ParsedRequirement] = Field(default_factory=list)
    satisfy: list[ParsedSatisfy] = Field(default_factory=list)
    verify: list[ParsedVerify] = Field(default_factory=list)


class ValidationResult(BaseModel):
    validator: str
    validator_version: str | None = None
    valid: bool
    syntax_ok: bool = Field(description="No syntax errors (grammar-level parse succeeded).")
    diagnostics: list[Diagnostic] = Field(default_factory=list)
    model: SemanticModel | None = None
    exception: str | None = None
    elapsed_ms: float | None = None

    @property
    def errors(self) -> list[Diagnostic]:
        return [d for d in self.diagnostics if d.severity == "error"]

    @property
    def warnings(self) -> list[Diagnostic]:
        return [d for d in self.diagnostics if d.severity == "warning"]

    def error_counts(self) -> dict[str, int]:
        counts: dict[str, int] = {c.value: 0 for c in DiagnosticCategory}
        for d in self.errors:
            counts[str(d.category)] = counts.get(str(d.category), 0) + 1
        return counts

    def summary(self) -> str:
        c = self.error_counts()
        return (
            f"valid={self.valid} errors={len(self.errors)} (syntax={c['syntax']}, "
            f"unresolved={c['unresolved_reference']}, semantic={c['semantic']}) warnings={len(self.warnings)}"
        )


# ------------------------------------------------------------------------------ repair


class RepairAttempt(BaseModel):
    iteration: int = Field(description="0 = initial generation, 1..N = repair attempts.")
    model_path: str | None = None
    diagnostics_path: str | None = None
    valid: bool
    error_count: int
    error_signatures: list[str] = Field(default_factory=list)
    unchanged_from_previous: bool = False
    lost_requirement_ids: list[str] = Field(default_factory=list)
    note: str | None = None


# ------------------------------------------------------------------------ traceability


class TraceStatus(StrEnum):
    LINKED = "linked"
    MISSING = "missing"
    DANGLING = "dangling"


class TraceRow(BaseModel):
    requirement_id: str
    requirement_text: str
    classification: str
    model_element: str | None = Field(default=None, description="Qualified name of the requirement in the model.")
    satisfied_by: list[str] = Field(default_factory=list)
    verified_by: list[str] = Field(default_factory=list)
    satisfaction_status: TraceStatus = TraceStatus.MISSING
    verification_status: TraceStatus = TraceStatus.MISSING
    issues: list[str] = Field(default_factory=list)


class TraceIssue(BaseModel):
    kind: Literal[
        "unsatisfied_requirement",
        "unverified_requirement",
        "missing_requirement_element",
        "duplicate_requirement",
        "invalid_requirement_id",
        "dangling_satisfy",
        "dangling_verify",
        "satisfied_by_nonexistent_element",
        "satisfied_by_non_structural_element",
        "satisfy_declares_new_requirement",
        "model_not_parsed",
        "ambiguous_requirement",
    ]
    requirement_id: str | None = None
    detail: str


class TraceabilityReport(BaseModel):
    analysis_basis: Literal["parser_semantic_model", "unavailable"] = "parser_semantic_model"
    rows: list[TraceRow] = Field(default_factory=list)
    issues: list[TraceIssue] = Field(default_factory=list)
    satisfaction_coverage: float = 0.0
    verification_coverage: float = 0.0
    requirement_element_coverage: float = 0.0
    n_requirements: int = 0
    note: str = (
        "Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not "
        "establish that a link is semantically correct, and a modeled verification case does not mean the "
        "real system has passed verification."
    )


# ----------------------------------------------------------------------------- usage


class LLMCallRecord(BaseModel):
    stage: str
    provider: str
    model: str
    input_tokens: int = 0
    output_tokens: int = 0
    cache_read_tokens: int = 0
    cache_write_tokens: int = 0
    cost_usd: float | None = None
    latency_s: float = 0.0
    prompt_path: str | None = None
    response_path: str | None = None
    error: str | None = None


class RunState(BaseModel):
    """Explicit execution state of one pipeline run (persisted as state.json)."""

    run_id: str
    started_at: str = Field(default_factory=lambda: datetime.now(UTC).isoformat())
    finished_at: str | None = None
    strategy: str
    config: dict[str, Any] = Field(default_factory=dict)
    stage: str = "created"
    stage_history: list[dict[str, Any]] = Field(default_factory=list)
    document: SourceDocument | None = None
    requirements: RequirementSet | None = None
    architecture: Architecture | None = None
    current_model: str | None = None
    model_versions: list[str] = Field(default_factory=list)
    validation: ValidationResult | None = None
    initial_validation: ValidationResult | None = None
    repair_attempts: list[RepairAttempt] = Field(default_factory=list)
    repair_count: int = 0
    repair_stop_reason: str | None = None
    traceability: TraceabilityReport | None = None
    llm_calls: list[LLMCallRecord] = Field(default_factory=list)
    errors: list[str] = Field(default_factory=list)
    elapsed_s: float = 0.0

    def usage_totals(self) -> dict[str, Any]:
        cost_known = [c.cost_usd for c in self.llm_calls if c.cost_usd is not None]
        return {
            "llm_calls": len(self.llm_calls),
            "input_tokens": sum(c.input_tokens for c in self.llm_calls),
            "output_tokens": sum(c.output_tokens for c in self.llm_calls),
            "cache_read_tokens": sum(c.cache_read_tokens for c in self.llm_calls),
            "cache_write_tokens": sum(c.cache_write_tokens for c in self.llm_calls),
            "cost_usd": round(sum(cost_known), 6) if cost_known else None,
            "repair_calls": sum(1 for c in self.llm_calls if c.stage == "repair"),
        }
