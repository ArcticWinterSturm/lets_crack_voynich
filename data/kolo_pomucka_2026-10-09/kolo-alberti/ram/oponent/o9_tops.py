"""
Every one-legged gallows (f or p) of the wheel of f57v cut out alone at one scale, to be sorted by shape and
not by the transliteration: does the stem carry a closed loop on its left (p) or only the bar (f)?

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import o6_crops as crops
from PIL import Image
from PIL import ImageDraw
from pathlib import Path

HERE = Path(__file__).parent
HALF = 2.3
RADII = {"1": (1085, 1195), "2": (860, 1005), "3": (672, 800), "4": (515, 637), "c": (395, 505)}
TOPS = [
    ("row 9 Q1 (f)", "2", 350.1),
    ("row 9 Q2 (f)", "2", 85.0),
    ("row 9 Q3 (p)", "2", 175.2),
    ("row 9 Q4 (p)", "2", 254.9),
    ("r4 Q1 f", "4", 17.0),
    ("r3 Q2 yf", "3", 72.6),
    ("r1 Q1 f (o)", "1", 38.6),
    ("r1 Q1 defo", "1", 33.6),
    ("r1 Q2 ofol", "1", 63.6),
    ("r1 Q1 soefchees", "1", 2.6),
    ("r3 Q1 ofchey", "3", 332.6),
    ("r1 Q3 pchchy", "1", 150.0),
    ("r1 Q3 opaiin", "1", 168.6),
    ("centre oparairdly", "c", 127.5),
]
PER_ROW = 5


def main() -> None:
    wheel = Image.open(crops.WHEEL).convert("RGB")
    cuts = []
    for name, ring, angle in TOPS:
        inner, outer = RADII[ring]
        half = HALF * 1140 / ((inner + outer) / 2) if ring != "c" else 6.5
        cuts.append((name, crops.arc_cut(wheel, angle - half, angle + half, inner, outer)))

    wide = max(cut.width for _, cut in cuts) + 8
    high = max(cut.height for _, cut in cuts) + 34
    rows = (len(cuts) + PER_ROW - 1) // PER_ROW
    page = Image.new("RGB", (wide * PER_ROW, high * rows), "white")
    draw = ImageDraw.Draw(page)
    for place, (name, cut) in enumerate(cuts):
        left, top = (place % PER_ROW) * wide, (place // PER_ROW) * high
        draw.text((left + 6, top + 6), name, fill=(0, 0, 0))
        page.paste(cut, (left + 4, top + 28))
    page.save(HERE / "close_tops.png")
    print("written: close_tops.png", page.size)


if __name__ == "__main__":
    main()
