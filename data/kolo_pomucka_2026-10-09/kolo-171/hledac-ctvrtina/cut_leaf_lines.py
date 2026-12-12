"""
The lines of f66r that write f or p, cut from the scan, to check the readings the count of halves stands on.

Sheets    Every line of the leaf that has f, p, cfh or cph, cut whole with its sign, its number, the sign,
          the quarter the hypothesis gives it and our reading over it; PER lines to a sheet.

Run from data/ (written beside this script):
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/cut_leaf_lines.py
"""

from __future__ import annotations

import common
import f66r_figure as leaf
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path

HERE = Path(__file__).parent
LOOPED = ("p", "f", "cph", "cfh")
LEFT = 210
RIGHT = 2380
ABOVE = 105
BELOW = 34
HEAD = 44
PER = 4


def main() -> None:
    scan = Image.open(leaf.SCAN).convert("RGB")
    rows = leaf.read_rows()["radek"]
    lines = [line for line in common.lines_of_leaf() if line.number]
    chosen = [line for line in lines if any(glyph in LOOPED for word in line.written for glyph in word)]
    letters = ImageFont.truetype(figures.MONO, 30)
    for sheet_number in range(0, len(chosen), PER):
        tiles = []
        for line in chosen[sheet_number : sheet_number + PER]:
            row = rows[line.number - 1]
            cut = scan.crop((LEFT, row.top - ABOVE, RIGHT, row.bottom + BELOW))
            tile = Image.new("RGB", (cut.width, cut.height + HEAD), "white")
            tile.paste(cut, (0, HEAD))
            said = f"line {line.number}  sign {line.sign}  quadrant {line.quarters[0] if line.quarters else '?'}   {line.text}"
            ImageDraw.Draw(tile).text((8, 6), said, font=letters, fill="black")
            tiles.append(tile)
        sheet = Image.new("RGB", (max(tile.width for tile in tiles), sum(tile.height for tile in tiles)), "white")
        top = 0
        for tile in tiles:
            sheet.paste(tile, (0, top))
            top += tile.height
        name = HERE / f"list_radky_f_p_{sheet_number // PER + 1}.jpg"
        sheet.save(name, quality=90)
        print(name, sheet.size, [line.number for line in chosen[sheet_number : sheet_number + PER]])


if __name__ == "__main__":
    main()
