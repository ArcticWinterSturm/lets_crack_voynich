"""
The opponent's cuts from the scan of f57v. A cut is a box round a point of the wheel given by its angle (0 at the top,
clockwise) and its distance from the centre, turned so that the direction out of the wheel points up (the way the
text of the rings stands), or down for the inscriptions written with their tops to the centre.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> NAME ANGLE RADIUS HALF_WIDTH HALF_HEIGHT [ZOOM] [flip] [ticks]
"""
from __future__ import annotations
import sys
import math
from pathlib import Path
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
HERE = Path(__file__).parent
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def at(angle: float, radius: float) -> tuple[float, float]:
    turn = math.radians(angle)
    return CENTRE[0] + radius * math.sin(turn), CENTRE[1] - radius * math.cos(turn)


def upright(scan: Image.Image, angle: float, radius: float, half_width: float, half_height: float, zoom: float = 3.0, flip: bool = False, extra: float = 0.0) -> Image.Image:
    x, y = at(angle, radius)
    side = int(math.hypot(half_width, half_height)) + 6
    box = scan.crop((int(x - side), int(y - side), int(x + side), int(y + side)))
    level = box.rotate(angle + (180 if flip else 0) + extra, resample=Image.BICUBIC, expand=False)
    cut = level.crop((int(side - half_width), int(side - half_height), int(side + half_width), int(side + half_height)))
    return cut.resize((int(cut.width * zoom), int(cut.height * zoom)), Image.LANCZOS)


def ticked(cut: Image.Image, angle: float, radius: float, half_width: float, half_height: float, zoom: float, flip: bool, every: float = 5.0) -> Image.Image:
    """
    Rays of whole angles drawn into an upright cut: a thin line for every `every` degrees, with its number.
    """
    pen = ImageDraw.Draw(cut)
    font = ImageFont.truetype(FONT, 16)
    low = math.floor((angle - 60) / every) * every
    for k in range(int(120 / every) + 1):
        ray = low + k * every
        points = []
        for distance in (radius - half_height, radius + half_height):
            x, y = at(ray, distance)
            mx, my = at(angle, radius)
            dx, dy = x - mx, y - my
            turn = math.radians(angle + (180 if flip else 0))
            rx = dx * math.cos(turn) + dy * math.sin(turn)
            ry = -dx * math.sin(turn) + dy * math.cos(turn)
            points.append(((rx + half_width) * zoom, (ry + half_height) * zoom))
        if all(-50 <= px <= cut.width + 50 for px, _ in points):
            pen.line(points, fill=(0, 140, 255), width=1)
            top = min(points, key=lambda point: point[1])
            pen.text((top[0] + 3, 3), f"{ray % 360:.0f}", font=font, fill=(0, 90, 200))
    return cut


def main() -> None:
    name, angle, radius, half_width, half_height = sys.argv[1], *(float(given) for given in sys.argv[2:6])
    rest = sys.argv[6:]
    zoom = float(rest[0]) if rest and rest[0] not in ("flip", "ticks", "ray", "yar") else 3.0
    flip = "flip" in rest
    extra = -90.0 if "ray" in rest else 90.0 if "yar" in rest else 0.0
    scan = Image.open(SCAN).convert("RGB")
    cut = upright(scan, angle, radius, half_width, half_height, zoom, flip, extra)
    if "ticks" in rest:
        cut = ticked(cut, angle, radius, half_width, half_height, zoom, flip)
    cut.save(HERE / f"{name}.jpg", quality=92)
    print(f"{name}.jpg {cut.size}")


if __name__ == "__main__":
    main()
