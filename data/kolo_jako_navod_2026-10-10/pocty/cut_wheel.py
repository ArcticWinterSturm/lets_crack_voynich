"""
Cut pieces of the wheel of f57v from the scan, straightened: the angle runs to the right, the outer edge is up.

sheet NAME ring:first-last ...   one straightened strip per argument, stacked, with the reading over each item
pairs NAME                       the words of the two series of ring 3 side by side

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> sheet|pairs ...
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = Path(__file__).parent
PACK = HERE.parent.parent / "isolog" / "pack.json"
SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
BANDS = {"ring4": (500, 615), "ring3": (665, 800), "row": (860, 985), "ring1": (1055, 1200)}
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
SHARP = True
SERIES = (("ofchey", "chedaiin"), ("shes", "eeety"), ("okeeod", "deeodal"), ("lkeeol", "tchor"), ("dkedar", "kedar"), ("aros", "dal"))


def main() -> None:
    mode, name = sys.argv[1], sys.argv[2]
    scan = Image.open(SCAN).convert("RGB")
    pack = json.loads(PACK.read_text())
    if mode == "sheet":
        strips = []
        for spec in sys.argv[3:]:
            ring, span = spec.split(":")
            first, last = (float(value) for value in span.split("-"))
            strips.append(labelled(scan, pack, ring, first, last, 26.0))
        stack(strips).save(HERE / name, quality=92)
    elif mode == "words":
        per_degree = float(sys.argv[3])
        cuts = []
        for spec in sys.argv[4:]:
            ring, word = spec.split(":")
            item = next(item for item in pack[ring] if item["text"] == word.rstrip("0123456789") and (not word[-1].isdigit() or item["index"] == int("".join(c for c in word if c.isdigit()))))
            cuts.append(labelled(scan, pack, ring, item["start"] - 1.2, item["end"] + 1.2, per_degree * (732 / ((BANDS[ring][0] + BANDS[ring][1]) / 2))))
        rows = [beside(cuts[i : i + 2]) for i in range(0, len(cuts), 2)]
        stack(rows).save(HERE / name, quality=93)
    elif mode == "pairs":
        items = {item["text"]: item for item in pack["ring3"] if item["kind"] == "word"}
        rows = []
        for first, second in SERIES:
            cuts = [labelled(scan, pack, "ring3", items[word]["start"] - 6.5, items[word]["end"] + 1.5, 34.0) for word in (first, second)]
            rows.append(beside(cuts))
        stack(rows).save(HERE / name, quality=92)
    print(f"{name} written")


def strip(scan: Image.Image, ring: str, first: float, last: float, per_degree: float) -> Image.Image:
    inner, outer = BANDS[ring]
    if last < first:
        last += 360
    scale = per_degree / (math.radians(1) * (inner + outer) / 2)
    width, height = round((last - first) * per_degree), round((outer - inner) * scale)
    source = np.asarray(scan)
    angle = np.radians(first + np.arange(width) / per_degree)[None, :]
    radius = (outer - np.arange(height) / scale)[:, None]
    fx = np.clip(CENTRE[0] + radius * np.sin(angle), 0, source.shape[1] - 2)
    fy = np.clip(CENTRE[1] - radius * np.cos(angle), 0, source.shape[0] - 2)
    x0, y0 = np.floor(fx).astype(int), np.floor(fy).astype(int)
    wx, wy = (fx - x0)[..., None], (fy - y0)[..., None]
    pixels = source.astype(float)
    mixed = (pixels[y0, x0] * (1 - wx) + pixels[y0, x0 + 1] * wx) * (1 - wy) + (pixels[y0 + 1, x0] * (1 - wx) + pixels[y0 + 1, x0 + 1] * wx) * wy
    picture = Image.fromarray(np.rint(mixed).astype(np.uint8))
    return ImageOps.autocontrast(picture, cutoff=1) if SHARP else picture


def labelled(scan: Image.Image, pack: dict, ring: str, first: float, last: float, per_degree: float) -> Image.Image:
    cut = strip(scan, ring, first, last, per_degree)
    font = ImageFont.truetype(FONT, 22)
    picture = Image.new("RGB", (cut.size[0], cut.size[1] + 34), "white")
    picture.paste(cut, (0, 34))
    draw = ImageDraw.Draw(picture)
    span = (last - first) % 360 or 360
    for item in pack[ring]:
        text = item.get("text", item.get("sign"))
        offset = (item["middle"] - first) % 360
        if offset < span:
            colour = (10, 40, 160) if item.get("kind") == "word" else (190, 20, 20)
            draw.text((offset * per_degree, 4), text, fill=colour, font=font, anchor="ma")
    return picture


def beside(pictures: list[Image.Image]) -> Image.Image:
    height = max(picture.size[1] for picture in pictures)
    width = sum(picture.size[0] for picture in pictures) + 30 * (len(pictures) - 1)
    out = Image.new("RGB", (width, height), "white")
    left = 0
    for picture in pictures:
        out.paste(picture, (left, 0))
        left += picture.size[0] + 30
    return out


def stack(pictures: list[Image.Image]) -> Image.Image:
    width = max(picture.size[0] for picture in pictures)
    height = sum(picture.size[1] for picture in pictures) + 14 * (len(pictures) - 1)
    out = Image.new("RGB", (width, height), "white")
    top = 0
    for picture in pictures:
        out.paste(picture, (0, top))
        top += picture.size[1] + 14
    return out


if __name__ == "__main__":
    main()
