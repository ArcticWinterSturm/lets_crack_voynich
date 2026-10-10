"""
The first line of a paragraph on the wheel f57v: one picture of what was found (key prvni_radek).

Drawn on the scan with our reading (theory_page_figures.overlaid):
  row      places 3 and 15 (d, y: the signs put in front of a line), 7 and 11 (k, t) and 9 (f or p: the signs
           put in front of a paragraph), with the axis of every quarter through place 9
  rings    every item that holds f (pink) or p (green); the words that begin with a tall sign (orange frame);
           the words next to the start bar (yellow frame); the three line signs s d y of ring 4 (blue frame)
Positions are read from the pack of the wheel (isolog/pack.json).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import json
import math
import f57v_reading as reading
import f57v_turntable as turntable
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path

HERE = Path(__file__).resolve().parent
PACK = HERE.parents[1] / "isolog" / "pack.json"
PANEL = 900
RADII = {"ring1": (1090, 1160), "row": (890, 960), "ring3": (700, 750), "ring4": (530, 600)}
LINE, SIDE, F_INK, P_INK, TALL, BAR = "#1e88e5", "#8e24aa", "#d81b60", "#2e7d32", "#fb8c00", "#f9d100"
TALL_WORDS = {("ring1", "pchchy"), ("ring1", "karody"), ("ring3", "tchor"), ("ring3", "kedar"), ("ring4", "teodar")}
BAR_WORDS = {("ring1", 50), ("ring1", 1), ("ring3", 0), ("ring3", 29)}
LINE_SIGNS = {("ring4", 24), ("ring4", 25), ("ring4", 26)}


def main() -> None:
    pack = json.loads(PACK.read_text())
    shapes = []
    for sign in pack["row"]:
        place = sign["place"] + 1
        ink = {3: LINE, 15: LINE, 7: SIDE, 11: SIDE}.get(place) or ({"f": F_INK, "p": P_INK}[sign["sign"]] if place == 9 else None)
        if ink:
            shapes.append(band(sign["start"] - 0.6, sign["end"] + 0.6, 880, 970, ink, 0.45))
        if place == 9:
            a, b = point(sign["middle"], 500), point(sign["middle"], 1200)
            shapes.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{ink}" stroke-width="5" stroke-dasharray="18 12"/>')
    for ring in ("ring1", "ring3", "ring4"):
        inner, outer = RADII[ring]
        for item in pack[ring]:
            if "f" in item["text"] or "p" in item["text"]:
                shapes.append(band(item["start"], item["end"], inner - 14, outer + 14, F_INK if "f" in item["text"] else P_INK, 0.4))
            if (ring, item["text"]) in TALL_WORDS:
                shapes.append(frame(item["start"] - 0.5, item["end"] + 0.5, inner - 24, outer + 24, TALL))
            if (ring, item["index"]) in BAR_WORDS:
                shapes.append(frame(item["start"] - 0.5, item["end"] + 0.5, inner - 24, outer + 24, BAR))
            if (ring, item["index"]) in LINE_SIGNS:
                shapes.append(frame(item["start"] - 0.5, item["end"] + 0.5, inner - 18, outer + 18, LINE))
    shapes.append(frame(311, 323, 1205, 1285, BAR))

    items = reading.joined(turntable.ring_items())
    scan = Image.open(turntable.SCAN).convert("RGB")
    cx, cy = turntable.CENTRE
    square = figures.overlaid(scan.crop((cx - turntable.OUTER, cy - turntable.OUTER, cx + turntable.OUTER, cy + turntable.OUTER)), items, shapes).convert("RGB")
    side = square.width
    sheet = Image.new("RGB", (side + PANEL, side), "white")
    sheet.paste(square, (0, 0))
    pen = ImageDraw.Draw(sheet)
    title, letters, small = ImageFont.truetype(figures.MONO, 30), ImageFont.truetype(figures.MONO, 24), ImageFont.truetype(figures.MONO, 19)
    left, top = side + 30, 40
    pen.text((left, top), "První řádek odstavce na kole", font=title, fill="black")
    top += 70
    for ink, head, rows in (
        (F_INK, "9. místo řady, psané f", ["1. a 2. čtvrtina; položky prstenců s f", "leží jen v téhle půlce (7 ze 7)"]),
        (P_INK, "9. místo řady, psané p", ["3. a 4. čtvrtina; položky s p jen tady", "(2 ze 2); odstavec začíná p 333krát"]),
        (SIDE, "7. a 11. místo: k a t", ["dvě místa od osy; odstavec začíná", "t 172krát, k 78krát"]),
        (LINE, "3. a 15. místo: d a y", ["šest míst od osy; jiný řádek začíná", "d 616krát, y 589krát; modrý rám:", "s d y ve 4. prstenci za sebou"]),
        (TALL, "slova začínající vysokým znakem", ["pchchy, karody, tchor, kedar, teodar:", "všech pět ve 3. čtvrtině, tři na paprsku", "t řady (186°)"]),
        (BAR, "slova u čáry začátku", ["saiin | saly, daro | daiin, dairal:", "d nebo s před slovem na a,", "tedy podoba ze začátku řádku"]),
    ):
        pen.rectangle((left, top + 4, left + 40, top + 34), fill=ink)
        pen.text((left + 58, top), head, font=letters, fill="black")
        for number, row in enumerate(rows):
            pen.text((left + 58, top + 36 + 26 * number), row, font=small, fill="#333333")
        top += 60 + 26 * len(rows)
    top += 10
    for row in (
        "Před lavicí (ch) píše kolo f nebo p:",
        "soefchees, ofchey, pchchy (3 ze 4, tchor ne).",
        "Před e vždy k nebo t (13 ze 13).",
        "První řádky odstavců: 62 % a 0 %,",
        "ostatní řádky: 10 % a 0 %.",
        "",
        "Čárkovaně osa čtvrtiny (9. místo).",
        "p řady stojí nad t slov teodar a oteeody.",
    ):
        pen.text((left, top), row, font=small, fill="black")
        top += 27
    sheet.save(HERE / "prvni_radek_na_kole.jpg", quality=88)
    print("written", HERE / "prvni_radek_na_kole.jpg", sheet.size)


def point(angle: float, radius: float) -> tuple[float, float]:
    return turntable.OUTER + radius * math.sin(math.radians(angle)), turntable.OUTER - radius * math.cos(math.radians(angle))


def outline(start: float, end: float, inner: float, outer: float) -> str:
    span = (end - start) % 360
    angles = [start + span * step / 24 for step in range(25)]
    points = [point(angle, outer) for angle in angles] + [point(angle, inner) for angle in reversed(angles)]
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in points)


def band(start: float, end: float, inner: float, outer: float, ink: str, opacity: float) -> str:
    return f'<polygon points="{outline(start, end, inner, outer)}" fill="{ink}" fill-opacity="{opacity}" stroke="{ink}" stroke-width="3"/>'


def frame(start: float, end: float, inner: float, outer: float, ink: str) -> str:
    return f'<polygon points="{outline(start, end, inner, outer)}" fill="none" stroke="{ink}" stroke-width="9"/>'


if __name__ == "__main__":
    main()
