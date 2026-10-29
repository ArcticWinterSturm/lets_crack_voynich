"""
The four seams of the row of f57v (172 | o) side by side, straightened from the scan, with our reading above
every item: what the wheel carries where a quarter ends and the next begins. Words ending in am or ly are
red, words ending in ar or al orange, the rest blue; the seam is the thin red line.

Run from data/: python seam_figure.py PACK TARGET
"""

from __future__ import annotations

import json
import math
import argparse
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
SEAMS = ((304.3, "seam at the start bar, 304°"), (44.7, "seam 45°"), (134.1, "seam 134°"), (219.1, "seam 219°"))
REACH = 15.0
PER_DEGREE = 15.0
INNER, OUTER = 330, 1310
HEAD = 44
GAP = 14
LABEL_RADIUS = {"ring1": 1180, "row": 962, "ring3": 786, "ring4": 612}
ARCS = (("otodaram", 43, 72, 462), ("oparairdly", 124, 156, 450), ("olkeedal", 196, 226, 390), ("otardaly", 255, 306, 245))
OUTSIDE = ("dairal", 312.5, 1262)
FONTS = ("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf")
RED, ORANGE, BLUE, VIOLET = (190, 20, 20), (205, 110, 0), (20, 50, 150), (110, 40, 150)


def main() -> None:
    parser = argparse.ArgumentParser(description="The four seams of the row side by side.")
    parser.add_argument("pack", type=Path)
    parser.add_argument("target", type=Path)
    given = parser.parse_args()

    pack = json.loads(given.pack.read_text())
    scan = Image.open(SCAN).convert("RGB")
    font = load_font(15)
    title = load_font(17)
    width = round(2 * REACH * PER_DEGREE)
    height = OUTER - INNER
    sheet = Image.new("RGB", (len(SEAMS) * width + (len(SEAMS) - 1) * GAP, height + HEAD), "white")
    for place, (seam, name) in enumerate(SEAMS):
        strip = straightened(scan, seam - REACH, width, height)
        left = place * (width + GAP)
        sheet.paste(strip, (left, HEAD))
        draw = ImageDraw.Draw(sheet)
        draw.text((left + 6, 4), name, fill="black", font=title)
        draw.text((left + 6, 24), f"{(seam - REACH) % 360:.0f}° to {(seam + REACH) % 360:.0f}°, clockwise to the right, outer ring on top", fill=(90, 90, 90), font=load_font(11))
        column = left + REACH * PER_DEGREE
        draw.line([(column, HEAD), (column, HEAD + height)], fill=RED, width=1)
        for ring in ("ring1", "ring3", "ring4"):
            for item in pack[ring]:
                write(draw, font, left, seam, item["middle"], LABEL_RADIUS[ring], item["text"], colour_of(item["text"], item["kind"]))
        for item in pack["row"]:
            write(draw, font, left, seam, item["middle"], LABEL_RADIUS["row"], item["sign"], VIOLET if item["sign"][0].isdigit() else BLUE)
        for text, start, end, radius in ARCS:
            write(draw, font, left, seam, (start + end) / 2, radius + 62, f"{text} ({start}°-{end}°)", colour_of(text, "word"))
        write(draw, font, left, seam, OUTSIDE[1], OUTSIDE[2] + 36, OUTSIDE[0], BLUE)

    sheet.save(given.target, quality=92)
    print(f"{given.target.name}: {sheet.size[0]} x {sheet.size[1]}")


def straightened(scan: Image.Image, start: float, width: int, height: int) -> Image.Image:
    strip = Image.new("RGB", (width, height), "white")
    source = scan.load()
    target = strip.load()
    for column in range(width):
        angle = math.radians(start + column / PER_DEGREE)
        sine, cosine = math.sin(angle), math.cos(angle)
        for row in range(height):
            radius = OUTER - row
            x = round(CENTRE[0] + radius * sine)
            y = round(CENTRE[1] - radius * cosine)
            if 0 <= x < scan.size[0] and 0 <= y < scan.size[1]:
                target[column, row] = source[x, y]
    return strip


def write(draw: ImageDraw.ImageDraw, font: ImageFont.ImageFont, left: int, seam: float, angle: float, radius: int, text: str, colour: tuple[int, int, int]) -> None:
    away = (angle - seam + 180) % 360 - 180
    if abs(away) > REACH:
        return

    box = draw.textbbox((0, 0), text, font=font)
    x = left + (away + REACH) * PER_DEGREE - (box[2] - box[0]) / 2
    y = HEAD + OUTER - radius
    draw.rectangle([x - 2, y - 1, x + box[2] - box[0] + 2, y + box[3] - box[1] + 4], fill=(255, 255, 255))
    draw.text((x, y), text, fill=colour, font=font)


def colour_of(text: str, kind: str) -> tuple[int, int, int]:
    if text.endswith(("am", "ly")) or (kind == "mark" and text == "m"):
        return RED

    if kind == "word" and text.endswith(("ar", "al")):
        return ORANGE

    return VIOLET if text[0].isdigit() else BLUE


def load_font(size: int) -> ImageFont.ImageFont:
    for path in FONTS:
        if Path(path).exists():
            return ImageFont.truetype(path, size)

    return ImageFont.load_default()


if __name__ == "__main__":
    main()
