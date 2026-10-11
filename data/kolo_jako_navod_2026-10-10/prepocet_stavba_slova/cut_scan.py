"""
Cut-outs of the scan of f57v for the places the report 'stavba_slova' says something about.

Every cut-out is a piece of a ring straightened (ring_strips.unroll: the angle runs to the right, the outer
edge is on top), with the project's reading and the angle written over it. A sheet of single signs puts the
same place of the row in the four quarters side by side.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> <wheel_items.json> <folder>
"""

from __future__ import annotations

import sys
import json
import numpy
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path
from ring_strips import unroll

RADII = {"prstenec1": (1050, 1200), "prstenec2": (860, 985), "prstenec3": (660, 800), "prstenec4": (500, 615)}
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
STRIPS = {
    "o_l_d_r": (("prstenec1", "prstenec2", "prstenec3"), 352, 70, 22),
    "ring3_k_eeety": (("prstenec2", "prstenec3"), 118, 146, 34),
    "ring4_head": (("prstenec2", "prstenec4"), 296, 360, 26),
    "ring4_ar": (("prstenec4",), 60, 132, 22),
    "ring4_tail": (("prstenec4",), 132, 292, 11),
    "bar": (("prstenec1", "prstenec2", "prstenec3", "prstenec4"), 286, 326, 30),
}
SIGNS = {
    "row_r_and_rkedam": [("prstenec2", "r"), ("prstenec2", "r?"), ("prstenec4", "r"), ("prstenec4", "r?")],
    "row_v_x": [("prstenec2", "v"), ("prstenec2", "x"), ("prstenec2", "169v")],
    "row_170_171": [("prstenec2", "170"), ("prstenec2", "171")],
    "row_c_172_y": [("prstenec2", "c"), ("prstenec2", "172"), ("prstenec2", "y")],
}
ZOOM = 52
MARGIN = 1.2


def main() -> None:
    wheel = json.loads(Path(sys.argv[1]).read_text())
    folder = Path(sys.argv[2])
    scan = numpy.asarray(Image.open("scans/f57v.jpg").convert("RGB"))
    for name, (rings, start, end, per_degree) in STRIPS.items():
        span = (end - start) % 360
        parts = [labelled(scan, wheel, ring, start, span, per_degree) for ring in rings]
        stacked(parts).save(folder / f"{name}.jpg", quality=90)
        print(name, rings, start, end)

    first = wheel["prstenec1"][16]
    for name, wanted in SIGNS.items():
        rows = []
        for ring, text in wanted:
            cells = [cell(scan, ring, item, f"{text} {item['middle']:.0f}") for item in wheel[ring] if item["shown"] == text]
            rows.append(beside(cells))
        if name == "row_r_and_rkedam":
            head = dict(first, end=first["start"] + 2.6, middle=first["start"] + 1.3)
            rows.append(beside([cell(scan, "prstenec1", head, "rkedam, first sign"), cell(scan, "prstenec1", first, "rkedam")]))
        stacked(rows).save(folder / f"{name}.jpg", quality=92)
        print(name)


def labelled(scan: numpy.ndarray, wheel: dict, ring: str, start: float, span: float, per_degree: float) -> Image.Image:
    inner, outer = RADII[ring]
    strip = unroll(scan, inner, outer, start, start + span, per_degree)
    picture = Image.new("RGB", (strip.width, strip.height + 30), "white")
    picture.paste(strip, (0, 30))
    draw = ImageDraw.Draw(picture)
    font = ImageFont.truetype(FONT, 17)
    for item in wheel[ring]:
        at = (item["middle"] - start) % 360
        if at < span:
            said = f"{item['shown']} {item['middle']:.0f}"
            draw.text((at * per_degree - draw.textlength(said, font=font) / 2, 6), said, fill=(160, 0, 0), font=font)
    return picture


def cell(scan: numpy.ndarray, ring: str, item: dict, said: str) -> Image.Image:
    inner, outer = RADII[ring]
    span = (item["end"] - item["start"]) % 360
    strip = unroll(scan, inner, outer, item["start"] - MARGIN, item["start"] + span + MARGIN, ZOOM * 925 / ((inner + outer) / 2))
    picture = Image.new("RGB", (max(strip.width, 150), strip.height + 26), "white")
    picture.paste(strip, (0, 26))
    ImageDraw.Draw(picture).text((4, 4), said, fill=(160, 0, 0), font=ImageFont.truetype(FONT, 16))
    return picture


def beside(cells: list[Image.Image]) -> Image.Image:
    picture = Image.new("RGB", (sum(c.width for c in cells) + 8 * len(cells), max(c.height for c in cells)), "white")
    x = 0
    for c in cells:
        picture.paste(c, (x, 0))
        x += c.width + 8
    return picture


def stacked(parts: list[Image.Image]) -> Image.Image:
    picture = Image.new("RGB", (max(p.width for p in parts), sum(p.height for p in parts) + 6 * len(parts)), "white")
    y = 0
    for p in parts:
        picture.paste(p, (0, y))
        y += p.height + 6
    return picture


if __name__ == "__main__":
    main()
