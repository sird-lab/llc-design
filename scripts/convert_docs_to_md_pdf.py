#!/usr/bin/env python3
from __future__ import annotations

import shutil
import subprocess
import os
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
BUILD = ROOT / "generated" / "docx-intermediate"
REFERENCE_DOCX = BUILD / "print-reference.docx"

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS = {"w": W_NS}
ET.register_namespace("w", W_NS)
ET.register_namespace("a", A_NS)

PRINT_FONT = os.environ.get("PDF_PRINT_FONT", "Noto Sans CJK JP")
MONO_FONT = os.environ.get("PDF_MONO_FONT", "Noto Sans Mono CJK JP")
ACCENT = "1F4E5F"
BODY_SIZE = 21
TITLE_SIZE = 34
HEADING_1_SIZE = 27
HEADING_2_SIZE = 23
HEADING_3_SIZE = 21
A4_WIDTH = 11906
A4_HEIGHT = 16838
PAGE_MARGIN = 1440


def run(cmd: list[str], cwd: Path = ROOT) -> None:
    subprocess.run(cmd, cwd=cwd, check=True)


def w_tag(name: str) -> str:
    return f"{{{W_NS}}}{name}"


def get_or_create(parent: ET.Element, name: str) -> ET.Element:
    child = parent.find(f"w:{name}", NS)
    if child is None:
        child = ET.SubElement(parent, w_tag(name))
    return child


def set_val(element: ET.Element, value: str) -> None:
    element.set(w_tag("val"), value)


def set_style_typeface(style: ET.Element, font: str) -> None:
    r_pr = get_or_create(style, "rPr")
    r_fonts = get_or_create(r_pr, "rFonts")
    for attr in ("ascii", "hAnsi", "eastAsia", "cs"):
        r_fonts.set(w_tag(attr), font)


def set_style_size(style: ET.Element, size: int) -> None:
    r_pr = get_or_create(style, "rPr")
    set_val(get_or_create(r_pr, "sz"), str(size))
    set_val(get_or_create(r_pr, "szCs"), str(size))


def set_style_color(style: ET.Element, color: str) -> None:
    r_pr = get_or_create(style, "rPr")
    color_el = get_or_create(r_pr, "color")
    color_el.set(w_tag("val"), color)


def set_style_spacing(style: ET.Element, before: int, after: int, line: int = 360) -> None:
    p_pr = get_or_create(style, "pPr")
    spacing = get_or_create(p_pr, "spacing")
    spacing.set(w_tag("before"), str(before))
    spacing.set(w_tag("after"), str(after))
    spacing.set(w_tag("line"), str(line))
    spacing.set(w_tag("lineRule"), "auto")


def ensure_bold(style: ET.Element) -> None:
    r_pr = get_or_create(style, "rPr")
    get_or_create(r_pr, "b")
    get_or_create(r_pr, "bCs")


