"""
Second count, key vysoky_znak: the one-legged tall signs of the wheel side by side, contrast stretched, to see
which carry a loop on the left (p) and which do not (f). Run from data/.
"""

from __future__ import annotations

import sys
from pathlib import Path
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from PIL import ImageOps

sys.path.insert(0, str(Path(__file__).parent))
import strips

SIGNS = (
    ("r1 soefchees f", 1080, 1290, 359.0, 6.0),
    ("r1 defo f", 1080, 1290, 31.0, 36.5),
    ("r1 mark f", 1080, 1290, 36.0, 41.0),
    ("r1 ofol f", 1080, 1290, 61.5, 67.5),
    ("r1 pchchy p", 1080, 1290, 147.5, 153.5),
    ("r1 opaiin p", 1080, 1290, 165.5, 171.5),
    ("r3 ofchey f", 660, 810, 329.0, 337.0),
    ("r3 yf f", 660, 810, 68.0, 76.0),
    ("r4 mark f", 520, 630, 11.5, 21.5),
    ("row 9 q1 f", 850, 1010, 347.0, 353.0),
    ("row 9 q2 f", 850, 1010, 81.5, 88.5),
    ("row 9 q3 p", 850, 1010, 172.0, 178.5),
    ("row 9 q4 p", 850, 1010, 251.0, 258.5),
)


def main() -> None:
    scan = Image.open(strips.SCAN).convert("RGB")
    font = ImageFont.truetype(strips.FONT, 18)
    tiles = []
    for name, inner, outer, start, end in SIGNS:
        zoom = 520 / (outer - inner)
        tile = strips.unrolled(inner, outer, start, end, zoom, scan, ruler=False)
        tile = ImageOps.autocontrast(tile.convert("L"), cutoff=1).convert("RGB")
        tile = tile.resize((int(tile.width * 300 / tile.height), 300))
        labelled = Image.new("RGB", (tile.width, 326), "white")
        labelled.paste(tile, (0, 26))
        ImageDraw.Draw(labelled).text((3, 2), name, fill="black", font=font)
        tiles.append(labelled)
    rows = [tiles[:6], tiles[6:9], tiles[9:]]
    width = max(sum(tile.width + 6 for tile in row) for row in rows)
    sheet = Image.new("RGB", (width, 332 * len(rows)), "white")
    for number, row in enumerate(rows):
        x = 0
        for tile in row:
            sheet.paste(tile, (x, number * 332))
            x += tile.width + 6
    sheet.save(Path(__file__).with_name("one_leg_compare.jpg"), quality=92)
    print(sheet.size)


if __name__ == "__main__":
    main()
