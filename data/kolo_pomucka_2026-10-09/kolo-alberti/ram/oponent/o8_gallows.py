"""
The doubtful gallows of the wheel of f57v very close: the first gallows of pchchy (ring 1, third quarter),
those of opaiin, soefchees, ofchey, the benched gallows of ocfhor in the centre and the gallows of
oparairdly in the centre with the boundary of the second and third quarter of the row drawn in.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import o6_crops as crops
from PIL import Image
from PIL import ImageDraw
from pathlib import Path

HERE = Path(__file__).parent
TILE = (640, 520)
CUTS = [
    ("ring1 Q3 pchchy: gallows", ("arc", 147.3, 152.6, 1090, 1290, None)),
    ("ring1 Q3 opaiin: gallows", ("arc", 165.3, 171.0, 1090, 1290, None)),
    ("ring1 Q1 soefchees: gallows", ("arc", 359.5, 5.5, 1090, 1290, None)),
    ("ring3 Q1 ofchey: gallows", ("arc", 328.5, 336.5, 660, 827, None)),
    ("centre oparairdly: o p a, line = 134.1", ("arc", 121.0, 137.0, 390, 505, 134.1)),
    ("centre ocfhor: o cfh o r (centre left)", ("spoke", 225.5, 60, 300, 110, None)),
]


def main() -> None:
    wheel = Image.open(crops.WHEEL).convert("RGB")
    page = Image.new("RGB", (TILE[0] * 3, (TILE[1] + 30) * 2), "white")
    draw = ImageDraw.Draw(page)
    for place, (name, (kind, *given)) in enumerate(CUTS):
        if kind == "arc":
            start, end, inner, outer, mark = given
            cut = crops.arc_cut(wheel, start, end, inner, outer, mark=mark)
        else:
            heading, inner, outer, wide, _ = given
            cut = crops.spoke_cut(wheel, heading, inner, outer, wide)
        scale = min((TILE[0] - 10) / cut.width, TILE[1] / cut.height)
        cut = cut.resize((int(cut.width * scale), int(cut.height * scale)), Image.LANCZOS)
        left, top = (place % 3) * TILE[0], (place // 3) * (TILE[1] + 30)
        draw.text((left + 8, top + 8), name, fill=(0, 0, 0))
        page.paste(cut, (left + 5, top + 30))
    page.save(HERE / "close_gallows.png")
    print("written: close_gallows.png", page.size)


if __name__ == "__main__":
    main()
