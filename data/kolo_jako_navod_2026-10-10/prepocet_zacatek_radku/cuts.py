"""
Cuts from the scans for the second count: the left margin of f66r, f49v and f76r with the columns of single
signs, and pieces of the wheel of f57v straightened (angle runs to the right, the outer edge is up).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python cuts.py
"""

from __future__ import annotations

import json
import math
import numpy as np
from PIL import Image
from PIL import ImageDraw
from pathlib import Path

HERE = Path(__file__).parent
CENTRE = (1728, 1459)
BANDS = {1: (1050, 1200), 2: (860, 985), 3: (665, 800), 4: (500, 615)}
OUTSIDE = (1180, 1330)
WHEEL_CUTS = [
    ("1: v saly, dairal outside", 1, 304, 324, True),
    ("1: defo f o", 1, 27, 43, False),
    ("1: sar ddal yty", 1, 68, 96, False),
    ("1: dshdy dkals oty", 1, 121, 149, False),
    ("3: lkeeol dkedar yf", 3, 40, 76, False),
    ("3: x deeodal vo tchor", 3, 144, 198, False),
    ("3: dal 172 daiin aiin", 3, 221, 266, False),
    ("4: r 171 ar o r? y", 4, 66, 116, False),
    ("4: y dar teodar", 4, 150, 199, False),
]
ZOOM = 2.2


def main() -> None:
    wheel_sheet()
    for page, scan in (("f66r", "f66r.jpg"), ("f49v", "f49v_full.jpg"), ("f76r", "f76r.jpg")):
        margin(page, scan)


def straightened(scan: np.ndarray, ring: tuple[int, int], first: float, last: float) -> Image.Image:
    inner, outer = ring
    middle = (inner + outer) / 2
    per_degree = middle * math.pi / 180
    wide, tall = round((last - first) * per_degree * ZOOM), round((outer - inner) * ZOOM)
    angle = np.radians(first + (last - first) * (np.arange(wide) + 0.5) / wide)[None, :]
    radius = (outer - (np.arange(tall) + 0.5) / ZOOM)[:, None]
    x = np.clip(np.rint(CENTRE[0] + radius * np.sin(angle)).astype(int), 0, scan.shape[1] - 1)
    y = np.clip(np.rint(CENTRE[1] - radius * np.cos(angle)).astype(int), 0, scan.shape[0] - 1)
    return Image.fromarray(scan[y, x])


def wheel_sheet() -> None:
    scan = np.asarray(Image.open("scans/f57v.jpg").convert("RGB"))
    strips = []
    for label, ring, first, last, with_outside in WHEEL_CUTS:
        band = (BANDS[ring][0], OUTSIDE[1]) if with_outside else BANDS[ring]
        strips.append((f"{label}   {first} to {last} degrees", straightened(scan, band, first, last)))
    wide = max(strip.width for _, strip in strips) + 20
    tall = sum(strip.height + 34 for _, strip in strips) + 10
    sheet = Image.new("RGB", (wide, tall), "white")
    pen = ImageDraw.Draw(sheet)
    down = 6
    for label, strip in strips:
        pen.text((10, down), label, fill="black")
        sheet.paste(strip, (10, down + 16))
        down += strip.height + 34
    sheet.save(HERE / "cut_wheel_places.jpg", quality=90)
    print("cut_wheel_places.jpg", sheet.size)


def margin(page: str, scan_name: str) -> None:
    path = Path("scans") / scan_name
    if not path.exists():
        path = Path("scans") / f"{page}.jpg"
    scan = Image.open(path).convert("RGB")
    boxes = json.loads(Path(f"line_boxes/{page}.json").read_text())
    scale = scan.width / boxes["width"]
    lines = [line for found in boxes["pages"] if found["page"] == page for line in found["lines"]]
    tops = {line["locus"]: (min(x for polygon in line["polygons"] for x, _ in polygon), min(y for polygon in line["polygons"] for _, y in polygon), max(y for polygon in line["polygons"] for _, y in polygon)) for line in lines}
    left = min(x for x, _, _ in tops.values())
    top = min(y for _, y, _ in tops.values())
    bottom = max(y for _, _, y in tops.values())
    print(page, path.name, scan.size, "boxes", boxes["width"], boxes["height"], "lines", len(lines), "left", left, "top", top, "bottom", bottom)
    for locus, (x, y, y2) in tops.items():
        print(f"   {locus} left {x} top {y} bottom {y2}")
    span = {"f66r": (150, 640), "f49v": (245, 520), "f76r": (120, 560)}[page]
    first, last = round(span[0] * scale), round(span[1] * scale)
    upper, lower = max(0, round((top - 60) * scale)), min(scan.height, round((bottom + 60) * scale))
    strip = scan.crop((first, upper, last, lower))
    parts = {"f66r": 3, "f49v": 3, "f76r": 4}[page]
    tall = math.ceil(strip.height / parts)
    panels = [strip.crop((0, part * tall, strip.width, min(strip.height, (part + 1) * tall + 40))) for part in range(parts)]
    sheet = Image.new("RGB", (sum(panel.width + 12 for panel in panels), max(panel.height for panel in panels)), "white")
    across = 0
    for panel in panels:
        sheet.paste(panel, (across, 0))
        across += panel.width + 12
    sheet.save(HERE / f"cut_{page}_margin.jpg", quality=88)
    print(f"cut_{page}_margin.jpg", sheet.size)


if __name__ == "__main__":
    main()
