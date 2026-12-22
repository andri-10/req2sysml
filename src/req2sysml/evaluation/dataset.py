"""Benchmark manifest and reference annotations."""

from __future__ import annotations

import json
from pathlib import Path

from pydantic import BaseModel, Field


class RefComponent(BaseModel):
    key: str
    aliases: list[str] = Field(default_factory=list)


class RefRequirement(BaseModel):
    id: str
    text: str
    type: str
    subtype: str | None = None
    satisfied_by: list[str]
    verifiable: bool = True
    verification_method: str | None = None
    ambiguous: bool = False


class Reference(BaseModel):
    case_id: str
    domain: str
    title: str
    split: str
    source: str
    license: str | None = None
    annotation_status: str
    document_has_ids: bool = True
    components: list[RefComponent]
    interfaces: list[list[str]] = Field(default_factory=list)
    requirements: list[RefRequirement]
    annotation_notes: list[str] = Field(default_factory=list)
    features: dict = Field(default_factory=dict)

    def by_id(self) -> dict[str, RefRequirement]:
        return {r.id: r for r in self.requirements}


class Case(BaseModel):
    id: str
    domain: str
    split: str
    format: str
    style: str
    source: str
    document: Path
    reference_path: Path
    features: dict

    def reference(self) -> Reference:
        return Reference.model_validate(json.loads(self.reference_path.read_text(encoding="utf-8")))


def load_cases(root: str | Path, split: str | None = "all", ids: list[str] | None = None) -> list[Case]:
    root = Path(root)
    manifest = json.loads((root / "manifest.json").read_text())
    base = root.parent
    cases = []
    for c in manifest["cases"]:
        if split not in (None, "all") and c["split"] != split:
            continue
        if ids and c["id"] not in ids:
            continue
        cases.append(Case(id=c["id"], domain=c["domain"], split=c["split"], format=c["format"], style=c["style"],
                          source=c["source"], document=base / c["document"], reference_path=base / c["reference"],
                          features=c["features"]))
    return cases