def patch_styles_xml(xml_bytes: bytes) -> bytes:
    root = ET.fromstring(xml_bytes)
    style_by_id = {
        style.get(w_tag("styleId")): style
        for style in root.findall("w:style", NS)
    }

    for style in style_by_id.values():
        set_style_typeface(style, PRINT_FONT)

    for style_id in ("Normal", "BodyText", "FirstParagraph"):
        style = style_by_id.get(style_id)
        if style is not None:
            set_style_size(style, BODY_SIZE)
            set_style_spacing(style, before=0, after=180, line=360)

    for style_id in ("Title",):
        style = style_by_id.get(style_id)
        if style is not None:
            set_style_size(style, TITLE_SIZE)
            set_style_color(style, "000000")
            set_style_spacing(style, before=0, after=420, line=420)

    heading_tokens = {
        "Heading1": (HEADING_1_SIZE, 360, 160),
        "Heading2": (HEADING_2_SIZE, 300, 120),
        "Heading3": (HEADING_3_SIZE, 240, 80),
    }
    for style_id, (size, before, after) in heading_tokens.items():
        style = style_by_id.get(style_id)
        if style is not None:
            set_style_size(style, size)
            set_style_color(style, ACCENT)
            set_style_spacing(style, before=before, after=after, line=360)
            ensure_bold(style)

    list_style = style_by_id.get("Compact")
    if list_style is not None:
        set_style_size(list_style, BODY_SIZE)
        set_style_spacing(list_style, before=0, after=80, line=360)

    source_code = style_by_id.get("SourceCode")
    if source_code is not None:
        set_style_typeface(source_code, MONO_FONT)
        set_style_size(source_code, 19)

    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def patch_document_xml(xml_bytes: bytes) -> bytes:
    root = ET.fromstring(xml_bytes)
    for sect_pr in root.findall(".//w:sectPr", NS):
        pg_sz = get_or_create(sect_pr, "pgSz")
        pg_sz.set(w_tag("w"), str(A4_WIDTH))
        pg_sz.set(w_tag("h"), str(A4_HEIGHT))
        pg_mar = get_or_create(sect_pr, "pgMar")
        for attr in ("top", "right", "bottom", "left"):
            pg_mar.set(w_tag(attr), str(PAGE_MARGIN))
        pg_mar.set(w_tag("header"), "720")
        pg_mar.set(w_tag("footer"), "720")
        pg_mar.set(w_tag("gutter"), "0")
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def patch_font_table_xml(xml_bytes: bytes) -> bytes:
    root = ET.fromstring(xml_bytes)
    for font in root.findall("w:font", NS):
        name = font.get(w_tag("name"))
        if name in {
            "Aptos",
            "Aptos Display",
            "Calibri",
            "Cambria",
            "Times New Roman",
        }:
            font.set(w_tag("name"), PRINT_FONT)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def patch_theme_xml(xml_bytes: bytes) -> bytes:
    root = ET.fromstring(xml_bytes)
    for element in root.iter():
        if element.tag.endswith(("latin", "ea", "cs")):
            if "typeface" in element.attrib:
                element.set("typeface", PRINT_FONT)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def build_reference_docx() -> Path:
    default_reference = BUILD / "pandoc-default-reference.docx"
    default_reference.write_bytes(
        subprocess.run(
            ["pandoc", "--print-default-data-file", "reference.docx"],
            check=True,
            stdout=subprocess.PIPE,
        ).stdout
    )

    with zipfile.ZipFile(default_reference) as src, zipfile.ZipFile(
        REFERENCE_DOCX, "w", compression=zipfile.ZIP_DEFLATED
    ) as dst:
        for item in src.infolist():
            data = src.read(item.filename)
            if item.filename == "word/styles.xml":
                data = patch_styles_xml(data)
            elif item.filename == "word/document.xml":
                data = patch_document_xml(data)
            elif item.filename == "word/fontTable.xml":
                data = patch_font_table_xml(data)
            elif item.filename.startswith("word/theme/") and item.filename.endswith(".xml"):
                data = patch_theme_xml(data)
            dst.writestr(item, data)
    return REFERENCE_DOCX


def find_soffice() -> str:
    env_path = os.environ.get("SOFFICE")
    if env_path:
        path = Path(env_path)
        if path.exists():
            return str(path)
        raise SystemExit(f"SOFFICE does not exist: {env_path}")

    for name in ("soffice", "libreoffice"):
        path = shutil.which(name)
        if path:
            return path

    raise SystemExit("soffice or libreoffice is required")


def convert_md_to_pdf(md_path: Path) -> Path:
    docx_path = BUILD / f"{md_path.stem}.docx"
    pdf_path = md_path.with_suffix(".pdf")
    if pdf_path.exists():
        pdf_path.unlink()

    run(
        [
            "pandoc",
            str(md_path),
            "-f",
            "gfm+yaml_metadata_block",
            "-t",
            "docx",
            "--reference-doc",
            str(REFERENCE_DOCX),
            "-o",
            str(docx_path),
        ]
    )
    run(
        [
            find_soffice(),
            "--headless",
            "--convert-to",
            "pdf",
            "--outdir",
            str(DOCS),
            str(docx_path),
        ]
    )

    produced = DOCS / f"{docx_path.stem}.pdf"
    if produced != pdf_path:
        if pdf_path.exists():
            pdf_path.unlink()
        produced.rename(pdf_path)
    return pdf_path


def main() -> None:
    if not shutil.which("pandoc"):
        raise SystemExit("pandoc is required")

    BUILD.mkdir(parents=True, exist_ok=True)
    build_reference_docx()
    for md in sorted(DOCS.glob("*.md")):
        pdf = convert_md_to_pdf(md)
        print(f"wrote {md.relative_to(ROOT)}")
        print(f"wrote {pdf.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
