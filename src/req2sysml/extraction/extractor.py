"""Stage 2: requirement extraction with schema-validated LLM output.

After the LLM call, deterministic checks guard against hallucination:
- requirement text is located in the source (fuzzy) and its location copied from the source block;
- IDs claimed to come from the source must occur in the source text;
- constraint values/units must occur verbatim in the requirement's source text, otherwise the
  constraint is kept but marked ``verified_in_source=False`` and an inferred note is added.
"""

from __future__ import annotations

import difflib
import re
from collections.abc import Callable

from pydantic import BaseModel, Field

from ..llm import LLMClient, LLMResponse, complete_json
from ..prompting import render
from ..schemas import Requirement, RequirementSet, SourceDocument, SourceLocation


class _ExtractedRequirement(Requirement):
    block: str | None = None


class _ExtractionOutput(BaseModel):
    requirements: list[_ExtractedRequirement] = Field(default_factory=list)
    notes: list[str] = Field(default_factory=list)


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[*_`#>|]", " ", s)).strip().lower()


def _best_block(doc: SourceDocument, text: str, hint: str | None) -> tuple[int | None, float]:
    if hint and hint.upper().startswith("B") and hint[1:].isdigit():
        i = int(hint[1:]) - 1
        if 0 <= i < len(doc.blocks) and _norm(text)[:40] in _norm(doc.blocks[i].text):
            return i, 1.0
    target = _norm(text)
    best, best_score = None, 0.0
    for i, b in enumerate(doc.blocks):
        bt = _norm(b.text)
        if target and target in bt:
            return i, 1.0
        score = difflib.SequenceMatcher(None, target, bt).ratio()
        if score > best_score:
            best, best_score = i, score
    return best, best_score


def verify_against_source(reqs: RequirementSet, doc: SourceDocument) -> RequirementSet:
    """Deterministic post-checks that separate extracted from inferred information."""
    full = _norm(doc.text)
    seen: dict[str, int] = {}
    for idx, r in enumerate(reqs.requirements):
        hint = getattr(r, "block", None)
        bi, score = _best_block(doc, r.original_text, hint)
        if bi is not None and score >= 0.6:
            block = doc.blocks[bi]
            r.location = SourceLocation(**block.location.model_dump())
            if block.candidate_id and not r.id_from_source:
                r.id, r.id_from_source = block.candidate_id, True
        else:
            r.inferred_notes.append(
                f"original_text could not be located in the source (best similarity {score:.2f})")
        if r.id_from_source and r.id.lower() not in doc.text.lower():
            r.inferred_notes.append(f"ID '{r.id}' does not occur in the source; replaced by a generated ID")
            r.id_from_source = False
            r.id = f"R-{idx + 1:03d}"
        source_text = _norm(doc.blocks[bi].text) if bi is not None and score >= 0.6 else full
        for c in r.constraints:
            value_ok = c.value is None or _norm(str(c.value)) in source_text
            quote_ok = c.source_quote is None or _norm(c.source_quote) in full
            c.verified_in_source = bool(value_ok and quote_ok)
            if not c.verified_in_source:
                r.inferred_notes.append(
                    f"constraint '{c.parameter} {c.operator or ''} {c.value or ''} {c.unit or ''}' not found "
                    "verbatim in the source")
        # de-duplicate IDs
        if r.id in seen:
            seen[r.id] += 1
            new_id = f"{r.id}-{seen[r.id]}"
            r.inferred_notes.append(f"duplicate ID '{r.id}' renamed to '{new_id}'")
            r.id = new_id
        else:
            seen[r.id] = 1
    clean = [Requirement.model_validate(r.model_dump(exclude={"block"})) for r in reqs.requirements]
    return RequirementSet(document=reqs.document, requirements=clean, notes=reqs.notes)


class RequirementExtractor:
    def __init__(self, client: LLMClient, on_response: Callable[[str, LLMResponse], None] | None = None,
                 max_document_chars: int = 60000) -> None:
        self.client = client
        self.on_response = on_response
        self.max_document_chars = max_document_chars

    def extract(self, doc: SourceDocument) -> RequirementSet:
        numbered = doc.numbered_text()
        if len(numbered) > self.max_document_chars:
            numbered = numbered[: self.max_document_chars] + "\n[... document truncated ...]"
        system = render("extract_system")
        prompt = render("extract_user", document_name=doc.name, document=numbered)
        out = complete_json(self.client, system, prompt, _ExtractionOutput,
                            on_response=(lambda r: self.on_response("extract", r)) if self.on_response else None)
        rs = RequirementSet(document=doc.name, requirements=out.requirements, notes=out.notes)  # type: ignore[arg-type]
        return verify_against_source(rs, doc)
