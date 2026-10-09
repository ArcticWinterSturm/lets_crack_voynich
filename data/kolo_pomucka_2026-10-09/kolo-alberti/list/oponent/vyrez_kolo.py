"""
Cuts an arc of the wheel of f57v out of the scan and straightens it: the angle runs to the right, the
outer edge is up. Saved enlarged into this folder.

Run from data/:
uv run --project .. python <this file> NAME FROM TO INNER OUTER [--scale 3]
FROM and TO are degrees (0 up, clockwise), INNER and OUTER radii in pixels of the scan.
"""
from __future__ import annotations
import math
import argparse
from PIL import Image
from pathlib import Path

HERE = Path(__file__).parent
SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name")
    parser.add_argument("start", type=float)
    parser.add_argument("end", type=float)
    parser.add_argument("inner", type=float)
    parser.add_argument("outer", type=float)
    parser.add_argument("--scale", type=float, default=3.0)
    given = parser.parse_args()

    image = Image.open(SCAN).convert("RGB")
    source = image.load()
    middle = (given.inner + given.outer) / 2
    span = (given.end - given.start) % 360
    width = int(math.radians(span) * middle * given.scale)
    height = int((given.outer - given.inner) * given.scale)
    out = Image.new("RGB", (width, height), (255, 255, 255))
    target = out.load()
    for column in range(width):
        angle = math.radians(given.start + span * column / width)
        for row in range(height):
            radius = given.outer - row / given.scale
            x = CENTRE[0] + radius * math.sin(angle)
            y = CENTRE[1] - radius * math.cos(angle)
            if 0 <= x < image.width - 1 and 0 <= y < image.height - 1:
                target[column, row] = source[int(round(x)), int(round(y))]

    path = HERE / f"{given.name}.jpg"
    out.save(path, quality=92)
    print(path.name, out.size)


if __name__ == "__main__":
    main()
