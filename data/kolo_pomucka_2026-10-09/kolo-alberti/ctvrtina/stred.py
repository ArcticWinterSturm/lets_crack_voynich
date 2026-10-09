"""
Cuts of the centre of the wheel of f57v: the inscription written along the circle at the boundary of the
second and third quarter (oparairdly), unrolled, and the one written as a ray in the fourth (ocfhor okear),
turned so that it reads from left to right.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import math
import numpy
import vyrez
from PIL import Image


def ray(scan: Image.Image, angle: float, near: float, far: float, half: float = 70, zoom: float = 2.0) -> Image.Image:
    turn = math.radians(angle)
    middle = (near + far) / 2
    x, y = vyrez.CENTRE[0] + middle * math.sin(turn), vyrez.CENTRE[1] - middle * math.cos(turn)
    side = int((far - near) / 2 + half + 40)
    box = scan.crop((int(x - side), int(y - side), int(x + side), int(y + side)))
    turned = box.rotate(angle - 90, resample=Image.BICUBIC, expand=False)
    wide, high = (far - near) / 2 + 20, half
    cut = turned.crop((int(side - wide), int(side - high), int(side + wide), int(side + high)))
    return cut.resize((int(cut.width * zoom), int(cut.height * zoom)), Image.LANCZOS)


def main() -> None:
    scan = Image.open(vyrez.SCAN).convert("RGB")
    pixels = numpy.asarray(scan)
    cuts = [
        ("oparairdly: arc 120-160, radius 400-505 (boundary of Q2 and Q3 at 134)", vyrez.strip(pixels, 400, 505, 120, 160, 3.0)),
        ("otodaram: arc 40-76, radius 410-505", vyrez.strip(pixels, 410, 505, 40, 76, 3.0)),
        ("olkeedal: arc 192-230, radius 340-440", vyrez.strip(pixels, 340, 440, 192, 230, 3.0)),
        ("otardaly: arc 250-310, radius 190-300", vyrez.strip(pixels, 190, 300, 250, 310, 3.0)),
        ("ocfhor okear: ray 223.5, from 70 to 360 from the centre", ray(scan, 223.5, 70, 360)),
        ("aralarar: ray 58", ray(scan, 58, 110, 350)),
        ("okeely: ray 135.5", ray(scan, 135.5, 100, 245)),
        ("arkaldy: ray 329", ray(scan, 329, 105, 280)),
    ]
    vyrez.sheet(cuts, vyrez.HERE / "arch_stred.jpg", columns=1)


if __name__ == "__main__":
    main()
