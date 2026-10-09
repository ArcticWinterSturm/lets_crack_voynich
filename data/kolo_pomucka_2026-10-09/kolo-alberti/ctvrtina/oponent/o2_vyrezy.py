"""
Opponent's own cuts of the scan of f57v, to look at the shapes the candidates stand on.

An arc of a ring is unrolled into a straight strip (angle to the right, outer edge up). Sheets:
  gallows   every item of rings 1, 3 and 4 that carries f or p, and the ninth place of the row in the four
            quarters (candidate 1 stands on one loop against two)
  centre    the two inscriptions of the centre with p and cfh
  cells     the three cells candidate 2 stands on: o l over p (Q4), ar over k (Q1), dar under m (Q3)

Geometry (centre of the wheel, radii of the bands) is taken from scripts/f57v_turntable.py.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file> SHEET
"""
from __future__ import annotations
import sys
import math
import numpy
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from PIL import Image
from pathlib import Path
from PIL import ImageDraw

HERE = Path(__file__).parent
CENTRE = turntable.CENTRE
BANDS = turntable.CUTS
ROW = "prstenec2"
MARGIN = 1.2


def sampled(pixels: numpy.ndarray, x: numpy.ndarray, y: numpy.ndarray) -> numpy.ndarray:
    """
    Bilinear sampling of the scan at float coordinates.
    """
    x = numpy.clip(x, 0, pixels.shape[1] - 2)
    y = numpy.clip(y, 0, pixels.shape[0] - 2)
    left, top = numpy.floor(x).astype(int), numpy.floor(y).astype(int)
    fx, fy = (x - left)[..., None], (y - top)[..., None]
    one = pixels[top, left] * (1 - fx) + pixels[top, left + 1] * fx
    other = pixels[top + 1, left] * (1 - fx) + pixels[top + 1, left + 1] * fx
    return (one * (1 - fy) + other * fy).astype(numpy.uint8)


def strip(pixels: numpy.ndarray, inner: float, outer: float, start: float, end: float, zoom: float) -> Image.Image:
    span = (end - start) % 360
    width = max(8, int(math.radians(span) * (inner + outer) / 2 * zoom))
    height = int((outer - inner) * zoom)
    angles = numpy.radians(start + numpy.linspace(0, span, width))
    radii = numpy.linspace(outer, inner, height)
    x = CENTRE[0] + numpy.outer(radii, numpy.sin(angles))
    y = CENTRE[1] - numpy.outer(radii, numpy.cos(angles))
    return Image.fromarray(sampled(pixels.astype(float), x, y))


def sheet(cuts: list[tuple[str, Image.Image]], path: Path, columns: int) -> None:
    gap, caption = 14, 20
    wide = max(image.width for _, image in cuts) + gap
    high = max(image.height for _, image in cuts) + caption + gap
    rows = math.ceil(len(cuts) / columns)
    page = Image.new("RGB", (wide * columns + gap, high * rows + gap), "white")
    draw = ImageDraw.Draw(page)
    for index, (text, image) in enumerate(cuts):
        left, top = gap + index % columns * wide, gap + index // columns * high
        draw.text((left, top), text, fill="black")
        page.paste(image, (left, top + caption))
    page.save(path, quality=93)
    print(f"{path.name}: {page.width} x {page.height}, {len(cuts)} cuts")


def quarter_of(wheel: virtual.Wheel, angle: float) -> int:
    row = wheel.standing(ROW)
    nearest = min(range(len(row)), key=lambda place: virtual.apart(row[place].middle, angle))
    return nearest // 17 + 1


def gallows(pixels: numpy.ndarray, wheel: virtual.Wheel) -> None:
    cuts = []
    for place, item in enumerate(wheel.standing(ROW)):
        if place % 17 == 8:
            inner, outer = BANDS[ROW]
            cuts.append((f"row place 9 Q{place // 17 + 1}: read {item.text} {item.start:.0f}-{item.end:.0f}", strip(pixels, inner, outer, item.start - MARGIN, item.end + MARGIN, 4.0)))
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        inner, outer = BANDS[name]
        for item in wheel.standing(name):
            if "f" in item.text or "p" in item.text:
                said = f"ring {name[-1]} Q{quarter_of(wheel, item.middle)}: {item.text} {item.start:.0f}-{item.end:.0f}"
                cuts.append((said, strip(pixels, inner, outer, item.start - MARGIN, item.end + MARGIN, 3.0)))
    sheet(cuts[:4], HERE / "vyrez_rada_9.jpg", columns=4)
    sheet(cuts[4:], HERE / "vyrez_f_p_prstence.jpg", columns=3)


def centre(pixels: numpy.ndarray, scan: Image.Image) -> None:
    cuts = [("oparairdly: arc 118-162, radius 420-505; the quarter boundary is at 134", strip(pixels, 420, 505, 118, 162, 4.0))]
    angle, near, far = 223.5, 60, 370
    turn = math.radians(angle)
    middle = (near + far) / 2
    x, y = CENTRE[0] + middle * math.sin(turn), CENTRE[1] - middle * math.cos(turn)
    side = int((far - near) / 2 + 120)
    box = scan.crop((int(x - side), int(y - side), int(x + side), int(y + side))).rotate(angle - 90, resample=Image.BICUBIC)
    cut = box.crop((int(side - (far - near) / 2 - 20), side - 75, int(side + (far - near) / 2 + 20), side + 75))
    cuts.append(("ocfhor okear: ray at 223.5, read from the centre outwards", cut.resize((cut.width * 3, cut.height * 3), Image.LANCZOS)))
    sheet(cuts, HERE / "vyrez_stred.jpg", columns=1)


def cells(pixels: numpy.ndarray) -> None:
    cuts = []
    for said, start, end in (("Q4 place 9: ring 1 d o l over row p (245-260)", 245, 260), ("Q1 place 7: ring 1 ar over row k (335-345)", 335, 345), ("Q3 places 7-8: row k m over ring 4 dar (158-175)", 158, 175)):
        rows = [strip(pixels, *BANDS[name], start, end, 3.0) for name in ("prstenec1", "prstenec2", "prstenec3", "prstenec4")]
        wide = max(row.width for row in rows)
        page = Image.new("RGB", (wide, sum(row.height for row in rows) + 6 * len(rows)), "white")
        top = 0
        for row in rows:
            page.paste(row.resize((wide, row.height)), (0, top))
            top += row.height + 6
        cuts.append((said + "; rings 1, 2, 3, 4 from the top, each stretched to one width", page))
    sheet(cuts, HERE / "vyrez_bunky_kandidat2.jpg", columns=3)


def main() -> None:
    scan = Image.open(turntable.SCAN).convert("RGB")
    pixels = numpy.asarray(scan)
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    which = sys.argv[1] if len(sys.argv) > 1 else "gallows"
    if which == "gallows":
        gallows(pixels, wheel)
    if which == "centre":
        centre(pixels, scan)
    if which == "cells":
        cells(pixels)


if __name__ == "__main__":
    main()
