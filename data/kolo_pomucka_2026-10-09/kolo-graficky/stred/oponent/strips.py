"""
The opponent's straightened strips: for every arc of the centre of f57v the band of ring 4 above it and the band
of the arc itself, both unrolled from the scan with one scale of the angle (the angle runs to the right, the outer
edge is up), one under the other, with a line every degree and a number every five. What stands on one ray on the
wheel stands in one column here.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""
from __future__ import annotations
import math
import numpy
from pathlib import Path
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
HERE = Path(__file__).parent
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
PER_DEGREE = 34
RING_4 = (505, 645)
ARCS = {
    "otodaram": (36, 78, (405, 505)),
    "oparairdly": (112, 162, (415, 505)),
    "olkeedal": (190, 232, (340, 440)),
    "otardaly": (244, 314, (170, 320)),
}


def unrolled(pixels: numpy.ndarray, start: float, end: float, inner: float, outer: float, tall: int) -> Image.Image:
    wide = int((end - start) * PER_DEGREE)
    angle = numpy.radians(start + (end - start) * (numpy.arange(wide) + 0.5) / wide)[None, :]
    radius = (outer - (outer - inner) * (numpy.arange(tall) + 0.5) / tall)[:, None]
    across = numpy.clip(numpy.rint(CENTRE[0] + radius * numpy.sin(angle)).astype(int), 0, pixels.shape[1] - 1)
    down = numpy.clip(numpy.rint(CENTRE[1] - radius * numpy.cos(angle)).astype(int), 0, pixels.shape[0] - 1)
    return Image.fromarray(pixels[down, across])


def main() -> None:
    pixels = numpy.asarray(Image.open(SCAN).convert("RGB"))
    font = ImageFont.truetype(FONT, 18)
    for name, (start, end, band) in ARCS.items():
        ring = unrolled(pixels, start, end, *RING_4, tall=260)
        arc = unrolled(pixels, start, end, *band, tall=260)
        sheet = Image.new("RGB", (ring.width, ring.height + arc.height + 30), "white")
        sheet.paste(ring, (0, 30))
        sheet.paste(arc, (0, 30 + ring.height))
        pen = ImageDraw.Draw(sheet)
        for degree in range(math.ceil(start), math.floor(end) + 1):
            x = (degree - start) * PER_DEGREE
            pen.line((x, 30, x, sheet.height), fill=(0, 140, 255) if degree % 5 else (220, 0, 0), width=1)
            if degree % 5 == 0:
                pen.text((x + 3, 4), str(degree), font=font, fill=(200, 0, 0))
        pen.line((0, 30 + ring.height, sheet.width, 30 + ring.height), fill=(0, 0, 0), width=2)
        sheet.save(HERE / f"pas_{name}.jpg", quality=92)
        print(f"pas_{name}.jpg {sheet.size}")


if __name__ == "__main__":
    main()
