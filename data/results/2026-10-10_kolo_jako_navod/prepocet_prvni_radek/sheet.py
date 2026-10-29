"""
Sheets of cuts from the scan of f57v: a list of (caption, start, end, inner radius, outer radius, zoom) is
laid out in a grid and saved. Imported by the cut lists.
"""

from __future__ import annotations

from cut import OUT
from cut import strip
from PIL import Image
from PIL import ImageDraw


def grid(name: str, cuts: list[tuple], columns: int = 2) -> None:
    pieces = [(caption, strip(start, end, inner, outer, zoom)) for caption, start, end, inner, outer, zoom in cuts]
    rows = [pieces[i : i + columns] for i in range(0, len(pieces), columns)]
    widths = [max((row[c][1].width for row in rows if len(row) > c), default=0) + 16 for c in range(columns)]
    heights = [max(p.height for _, p in row) + 30 for row in rows]
    sheet = Image.new("RGB", (sum(widths) + 8, sum(heights) + 8), "white")
    draw = ImageDraw.Draw(sheet)
    y = 4
    for row, height in zip(rows, heights):
        x = 8
        for (caption, picture), width in zip(row, widths):
            draw.text((x, y), caption, fill="black")
            sheet.paste(picture, (x, y + 14))
            x += width
        y += height
    OUT.mkdir(exist_ok=True)
    sheet.save(OUT / f"{name}.jpg", quality=90)
    print(name, sheet.size)
