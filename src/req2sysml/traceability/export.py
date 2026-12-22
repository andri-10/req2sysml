"""Export the requirements traceability matrix (CSV, JSON, Markdown)."""

from __future__ import annotations

import csv
import json
from pathlib import Path

from ..schemas import TraceabilityReport

COLUMNS = ["Requirement ID", "Requirement text", "Classification", "Satisfying component(s)",
           "Verification case(s)", "Satisfaction status", "Verification status", "Identified issues"]


def _rows(report: TraceabilityReport) -> list[list[str]]:
    return [[r.requirement_id, r.requirement_text, r.classification, "; ".join(r.satisfied_by) or "-",
             "; ".join(r.verified_by) or "-", str(r.satisfaction_status), str(r.verification_status),
             "; ".join(r.issues) or "-"] for r in report.rows]


def matrix_markdown(report: TraceabilityReport, title: str = "Requirements Traceability Matrix") -> str:
    def esc(s: str) -> str:
        return s.replace("|", "\\|").replace("\n", " ")

    out = [f"# {title}", "",
           f"- Analysis basis: `{report.analysis_basis}`",
           f"- Requirements: {report.n_requirements}",
           f"- Requirement elements present: {report.requirement_element_coverage:.0%}",
           f"- Satisfaction coverage: {report.satisfaction_coverage:.0%}",
           f"- Verification coverage: {report.verification_coverage:.0%}", "",
           f"> {report.note}", "",
           "| " + " | ".join(COLUMNS) + " |", "|" + "---|" * len(COLUMNS)]
    out += ["| " + " | ".join(esc(c) for c in row) + " |" for row in _rows(report)]
    model_level = [i for i in report.issues if i.kind not in {"unsatisfied_requirement", "unverified_requirement",
                                                               "missing_requirement_element"}]
    if model_level:
        out += ["", "## Model-level findings", ""]
        out += [f"- **{i.kind}**{f' ({i.requirement_id})' if i.requirement_id else ''}: {esc(i.detail)}"
                for i in model_level]
    return "\n".join(out) + "\n"


def export_matrix(report: TraceabilityReport, out_dir: str | Path, stem: str = "traceability_matrix") -> dict[str, Path]:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    paths = {"csv": out / f"{stem}.csv", "json": out / f"{stem}.json", "md": out / f"{stem}.md"}
    with open(paths["csv"], "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(COLUMNS)
        w.writerows(_rows(report))
    paths["json"].write_text(json.dumps(report.model_dump(mode="json"), indent=2), encoding="utf-8")
    paths["md"].write_text(matrix_markdown(report), encoding="utf-8")
    return paths
