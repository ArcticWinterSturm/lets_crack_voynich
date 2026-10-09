"""
The two gallows the candidate K4 stands or falls on, very close and with the local contrast stretched: the
gallows of pchchy (ring 1, third quarter; has it a closed loop on its left, as that of opaiin has?) next to
those of opaiin, soefchees and ofchey, and the benched gallows of ocfhor in the centre (one loop or two?).
Each cut is shown in colour and with the grey levels equalised.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import o6_crops as crops
from PIL import Image
from PIL import ImageOps
from PIL import ImageDraw
from pathlib import Path

HERE = Path(__file__).parent
HIGH = 460
ARCS = [
    ("ring 1 Q3 pchchy", 147.9, 152.9, 1100, 1200),
    ("ring 1 Q3 opaiin", 166.2, 171.2, 1100, 1200),
    ("ring 1 Q1 soefchees", 0.4, 5.4, 1100, 1200),
    ("ring 3 Q1 ofchey", 329.4, 337.4, 695, 800),
]
SPOKE = ("centre ocfhor (centre left, rim right)", 225.5, 70, 250, 120)


def main() -> None:
    wheel = Image.open(crops.WHEEL).convert("RGB")
    cuts = [(name, crops.arc_cut(wheel, start, end, inner, outer)) for name, start, end, inner, outer in ARCS]
    name, heading, inner, outer, wide = SPOKE
    cuts.append((name, crops.spoke_cut(wheel, heading, inner, outer, wide)))
    tiles = []
    for name, cut in cuts:
        cut = cut.resize((int(cut.width * HIGH / cut.height), HIGH), Image.LANCZOS)
        tiles.append((name, cut, ImageOps.equalize(ImageOps.grayscale(cut)).convert("RGB")))

    page = Image.new("RGB", (sum(cut.width + 10 for _, cut, _ in tiles), 2 * HIGH + 40), "white")
    draw = ImageDraw.Draw(page)
    left = 0
    for name, cut, stretched in tiles:
        draw.text((left + 4, 6), name, fill=(0, 0, 0))
        page.paste(cut, (left, 28))
        page.paste(stretched, (left, 34 + HIGH))
        left += cut.width + 10
    page.save(HERE / "gallows_very_close.png")
    print("written: gallows_very_close.png", page.size)


if __name__ == "__main__":
    main()
