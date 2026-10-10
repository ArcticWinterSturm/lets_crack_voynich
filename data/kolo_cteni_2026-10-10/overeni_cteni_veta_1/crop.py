"""
Straightened piece of the f57v wheel (angle clockwise from the top of the page runs to the right, the outer
edge is up), or a plain rectangle of any scan, enlarged.

Usage, from data/:
  PYTHONPATH=../scripts uv run --project .. python crop.py wheel <out.jpg> <angle from> <angle to> <r inner> <r outer> <zoom>
  PYTHONPATH=../scripts uv run --project .. python crop.py box <scan.jpg> <out.jpg> <left> <top> <right> <bottom> <zoom>
"""

from __future__ import annotations

import sys

import numpy
from PIL import Image

CENTRE = (1728.0, 1459.0)
WHEEL = "scans/f57v.jpg"


def main() -> None:
    if sys.argv[1] == "wheel":
        out, start, end, inner, outer, zoom = sys.argv[2], *map(float, sys.argv[3:8])
        picture = unrolled(start, end, inner, outer)
    else:
        scan, out = sys.argv[2], sys.argv[3]
        left, top, right, bottom, zoom = map(float, sys.argv[4:9])
        picture = Image.open(scan).convert("RGB").crop((int(left), int(top), int(right), int(bottom)))
    picture = picture.resize((int(picture.width * zoom), int(picture.height * zoom)), Image.LANCZOS)
    picture.save(out, quality=93)
    print(out, picture.size)


def unrolled(start: float, end: float, inner: float, outer: float) -> Image.Image:
    if end <= start:
        end += 360.0
    scan = numpy.asarray(Image.open(WHEEL).convert("RGB"), dtype=numpy.float32)
    per_degree = (inner + outer) / 2 * numpy.pi / 180
    width = int((end - start) * per_degree)
    height = int(outer - inner)
    angle = numpy.radians(start + numpy.arange(width) / per_degree)[None, :]
    radius = (outer - numpy.arange(height))[:, None]
    x = numpy.clip(CENTRE[0] + radius * numpy.sin(angle), 0, scan.shape[1] - 2)
    y = numpy.clip(CENTRE[1] - radius * numpy.cos(angle), 0, scan.shape[0] - 2)
    x0, y0 = x.astype(int), y.astype(int)
    fx, fy = (x - x0)[..., None], (y - y0)[..., None]
    mixed = (
        scan[y0, x0] * (1 - fx) * (1 - fy)
        + scan[y0, x0 + 1] * fx * (1 - fy)
        + scan[y0 + 1, x0] * (1 - fx) * fy
        + scan[y0 + 1, x0 + 1] * fx * fy
    )
    return Image.fromarray(mixed.astype(numpy.uint8))


if __name__ == "__main__":
    sys.exit(main())
