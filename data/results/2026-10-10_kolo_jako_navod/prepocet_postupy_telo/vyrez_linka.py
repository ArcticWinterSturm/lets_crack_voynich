"""
The lower line of ring 1 of f57v (the border between ring 1 and the row) unrolled the whole way round, in four
strips of ninety degrees, with a scale of angles, to see where the line is drawn and where it is not.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> OUT_FOLDER
"""

from __future__ import annotations

import sys
import math
import numpy
import vyrez
from PIL import Image
from pathlib import Path
from PIL import ImageDraw

INNER, OUTER = 985, 1215
ACROSS = 1.0
ALONG = 1.25


def main() -> None:
    out = Path(sys.argv[1])
    scan = numpy.asarray(Image.open(vyrez.WHEEL).convert("RGB"))
    strips = []
    for start in (0, 90, 180, 270):
        width = int(math.radians(90) * (INNER + OUTER) / 2 * ALONG)
        height = int((OUTER - INNER) * ACROSS)
        columns = numpy.radians(start + 90 * (numpy.arange(width) + 0.5) / width)
        rows = OUTER - (numpy.arange(height) + 0.5) / ACROSS
        x = vyrez.CENTRE[0] + rows[:, None] * numpy.sin(columns)[None, :]
        y = vyrez.CENTRE[1] - rows[:, None] * numpy.cos(columns)[None, :]
        strip = Image.fromarray(vyrez.sampled(scan, x, y))
        framed = Image.new("RGB", (width, height + 20), "white")
        framed.paste(strip, (0, 20))
        draw = ImageDraw.Draw(framed)
        for angle in range(start, start + 91, 5):
            at = int((angle - start) / 90 * width)
            draw.line((at, 12, at, 20), fill="black")
            draw.text((at + 2, 0), f"{angle % 360}", fill="black")
        strips.append(framed)
    vyrez.stacked(strips).save(out / "linka_pod_prvnim_prstencem.jpg", quality=90)
    for number, strip in enumerate(strips, 1):
        strip.save(out / f"linka_pod_prvnim_prstencem_{number}.jpg", quality=90)
    print(strips[0].size)


if __name__ == "__main__":
    main()
