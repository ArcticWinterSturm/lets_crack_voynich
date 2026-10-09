"""
Closer cuts for the two shapes the candidates stand on, each sheet at most 2000 points wide so that nothing
is lost when it is looked at:

  close_dot      the sign beside dary on f66r, the four 170 of the row, the 170 of ring 4, the doubted r of
                 ring 4 under the 170 of the second quarter, the four doubted r of the row, a plain r and s
                 of ring 4
  close_f_p_N    every gallows f or p of the wheel, eight to a sheet

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import o6_crops as crops
from PIL import Image
from PIL import ImageDraw
from pathlib import Path

HERE = Path(__file__).parent
TILE = (470, 400)
PER_ROW = 4
DOT = [
    ("f66r beside dary", "leaf", (845, 885)),
    ("row 170 Q1", "2", (15.8, 17.8)),
    ("row 170 Q2", "2", (103.7, 108.8)),
    ("row 170 Q3", "2", (194.2, 196.6)),
    ("row 170 Q4", "2", (277.0, 280.1)),
    ("ring4 170 Q1 (under t)", "4", (359.6, 4.4)),
    ("ring4 r? Q2 (under 170)", "4", (104.0, 108.5)),
    ("ring4 c Q1 (under r?)", "4", (7.7, 12.35)),
    ("row r? Q1", "2", (8.85, 11.6)),
    ("row r? Q2", "2", (98.7, 101.55)),
    ("ring4 r Q1 (under r)", "4", (321.15, 325.3)),
    ("ring4 r Q2", "4", (67.3, 71.8)),
    ("ring4 s Q1 (under 171)", "4", (22.45, 26.0)),
    ("ring4 s Q3", "4", (135.3, 139.4)),
    ("ring4 s Q4", "4", (280.05, 283.85)),
    ("ring4 ar Q2 (under 169)", "4", (85.9, 93.35)),
]
GALLOWS = [
    ("row 9th Q1", "2", (348.0, 352.15)),
    ("row 9th Q2", "2", (82.25, 87.65)),
    ("row 9th Q3", "2", (172.7, 177.75)),
    ("row 9th Q4", "2", (251.85, 257.95)),
    ("ring1 Q1 soefchees", "1", (357.75, 8.4)),
    ("ring1 Q1 defo", "1", (30.2, 35.15)),
    ("ring1 Q1 f (o)", "1", (37.05, 41.8)),
    ("ring1 Q2 ofol", "1", (61.8, 67.2)),
    ("ring1 Q3 pchchy", "1", (148.35, 156.25)),
    ("ring1 Q3 opaiin", "1", (166.1, 174.7)),
    ("ring3 Q1 ofchey", "3", (329.3, 341.9)),
    ("ring3 Q2 yf", "3", (66.7, 75.05)),
    ("ring4 Q1 f", "4", (13.5, 20.5)),
    ("row k Q1", "2", (339.6, 341.6)),
    ("row t Q1", "2", (1.7, 5.7)),
    ("ring4 t Q2", "4", (117.65, 125.65)),
]


def main() -> None:
    wheel = Image.open(crops.WHEEL).convert("RGB")
    leaf = Image.open(crops.LEAF).convert("RGB")
    tiled(wheel, leaf, DOT).save(HERE / "close_dot.png")
    for number, first in enumerate(range(0, len(GALLOWS), 8), 1):
        tiled(wheel, leaf, GALLOWS[first : first + 8]).save(HERE / f"close_f_p_{number}.png")
    print("written:", ", ".join(sorted(path.name for path in HERE.glob("close_*.png"))))


def tiled(wheel: Image.Image, leaf: Image.Image, wanted: list[tuple[str, str, tuple[float, float]]]) -> Image.Image:
    rows = (len(wanted) + PER_ROW - 1) // PER_ROW
    page = Image.new("RGB", (TILE[0] * PER_ROW, (TILE[1] + 30) * rows), "white")
    draw = ImageDraw.Draw(page)
    for place, (name, ring, span) in enumerate(wanted):
        cut = crops.leaf_cut(leaf, (int(span[0]), int(span[1]))) if ring == "leaf" else crops.wheel_cut(wheel, ring, *span, pad=1.5)
        cut = fitted(cut)
        left, top = (place % PER_ROW) * TILE[0], (place // PER_ROW) * (TILE[1] + 30)
        draw.text((left + 8, top + 8), name, fill=(0, 0, 0))
        page.paste(cut, (left + (TILE[0] - cut.width) // 2, top + 30))
    return page


def fitted(cut: Image.Image) -> Image.Image:
    scale = min((TILE[0] - 10) / cut.width, TILE[1] / cut.height)
    return cut.resize((int(cut.width * scale), int(cut.height * scale)), Image.LANCZOS)


if __name__ == "__main__":
    main()
