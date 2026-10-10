"""
Enlarged cut-outs of chosen places of the wheel, to read a tall sign by eye.

Usage: python zoom.py NAME ring:start:end[:label] ...   (ring is ring1, row, ring3, ring4 or inner:outer)

Run from data/.
"""

from __future__ import annotations

import sys
import math
import cuts
from PIL import Image

ZOOM = 4.0


def main() -> None:
    name, places = sys.argv[1], sys.argv[2:]
    scan = cuts.load()
    pictures = []
    for place in places:
        ring, start, end, *label = place.split(":")
        inner, outer = cuts.BANDS[ring] if ring in cuts.BANDS else tuple(float(part) for part in ring.split("-"))
        per_degree = ZOOM * math.pi * (inner + outer) / 2 / 180
        cut = cuts.ticks(cuts.strip(scan, inner, outer, float(start), float(end), per_degree), float(start), per_degree)
        pictures.append(cuts.labelled(cut, (label[0] if label else ring) + f" {start}-{end}"))
    cuts.sheet(pictures, width=1900).save(cuts.HERE / f"{name}.jpg", quality=92)


if __name__ == "__main__":
    main()
