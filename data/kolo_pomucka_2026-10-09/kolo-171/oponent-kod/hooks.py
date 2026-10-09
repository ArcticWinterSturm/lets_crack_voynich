"""
The hooks of the wheel read s or r and the hooks of the column of f66r, cut tight and large on one sheet.

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/hooks.py
"""

from __future__ import annotations

import cuts
import kolo
import math
import f66r_figure as leaf_figure
import f57v_turntable as turntable
from PIL import Image
from pathlib import Path

FOLDER = Path(__file__).parent / "vyrezy"
ZOOM = 9
HALF = 34
INK = {"prstenec1": 1125, "prstenec2": 925, "prstenec3": 725, "prstenec4": 565}
WHEEL = (
    ("prstenec4", 22.45, "kolo 4. 24° s (pod 171)"),
    ("prstenec4", 280.05, "kolo 4. 282° s (pod 171)"),
    ("prstenec4", 135.30, "kolo 4. 137° s"),
    ("prstenec4", 321.15, "kolo 4. 323° r"),
    ("prstenec4", 67.30, "kolo 4. 70° r"),
    ("prstenec4", 103.95, "kolo 4. 106° r?"),
    ("prstenec1", 96.25, "kolo 1. 98° s"),
    ("prstenec3", 90.85, "kolo 3. 92° s"),
    ("prstenec1", 162.65, "kolo 1. 163° r"),
    ("prstenec1", 198.45, "kolo 1. 199° r (pod 171)"),
    ("prstenec2", 323.80, "rada 4. misto 325° r"),
    ("prstenec2", 8.85, "rada 12. misto 10° r?"),
)
LEAF = ((3, "list 3 s (sals)"), (20, "list 20 s (qotesy)"), (29, "list 29 r (qokal)"))
LEAF_BOX = (250, 380)


def main() -> None:
    wheel_scan = Image.open(turntable.SCAN).convert("RGB")
    leaf_scan = Image.open(leaf_figure.SCAN).convert("RGB")
    wheel = kolo.drawn_wheel()
    rows = leaf_figure.read_rows()["znak"]

    tiles = []
    for number, said in LEAF:
        row = rows[number - 1]
        cut = leaf_scan.crop((LEAF_BOX[0], row.middle - HALF, LEAF_BOX[1], row.middle + HALF))
        tiles.append((said, cut.resize((cut.width * ZOOM, cut.height * ZOOM), Image.LANCZOS)))

    for ring, start, said in WHEEL:
        item = next(found for found in kolo.placed_items(wheel, ring) if found.start == start)
        tiles.append((said, tight(wheel_scan, item)))

    cuts.sheet_of(tiles, across=5).save(FOLDER / "hacky_zblizka.png")
    print("hacky_zblizka.png  " + "  |  ".join(said for said, _ in tiles))


def tight(scan: Image.Image, item: kolo.Placed) -> Image.Image:
    cx, cy = turntable.CENTRE
    radius = INK[item.ring]
    px = cx + radius * math.sin(math.radians(item.middle))
    py = cy - radius * math.cos(math.radians(item.middle))
    reach = HALF * 2
    around = scan.crop((int(px) - reach, int(py) - reach, int(px) + reach, int(py) + reach)).rotate(item.middle, resample=Image.BICUBIC)
    cut = around.crop((reach - HALF, reach - HALF, reach + HALF, reach + HALF))
    return cut.resize((cut.width * ZOOM, cut.height * ZOOM), Image.LANCZOS)


if __name__ == "__main__":
    main()
