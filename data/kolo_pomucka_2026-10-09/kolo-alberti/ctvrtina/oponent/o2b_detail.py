"""
Opponent's close cuts of single gallows of the wheel of f57v (one loop against two), each saved by itself.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import numpy
import o2_vyrezy as cuts
import f57v_turntable as turntable
from PIL import Image

WANTED = (
    ("p_pchchy", "prstenec1", 147.0, 152.5, 1090, 1290),
    ("p_opaiin", "prstenec1", 165.0, 171.0, 1090, 1290),
    ("f_soefchees", "prstenec1", 0.0, 5.5, 1090, 1290),
    ("f_defo", "prstenec1", 31.0, 36.0, 1090, 1290),
    ("f_mark_ring1", "prstenec1", 36.0, 41.0, 1090, 1290),
    ("f_ofol", "prstenec1", 61.0, 66.5, 1090, 1290),
    ("f_ofchey", "prstenec3", 329.0, 337.0, 660, 827),
    ("f_yf", "prstenec3", 66.0, 76.0, 660, 827),
    ("f_ring4", "prstenec4", 12.0, 22.0, 515, 639),
)


def main() -> None:
    pixels = numpy.asarray(Image.open(turntable.SCAN).convert("RGB"))
    for name, ring, start, end, inner, outer in WANTED:
        image = cuts.strip(pixels, inner, outer, start, end, 6.0)
        image.save(cuts.HERE / f"detail_{name}.jpg", quality=94)
        print(name, image.size)


if __name__ == "__main__":
    main()
