"""
Opponent's straight cuts of single signs of f57v: a square of the scan round a point of the wheel, turned so
that the outer edge is up, enlarged; nothing is unrolled. Each cut is saved in colour and with the contrast
pulled, side by side.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import math
import f57v_turntable as turntable
from PIL import Image
from pathlib import Path
from PIL import ImageOps

HERE = Path(__file__).parent
WANTED = (
    ("pchchy_gallows", 150.0, 1205, 95),
    ("opaiin_gallows", 168.2, 1205, 95),
    ("ofol_gallows", 63.8, 1205, 95),
    ("soefchees_gallows", 2.5, 1205, 95),
    ("row_Q2", 85.0, 930, 95),
    ("row_Q3", 175.2, 930, 95),
)


def cut(scan: Image.Image, angle: float, radius: float, half: int, zoom: int = 6) -> Image.Image:
    turn = math.radians(angle)
    x, y = turntable.CENTRE[0] + radius * math.sin(turn), turntable.CENTRE[1] - radius * math.cos(turn)
    side = half * 2
    box = scan.crop((int(x - side), int(y - side), int(x + side), int(y + side))).rotate(angle, resample=Image.BICUBIC)
    box = box.crop((side - half, side - half, side + half, side + half))
    return box.resize((box.width * zoom, box.height * zoom), Image.LANCZOS)


def main() -> None:
    scan = Image.open(turntable.SCAN).convert("RGB")
    for name, angle, radius, half in WANTED:
        colour = cut(scan, angle, radius, half)
        pulled = ImageOps.autocontrast(colour.convert("L"), cutoff=1).convert("RGB")
        both = Image.new("RGB", (colour.width * 2 + 10, colour.height), "white")
        both.paste(colour, (0, 0))
        both.paste(pulled, (colour.width + 10, 0))
        both.save(HERE / f"primo_{name}.jpg", quality=94)
        print(name, both.size)


if __name__ == "__main__":
    main()
