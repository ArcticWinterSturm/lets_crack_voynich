"""
Straighten a sector of the wheel f57v from the scan: angle runs to the right (clockwise from the top), the
outer ring is at the top. Usage: python unwrap.py <from angle> <to angle> <inner radius> <outer radius> <out file> [pixels per degree]
Run from data/ (reads scans/f57v.jpg).
"""

import sys
import numpy as np
from PIL import Image

CENTRE = (1728.0, 1459.0)


def main() -> None:
    start, end, inner, outer = (float(x) for x in sys.argv[1:5])
    out = sys.argv[5]
    per_degree = float(sys.argv[6]) if len(sys.argv) > 6 else 16.0
    scan = np.asarray(Image.open("scans/f57v.jpg").convert("RGB"))
    span = (end - start) % 360 or 360
    width, height = int(span * per_degree), int(outer - inner)
    angles = np.radians(start + np.arange(width) / per_degree)
    radii = outer - np.arange(height)
    x = CENTRE[0] + np.outer(radii, np.sin(angles))
    y = CENTRE[1] - np.outer(radii, np.cos(angles))
    xi = np.clip(np.rint(x).astype(int), 0, scan.shape[1] - 1)
    yi = np.clip(np.rint(y).astype(int), 0, scan.shape[0] - 1)
    Image.fromarray(scan[yi, xi]).save(out, quality=92)
    print(out, width, height, "scan", scan.shape)


if __name__ == "__main__":
    main()
