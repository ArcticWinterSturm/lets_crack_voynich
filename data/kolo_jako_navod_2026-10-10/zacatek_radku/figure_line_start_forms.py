"""
A picture: the words of the wheel of f57v by what stands before them, and whether they begin with a sign the
book puts before the first word of a line (d, y, s, t, p, f).

Drawn   The scan of the wheel with our reading (theory_page_figures.overlaid). Under the readings every word
        of rings 1, 3 and 4 has a band: green when no written mark stands before it and it begins with such a
        sign, grey when no written mark stands before it and it begins otherwise, orange when a written mark
        stands before it (dark edge when it begins with such a sign all the same).
Counted The same counts as checks.py A; printed.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

import math
import f57v_reading as reading
import f57v_turntable as turntable
import theory_page_figures as figures
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from lines import GLYPHS

HERE = Path(__file__).parent
SIGNS = {"d", "y", "s", "t", "p", "f"}
UNWRITTEN = {"v", "x", "172", "vo"}
PANEL = 980
MARGIN = 16
GREEN, GREY, ORANGE, DARK = "#1b9e3a", "#8a8a8a", "#f08c00", "#a33c00"


def point(angle: float, radius: float) -> tuple[float, float]:
    return turntable.OUTER + radius * math.sin(math.radians(angle)), turntable.OUTER - radius * math.cos(math.radians(angle))


def band(start: float, end: float, inner: float, outer: float) -> str:
    span = (end - start) % 360
    angles = [start + span * step / 24 for step in range(25)]
    points = [point(a, outer) for a in angles] + [point(a, inner) for a in reversed(angles)]
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in points)


def main() -> None:
    items = reading.joined(turntable.ring_items())
    shapes, lists = [], {"free line": [], "free other": [], "marked line": [], "marked other": []}
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        ring = items[name]
        inner, outer = figures.RING_INK[name]
        for place, (text, start, end) in enumerate(ring):
            if turntable.is_mark(name, text) or len(GLYPHS.findall(text)) < 2 or text.startswith("@") or (name == "prstenec4" and text == "ar"):
                continue
            before = ring[place - 1][0]
            sign_before = turntable.is_mark(name, before) or before.startswith("@") or (name == "prstenec4" and before == "ar")
            marked = place > 0 and sign_before and before not in UNWRITTEN and not before.startswith("@")
            if name == "prstenec1" and place == 1:
                marked = False
            line = GLYPHS.findall(text)[0] in SIGNS
            key = ("marked" if marked else "free") + (" line" if line else " other")
            lists[key].append(text)
            ink = (GREEN if line else GREY) if not marked else ORANGE
            edge = DARK if marked and line else ink
            shapes.append(f'<polygon points="{band(start, end, inner - MARGIN, outer + MARGIN)}" fill="{ink}" fill-opacity="{0.42 if line or marked else 0.22}" stroke="{edge}" stroke-width="{7 if marked and line else 4}"/>')
    inner, outer = 1250, 1330
    shapes.append(f'<polygon points="{band(turntable.OUTSIDE_ANGLE - 6.5, turntable.OUTSIDE_ANGLE + 4.5, inner, outer)}" fill="{GREEN}" fill-opacity="0.42" stroke="{GREEN}" stroke-width="4"/>')
    lists["free line"].append("dairal")

    scan = Image.open(turntable.SCAN).convert("RGB")
    cx, cy = turntable.CENTRE
    square = figures.overlaid(scan.crop((cx - turntable.OUTER, cy - turntable.OUTER, cx + turntable.OUTER, cy + turntable.OUTER)), items, shapes).convert("RGB")
    side = square.width
    sheet = Image.new("RGB", (side + PANEL, side), "white")
    sheet.paste(square, (0, 0))
    pen = ImageDraw.Draw(sheet)
    title, letters, small = ImageFont.truetype(figures.MONO, 29), ImageFont.truetype(figures.MONO, 23), ImageFont.truetype(figures.MONO, 20)
    left, top = side + 30, 40
    free = len(lists["free line"]) + len(lists["free other"])
    marked = len(lists["marked line"]) + len(lists["marked other"])
    for row in ("Slovo kola bez značky před sebou", "začíná jako první slovo řádku"):
        pen.text((left, top), row, font=title, fill="black")
        top += 38
    top += 22
    rows = [
        (GREEN, f"bez psané značky před sebou, začíná na", f"d, y, s, t, p: {len(lists['free line'])} z {free}", wrapped(lists["free line"])),
        (GREY, "bez psané značky před sebou, začíná jinak:", f"{len(lists['free other'])} z {free}", wrapped(lists["free other"])),
        (ORANGE, "po psané značce:", f"na d, y, s, t, p začínají {len(lists['marked line'])} z {marked}", wrapped(lists["marked line"], "tmavý okraj: ") + wrapped(lists["marked other"], "ostatní: ")),
    ]
    for ink, head, count, words in rows:
        pen.rectangle((left, top + 4, left + 36, top + 32), fill=ink)
        pen.text((left + 52, top), head, font=letters, fill="black")
        pen.text((left + 52, top + 30), count, font=letters, fill="black")
        top += 66
        for line in words:
            pen.text((left + 52, top), line, font=small, fill="#333333")
            top += 26
        top += 22
    for line in (
        "V textu knihy začíná na d, y, s, t, p:",
        "  první slovo řádku     56 %",
        "  slovo uvnitř řádku    17 %",
        "  kruhové texty jinde   18 %",
        "",
        "Příklad: otey dshdy (1. prstenec, 117° a 127°)",
        "  před dshdy nestojí značka",
        "  dshdy = d + shdy; shdy je slovo textu",
        "  slovo na sh dostane na začátku řádku d",
        "  (41 % prvních slov řádku na sh; uvnitř",
        "  řádku po -y nedostane nic v 93 %)",
        "",
        "Značka, kterou kniha nepíše (v, x, 172, vo),",
        "a čára začátku se počítají jako nic.",
    ):
        pen.text((left, top), line, font=small, fill="black")
        top += 27
    sheet.save(HERE / "f57v_slova_jako_zacatky_radku.jpg", quality=88)
    for key, words in lists.items():
        print(f"{key}: {len(words)}: {' '.join(words)}")
    print("picture", sheet.size)


def wrapped(words: list[str], lead: str = "", width: int = 58) -> list[str]:
    out, line = [], lead
    for word in words:
        if len(line) + len(word) + 1 > width:
            out.append(line)
            line = " " * len(lead)
        line += word + " "
    return out + ([line] if line.strip() else [])


main()
