"""
Zoomed cuts of the signs of the column of f66r the report describes (the ninth, the eleventh, signs 22 to 29)
beside the places of the row of the wheel they are compared with.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python cuts_zoom.py
"""

from __future__ import annotations

import math
import numpy as np
from PIL import Image
from PIL import ImageDraw
from pathlib import Path

HERE = Path(__file__).parent
CENTRE = (1728, 1459)
ROW = (860, 985)
ZOOM = 3


def main() -> None:
    leaf = Image.open("scans/f66r.jpg").convert("RGB")
    cuts = [("f66r signs 8 to 11 (f 169 x air), lines 57 to 60", (200, 770, 470, 1090)), ("f66r signs 21 to 24 (f c 172 x), lines 69 to 72", (200, 1680, 470, 2000)), ("f66r signs 26 to 29 (o 195 l r), lines 73 to 76", (200, 1975, 470, 2330))]
    panels = [(label, leaf.crop(box).resize(((box[2] - box[0]) * 2, (box[3] - box[1]) * 2), Image.LANCZOS)) for label, box in cuts]
    scan = np.asarray(Image.open("scans/f57v.jpg").convert("RGB"))
    for label, first, last in (("row copy 2, places 9 to 17 (f 169v t r? 170 171 y c 172)", 81, 134), ("row copy 1, places 1 to 5 (o l d r v)", 306, 332)):
        panels.append((label, straightened(scan, first, last)))
    wide = sum(panel.width + 16 for _, panel in panels[:3])
    tall = max(panel.height for _, panel in panels[:3]) + 30 + sum(panel.height + 30 for _, panel in panels[3:])
    sheet = Image.new("RGB", (max(wide, max(panel.width for _, panel in panels[3:]) + 20), tall), "white")
    pen = ImageDraw.Draw(sheet)
    across = 8
    for label, panel in panels[:3]:
        pen.text((across, 4), label, fill="black")
        sheet.paste(panel, (across, 20))
        across += panel.width + 16
    down = max(panel.height for _, panel in panels[:3]) + 30
    for label, panel in panels[3:]:
        pen.text((8, down), label, fill="black")
        sheet.paste(panel, (8, down + 14))
        down += panel.height + 30
    sheet.save(HERE / "cut_f66r_signs_zoom.jpg", quality=90)
    print(sheet.size)


def straightened(scan: np.ndarray, first: float, last: float) -> Image.Image:
    inner, outer = ROW
    per_degree = (inner + outer) / 2 * math.pi / 180
    wide, tall = round((last - first) * per_degree * ZOOM / 1.5), round((outer - inner) * ZOOM / 1.5)
    angle = np.radians(first + (last - first) * (np.arange(wide) + 0.5) / wide)[None, :]
    radius = (outer - (np.arange(tall) + 0.5) / (ZOOM / 1.5))[:, None]
    x = np.clip(np.rint(CENTRE[0] + radius * np.sin(angle)).astype(int), 0, scan.shape[1] - 1)
    y = np.clip(np.rint(CENTRE[1] - radius * np.cos(angle)).astype(int), 0, scan.shape[0] - 1)
    return Image.fromarray(scan[y, x])


if __name__ == "__main__":
    main()
