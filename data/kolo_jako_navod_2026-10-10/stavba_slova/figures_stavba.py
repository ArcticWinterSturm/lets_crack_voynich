"""
Two pictures of the look 'how a word is built', drawn on the scan of the wheel of f57v with our reading over it
(theory_page_figures.overlaid). They draw what looks.py counts; nothing is counted here.

stavba_dva_druhy.jpg       every word of rings 1, 3 and 4 by its kind: with a run of e and no a (blue), with a and
                           no e (red), with both (violet), with neither (grey); the four quarters of the row.
stavba_rada_prochazka.jpg  the row and ring 4 by what a sign does in a word of the text (does not close a word:
                           green; closes one: orange), the four words led by o, l, d, r (magenta) and the three
                           single marks k, x, vo of ring 3 (turquoise).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/figures_stavba.py
"""

from __future__ import annotations

import math

import f57v_reading as reading
import f57v_turntable as turntable
import theory_page_figures as figures
from PIL import Image, ImageDraw, ImageFont
from wheel import OUT, glyphs, pack, run_of_e

RADII = {"ring1": figures.RING_INK["prstenec1"], "row": figures.RING_INK["prstenec2"], "ring3": figures.RING_INK["prstenec3"], "ring4": figures.RING_INK["prstenec4"]}
PANEL = 760
MARGIN = 14
KIND_INK = {"e": "#1e66d0", "a": "#d02020", "ea": "#8a2be2", "-": "#8c8c8c"}
OPEN, CLOSE = "#2e9a3c", "#f08a00"
WALK, MARKS = "#e6007e", "#00a0c6"
NOT_CLOSING = {"o", "d", "k", "f", "p", "t"}
CLOSING = {"l", "r", "m", "y", "s", "aiin", "ar"}


def point(angle: float, radius: float) -> tuple[float, float]:
    return turntable.OUTER + radius * math.sin(math.radians(angle)), turntable.OUTER - radius * math.cos(math.radians(angle))


def band(item: dict, ring: str, ink: str, opacity: float = 0.42, outline: int = 3) -> str:
    inner, outer = RADII[ring]
    span = (item["end"] - item["start"]) % 360
    angles = [item["start"] + span * step / 16 for step in range(17)]
    points = [point(angle, outer + MARGIN) for angle in angles] + [point(angle, inner - MARGIN) for angle in reversed(angles)]
    said = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polygon points="{said}" fill="{ink}" fill-opacity="{opacity}" stroke="{ink}" stroke-width="{outline}"/>'


def ray(angle: float, inner: float, outer: float, ink: str, width: int = 5, dash: str = "") -> str:
    (x1, y1), (x2, y2) = point(angle, inner), point(angle, outer)
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{ink}" stroke-width="{width}"{dash}/>'


def kind_of(word: str) -> str:
    e, a = run_of_e(word) > 0, "a" in glyphs(word)
    return "ea" if e and a else "e" if e else "a" if a else "-"


def sheet(square: Image.Image, title: list[str], rows: list[tuple[str | None, str]]) -> Image.Image:
    side = square.width
    out = Image.new("RGB", (side + PANEL, side), "white")
    out.paste(square, (0, 0))
    pen = ImageDraw.Draw(out)
    big, small = ImageFont.truetype(figures.MONO, 30), ImageFont.truetype(figures.MONO, 21)
    left, top = side + 30, 40
    for line in title:
        pen.text((left, top), line, font=big, fill="black")
        top += 40
    top += 24
    for ink, text in rows:
        if ink:
            pen.rectangle((left, top + 2, left + 34, top + 26), fill=ink)
        for n, line in enumerate(text.split("\n")):
            pen.text((left + (50 if ink else 0), top + n * 27), line, font=small, fill="#222222")
        top += 27 * len(text.split("\n")) + 16
    return out


