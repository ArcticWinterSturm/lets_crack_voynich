"""
A picture for the remainder of the seam on the wheel of f57v: every word of rings 1, 3 and 4 that carries a tall
sign right after its start, coloured by what stands before the tall sign, and the four cuts of the row.

Drawn     The scan of the wheel with our reading over every item (theory_page_figures.overlaid). Under the
          readings the ink of every such word is coloured: o before the tall sign, nothing before it, one of
          d r l qo before it, y before it. The cuts of the row (the middle of the gap between 172 and o) are
          drawn as rays through all rings.
Beside    The counts of tall_words.py and dealt_anew.py in words; nothing is counted here.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import math
import re
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path

OUT = Path(__file__).parent / "f57v_vysoky_znak_a_zacatek.jpg"
GLYPHS = re.compile(r"ckh|cth|cph|cfh|ch|sh|i+|.")
TALL = {"k", "t", "p", "f"}
PANEL = 980
MARGIN = 20
CUTS = (304.3, 44.7, 134.1, 219.1)
INKS = {"o": "#1e88e5", "nic": "#fb8c00", "odd": "#d81b60", "y": "#43a047"}
WORD_RINGS = ("prstenec1", "prstenec3", "prstenec4")


def main() -> None:
    items = reading.joined(turntable.ring_items())
    wheel = virtual.Wheel(items)
    shapes = []
    found: dict[str, list[str]] = {kind: [] for kind in INKS}
    for name in WORD_RINGS:
        for item in wheel.standing(name):
            kind = kind_of(item.text)
            if kind is None:
                continue

            inner, outer = figures.RING_INK[name]
            shapes.append(f'<polygon points="{said(band(item.start, item.end, inner - MARGIN, outer + MARGIN))}" fill="{INKS[kind]}" fill-opacity="0.38" stroke="{INKS[kind]}" stroke-width="5"/>')
            found[kind].append(item.text)
    for cut in CUTS:
        (x1, y1), (x2, y2) = point(cut, 500), point(cut, 1215)
        shapes.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="black" stroke-width="5" stroke-dasharray="18 10"/>')

    scan = Image.open(turntable.SCAN).convert("RGB")
    cx, cy = turntable.CENTRE
    square = figures.overlaid(scan.crop((cx - turntable.OUTER, cy - turntable.OUTER, cx + turntable.OUTER, cy + turntable.OUTER)), items, shapes).convert("RGB")

    side = square.width
    sheet = Image.new("RGB", (side + PANEL, side), "white")
    sheet.paste(square, (0, 0))
    pen = ImageDraw.Draw(sheet)
    title, letters, small = ImageFont.truetype(figures.MONO, 30), ImageFont.truetype(figures.MONO, 25), ImageFont.truetype(figures.MONO, 20)
    left, top = side + 36, 48
    pen.text((left, top), "Slovo s vysokým znakem:", font=title, fill="black")
    pen.text((left, top + 38), "co stojí před ním", font=title, fill="black")
    top += 120
    told = {
        "o": ("o před vysokým znakem", ["tabulka švu z kruhů knihy:", "sedí 14 slov ze 14", "tabulka z odstavců: 11 ze 14"]),
        "nic": ("nic (holý vysoký znak)", ["všech 5 ve třetí čtvrtině řady", "(slova rozdaná znovu: 9 z 5000)", "tři nad sebou pod t řady"]),
        "odd": ("d, r, l nebo qo", ["1. prstenec: jsou to právě tři první", "slova nad novou kopií řady", "(rozdaná znovu: 4 z 20000)"]),
        "y": ("y", ["jedno slovo, pod t druhé čtvrtiny"]),
    }
    for kind, (head, lines) in told.items():
        pen.rectangle((left, top + 4, left + 40, top + 36), fill=INKS[kind])
        pen.text((left + 58, top), f"{head}: {len(found[kind])}", font=letters, fill="black")
        words = ", ".join(found[kind])
        row = top + 38
        for piece in wrapped(words, 58):
            pen.text((left + 58, row), piece, font=small, fill="#333333")
            row += 26
        for line in lines:
            pen.text((left + 58, row), line, font=small, fill="#7a0000")
            row += 26
        top = row + 26
    pen.line((left, top + 14, left + 40, top + 14), fill="black", width=4)
    pen.text((left + 58, top), "řez řady: mezi 172 a o", font=letters, fill="black")
    pen.text((left + 58, top + 34), "304°, 45°, 134°, 219°", font=small, fill="#333333")
    sheet.save(OUT, quality=88)
    print(OUT, sheet.size)
    for kind, words in found.items():
        print(kind, len(words), words)


def kind_of(text: str) -> str | None:
    """
    What stands before the tall sign when the word is a start (nothing, o, qo, y, d, r, l) and then a tall sign.
    """
    word = GLYPHS.findall(text)
    if len(word) < 3:
        return None

    for place in range(min(3, len(word))):
        if word[place] in TALL:
            head = "".join(word[:place])
            return {"": "nic", "o": "o", "y": "y", "qo": "odd", "d": "odd", "r": "odd", "l": "odd"}.get(head)
    return None


def wrapped(text: str, width: int) -> list[str]:
    out, line = [], ""
    for word in text.split():
        if len(line) + len(word) + 1 > width:
            out.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    return out + [line] if line else out


def band(start: float, end: float, inner: float, outer: float) -> list[tuple[float, float]]:
    span = (end - start) % 360
    angles = [start + span * step / 24 for step in range(25)]
    return [point(angle, outer) for angle in angles] + [point(angle, inner) for angle in reversed(angles)]


def point(angle: float, radius: float) -> tuple[float, float]:
    return turntable.OUTER + radius * math.sin(math.radians(angle)), turntable.OUTER - radius * math.cos(math.radians(angle))


def said(points: list[tuple[float, float]]) -> str:
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in points)


if __name__ == "__main__":
    main()
