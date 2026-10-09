"""
Play: is there a trace of a ruled line along the whole chord? The scan is turned so that the line through
the drawn strokes runs level, and a band of it (the line in the middle, marked only by two ticks at the
edges) is cut into pieces with stronger contrast, to look for a faint ruling with the eye.

Run from data/: PYTHONPATH=../scripts:<zobacky>:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import math
import numpy
import geo
import zob
import g02_start_line as start
from PIL import Image
from PIL import ImageDraw
from PIL import ImageOps
from scipy import ndimage

HALF = 110
PIECE = 900
ZOOM = 2


def main() -> None:
    nearest, direction = start.fitted()
    normal = nearest / numpy.linalg.norm(nearest)
    pixels = numpy.asarray(Image.open(zob.SCAN).convert("L")).astype(float)
    centre = numpy.array(zob.CENTRE, dtype=float)
    along = numpy.arange(-1900, 1500)
    across = numpy.arange(-HALF, HALF + 1)
    x = centre[0] + nearest[0] + numpy.outer(across, normal[0] * numpy.ones_like(along, dtype=float)) + numpy.outer(numpy.ones_like(across, dtype=float), along * direction[0])
    y = centre[1] + nearest[1] + numpy.outer(across, normal[1] * numpy.ones_like(along, dtype=float)) + numpy.outer(numpy.ones_like(across, dtype=float), along * direction[1])
    band = ndimage.map_coordinates(pixels, [y, x], order=1, mode="constant", cval=255)
    picture = Image.fromarray(band.astype(numpy.uint8))
    picture = ImageOps.autocontrast(picture, cutoff=1)
    number = 0
    for left in range(0, picture.width, PIECE):
        piece = picture.crop((left, 0, min(left + PIECE, picture.width), picture.height)).convert("RGB")
        piece = piece.resize((piece.width * ZOOM, piece.height * ZOOM), Image.LANCZOS)
        pen = ImageDraw.Draw(piece)
        middle = HALF * ZOOM
        pen.line([(0, middle), (24, middle)], fill=(255, 0, 0), width=2)
        pen.line([(piece.width - 24, middle), (piece.width, middle)], fill=(255, 0, 0), width=2)
        for tick in range(0, PIECE, 100):
            position = along[0] + left + tick
            pen.text((tick * ZOOM + 2, 2), f"{position}", fill=(0, 0, 220), font=zob.font(15), stroke_width=2, stroke_fill="white")
        number += 1
        piece.save(geo.HERE / f"g08_band_{number}.jpg", quality=90)
        print(f"g08_band_{number}.jpg: along the line from {along[0] + left} to {along[0] + left + PIECE} points (0 is the point nearest to the centre; negative is the start side)")
    radius = lambda t: math.hypot(*(nearest + t * direction))
    print("radii along the line: " + ", ".join(f"{t}: {radius(t):.0f}" for t in range(-1900, 1500, 200)))


if __name__ == "__main__":
    main()
