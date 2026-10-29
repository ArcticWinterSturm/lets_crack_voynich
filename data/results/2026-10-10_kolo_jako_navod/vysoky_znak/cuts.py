"""
Cut-outs of the scan of f57v, straightened: angle runs to the right (clockwise), the outer edge is up.

Shared by the other scripts of this folder (strip, ticks) and, run by itself, writes contact sheets of every
item of the wheel that carries a tall sign, ring by ring, to look at.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import json
import math
import numpy as np
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path

HERE = Path(__file__).parent
PACK = HERE.parent.parent / "isolog" / "pack.json"
SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
BANDS = {"ring1": (1060, 1215), "row": (865, 1005), "ring3": (680, 800), "ring4": (510, 645)}
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
TALL = ("k", "t", "p", "f")


def strip(scan: np.ndarray, inner: float, outer: float, start: float, end: float, per_degree: float) -> Image.Image:
    """
    The band between two radii from angle start to angle end (degrees clockwise from the top), straightened.
    """
    span = (end - start) % 360 or 360
    width = max(2, round(span * per_degree))
    height = max(2, round((outer - inner) * per_degree * 180 / math.pi / ((inner + outer) / 2)))
    angles = np.radians(start + np.arange(width) / per_degree)
    radii = outer - np.arange(height) * (outer - inner) / height
    across = CENTRE[0] + np.outer(radii, np.sin(angles))
    down = CENTRE[1] - np.outer(radii, np.cos(angles))
    x0 = np.clip(np.floor(across).astype(int), 0, scan.shape[1] - 2)
    y0 = np.clip(np.floor(down).astype(int), 0, scan.shape[0] - 2)
    fx = (across - x0)[..., None]
    fy = (down - y0)[..., None]
    out = scan[y0, x0] * (1 - fx) * (1 - fy) + scan[y0, x0 + 1] * fx * (1 - fy) + scan[y0 + 1, x0] * (1 - fx) * fy + scan[y0 + 1, x0 + 1] * fx * fy
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def ticks(picture: Image.Image, start: float, per_degree: float, every: int = 1) -> Image.Image:
    """
    The picture with a scale of angles over it.
    """
    scale = 26
    out = Image.new("RGB", (picture.width, picture.height + scale), "white")
    out.paste(picture, (0, scale))
    pen = ImageDraw.Draw(out)
    font = ImageFont.truetype(MONO, 13)
    first = math.ceil(start)
    degree = first
    while (degree - start) * per_degree < picture.width:
        across = (degree - start) * per_degree
        tall = 10 if degree % 5 == 0 else 5
        pen.line([(across, scale - tall), (across, scale)], fill="black", width=1)
        if degree % (5 * every) == 0:
            pen.text((across + 2, 0), f"{degree % 360}", font=font, fill="black")
        degree += 1
    return out


def labelled(picture: Image.Image, text: str) -> Image.Image:
    out = Image.new("RGB", (picture.width, picture.height + 22), "white")
    out.paste(picture, (0, 22))
    ImageDraw.Draw(out).text((3, 2), text, font=ImageFont.truetype(MONO, 15), fill="#0a2f9c")
    return out


def sheet(pictures: list[Image.Image], width: int = 1900, gap: int = 10) -> Image.Image:
    rows: list[list[Image.Image]] = [[]]
    used = 0
    for picture in pictures:
        if rows[-1] and used + picture.width + gap > width:
            rows.append([])
            used = 0
        rows[-1].append(picture)
        used += picture.width + gap
    height = sum(max(p.height for p in row) + gap for row in rows)
    out = Image.new("RGB", (width, height), "white")
    down = 0
    for row in rows:
        across = 0
        for picture in row:
            out.paste(picture, (across, down))
            across += picture.width + gap
        down += max(p.height for p in row) + gap
    return out


def load() -> np.ndarray:
    return np.asarray(Image.open(SCAN).convert("RGB")).astype(np.float32)


def main() -> None:
    pack = json.loads(PACK.read_text())
    scan = load()
    for ring in ("ring1", "ring3", "ring4"):
        inner, outer = BANDS[ring]
        per_degree = 2.2 * math.pi * (inner + outer) / 2 / 180
        pictures = []
        for item in pack[ring]:
            if not any(sign in item["text"] for sign in TALL):
                continue

            start, end = item["start"] - 1.5, item["end"] + 1.5
            cut = ticks(strip(scan, inner, outer, start, end, per_degree), start, per_degree)
            pictures.append(labelled(cut, f"{item['index']}:{item['text']} {item['middle']:.0f}°"))
        sheet(pictures).save(HERE / f"tall_{ring}.jpg", quality=90)
        print(ring, len(pictures), "items with a tall sign")

    inner, outer = BANDS["row"]
    per_degree = 2.2 * math.pi * (inner + outer) / 2 / 180
    pictures = []
    for quarter in range(4):
        row = [item for item in pack["row"] if item["quarter"] == quarter and item["place"] in (5, 6, 7, 8, 9, 10, 11)]
        start, end = row[0]["start"] - 1.0, row[-1]["end"] + 1.0
        cut = ticks(strip(scan, inner, outer, start, end, per_degree), start, per_degree)
        pictures.append(labelled(cut, f"row, quarter {quarter + 1}: " + " ".join(item["sign"] for item in row)))
    sheet(pictures).save(HERE / "tall_row.jpg", quality=90)


if __name__ == "__main__":
    main()
