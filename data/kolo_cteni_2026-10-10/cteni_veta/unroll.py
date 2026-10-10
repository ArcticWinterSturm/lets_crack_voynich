"""
Cut a piece of the f57v wheel out of the scan and straighten it: angle runs to the right (clockwise from the
top of the page), the outer edge is up.

Usage: python unroll.py <out.jpg> <angle from> <angle to> <radius inner> <radius outer> [pixels per degree]
Run from the repository root: PYTHONPATH=scripts uv run python <this file> ...
"""

from __future__ import annotations

import sys
import math
from PIL import Image

CENTRE = (1728.0, 1459.0)
SCAN = "data/scans/f57v.jpg"


def main() -> None:
    out, start, end, inner, outer = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
    per_degree = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0
    if end <= start:
        end += 360.0
    scan = Image.open(SCAN).convert("RGB")
    middle = (inner + outer) / 2
    per_degree = per_degree or middle * math.pi / 180
    width = int((end - start) * per_degree)
    height = int(outer - inner)
    strip = Image.new("RGB", (width, height))
    pixels = strip.load()
    source = scan.load()
    for x in range(width):
        angle = math.radians(start + x / per_degree)
        sin, cos = math.sin(angle), math.cos(angle)
        for y in range(height):
            radius = outer - y
            px = CENTRE[0] + radius * sin
            py = CENTRE[1] - radius * cos
            if 0 <= px < scan.width - 1 and 0 <= py < scan.height - 1:
                pixels[x, y] = bilinear(source, px, py)
    strip.save(out, quality=92)
    print(out, strip.size)


def bilinear(source, x: float, y: float) -> tuple[int, int, int]:
    x0, y0 = int(x), int(y)
    fx, fy = x - x0, y - y0
    a, b, c, d = source[x0, y0], source[x0 + 1, y0], source[x0, y0 + 1], source[x0 + 1, y0 + 1]
    return tuple(int(a[i] * (1 - fx) * (1 - fy) + b[i] * fx * (1 - fy) + c[i] * (1 - fx) * fy + d[i] * fx * fy) for i in range(3))


if __name__ == "__main__":
    main()
