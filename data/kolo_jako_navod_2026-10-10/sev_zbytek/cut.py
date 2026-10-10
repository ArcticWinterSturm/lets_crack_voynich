"""
Cut a piece of the wheel of f57v out of the scan and straighten it: angle runs to the right (0 at the top of the
page, clockwise), the outside of the wheel is up. Our reading of every item of rings 1 to 4 (pack.json) is written
over the band of its ring.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python cut.py OUT ANGLE_FROM ANGLE_TO [R_IN R_OUT [PX_PER_DEG]]
"""

from __future__ import annotations

import json
import sys
import numpy
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path
from scipy.ndimage import map_coordinates

HERE = Path(__file__).parent
SCAN = Path("/home/bystrousak/media/syncthing/syncthing/public/tmp/voynich/data/scans/f57v.jpg")
PACK = HERE.parent.parent / "isolog" / "pack.json"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
CENTRE = (1728.0, 1459.0)
BANDS = {"ring1": (1066, 1190), "row": (866, 974), "ring3": (672, 788), "ring4": (508, 606)}
COLOURS = {"mark": (200, 0, 0), "word": (0, 40, 170), "row": (120, 0, 150)}


def main() -> None:
    out = HERE / sys.argv[1]
    start, end = float(sys.argv[2]), float(sys.argv[3])
    if end <= start:
        end += 360
    inner = float(sys.argv[4]) if len(sys.argv) > 4 else 480.0
    outer = float(sys.argv[5]) if len(sys.argv) > 5 else 1300.0
    per_degree = float(sys.argv[6]) if len(sys.argv) > 6 else 40.0
    scan = numpy.asarray(Image.open(SCAN).convert("RGB")).astype(float)
    picture = unroll(scan, inner, outer, start, end, per_degree)
    label(picture, inner, outer, start, end, per_degree)
    picture.save(out, quality=92)
    print(out, picture.size)


def unroll(scan: numpy.ndarray, inner: float, outer: float, start: float, end: float, per_degree: float) -> Image.Image:
    middle = (inner + outer) / 2
    per_pixel = per_degree / (middle * numpy.pi / 180)
    width = round((end - start) * per_degree)
    height = round((outer - inner) * per_pixel)
    angles = numpy.deg2rad(start + numpy.arange(width) / per_degree)
    radii = outer - numpy.arange(height) / per_pixel
    angle_grid, radius_grid = numpy.meshgrid(angles, radii)
    x = CENTRE[0] + radius_grid * numpy.sin(angle_grid)
    y = CENTRE[1] - radius_grid * numpy.cos(angle_grid)
    channels = [map_coordinates(scan[:, :, channel], [y, x], order=1, mode="nearest") for channel in range(3)]
    return Image.fromarray(numpy.stack(channels, -1).clip(0, 255).astype("uint8"))


def label(picture: Image.Image, inner: float, outer: float, start: float, end: float, per_degree: float) -> None:
    pack = json.loads(PACK.read_text())
    draw = ImageDraw.Draw(picture)
    middle = (inner + outer) / 2
    per_pixel = per_degree / (middle * numpy.pi / 180)
    font = ImageFont.truetype(FONT, max(14, round(per_degree * 0.45)))
    small = ImageFont.truetype(FONT, 14)
    for name, (low, high) in BANDS.items():
        if high < inner or low > outer:
            continue
        top = (outer - high) * per_pixel
        for item in pack[name]:
            text = item.get("text") or item.get("sign")
            centre = item["middle"]
            offset = (centre - start) % 360
            if offset > end - start:
                continue
            x = offset * per_degree
            colour = COLOURS["row"] if name == "row" else COLOURS[item.get("kind", "mark")]
            draw.text((x, max(0, top - font.size - 2)), text, fill=colour, font=font, anchor="ma", stroke_width=3, stroke_fill="white")
    for angle in range(int(start), int(end) + 1):
        x = (angle - start) * per_degree
        draw.line((x, 0, x, 8 if angle % 5 else 16), fill="black", width=1)
        if angle % 5 == 0:
            draw.text((x + 2, 16), f"{angle % 360}°", fill="black", font=small)


if __name__ == "__main__":
    main()
