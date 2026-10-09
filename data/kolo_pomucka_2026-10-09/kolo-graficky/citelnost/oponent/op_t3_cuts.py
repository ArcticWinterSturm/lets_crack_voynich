"""
Opponent of direction "citelnost", T3: my own cuts of the three words the wheel and the leaf are said to share
(daiin otey ofchey on ring 3 of f57v, pdaiin oteedy opchedy in line 1 of f66r), straight from the scans.

Writes the start of ring 3 straightened, each of its three words as a plain upright cut (nothing stretched),
and the top left of f66r at full size.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/op_t3_cuts.py <this folder>
"""

from __future__ import annotations

import sys
import op_scan
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from PIL import Image
from pathlib import Path

LEAF = Path("scans/f66r.jpg")
RING = "prstenec3"
WORDS = ("daiin", "otey", "ofchey", "shes")
ZOOM = 4


def main() -> None:
    folder = Path(sys.argv[1])
    scan = op_scan.read_scan()
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    ring = wheel.standing(RING)
    inner, outer = op_scan.CUTS[RING]

    first = [item for item in ring if item.text in WORDS][:4]
    for item in first:
        print(f"{item.text}: {item.start:.1f} to {item.end:.1f}")

    start, end = first[0].start - 3, first[-1].end + 1
    band = op_scan.straightened(scan, inner, outer, start, end, per_degree=60, per_point=3)
    band.save(folder / "t3_prstenec3_zacatek.jpg", quality=93)
    print(f"band {start:.1f} to {end:.1f}: {band.size}")

    for item in first[:3]:
        span = (item.end - item.start) % 360
        half = int(span / 2 * 3.1416 / 180 * (inner + outer) / 2) + 30
        cut = op_scan.upright(scan, (inner + outer) / 2, item.middle, half, int((outer - inner) / 2), ZOOM)
        cut.save(folder / f"t3_kolo_{item.text}.jpg", quality=93)
        print(f"{item.text}: {cut.size}")

    leaf = Image.open(LEAF)
    print(f"leaf {leaf.size}")
    leaf.crop((0, 0, 2793, 700)).save(folder / "t3_list_vrsek.jpg", quality=90)


if __name__ == "__main__":
    main()
