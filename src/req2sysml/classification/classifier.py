"""Functional / non-functional classification (dedicated LLM pass + transparent heuristic).

The extraction prompt already proposes a type; the dedicated classification
pass re-classifies all requirements with a focused prompt. The keyword
heuristic is provided as a transparent, LLM-free reference baseline and as a
fallback when classification output is missing for a requirement.
"""

from __future__ import annotations

import re
from collections.abc import Callable

from pydantic import BaseModel, Field

from ..llm import LLMClient, LLMResponse, complete_json
from ..prompting import render
from ..schemas import NFRSubtype, RequirementSet, RequirementType

_NFR_PATTERNS: list[tuple[NFRSubtype, str]] = [
    (NFRSubtype.PERFORMANCE, r"\bwithin \d|\bper second\b|\blatency\b|\bresponse time\b|\bthroughput\b|"
                             r"\bat least \d+ (?:concurrent|simultaneous)|\b\d+\s*(?:ms|s|seconds|minutes)\b"),
    (NFRSubtype.SECURITY, r"\bencrypt|\bauthenticat|\bauthori[sz]|\bpassword|\baccess control|\btls\b|\bsecur"),
    (NFRSubtype.PRIVACY, r"\bpersonal data|\bgdpr\b|\bprivacy|\banonymi"),
    (NFRSubtype.AVAILABILITY, r"\bavailab|\buptime\b|\b24/7\b"),
    (NFRSubtype.RELIABILITY, r"\breliab|\bmtbf\b|\bfault[- ]toleran|\bfailure rate|\bredundan"),
    (NFRSubtype.SAFETY, r"\bsafe(?:ty|ly)?\b|\bhazard|\bemergency stop|\bfail-safe|\bsil\s?\d"),
    (NFRSubtype.USABILITY, r"\busab|\buser[- ]friendly|\bintuitive|\baccessib|\blearn(?:able|ability)"),
    (NFRSubtype.MAINTAINABILITY, r"\bmaintainab|\bmodular|\bupdat(?:e|ed|able) (?:remotely|over)|\blogs?\b"),
    (NFRSubtype.COMPLIANCE, r"\bcompl(?:y|iance|iant)\b|\bin accordance with\b|\bstandard\b|\biso\b|\biec\b|\ben \d"),
    (NFRSubtype.ENVIRONMENTAL, r"\btemperature range|\boperat\w+ (?:between|from) -?\d|\bip\d\d\b|\bhumidity"),
    (NFRSubtype.PHYSICAL, r"\bweigh|\bdimension|\bno larger than|\bpower consumption|\bbattery life"),
    (NFRSubtype.INTEROPERABILITY, r"\binteroperab|\bcompatible with\b|\bopen api|\bprotocol\b"),
]


def heuristic_type(text: str) -> tuple[RequirementType, NFRSubtype | None]:
    t = text.lower()
    for subtype, pattern in _NFR_PATTERNS:
        if re.search(pattern, t):
            return RequirementType.NON_FUNCTIONAL, subtype
    return RequirementType.FUNCTIONAL, None


class _Classification(BaseModel):
    id: str
    type: RequirementType
    subtype: str | None = None
    rationale: str = ""


class _ClassificationOutput(BaseModel):
    classifications: list[_Classification] = Field(default_factory=list)


class RequirementClassifier:
    def __init__(self, client: LLMClient | None,
                 on_response: Callable[[str, LLMResponse], None] | None = None) -> None:
        self.client = client
        self.on_response = on_response

    def classify(self, reqs: RequirementSet) -> RequirementSet:
        if self.client is None:
            for r in reqs.requirements:
                t, st = heuristic_type(r.original_text)
                r.type, r.subtype = t.value, (st.value if st else None)  # type: ignore[assignment]
            return reqs
        listing = "\n".join(f"- {r.id}: {r.original_text}" for r in reqs.requirements)
        out = complete_json(
            self.client, render("classify_system"), render("classify_user", requirements=listing),
            _ClassificationOutput,
            on_response=(lambda resp: self.on_response("classify", resp)) if self.on_response else None,
        )
        by_id = {c.id: c for c in out.classifications}
        for r in reqs.requirements:
            c = by_id.get(r.id)
            if c is None:
                r.inferred_notes.append("classification pass returned no result; extraction-stage type kept")
                continue
            r.type = RequirementType(c.type).value  # type: ignore[assignment]
            r.subtype = None
            if r.type == RequirementType.NON_FUNCTIONAL.value and c.subtype:
                st = c.subtype.strip().lower()
                r.subtype = st if st in {s.value for s in NFRSubtype} else NFRSubtype.OTHER.value  # type: ignore[assignment]
        return reqs
