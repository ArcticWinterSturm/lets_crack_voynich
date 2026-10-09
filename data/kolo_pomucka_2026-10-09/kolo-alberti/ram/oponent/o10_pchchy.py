"""
The gallows of pchchy (ring 1, third quarter, faded) next to those of soefchees and ofchey (first quarter,
read f) and of opaiin (third quarter, read p): the same cuts in colour and with the contrast stretched, to
see whether the stem of pchchy carries a closed loop on its left.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import o6_crops as crops
from PIL import Image
from PIL import ImageOps
from PIL import ImageDraw
from pathlib import Path

HERE = Path(__file__).parent
CUTS = [
    ("r1 Q3 pchchy", 148.2, 152.4, 1095, 1190),
    ("r1 Q1 soefchees", 0.6, 4.8, 1095, 1190),
    ("r3 Q1 ofchey", 329.6, 336.2, 690, 795),
    ("r1 Q3 opaiin", 166.4, 170.6, 1095, 1190),
    ("row 9 Q1", 347.6, 352.6, 880, 990),
    ("row 9 Q3", 172.4, 178.0, 880, 990),
]
HIGH = 520


def main() -> None:
    wheel = Image.open(crops.WHEEL).convert("RGB")
    tiles = []
    for name, start, end, inner, outer in CUTS:
        cut = crops.arc_cut(wheel, start, end, inner, outer)
        cut = cut.resize((int(cut.width * HIGH / cut.height), HIGH), Image.LANCZOS)
        tiles.append((name, cut, ImageOps.autocontrast(ImageOps.grayscale(cut), cutoff=2).convert("RGB")))

    wide = max(cut.width for _, cut, _ in tiles) + 10
    page = Image.new("RGB", (wide * len(tiles), 2 * HIGH + 40), "white")
    draw = ImageDraw.Draw(page)
    for place, (name, cut, stretched) in enumerate(tiles):
        draw.text((place * wide + 6, 6), name, fill=(0, 0, 0))
        page.paste(cut, (place * wide + 5, 28))
        page.paste(stretched, (place * wide + 5, 34 + HIGH))
    page.save(HERE / "close_pchchy.png")
    print("written: close_pchchy.png", page.size)


if __name__ == "__main__":
    main()
