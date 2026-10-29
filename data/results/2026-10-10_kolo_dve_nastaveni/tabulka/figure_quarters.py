"""
The wheel of f57v with the cuts into equal-count quarters of every ring drawn across its own band, and the four lines
that cut both word rings at once. Scan with the project's readings laid over it; saved next to this file.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))

import cuts
import tab_common as tc
import f57v_reading as reading
import f57v_turntable as turntable
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

PANEL = 860
BANDS = {"ring1": (1030, 1262), "row": (838, 1022), "ring3": (648, 826), "ring4": (512, 640)}
INKS = {"ring1": "#1565c0", "row": "#111111", "ring3": "#e65100", "ring4": "#ad1457"}
COMMON = "#2e7d32"
NAMES = {"ring1": "1. prstenec", "row": "řada (2. prstenec)", "ring3": "3. prstenec", "ring4": "4. prstenec"}


def line(angle: float, inner: float, outer: float, colour: str, width: float, dash: str = "") -> str:
    (x1, y1), (x2, y2) = turntable.at(inner, angle), turntable.at(outer, angle)
    dashed = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#ffffff" stroke-width="{width + 6}" stroke-linecap="round" stroke-opacity="0.85"/><line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{colour}" stroke-width="{width}" stroke-linecap="round"{dashed}/>'


def own_cuts(name: str) -> list[float]:
    start, parts = cuts.spans(name)
    items = tc.PACK[name]
    first = (items[0]["start"] - ((items[0]["start"] - items[-1]["end"]) % 360) / 2) % 360
    return [first] + cuts.cut_angles(start, parts, tc.CELLS[name], False)


def counted(name: str, edges: list[float]) -> list[int]:
    counts = [0, 0, 0, 0]
    for item in tc.PACK[name]:
        turned = (item["middle"] - edges[0]) % 360
        counts[sum(turned >= (edge - edges[0]) % 360 for edge in edges[1:])] += 1
    return counts


def said(angles: list[float]) -> str:
    return ", ".join(f"{angle:.0f}°" for angle in angles)


def main() -> None:
    own = {name: own_cuts(name) for name in BANDS}
    common = [cuts.apart_mean(a, b) for a, b in zip(own["ring1"], own["ring3"])]
    shapes = []
    for angle in common:
        shapes.append(line(angle, 0, 1300, COMMON, 5, "22 14"))
    for name, (inner, outer) in BANDS.items():
        for angle in own[name]:
            shapes.append(line(angle, inner, outer, INKS[name], 9))

    items = reading.joined(turntable.ring_items())
    scan = Image.open(turntable.SCAN).convert("RGB")
    cx, cy = turntable.CENTRE
    square = figures.overlaid(scan.crop((cx - turntable.OUTER, cy - turntable.OUTER, cx + turntable.OUTER, cy + turntable.OUTER)), items, shapes).convert("RGB")

    side = square.width
    sheet = Image.new("RGB", (side + PANEL, side), "white")
    sheet.paste(square, (0, 0))
    pen = ImageDraw.Draw(sheet)
    title, letters, small = ImageFont.truetype(figures.MONO, 32), ImageFont.truetype(figures.MONO, 24), ImageFont.truetype(figures.MONO, 20)
    left, top = side + 36, 48
    pen.text((left, top), "Čtvrtiny podle počtu položek", font=title, fill="black")
    top += 70
    for text in ("Každý prstenec je rozříznutý tam, kde končí", "čtvrtina jeho položek (od začátku prstence,", "po směru hodin). Úhly od svislice."):
        pen.text((left, top), text, font=small, fill="#333333")
        top += 28
    top += 26
    for name in ("ring1", "ring3", "row", "ring4"):
        pen.rectangle((left, top + 4, left + 40, top + 30), fill=INKS[name])
        sizes = counted(name, own[name])
        pen.text((left + 56, top), f"{NAMES[name]}: " + " / ".join(str(size) for size in sizes), font=letters, fill="black")
        top += 36
        pen.text((left + 56, top), "řezy " + said(own[name]), font=small, fill="#333333")
        top += 28
        widths = [(own[name][(at + 1) % 4] - own[name][at]) % 360 for at in range(4)]
        pen.text((left + 56, top), "čtvrtiny široké " + ", ".join(f"{width:.0f}°" for width in widths), font=small, fill="#333333")
        top += 28
        by_common = counted(name, common)
        if name in ("row", "ring4"):
            pen.text((left + 56, top), "zelenými přímkami: " + " / ".join(str(size) for size in by_common), font=small, fill=COMMON)
            top += 28
        top += 22
    for at in range(0, 40, 14):
        pen.rectangle((left + at, top + 14, left + at + 8, top + 20), fill=COMMON)
    pen.text((left + 56, top), "čtyři přímky ze středu", font=letters, fill="black")
    top += 36
    for text in (said(common), "dělí 1. prstenec na " + " / ".join(str(size) for size in counted("ring1", common)), "a 3. prstenec na " + " / ".join(str(size) for size in counted("ring3", common)) + " naráz;", "řezy obou prstenců jsou od sebe", ", ".join(f"{cuts.apart(a, b):.1f}°" for a, b in zip(own["ring1"], own["ring3"])) + " (první je začátek)."):
        pen.text((left + 56, top), text, font=small, fill="#333333")
        top += 28
    top += 26
    for text in ("Jedna čtveřice přímek, která by dala stejné", "počty na všech čtyřech prstencích, není:", "řada má druhý a třetí řez o 16° a 12° dál,", "4. prstenec má tři čtvrtiny znaků na 224°", "a pět slov s třemi znaky na 136°."):
        pen.text((left, top), text, font=small, fill="#333333")
        top += 28
    target = HERE / "f57v_ctvrtiny_podle_poctu.jpg"
    sheet.save(target, quality=88)
    print("saved", target, sheet.size)
    for name in BANDS:
        print(name, "cuts", [round(angle, 1) for angle in own[name]], "counts by own cuts", counted(name, own[name]), "by the common lines", counted(name, common))
    print("common lines", [round(angle, 1) for angle in common])


if __name__ == "__main__":
    main()
