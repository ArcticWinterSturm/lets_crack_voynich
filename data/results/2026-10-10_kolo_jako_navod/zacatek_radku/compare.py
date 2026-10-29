"""
Enlarged comparisons: doubtful signs of the sign column of f66r next to the signs of the wheel they may be.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

import csv
import json
from PIL import Image
from pathlib import Path
from cuts import RADIUS
from cuts import sheet
from cuts import wheel_tile

HERE = Path(__file__).parent
PACK = json.loads((HERE.parent.parent / "isolog" / "pack.json").read_text())
LEAF = Image.open("scans/f66r.jpg")
WHEEL = Image.open("scans/f57v.jpg")
SIGNS = {int(r["poradi"]): r for r in csv.DictReader(open("f66r_sloupce.tsv"), delimiter="\t") if r["druh"] == "znak"}


def column(number: int, left: int = 245, right: int = 385, reach: int = 55) -> tuple[str, Image.Image]:
    y = int(SIGNS[number]["y_stred"])
    return f"f66r #{number} {SIGNS[number]['text'].strip('@;')}", LEAF.crop((left, y - reach, right, y + reach))


def row(place: int, quarter: int, half: int = 70) -> tuple[str, Image.Image]:
    item = next(r for r in PACK["row"] if r["place"] == place - 1 and r["quarter"] == quarter - 1)
    return f"row {place} {item['sign']} q{quarter}", wheel_tile(WHEEL, item["middle"], RADIUS["row"], half, 55)


def mark(ring: str, index: int, half: int = 70) -> tuple[str, Image.Image]:
    item = PACK[ring][index]
    return f"{ring} {item['text']} {item['middle']:.0f}", wheel_tile(WHEEL, item["middle"], RADIUS[ring], half, 55)


sheet([column(3), column(20), column(29)] + [row(4, q) for q in (1, 2, 3, 4)] + [row(12, q) for q in (1, 2, 3, 4)] + [mark("ring4", 10), mark("ring4", 24), mark("ring4", 33), mark("ring4", 3), mark("ring4", 16), mark("ring4", 20), mark("ring1", 22), mark("ring3", 13)], 8, 2.2, HERE / "compare_hooks.jpg")
sheet([column(9), column(11)] + [row(13, q) for q in (1, 2, 3, 4)] + [row(10, q) for q in (1, 2, 3, 4)] + [mark("ring4", 7), mark("ring4", 18), mark("ring4", 5, 110), mark("ring3", 20)], 7, 2.2, HERE / "compare_169_170_air.jpg")
sheet([column(4), column(13)] + [mark("ring1", 17), mark("ring3", 22)] + [row(8, q) for q in (1, 2, 3, 4)] + [row(14, q, 90) for q in (1, 2)] + [mark("ring4", 17, 100)], 6, 2.2, HERE / "compare_sh.jpg")
sheet([column(22), column(23), column(27), column(28), column(7), column(8)] + [row(16, q) for q in (1, 2, 3, 4)] + [row(17, q) for q in (1, 2, 3, 4)] + [row(2, q) for q in (1, 2)], 8, 2.2, HERE / "compare_c_172_195.jpg")
