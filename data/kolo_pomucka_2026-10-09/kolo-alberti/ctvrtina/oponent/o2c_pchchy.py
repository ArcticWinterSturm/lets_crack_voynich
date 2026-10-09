"""
Opponent's cut of `pchchy` (ring 1 of f57v, 148 to 156 degrees) with the contrast pulled, beside the ninth
place of the row in the second and the third quarter and `opaiin`, all at one zoom: is its gallows one loop
or two?

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import numpy
import o2_vyrezy as cuts
import f57v_turntable as turntable
from PIL import Image
from PIL import ImageOps

WANTED = (
    ("pchchy_wide", 146.0, 157.5, 1060, 1300),
    ("opaiin_wide", 164.5, 176.0, 1060, 1300),
    ("row_Q2_f", 80.5, 89.5, 840, 1010),
    ("row_Q3_p", 171.0, 180.0, 840, 1010),
    ("row_Q1_f", 346.5, 353.5, 840, 1010),
    ("row_Q4_p", 250.0, 259.5, 840, 1010),
)


def main() -> None:
    pixels = numpy.asarray(Image.open(turntable.SCAN).convert("RGB"))
    for name, start, end, inner, outer in WANTED:
        image = cuts.strip(pixels, inner, outer, start, end, 5.0)
        pulled = ImageOps.autocontrast(image.convert("L"), cutoff=1)
        pulled.save(cuts.HERE / f"kontrast_{name}.jpg", quality=94)
        print(name, pulled.size)


if __name__ == "__main__":
    main()
