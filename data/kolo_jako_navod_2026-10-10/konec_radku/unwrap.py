"""
A sector of the wheel of f57v straightened from the scan: the angle runs to the right (clockwise from the
top of the leaf), the outer edge is at the top, so that what stands on one ray stands in one column. Rays
given with --rays are drawn as thin vertical lines, a scale of degrees along the top.

Run from data/: python unwrap.py FROM TO INNER OUTER TARGET [--rays 219.1 220.3] [--per-degree 24]
"""

from __future__ import annotations

import math
import argparse
from PIL import Image
from pathlib import Path
from PIL import ImageDraw

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
MARGIN = 26


def main() -> None:
    parser = argparse.ArgumentParser(description="Straighten a sector of the wheel of f57v.")
    parser.add_argument("start", type=float, help="first angle in degrees")
    parser.add_argument("end", type=float, help="last angle in degrees (may pass 360)")
    parser.add_argument("inner", type=int, help="inner radius in points of the scan")
    parser.add_argument("outer", type=int, help="outer radius in points of the scan")
    parser.add_argument("target", type=Path)
    parser.add_argument("--rays", type=float, nargs="*", default=[])
    parser.add_argument("--per-degree", type=float, default=20.0, help="points of the picture for one degree")
    given = parser.parse_args()

    scan = Image.open(SCAN).convert("RGB")
    width = round((given.end - given.start) * given.per_degree)
    height = given.outer - given.inner
    picture = Image.new("RGB", (width, height + MARGIN), "white")
    source = scan.load()
    target = picture.load()
    for column in range(width):
        angle = math.radians(given.start + column / given.per_degree)
        for row in range(height):
            radius = given.outer - row
            x = CENTRE[0] + radius * math.sin(angle)
            y = CENTRE[1] - radius * math.cos(angle)
            if 0 <= x < scan.size[0] - 1 and 0 <= y < scan.size[1] - 1:
                target[column, row + MARGIN] = source[round(x), round(y)]

    draw = ImageDraw.Draw(picture)
    first = math.ceil(given.start / 5) * 5
    for degree in range(first, int(given.end) + 1, 5):
        column = (degree - given.start) * given.per_degree
        draw.line([(column, MARGIN - 8), (column, MARGIN)], fill="black")
        draw.text((column + 3, 4), f"{degree % 360}°", fill="black")
    for ray in given.rays:
        column = (ray - given.start) * given.per_degree
        draw.line([(column, MARGIN), (column, height + MARGIN)], fill=(200, 30, 30))
        draw.text((column + 3, MARGIN + 2), f"{ray:g}", fill=(200, 30, 30))

    picture.save(given.target, quality=92)
    print(f"{given.target.name}: {picture.size[0]} x {picture.size[1]}, scan {scan.size[0]} x {scan.size[1]}")


if __name__ == "__main__":
    main()
