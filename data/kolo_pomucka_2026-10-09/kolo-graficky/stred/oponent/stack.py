"""
The opponent's straightened stacks: all the layers of the wheel of f57v over a span of angles (ring 1, the row,
ring 3, ring 4 and the band of the arc of the centre), each band unrolled from the scan with one scale of the angle
and put one under the other, with a line every degree and a number every five. What stands on one ray on the wheel
stands in one column here.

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
TALL = 150
BANDS = (("1. prstenec", (1085, 1215)), ("řada", (890, 1010)), ("3. prstenec", (690, 790)), ("4. prstenec", (525, 635)))
SPANS = {
    "hranice_3_4": (190, 232, ("oblouk", (345, 440))),
    "hranice_1_2": (30, 78, ("oblouk", (410, 505))),
}


def unrolled(pixels: numpy.ndarray, start: float, end: float, inner: float, outer: float, tall: int) -> Image.Image:
    wide = int((end - start) * PER_DEGREE)
    angle = numpy.radians(start + (end - start) * (numpy.arange(wide) + 0.5) / wide)[None, :]
    radius = (outer - (outer - inner) * (numpy.arange(tall) + 0.5) / tall)[:, None]
    across = numpy.clip(numpy.rint(CENTRE[0] + radius * numpy.sin(angle)).astype(int), 0, pixels.shape[1] - 1)
    down = numpy.clip(numpy.rint(CENTRE[1] - radius * numpy.cos(angle)).astype(int), 0, pixels.shape[0] - 1)
    return Image.fromarray(pixels[down, across])


def stacked(pixels: numpy.ndarray, start: float, end: float, arc: tuple[str, tuple[float, float]]) -> Image.Image:
    font = ImageFont.truetype(FONT, 18)
    bands = list(BANDS) + [arc]
    wide = int((end - start) * PER_DEGREE)
    sheet = Image.new("RGB", (wide, 30 + TALL * len(bands)), "white")
    pen = ImageDraw.Draw(sheet)
    for place, (said, (inner, outer)) in enumerate(bands):
        sheet.paste(unrolled(pixels, start, end, inner, outer, TALL), (0, 30 + place * TALL))
    for degree in range(math.ceil(start), math.floor(end) + 1):
        x = (degree - start) * PER_DEGREE
        if degree % 5 == 0:
            pen.line((x, 30, x, sheet.height), fill=(220, 0, 0), width=1)
            pen.text((x + 3, 4), str(degree), font=font, fill=(200, 0, 0))
    for place, (said, _) in enumerate(bands):
        pen.line((0, 30 + place * TALL, wide, 30 + place * TALL), fill=(0, 0, 0), width=2)
        pen.text((6, 34 + place * TALL), said, font=font, fill=(0, 90, 200))
    return sheet


def main() -> None:
    pixels = numpy.asarray(Image.open(SCAN).convert("RGB"))
    for name, (start, end, arc) in SPANS.items():
        sheet = stacked(pixels, start, end, arc)
        sheet.save(HERE / f"vrstvy_{name}.jpg", quality=92)
        print(f"vrstvy_{name}.jpg {sheet.size}")


if __name__ == "__main__":
    main()
