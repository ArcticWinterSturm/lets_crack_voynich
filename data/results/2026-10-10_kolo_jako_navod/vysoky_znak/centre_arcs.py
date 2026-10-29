"""
The four arc inscriptions of the centre, straightened as bands (angle to the right, outer edge up), enlarged.

Run from data/.
"""

from __future__ import annotations

import math
import cuts

ARCS = (("otodaram", 38, 76, 410, 520), ("oparairdly", 120, 160, 420, 520), ("olkeedal", 192, 231, 345, 440), ("otardaly_a", 248, 282, 215, 320), ("otardaly_b", 276, 312, 180, 285))
ZOOM = 5.0


def main() -> None:
    scan = cuts.load()
    pictures = []
    for name, start, end, inner, outer in ARCS:
        per_degree = ZOOM * math.pi * (inner + outer) / 2 / 180
        cut = cuts.ticks(cuts.strip(scan, inner, outer, start, end, per_degree), start, per_degree)
        pictures.append(cuts.labelled(cut, f"{name} {start}-{end} deg, r {inner}-{outer}"))
    cuts.sheet(pictures, width=1700).save(cuts.HERE / "centre_arcs.jpg", quality=92)


if __name__ == "__main__":
    main()
