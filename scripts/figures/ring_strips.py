"""
Unroll the four rings of the f57v diagram into straight strips with a shared angle axis.

The circles of f57v share one centre (CENTRE, in pixels of data/scans/f57v.jpg). Each ring is resampled from
polar to rectangular coordinates: x is the angle (0 at the top of the page, clockwise), y is the radius with
the outside of the ring up, so the writing stands upright and reads left to right. The page is cut into four
rows of SPAN degrees starting at FIRST, one row for each repetition of the series of seventeen glyphs in the
second ring; in every row the four rings lie under one another on the same angle axis, so whatever stands at
the same angle stands in the same column. Under each ring the tokens of data/f57v_prstence.tsv are drawn at
their measured angles (ring, order, text, start angle, end angle).

Writes images/cisla/f57v_pasy.jpg.

Run from the project root: uv run python scripts/figures/ring_strips.py
"""

from __future__ import annotations

import csv
import numpy
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path
from scipy.ndimage import map_coordinates

SCAN = Path("data/scans/f57v.jpg")
TOKENS = Path("data/f57v_prstence.tsv")
OUTPUT = Path("images/cisla/f57v_pasy.jpg")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
CENTRE = (1728.0, 1459.0)
RINGS = {1: (1066, 1190), 2: (866, 974), 3: (672, 788), 4: (508, 606)}
FIRST = 305
SPAN = 96
WIDTH = 3000
MARGIN = 90
RED = (200, 0, 0)
BLUE = (0, 40, 170)


def main() -> None:
    scan = numpy.asarray(Image.open(SCAN).convert("RGB")).astype(float)
    tokens = read_tokens(TOKENS)
    per_degree = (WIDTH - MARGIN) / SPAN
    rows = [draw_row(scan, tokens, FIRST + 90 * quarter, per_degree) for quarter in range(4)]

    picture = stack(rows)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    picture.save(OUTPUT, quality=88)
    print(OUTPUT, picture.size)


def read_tokens(path: Path) -> dict[int, list[Token]]:
    tokens: dict[int, list[Token]] = {ring: [] for ring in RINGS}
    with path.open() as file:
        for row in csv.DictReader(file, delimiter="\t"):
            token = Token(row["text"], float(row["uhel_zacatku"]), float(row["uhel_konce"]))
            tokens[int(row["prstenec"])].append(token)

    return tokens


def draw_row(scan: numpy.ndarray, tokens: dict[int, list[Token]], start: int, per_degree: float) -> Image.Image:
    parts = [draw_axis(start, per_degree)]
    for ring, (inner, outer) in RINGS.items():
        strip = unroll(scan, inner, outer, start, start + SPAN, per_degree)
        parts.append(with_margin(strip, f"{ring}."))
        parts.append(draw_tokens(tokens[ring], start, per_degree))

    return stack(parts)


def unroll(scan: numpy.ndarray, inner: float, outer: float, start: float, end: float, per_degree: float) -> Image.Image:
    per_pixel = per_degree / ((inner + outer) / 2 * numpy.pi / 180)
    width = round((end - start) * per_degree)
    height = round((outer - inner) * per_pixel)
    angles = numpy.deg2rad(start + numpy.arange(width) / per_degree)
    radii = outer - numpy.arange(height) / per_pixel
    angle_grid, radius_grid = numpy.meshgrid(angles, radii)
    x = CENTRE[0] + radius_grid * numpy.sin(angle_grid)
    y = CENTRE[1] - radius_grid * numpy.cos(angle_grid)

    channels = [map_coordinates(scan[:, :, channel], [y, x], order=1, mode="nearest") for channel in range(3)]
    return Image.fromarray(numpy.stack(channels, -1).clip(0, 255).astype("uint8"))


def with_margin(strip: Image.Image, name: str) -> Image.Image:
    picture = Image.new("RGB", (strip.width + MARGIN, strip.height), "white")
    picture.paste(strip, (MARGIN, 0))
    ImageDraw.Draw(picture).text((14, strip.height // 2 - 26), name, fill="black", font=ImageFont.truetype(FONT, 44))
    return picture


def draw_axis(start: int, per_degree: float) -> Image.Image:
    picture = Image.new("RGB", (WIDTH, 44), "white")
    draw = ImageDraw.Draw(picture)
    font = ImageFont.truetype(FONT, 24)
    for angle in range(start, start + SPAN + 1):
        x = MARGIN + (angle - start) * per_degree
        if angle % 5:
            draw.line((x, 34, x, 44), fill="gray")
            continue

        draw.line((x, 26, x, 44), fill="black", width=2)
        draw.text((x + 4, 0), f"{angle % 360}°", fill="black", font=font)

    return picture


def draw_tokens(tokens: list[Token], start: int, per_degree: float) -> Image.Image:
    picture = Image.new("RGB", (WIDTH, 40), "white")
    draw = ImageDraw.Draw(picture)
    font = ImageFont.truetype(FONT, 22)
    for token in tokens:
        length = (token.end - token.start) % 360
        offset = (token.start - start) % 360
        if offset + length > 360:
            offset -= 360
        if offset > SPAN or offset + length < 0:
            continue

        x0 = MARGIN + offset * per_degree
        x1 = x0 + length * per_degree
        draw.line((x0, 4, x1, 4), fill=RED, width=4)
        draw.line((x0, 0, x0, 10), fill=RED, width=2)
        draw.text(((x0 + x1) / 2, 12), token.text.replace(";", ""), fill=BLUE, font=font, anchor="ma")

    draw.rectangle((0, 0, MARGIN - 1, 40), fill="white")
    return picture


def stack(parts: list[Image.Image]) -> Image.Image:
    picture = Image.new("RGB", (WIDTH, sum(part.height for part in parts)), "white")
    top = 0
    for part in parts:
        picture.paste(part, (0, top))
        top += part.height

    return picture


class Token:
    def __init__(self, text: str, start: float, end: float) -> None:
        self.text = text
        self.start = start
        self.end = end


if __name__ == "__main__":
    main()
