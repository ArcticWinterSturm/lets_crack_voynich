"""
The optical transcript of the leaf f66r by RemoteFox (papir_prepis.txt in the root) as a table to print.

Read      Every line of the file: a line that starts with # is a comment, an empty line a gap between
          blocks, any other line a row of cells parted by two or more spaces (the word of the left column,
          the sign, the words of the line); a row that starts with a space has no word of the column.
Written   papir_prepis.pdf beside it: A4 on its side, one row of the table for a row of the file, the cells
          as they are written, the comments in dark grey across the whole width. The letters are as large
          as the widest row allows, and what is left of the width is shared out among the words.

Run from the root:
uv run --with reportlab python scripts/paper_transcript_pdf.py
"""

from __future__ import annotations

import re
from pathlib import Path
from datetime import datetime
from reportlab.lib import colors
from dataclasses import dataclass
from reportlab.lib.units import mm
from reportlab.platypus import Table
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import TableStyle
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import landscape
from reportlab.platypus import SimpleDocTemplate

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "papir_prepis.txt"
TARGET = ROOT / "papir_prepis.pdf"
FONTS = Path("/usr/share/fonts/truetype/dejavu")
FACES = {"Mono": "DejaVuSansMono.ttf", "MonoBold": "DejaVuSansMono-Bold.ttf", "MonoOblique": "DejaVuSansMono-Oblique.ttf"}
SIZES = (12, 11.5, 11, 10.5, 10, 9.5, 9, 8.5, 8, 7.5, 7, 6.5, 6)
LABELS = 2
MARGIN = 10 * mm
FOOT = 5 * mm
PAD = 1.6 * mm
ROW_HIGH = 9 * mm
COMMENT_HIGH = 6 * mm
GAP_HIGH = 3.5 * mm
GRID = colors.HexColor("#a8a8a8")
COMMENT_INK = colors.HexColor("#404040")
FOOT_INK = colors.HexColor("#808080")


def main() -> None:
    for face, file in FACES.items():
        pdfmetrics.registerFont(TTFont(face, str(FONTS / file)))

    rows = read_rows()
    columns = max(len(row.cells) for row in rows)
    wide = landscape(A4)[0] - 2 * MARGIN
    size, widths = fitted(rows, columns, wide)
    small = comment_size(rows, wide, size)

    table = Table(
        [[row.comment] + [""] * (columns - 1) if row.comment else row.cells + [""] * (columns - len(row.cells)) for row in rows],
        colWidths=widths,
        rowHeights=[COMMENT_HIGH if row.comment else ROW_HIGH if row.cells else GAP_HIGH for row in rows],
    )
    table.setStyle(TableStyle(styled(rows, size, small)))
    document = SimpleDocTemplate(str(TARGET), pagesize=landscape(A4), leftMargin=MARGIN, rightMargin=MARGIN, topMargin=MARGIN, bottomMargin=MARGIN + FOOT, title="f66r, papir_prepis.txt")
    document.build([table], onFirstPage=footer, onLaterPages=footer)
    print(f"{TARGET.name}: {sum(bool(row.cells) for row in rows)} rows, {sum(bool(row.comment) for row in rows)} comments, {columns} columns, letters of {size} points")


def read_rows() -> list[Row]:
    """
    The rows of the transcript in order: rows of cells, comments, and one gap for every run of empty lines.
    """
    rows: list[Row] = []
    for line in SOURCE.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            if rows and (rows[-1].cells or rows[-1].comment):
                rows.append(Row([], ""))
            continue

        if line.lstrip().startswith("#"):
            rows.append(Row([], line.rstrip()))
            continue

        cells = re.split(r" {2,}", line.strip())
        rows.append(Row(([""] if line[0] == " " else []) + cells, ""))

    while rows and not (rows[-1].cells or rows[-1].comment):
        rows.pop()
    if not any(row.cells for row in rows):
        raise ValueError(f"{SOURCE} has no rows of cells")

    return rows


def fitted(rows: list[Row], columns: int, wide: float) -> tuple[float, list[float]]:
    """
    The largest size of letters at which the widest row fits the page, and the widths of the columns at it.
    """
    for size in SIZES:
        natural = []
        for column in range(columns):
            face = "MonoBold" if column < LABELS else "Mono"
            natural.append(max((pdfmetrics.stringWidth(row.cells[column], face, size) for row in rows if len(row.cells) > column), default=0) + 2 * PAD)

        if sum(natural) <= wide:
            spare = (wide - sum(natural)) / (columns - LABELS)
            return size, natural[:LABELS] + [width + spare for width in natural[LABELS:]]

    raise ValueError("the widest row does not fit the page even at the smallest size of letters")


def comment_size(rows: list[Row], wide: float, size: float) -> float:
    comments = [row.comment for row in rows if row.comment]
    for small in SIZES:
        if small < size and all(pdfmetrics.stringWidth(comment, "MonoOblique", small) <= wide - 2 * PAD for comment in comments):
            return small

    raise ValueError("a comment does not fit the page even at the smallest size of letters")


def styled(rows: list[Row], size: float, small: float) -> list[tuple]:
    style: list[tuple] = [
        ("FONT", (0, 0), (-1, -1), "Mono", size),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), PAD),
        ("RIGHTPADDING", (0, 0), (-1, -1), PAD),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]
    for at, row in enumerate(rows):
        if row.comment:
            style.append(("SPAN", (0, at), (-1, at)))
            style.append(("FONT", (0, at), (-1, at), "MonoOblique", small))
            style.append(("TEXTCOLOR", (0, at), (-1, at), COMMENT_INK))
        elif row.cells:
            style.append(("GRID", (0, at), (-1, at), 0.5, GRID))
            style.append(("FONT", (0, at), (LABELS - 1, at), "MonoBold", size))

    return style


def footer(canvas, document) -> None:
    changed = datetime.fromtimestamp(SOURCE.stat().st_mtime)
    canvas.setFont("Mono", 7)
    canvas.setFillColor(FOOT_INK)
    canvas.drawString(MARGIN, MARGIN, f"{SOURCE.name}, {changed.day}. {changed.month}. {changed.year} {changed:%H:%M}, strana {document.page}")


@dataclass
class Row:
    cells: list[str]
    comment: str


if __name__ == "__main__":
    main()
