"""Stage 4: SysML v2 code generation (structured pipeline and single-shot baseline)."""

from __future__ import annotations

import json
from collections.abc import Callable

from ..llm import LLMClient, LLMResponse, extract_code_block
from ..prompting import guide_text, render
from ..schemas import Architecture, RequirementSet, SourceDocument


class SysMLGenerator:
    def __init__(self, client: LLMClient, on_response: Callable[[str, LLMResponse], None] | None = None,
                 max_document_chars: int = 60000, syntax_guide: bool = True) -> None:
        self.client = client
        self.guide = guide_text(syntax_guide)
        self.on_response = on_response
        self.max_document_chars = max_document_chars

    def _call(self, stage: str, system: str, prompt: str) -> str:
        resp = self.client.complete(system, prompt)
        if self.on_response:
            self.on_response(stage, resp)
        return extract_code_block(resp.text)

    def generate(self, reqs: RequirementSet, arch: Architecture) -> str:
        req_payload = [{"id": r.id, "original_text": r.original_text, "normalized_text": r.normalized_text,
                        "type": r.type, "subtype": r.subtype,
                        "constraints": [c.model_dump(exclude_none=True) for c in r.constraints
                                        if c.verified_in_source is not False]}
                       for r in reqs.requirements]
        prompt = render("generate_user", requirements=json.dumps(req_payload, indent=1),
                        architecture=arch.model_dump_json(indent=1, exclude_none=True))
        return self._call("generate", render("generate_system", guide=self.guide), prompt)

    def single_shot(self, doc: SourceDocument) -> str:
        text = doc.text if len(doc.text) <= self.max_document_chars else doc.text[: self.max_document_chars]
        prompt = render("single_shot_user", document_name=doc.name, document=text)
        return self._call("single_shot", render("single_shot_system", guide=self.guide), prompt)
