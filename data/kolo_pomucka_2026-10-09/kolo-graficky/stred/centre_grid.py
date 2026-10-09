"""
The centre of the wheel of f57v cut from the scan and enlarged, with a polar grid over it: a thin ray every ten
degrees with its number at the rim, the boundaries of the quarters of the row as thick rays, circles every
hundred points of the scan. For reading where the hands of the figures and the inscriptions lie.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file> [RADIUS ZOOM]
"""
from __future__ import annotations
import sys
import math
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
HERE = Path(__file__).parent
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
BOUNDS = (44.5, 133.8, 218.8, 304.0)


def grid(radius: int, zoom: float, rays: bool = True) -> Image.Image:
    scan = Image.open(SCAN).convert("RGB")
    box = scan.crop((CENTRE[0] - radius, CENTRE[1] - radius, CENTRE[0] + radius, CENTRE[1] + radius))
    side = int(2 * radius * zoom)
    page = box.resize((side, side), Image.LANCZOS)
    draw = ImageDraw.Draw(page, "RGBA")
    font = ImageFont.truetype(FONT, 20)
    middle = side / 2

    def at(angle: float, distance: float) -> tuple[float, float]:
        turn = math.radians(angle)
        return middle + distance * zoom * math.sin(turn), middle - distance * zoom * math.cos(turn)

    if rays:
        for degree in range(0, 360, 10):
            draw.line((*at(degree, 60), *at(degree, radius)), fill=(40, 60, 220, 90), width=1)
            x, y = at(degree, radius - 22)
            draw.text((x - 16, y - 10), f"{degree}", fill=(0, 0, 160, 255), font=font)
        for distance in range(100, radius, 100):
            draw.ellipse((middle - distance * zoom, middle - distance * zoom, middle + distance * zoom, middle + distance * zoom), outline=(40, 60, 220, 70))
    for bound in BOUNDS:
        draw.line((*at(bound, 40), *at(bound, radius)), fill=(210, 0, 0, 150), width=2)
    return page


def main() -> None:
    radius = int(sys.argv[1]) if len(sys.argv) > 1 else 520
    zoom = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
    page = grid(radius, zoom)
    path = HERE / f"stred_mrizka_{radius}.jpg"
    page.save(path, quality=90)
    print(path, page.size)


if __name__ == "__main__":
    main()