def main() -> None:
    wheel = pack()
    items = reading.joined(turntable.ring_items())
    scan = Image.open(turntable.SCAN).convert("RGB")
    cx, cy = turntable.CENTRE
    crop = scan.crop((cx - turntable.OUTER, cy - turntable.OUTER, cx + turntable.OUTER, cy + turntable.OUTER))

    shapes = []
    counts = {q: {kind: 0 for kind in KIND_INK} for q in range(4)}
    for ring in ("ring1", "ring3", "ring4"):
        for item in wheel[ring]:
            if item["kind"] != "word":
                continue
            kind = kind_of(item["text"])
            shapes.append(band(item, ring, KIND_INK[kind]))
            if ring != "ring4":
                counts[item["quarter_by_row_angle"]][kind] += 1
    for start in wheel["row_quarter_starts"]:
        shapes.append(ray(start, 480, 1200, "#111111", 5, ' stroke-dasharray="18 10"'))
    square = figures.overlaid(crop, items, shapes).convert("RGB")
    rows = [
        (KIND_INK["e"], "slovo s řadou e a bez a\n(okey, okees, otey, shes)"),
        (KIND_INK["a"], "slovo s a a bez e\n(dal, daiin, okal, daram)"),
        (KIND_INK["ea"], "obojí v jednom slově\n(dkedar, chedaiin, rkedam)"),
        (KIND_INK["-"], "ani jedno (sos, oty, tchor)"),
        (None, "Čárkovaně: hranice čtvrtin řady.\nPrstence 1 a 3 po čtvrtinách řady,\nod čáry začátku po směru hodin:"),
    ]
    for q in range(4):
        c = counts[q]
        total = sum(c.values())
        rows.append((None, f"{q + 1}. čtvrtina: s e {c['e'] + c['ea']} z {total}, s a {c['a'] + c['ea']} z {total}\n   jen e {c['e']}, jen a {c['a']}, obojí {c['ea']}, nic {c['-']}"))
    sheet(square, ["Dva druhy slova", "po čtvrtinách kola"], rows).save(OUT / "stavba_dva_druhy.jpg", quality=88)
    print("stavba_dva_druhy.jpg", {q: counts[q] for q in range(4)})

    shapes = []
    for sign in wheel["row"]:
        text = sign["sign"]
        ink = OPEN if text in NOT_CLOSING else CLOSE if text in ("l", "r", "m", "y") else None
        if ink:
            shapes.append(band({"start": sign["start"] - 0.6, "end": sign["end"] + 0.6}, "row", ink))
    for item in wheel["ring4"][:27] + wheel["ring4"][32:]:
        ink = OPEN if item["text"] in NOT_CLOSING else CLOSE if item["text"] in CLOSING else None
        if ink:
            shapes.append(band(item, "ring4", ink))
    for ring, texts in (("ring3", ("okeeod", "lkeeol", "dkedar")), ("ring1", ("rkedam",))):
        for item in wheel[ring]:
            if item["text"] in texts:
                shapes.append(band(item, ring, WALK, 0.3, 6))
    for item in wheel["ring3"]:
        if item["text"] in ("k", "x", "vo"):
            shapes.append(band(item, "ring3", MARKS, 0.45, 6))
    for sign in wheel["row"][17:21]:
        shapes.append(band({"start": sign["start"] - 0.8, "end": sign["end"] + 0.8}, "row", WALK, 0.0, 7))
    square = figures.overlaid(crop, items, shapes).convert("RGB")
    rows = [
        (OPEN, "znak, který slovo nezavírá\n(o d k f/p t): v řadě na lichých\nmístech 1 3 7 9 11"),
        (CLOSE, "znak, který slovo zavírá\n(l r m na sudých místech 2 4 8;\ny na 15; ve 4. prstenci i s, aiin, ar)"),
        (WALK, "okeeod, lkeeol, dkedar (3. prstenec)\na rkedam (1. prstenec): první znak\njde po řadě o, l, d, r; nad nimi\nv řadě orámované o l d r"),
        (MARKS, "samostatné značky 3. prstence\nk, x, vo: místa 7, 6, 5 řady"),
        (None, "4. prstenec: mezi dvěma zelenými\nstojí vždy aspoň dva jiné znaky\n(o v l r m aiin | d 170 c | f s y l |\n k x l r 171 ar | o r? y | t l s | d y)"),
    ]
    sheet(square, ["Řada: otvírá, zavírá", "a procházka o l d r"], rows).save(OUT / "stavba_rada_prochazka.jpg", quality=88)
    print("stavba_rada_prochazka.jpg")


if __name__ == "__main__":
    main()
