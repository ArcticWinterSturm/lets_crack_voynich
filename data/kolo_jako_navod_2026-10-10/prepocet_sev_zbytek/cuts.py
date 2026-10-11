"""
Places of the wheel of f57v cut out of the scan and straightened (angle runs to the right, clockwise from the
top; the outer ring is on top), and the end of line f66r.50, to look at what the report 'sev_zbytek' says
stands there. Bands of the rings in points of the scan as in scripts/f57v_turntable.py.

Run from data/: PYTHONPATH=../scripts:<here> uv run --project .. --with quickjs --with cairosvg python <here>/cuts.py <out folder>
"""

from __future__ import annotations

import sys
import math
import numpy
from PIL import Image
from PIL import ImageDraw
from pathlib import Path

CENTRE = (1728, 1459)
BANDS = {"4": (505, 639), "3": (639, 827), "2": (827, 1020), "1": (1020, 1340)}
CUTS = {
    "cut4_qokar": (208, 240, 800, 1300, 26),
    "cut4_qokar_close": (217, 233, 960, 1260, 60),
    "cut2_rkedam": (30, 70, 620, 1300, 22),
    "cut2_rkedam_close": (40, 54, 990, 1260, 70),
    "cut3_dkals": (120, 152, 620, 1300, 22),
    "bare_pile": (170, 225, 500, 1300, 16),
    "vo_ring3": (168, 200, 630, 840, 40),
    "sign_172": (226, 244, 630, 1030, 40),
    "lkeeol": (28, 50, 630, 840, 50),
    "start_bar": (290, 325, 500, 1400, 22),
    "ring4_k_at_cut2": (36, 60, 500, 1030, 30),
}
LEAF = {"f66r_line50_end": (1500, 290, 2230, 440, 2.4), "f66r_line50": (300, 290, 2230, 440, 0.95), "f66r_line51": (300, 380, 2230, 500, 0.95)}


def main() -> None:
    out = Path(sys.argv[1])
    scan = numpy.asarray(Image.open("scans/f57v.jpg").convert("RGB"), dtype=numpy.float32)
    for name, (from_angle, to_angle, inner, outer, per_degree) in CUTS.items():
        width = int((to_angle - from_angle) * per_degree)
        middle = (inner + outer) / 2
        scale = per_degree / (math.pi * middle / 180)
        height = int((outer - inner) * scale)
        angles = numpy.radians(from_angle + numpy.arange(width) / per_degree)
        radii = outer - numpy.arange(height) / scale
        x = CENTRE[0] + numpy.outer(radii, numpy.sin(angles))
        y = CENTRE[1] - numpy.outer(radii, numpy.cos(angles))
        picture = Image.fromarray(sampled(scan, x, y).astype(numpy.uint8))
        pen = ImageDraw.Draw(picture)
        for degree in range(math.ceil(from_angle), to_angle + 1):
            at = (degree - from_angle) * per_degree
            long = degree % 5 == 0
            pen.line((at, 0, at, 14 if long else 6), fill=(200, 0, 0), width=1)
            if long:
                pen.text((at + 2, 2), str(degree % 360), fill=(200, 0, 0))
        for ring, (low, high) in BANDS.items():
            for bound in (low, high):
                if inner < bound < outer:
                    at = (outer - bound) * scale
                    pen.line((0, at, 10, at), fill=(0, 0, 200), width=1)
        picture.save(out / f"{name}.jpg", quality=90)
        print(name, picture.size)

    leaf = Image.open("scans/f66r.jpg").convert("RGB")
    for name, (left, top, right, bottom, zoom) in LEAF.items():
        part = leaf.crop((left, top, right, bottom))
        part = part.resize((int(part.width * zoom), int(part.height * zoom)), Image.LANCZOS)
        part.save(out / f"{name}.jpg", quality=90)
        print(name, part.size)


def sampled(scan: numpy.ndarray, x: numpy.ndarray, y: numpy.ndarray) -> numpy.ndarray:
    """
    The scan read at the given points, between the four points around each.
    """
    x = numpy.clip(x, 0, scan.shape[1] - 2)
    y = numpy.clip(y, 0, scan.shape[0] - 2)
    left, top = numpy.floor(x).astype(int), numpy.floor(y).astype(int)
    fx, fy = (x - left)[..., None], (y - top)[..., None]
    return scan[top, left] * (1 - fx) * (1 - fy) + scan[top, left + 1] * fx * (1 - fy) + scan[top + 1, left] * (1 - fx) * fy + scan[top + 1, left + 1] * fx * fy


if __name__ == "__main__":
    main()
