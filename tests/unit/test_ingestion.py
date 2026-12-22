from pathlib import Path

import pytest

from req2sysml.ingestion import find_requirement_id, load_document, load_text


@pytest.mark.parametrize("text,expected", [
    ("REQ-001: The system shall ...", "REQ-001"),
    ("- **SC-F01**: The system shall", "SC-F01"),
    ("[NFR_03] The system shall", "NFR_03"),
    ("EL-1.1 The group controller shall", "EL-1.1"),
    ("4.9.10.2 The co-operative revocation", None),
    ("ISO 26262 applies to the controller", None),
    ("The system shall do things", None),
])
def test_find_requirement_id(text, expected):
    assert find_requirement_id(text) == expected


def test_markdown_sections_lines_and_ids():
    md = "# Spec\n\nIntro text.\n\n## Functional\n\n- **R-1**: The system shall A.\n- **R-2**: The system shall B\n  continued.\n\n## Quality\n\n| ID | Text |\n|---|---|\n| Q-1 | The system shall be fast |\n"
    doc = load_text(md, name="s.md", fmt="markdown")
    by_id = {b.candidate_id: b for b in doc.blocks if b.candidate_id}
    assert set(by_id) == {"R-1", "R-2", "Q-1"}
    assert by_id["R-1"].location.section == "Functional"
    assert by_id["R-2"].text.endswith("continued.")
    assert by_id["R-2"].location.line_start == 8
    assert by_id["Q-1"].location.section == "Quality"
    assert "[B" in doc.numbered_text()


def test_plain_text_numbered_headings():
    txt = "SPEC\n\n3.1 Monitoring\n\nThe system shall monitor.\n\n3.2 Alarms\nThe system shall alarm.\n"
    doc = load_text(txt, name="s.txt", fmt="text")
    secs = [b.location.section for b in doc.blocks]
    assert "3.1 Monitoring" in secs and "3.2 Alarms" in secs


def test_docx_paragraphs_and_tables(tmp_path: Path):
    import docx

    d = docx.Document()
    d.add_heading("Requirements", level=1)
    d.add_paragraph("Context paragraph.")
    t = d.add_table(rows=1, cols=2)
    t.rows[0].cells[0].text, t.rows[0].cells[1].text = "ID", "Text"
    row = t.add_row().cells
    row[0].text, row[1].text = "AGV-01", "The fleet manager shall assign orders."
    p = tmp_path / "r.docx"
    d.save(str(p))
    doc = load_document(p)
    assert doc.format == "docx"
    req = [b for b in doc.blocks if b.candidate_id == "AGV-01"]
    assert req and req[0].location.section == "Requirements"


def test_pdf_pages(tmp_path: Path):
    fpdf = pytest.importorskip("fpdf")
    pdf = fpdf.FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=11)
    pdf.multi_cell(0, 6, "EL-1 The elevator shall stop.")
    pdf.add_page()
    pdf.multi_cell(0, 6, "EL-2 The doors shall reopen.")
    p = tmp_path / "r.pdf"
    pdf.output(str(p))
    doc = load_document(p)
    assert doc.page_count == 2
    pages = {b.candidate_id: b.location.page for b in doc.blocks if b.candidate_id}
    assert pages == {"EL-1": 1, "EL-2": 2}


def test_benchmark_documents_load():
    root = Path(__file__).parents[2] / "benchmarks" / "datasets"
    for p in root.glob("*/requirements.*"):
        doc = load_document(p)
        assert doc.blocks, p
