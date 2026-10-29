"""
Unroll a band of the f57v wheel between two angles into a straight strip, enlarged, for reading sign shapes.

Angle 0 is the top of the page, clockwise; the outside of the band is up, so the writing stands upright.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> <name> <inner> <outer> <from> <to> [per_degree]
"""

from __future__ import annotations

import sys
import numpy
from PIL import Image
from pathlib import Path
from scipy.ndimage import map_coordinates

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728.0, 1459.0)
HERE = Path(__file__).parent
BANDS = {"1": (1060, 1195), "2": (860, 980), "3": (668, 792), "4": (500, 612)}


def main() -> None:
    name = sys.argv[1]
    inner, outer = BANDS[sys.argv[2]] if sys.argv[2] in BANDS else (float(sys.argv[2]), float(sys.argv[3]))
    rest = sys.argv[3:] if sys.argv[2] in BANDS else sys.argv[4:]
    start, end = float(rest[0]), float(rest[1])
    per_degree = float(rest[2]) if len(rest) > 2 else 40.0
    scan = numpy.asarray(Image.open(SCAN).convert("RGB")).astype(float)
    strip = unroll(scan, inner, outer, start, end if end > start else end + 360, per_degree)
    strip.save(HERE / f"{name}.png")
    print(HERE / f"{name}.png", strip.size)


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

    return Image.fromarray(numpy.stack(channels, axis=2).clip(0, 255).astype(numpy.uint8))


if __name__ == "__main__":
    main()
