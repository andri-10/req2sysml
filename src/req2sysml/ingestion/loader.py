"""Stage 1: document ingestion (TXT, Markdown, PDF with text layer, DOCX).

Documents are split into blocks (paragraphs, list items, table rows) that keep
their page number, section heading and line range, plus any requirement
identifier that appears verbatim at the start of the block. Regular
expressions are used here only to segment *natural-language* input; they are
never used to parse or validate SysML.
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path

from ..schemas import DocumentBlock, SourceDocument, SourceLocation

# Requirement IDs at the start of a block, e.g. "REQ-001", "FR-1.2", "[NFR_03]", "SR 4", "R12:".
_ID_AT_START = re.compile(
    r"^\s*(?:[-*+•]\s*)?(?:\*\*|__)?\[?(?P<id>(?:[A-Z]{1,8}[-_ ]?){1,3}\d+(?:[.\-_]\d+)*[a-z]?)\]?(?:\*\*|__)?"
    r"\s*(?:[:.)\-–—|]|\s)"
)
_EXCLUDED_PREFIXES = ("ISO", "IEC", "EN", "IEEE", "RFC", "SIL", "ASIL", "IP", "USB", "UTC", "GMT", "PAGE")
_MD_HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
_NUMBERED_HEADING = re.compile(r"^(\d+(?:\.\d+)*)\.?\s+([A-Z][^.!?]{2,80})$")
_LIST_ITEM = re.compile(r"^\s*(?:[-*+•]|\d+[.)])\s+")


def find_requirement_id(text: str) -> str | None:
    m = _ID_AT_START.match(text)
    if not m:
        return None
    rid = m.group("id").strip()
    if rid.upper().startswith(_EXCLUDED_PREFIXES) and not rid.upper().startswith(("REQ", "IR")):
        return None
    if " " in rid:  # "SR 4" -> "SR-4" style is ambiguous; keep only space-free IDs
        return None
    return rid


def detect_format(path: Path) -> str:
    ext = path.suffix.lower()
    if ext in (".md", ".markdown"):
        return "markdown"
    if ext == ".pdf":
        return "pdf"
    if ext == ".docx":
        return "docx"
    return "text"


def _is_plain_heading(line: str) -> str | None:
    s = line.strip()
    if not s or len(s) > 90:
        return None
    m = _NUMBERED_HEADING.match(s)
    if m and not s.endswith((".", ";", ",")):
        return s
    if s.isupper() and len(s.split()) <= 8 and any(c.isalpha() for c in s):
        return s.title()
    if s.endswith(":") and len(s.split()) <= 6 and not _LIST_ITEM.match(s):
        return s[:-1]
    return None


def _segment_lines(lines: list[str], markdown: bool, page: int | None, doc_name: str,
                   start_section: str | None = None) -> tuple[list[DocumentBlock], str | None]:
    blocks: list[DocumentBlock] = []
    section = start_section
    buf: list[str] = []
    buf_start = 0

    def flush(end: int) -> None:
        nonlocal buf
        text = " ".join(x.strip() for x in buf).strip()
        if text:
            loc = SourceLocation(document=doc_name, page=page, section=section, line_start=buf_start,
                                 line_end=end)
            blocks.append(DocumentBlock(text=text, location=loc, candidate_id=find_requirement_id(text)))
        buf = []

    in_code = False
    for i, raw in enumerate(lines, start=1):
        line = raw.rstrip()
        if markdown and line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        heading = None
        if markdown:
            m = _MD_HEADING.match(line)
            if m:
                heading = m.group(2).strip()
        if heading is None and not markdown:
            if not buf:
                heading = _is_plain_heading(line)
            elif _NUMBERED_HEADING.match(line.strip()) and len(line.split()) <= 6 \
                    and not line.rstrip().endswith((".", ";", ",")):
                heading = line.strip()
        if heading is not None:
            flush(i - 1)
            section = heading
            continue
        if not line.strip() or (markdown and re.match(r"^\s*(---+|\|[\s:|-]+\|)\s*$", line)):
            flush(i - 1)
            continue
        starts_item = bool(_LIST_ITEM.match(line)) or find_requirement_id(line) is not None \
            or (markdown and line.lstrip().startswith("|"))
        if starts_item and buf:
            flush(i - 1)
        if not buf:
            buf_start = i
        if markdown and line.lstrip().startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            buf.append(" | ".join(c for c in cells if c))
            flush(i)
            continue
        buf.append(line)
    flush(len(lines))
    return blocks, section


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_text(text: str, name: str = "document.md", fmt: str = "markdown") -> SourceDocument:
    lines = text.splitlines()
    blocks, _ = _segment_lines(lines, markdown=(fmt == "markdown"), page=None, doc_name=name)
    return SourceDocument(path=None, name=name, format=fmt, text=text, blocks=blocks,
                          sha256=_sha(text.encode("utf-8")))


def _load_pdf(path: Path) -> SourceDocument:
    from pypdf import PdfReader

    reader = PdfReader(str(path))
    blocks: list[DocumentBlock] = []
    texts: list[str] = []
    section: str | None = None
    for pno, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        texts.append(text)
        page_blocks, section = _segment_lines(text.splitlines(), markdown=False, page=pno, doc_name=path.name,
                                              start_section=section)
        blocks.extend(page_blocks)
    full = "\n\n".join(texts)
    if not full.strip():
        raise ValueError(f"{path.name}: PDF has no extractable text layer (OCR is not supported)")
    return SourceDocument(path=str(path), name=path.name, format="pdf", text=full, blocks=blocks,
                          page_count=len(reader.pages), sha256=_sha(path.read_bytes()))


def _load_docx(path: Path) -> SourceDocument:
    import docx
    from docx.document import Document as _Doc
    from docx.table import Table
    from docx.text.paragraph import Paragraph

    d: _Doc = docx.Document(str(path))
    blocks: list[DocumentBlock] = []
    texts: list[str] = []
    section: str | None = None
    idx = 0
    body = d.element.body
    for child in body.iterchildren():
        tag = child.tag.rsplit("}", 1)[-1]
        if tag == "p":
            para = Paragraph(child, d)
            text = para.text.strip()
            idx += 1
            if not text:
                continue
            texts.append(text)
            style = (para.style.name or "").lower() if para.style is not None else ""
            if style.startswith("heading") or style == "title":
                section = text
                continue
            blocks.append(DocumentBlock(
                text=text, location=SourceLocation(document=path.name, section=section, line_start=idx,
                                                   line_end=idx),
                candidate_id=find_requirement_id(text)))
        elif tag == "tbl":
            table = Table(child, d)
            for row in table.rows:
                idx += 1
                cells: list[str] = []
                for c in row.cells:
                    t = c.text.strip()
                    if t and (not cells or cells[-1] != t):
                        cells.append(t)
                text = " | ".join(cells)
                if not text:
                    continue
                texts.append(text)
                blocks.append(DocumentBlock(
                    text=text, location=SourceLocation(document=path.name, section=section, line_start=idx,
                                                       line_end=idx),
                    candidate_id=find_requirement_id(cells[0] + " ") if cells else None))
    return SourceDocument(path=str(path), name=path.name, format="docx", text="\n".join(texts), blocks=blocks,
                          sha256=_sha(path.read_bytes()))


def load_document(path: str | Path) -> SourceDocument:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(p)
    fmt = detect_format(p)
    if fmt == "pdf":
        return _load_pdf(p)
    if fmt == "docx":
        return _load_docx(p)
    text = p.read_text(encoding="utf-8", errors="replace")
    doc = load_text(text, name=p.name, fmt=fmt)
    doc.path = str(p)
    doc.sha256 = _sha(p.read_bytes())
    return doc
