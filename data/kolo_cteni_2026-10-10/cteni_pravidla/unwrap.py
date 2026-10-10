import math
import sys

import numpy as np
from PIL import Image

CX, CY = 1728, 1459


def unwrap(im, a0, a1, r0, r1, px_per_deg):
    arr = np.asarray(im)
    span = (a1 - a0) % 360 or 360
    width = int(span * px_per_deg)
    height = int(r1 - r0)
    cols = np.arange(width)
    rows = np.arange(height)
    ang = np.radians(a0 + cols / px_per_deg)
    rad = r1 - rows
    x = CX + np.outer(rad, np.sin(ang))
    y = CY - np.outer(rad, np.cos(ang))
    xi = np.clip(np.rint(x).astype(int), 0, arr.shape[1] - 1)
    yi = np.clip(np.rint(y).astype(int), 0, arr.shape[0] - 1)
    return Image.fromarray(arr[yi, xi])


if __name__ == "__main__":
    out, name, a0, a1, r0, r1, ppd = sys.argv[1:8]
    im = Image.open("scans/f57v.jpg").convert("RGB")
    strip = unwrap(im, float(a0), float(a1), float(r0), float(r1), float(ppd))
    strip.save(f"{out}/{name}.jpg", quality=92)
    print(name, strip.size)
