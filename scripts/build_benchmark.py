#!/usr/bin/env python3
"""Render the Req2SysML benchmark from benchmarks/cases/*.yaml.

Outputs (all deterministic):
  benchmarks/datasets/<case>/requirements.{md,txt,docx,pdf}   input documents
  benchmarks/references/<case>.json                             reference annotations
  benchmarks/manifest.json                                      index with checksums and features

Usage: python scripts/build_benchmark.py [--check]
  --check  verify that committed outputs match the case sources (used by CI to detect
           un-frozen edits of reference annotations).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "benchmarks" / "cases"
DATASETS = ROOT / "benchmarks" / "datasets"
REFERENCES = ROOT / "benchmarks" / "references"
MANIFEST = ROOT / "benchmarks" / "manifest.json"
EXT = {"markdown": "md", "text": "txt", "docx": "docx", "pdf": "pdf"}
ANNOTATION_STATUS = ("provisional: authored by the Req2SysML developers with AI assistance before any "
                     "experiment was run; NOT validated by independent human domain experts")
MEASURABLE = re.compile(r"\d")


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _req_line(r: dict, ids: bool, md: bool) -> str:
    if not ids:
        return f"- {r['text']}" if md else f"- {r['text']}"
    return f"- **{r['id']}**: {r['text']}" if md else f"{r['id']}: {r['text']}"


def render_markdown_or_text(case: dict, md: bool) -> str:
    style, ids = case["style"], case.get("ids", True)
    reqs = case["requirements"]
    fr = [r for r in reqs if r["type"] == "F"]
    nfr = [r for r in reqs if r["type"] == "N"]
    h1 = (lambda s: f"# {s}") if md else (lambda s: s.upper())
    h2 = (lambda n, s: f"## {n}. {s}") if md else (lambda n, s: f"{n} {s}")
    out = [h1(case["title"] + " - Requirements"), "", case["intro"].strip(), ""]
    ctx = case.get("context") or []
    if style == "sectioned":
        if ctx:
            out += [h2(1, "Background"), "", " ".join(ctx), ""]
        out += [h2(2, "Functional requirements"), ""] + [_req_line(r, ids, md) for r in fr] + [""]
        out += [h2(3, "Non-functional requirements"), ""] + [_req_line(r, ids, md) for r in nfr] + [""]
    elif style == "table":
        if ctx:
            out += [" ".join(ctx), ""]
        out += [h2(1, "Requirements"), ""]
        if md:
            out += ["| ID | Requirement | Priority |", "|---|---|---|"]
            for r in reqs:
                out.append(f"| {r['id']} | {r['text']} | {'S' if r.get('ambiguous') else 'M'} |")
        else:
            for r in reqs:
                out.append(f"{r['id']} | {r['text']} | {'S' if r.get('ambiguous') else 'M'}")
        out.append("")
    elif style == "prose":
        out += [h2(1, "Description of the required behaviour"), ""]
        # group requirements into paragraphs of 2-3, interleaving context sentences (non-requirements)
        ctx_iter = iter(ctx)
        sentences = [r["text"].rstrip(".") + (f" ({r['id']})." if ids else ".") for r in reqs]
        for start in range(0, len(sentences), 3):
            paragraph = sentences[start:start + 3]
            extra = next(ctx_iter, None)
            if extra:
                paragraph.insert(1, extra)
            out += [" ".join(paragraph), ""]
    elif style == "numbered":
        if ctx:
            out += [h2(1, "Context"), ""] + [f"{c}" for c in ctx] + [""]
        out += [h2(2, "System requirements"), ""]
        for r in reqs:
            out.append(f"{r['id']} {r['text']}" if ids else r["text"])
            out.append("")
    else:
        raise ValueError(f"unknown style {style}")
    return "\n".join(out).rstrip() + "\n"


def render_docx(case: dict, path: Path) -> None:
    import docx

    d = docx.Document()
    d.core_properties.author = "Req2SysML benchmark"
    d.core_properties.title = case["title"]
    d.add_heading(case["title"] + " - Requirements", level=0)
    d.add_heading("1 Introduction", level=1)
    d.add_paragraph(case["intro"].strip())
    for c in case.get("context") or []:
        d.add_paragraph(c)
    d.add_heading("2 Requirements", level=1)
    table = d.add_table(rows=1, cols=3)
    table.style = "Table Grid"
    for cell, text in zip(table.rows[0].cells, ["ID", "Requirement", "Priority"], strict=True):
        cell.text = text
    for r in case["requirements"]:
        row = table.add_row().cells
        row[0].text, row[1].text, row[2].text = r["id"], r["text"], "S" if r.get("ambiguous") else "M"
    # docx embeds timestamps; pin them for reproducible bytes
    import datetime as _dt

    fixed = _dt.datetime(2026, 12, 1, tzinfo=_dt.UTC)
    d.core_properties.created = d.core_properties.modified = fixed
    d.save(str(path))


def render_pdf(case: dict, path: Path) -> None:
    from fpdf import FPDF

    def latin(s: str) -> str:
        return s.replace("–", "-").replace("—", "-").replace("’", "'").replace("“", '"').replace("”", '"')

    pdf = FPDF(format="A4")
    pdf.set_creation_date(__import__("datetime").datetime(2026, 12, 1, tzinfo=__import__("datetime").UTC))
    pdf.set_auto_page_break(True, margin=18)
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 15)
    pdf.multi_cell(0, 8, latin(case["title"] + " - Requirements"))
    pdf.ln(3)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, "1 Introduction", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 11)
    pdf.multi_cell(0, 6, latin(case["intro"].strip() + " " + " ".join(case.get("context") or [])))
    pdf.ln(2)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, "2 System requirements", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 11)
    for i, r in enumerate(case["requirements"]):
        if i == 7:  # force a second page to exercise page tracking
            pdf.add_page()
        pdf.multi_cell(0, 6, latin(f"{r['id']} {r['text']}"))
        pdf.ln(2)
    pdf.output(str(path))


def features(case: dict) -> dict:
    reqs = case["requirements"]
    n = len(reqs)
    n_nf = sum(1 for r in reqs if r["type"] == "N")
    n_meas = sum(1 for r in reqs if MEASURABLE.search(r["text"]))
    n_amb = sum(1 for r in reqs if r.get("ambiguous"))
    n_nonver = sum(1 for r in reqs if not r.get("verifiable", True))
    n_comp = len(case["components"])
    n_if = len(case.get("interfaces") or [])
    multi = sum(1 for r in reqs if len(r["by"]) > 1)
    return {
        "n_requirements": n, "n_functional": n - n_nf, "n_non_functional": n_nf,
        "nfr_ratio": round(n_nf / n, 3), "n_components": n_comp, "n_interfaces": n_if,
        "n_with_numbers": n_meas, "n_ambiguous": n_amb, "n_non_verifiable": n_nonver,
        "n_multi_component": multi,
        # simple additive complexity score used for the complexity-vs-success analysis
        "complexity": n + n_comp + n_if,
    }


def reference(case: dict) -> dict:
    reqs = []
    for r in case["requirements"]:
        reqs.append({
            "id": str(r["id"]), "text": r["text"],
            "type": "functional" if r["type"] == "F" else "non-functional",
            "subtype": r.get("subtype"), "satisfied_by": r["by"],
            "verifiable": bool(r.get("verifiable", True)), "verification_method": r.get("method"),
            "ambiguous": bool(r.get("ambiguous", False)),
        })
    for r in reqs:
        for c in r["satisfied_by"]:
            if c not in case["components"]:
                raise ValueError(f"{case['id']}: {r['id']} references unknown component {c}")
    return {
        "case_id": case["id"], "domain": case["domain"], "title": case["title"], "split": case["split"],
        "source": case.get("source", "synthetic"), "provenance": case.get("provenance"),
        "license": (case.get("provenance") or {}).get("license", "CC BY 4.0"),
        "annotation_status": ANNOTATION_STATUS, "document_has_ids": bool(case.get("ids", True)),
        "components": [{"key": k, "aliases": v} for k, v in case["components"].items()],
        "interfaces": case.get("interfaces") or [], "requirements": reqs,
        "annotation_notes": case.get("annotation_notes") or [], "features": features(case),
    }


def build(out_root: Path, force_binary: bool = False) -> dict:
    datasets, refs = out_root / "datasets", out_root / "references"
    datasets.mkdir(parents=True, exist_ok=True)
    refs.mkdir(parents=True, exist_ok=True)
    manifest_cases = []
    for src in sorted(CASES.glob("*.yaml")):
        case = yaml.safe_load(src.read_text(encoding="utf-8"))
        fmt = case["format"]
        cdir = datasets / case["id"]
        cdir.mkdir(parents=True, exist_ok=True)
        if case["style"] == "file":
            source_doc = ROOT / case["document_file"]
            doc = cdir / f"requirements{source_doc.suffix}"
            shutil.copyfile(source_doc, doc)
        else:
            doc = cdir / f"requirements.{EXT[fmt]}"
            if fmt in ("markdown", "text"):
                doc.write_text(render_markdown_or_text(case, md=(fmt == "markdown")), encoding="utf-8")
            elif doc.exists() and not force_binary:
                pass  # DOCX/PDF containers embed timestamps; keep the committed file unless --force
            elif fmt == "docx":
                render_docx(case, doc)
            elif fmt == "pdf":
                render_pdf(case, doc)
        ref = reference(case)
        ref_path = refs / f"{case['id']}.json"
        ref_path.write_text(json.dumps(ref, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        manifest_cases.append({
            "id": case["id"], "domain": case["domain"], "split": case["split"], "format": fmt,
            "style": case["style"], "source": ref["source"], "license": ref["license"],
            "document": str(doc.relative_to(out_root.parent)) if out_root.parent in doc.parents else str(doc),
            "reference": str(ref_path.relative_to(out_root.parent)) if out_root.parent in ref_path.parents else str(ref_path),
            "document_sha256": _sha(doc) if fmt not in ("docx", "pdf") else None,
            "reference_sha256": _sha(ref_path), "features": ref["features"],
        })
    manifest = {
        "name": "req2sysml-benchmark", "version": "1.1", "n_cases": len(manifest_cases),
        "splits": {s: [c["id"] for c in manifest_cases if c["split"] == s] for s in ("dev", "test")},
        "annotation_status": ANNOTATION_STATUS,
        "frozen": True,
        "freeze_note": "References were frozen (committed) before any benchmark experiment was run; any later "
                       "change must bump the manifest version and be reported.",
        "cases": manifest_cases,
    }
    return manifest


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--force", action="store_true", help="re-render DOCX/PDF documents too")
    args = ap.parse_args()
    if args.check:
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp) / "benchmarks"
            m = build(tmp_root)
            committed = json.loads(MANIFEST.read_text())
            bad = [c["id"] for c, d in zip(m["cases"], committed["cases"], strict=False)
                   if c["reference_sha256"] != d["reference_sha256"]
                   or (c["document_sha256"] and c["document_sha256"] != d["document_sha256"])]
            if bad or len(m["cases"]) != len(committed["cases"]):
                print(f"benchmark outputs are out of date / modified: {bad}")
                return 1
            print(f"benchmark OK: {len(m['cases'])} cases match their sources")
            return 0
    m = build(ROOT / "benchmarks", force_binary=args.force)
    MANIFEST.write_text(json.dumps(m, indent=2) + "\n", encoding="utf-8")
    print(f"built {m['n_cases']} cases: dev={len(m['splits']['dev'])} test={len(m['splits']['test'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
