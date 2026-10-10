"""
Cut places of the wheel of f57v out of the scan, each turned upright, for looking at shapes.

Usage: cut_signs.py <name> <ring>:<index>[,<index>...] ...   (ring is row, ring1, ring3, ring4)
Writes <name>.jpg next to this script: one row of cuts per argument, the reading above every cut.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this folder>/cut_signs.py ...
"""

from __future__ import annotations

import sys
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from wheel import OUT, pack

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
RADIUS = {"row": 925, "ring1": 1100, "ring3": 745, "ring4": 590}
HEIGHT = 150
ZOOM = 3
PAD = 1.2


def main() -> None:
    name, *wanted = sys.argv[1:]
    wheel = pack()
    scan = Image.open(SCAN).convert("RGB")
    radii = measured(scan, wheel)
    rows = []
    for argument in wanted:
        ring, numbers = argument.split(":")
        items = [wheel[ring][int(n)] for n in numbers.split(",")]
        rows.append([(item.get("sign") or item["text"], cut(scan, radii[ring], item)) for item in items])
    font = ImageFont.load_default(size=22)
    width = max(sum(image.width + 12 for _, image in row) for row in rows) + 12
    height = sum(max(image.height for _, image in row) + 44 for row in rows) + 12
    sheet = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(sheet)
    y = 8
    for row in rows:
        x = 12
        for label, image in row:
            draw.text((x, y), label, fill=(170, 0, 0), font=font)
            sheet.paste(image, (x, y + 30))
            x += image.width + 12
        y += max(image.height for _, image in row) + 44
    sheet.save(OUT / f"{name}.jpg", quality=92)
    print(f"{name}.jpg {sheet.size}; radii {radii}")


def measured(scan: Image.Image, wheel: dict) -> dict[str, float]:
    """
    The radius of every ring: where along the ray through its items the ink is darkest.
    """
    grey = scan.convert("L")
    found = {}
    for ring, guess in RADIUS.items():
        best = (0.0, guess)
        for radius in range(guess - 90, guess + 91, 6):
            dark = 0.0
            for item in wheel[ring][::3]:
                angle = math.radians(item["middle"])
                x, y = CENTRE[0] + radius * math.sin(angle), CENTRE[1] - radius * math.cos(angle)
                box = grey.crop((int(x) - 14, int(y) - 14, int(x) + 14, int(y) + 14))
                dark += 255 - sum(box.getdata()) / (28 * 28)
            best = max(best, (dark, radius))
        found[ring] = best[1]
    return found


def cut(scan: Image.Image, radius: float, item: dict) -> Image.Image:
    span = (item["end"] - item["start"]) % 360
    middle = (item["start"] + span / 2) % 360
    width = max(60, int(math.radians(span) * radius * PAD) + 50)
    angle = math.radians(middle)
    x, y = CENTRE[0] + radius * math.sin(angle), CENTRE[1] - radius * math.cos(angle)
    reach = int(math.hypot(width, HEIGHT)) // 2 + 4
    box = scan.crop((int(x) - reach, int(y) - reach, int(x) + reach, int(y) + reach)).rotate(middle, resample=Image.BICUBIC, expand=False)
    cx, cy = box.width // 2, box.height // 2
    piece = box.crop((cx - width // 2, cy - HEIGHT // 2, cx + width // 2, cy + HEIGHT // 2))
    return piece.resize((piece.width * ZOOM, piece.height * ZOOM), Image.LANCZOS)


if __name__ == "__main__":
    main()
