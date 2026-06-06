#!/usr/bin/env python3
from __future__ import annotations

import shutil
import subprocess
import os
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
BUILD = ROOT / "generated" / "docx-intermediate"


def run(cmd: list[str], cwd: Path = ROOT) -> None:
    subprocess.run(cmd, cwd=cwd, check=True)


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
            "--toc",
            "--toc-depth=2",
            "--metadata",
            "toc-title=目次",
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
    for md in sorted(DOCS.glob("*.md")):
        pdf = convert_md_to_pdf(md)
        print(f"wrote {md.relative_to(ROOT)}")
        print(f"wrote {pdf.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
