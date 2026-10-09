"""
The one-legged gallows (f or p) of the two columns of single signs of the set, cut out of the scans and put
side by side in the order they stand in: the column of f66r (five of them; the transliteration reads
f f f f p) and the column of f49v (three; f p p). To see by the shape (one loop or two) whether every f
stands before every p.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import o6_crops as crops
from PIL import Image
from PIL import ImageDraw
from pathlib import Path

HERE = Path(__file__).parent
OTHER_LEAF = Path("scans/f49v.jpg")
HIGH = 300
ON_F66R = [("f66r, sign 8 (beside dary)", "f"), ("f66r, sign 15 (salf)", "f (2)"), ("f66r, sign 16 (salf)", "f (3)"), ("f66r, sign 21 (qotesy)", "f (4)"), ("f66r, sign 33 (qolsa)", "p")]
ON_F49V = [("f49v, sign 1", (380, 195, 480, 285)), ("f49v, sign 9", (415, 585, 500, 655)), ("f49v, sign 16", (370, 940, 465, 1015))]


def main() -> None:
    leaf = Image.open(crops.LEAF).convert("RGB")
    other = Image.open(OTHER_LEAF).convert("RGB")
    rows = [[(name, crops.leaf_cut(leaf, crops.COLUMN[key])) for name, key in ON_F66R], [(name, other.crop(box)) for name, box in ON_F49V]]
    rows = [[(name, cut.resize((int(cut.width * HIGH / cut.height), HIGH), Image.LANCZOS)) for name, cut in row] for row in rows]
    page = Image.new("RGB", (max(sum(tile.width + 10 for _, tile in row) for row in rows), len(rows) * (HIGH + 30)), "white")
    draw = ImageDraw.Draw(page)
    for place, row in enumerate(rows):
        left = 0
        for name, tile in row:
            draw.text((left + 4, place * (HIGH + 30) + 6), name, fill=(0, 0, 0))
            page.paste(tile, (left, place * (HIGH + 30) + 28))
            left += tile.width + 10
    page.save(HERE / "columns_f_p.png")
    print("written: columns_f_p.png", page.size)


if __name__ == "__main__":
    main()
