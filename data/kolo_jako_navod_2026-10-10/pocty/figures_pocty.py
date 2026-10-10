"""
Four pictures of the counts on the wheel of f57v, on the scan with our reading (theory_page_figures.overlaid).

pocty_schody.jpg        ring 3: the two series of six words, the count of curves written at every word
pocty_po_znackach.jpg   rings 1 and 3: words with a loose run of two or three e, and the marks before them
pocty_poloha_064.jpg    the inner disc (ring 3, ring 4, centre) turned 64.0 degrees clockwise, rays of 171
pocty_poloha_157.jpg    the same turned 157.1 degrees

Curves of a word: e is one, a bench (ch, sh) two. Nothing is changed in the repository; the pictures are written
next to this script. Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import json
import math
import re
from pathlib import Path

import f57v_reading as reading
import f57v_turntable as turntable
import theory_page_figures as figures
from PIL import Image, ImageDraw, ImageFont

from curves import curves

HERE = Path(__file__).parent
PACK = HERE.parent.parent / "isolog" / "pack.json"
PANEL = 760
COUNT_INK = {3: "#b71c1c", 2: "#ef6c00", 1: "#f9c80e", 0: "#78909c"}
SERIES = ((2, 3, 6, 9, 10, 12), (15, 17, 19, 21, 23, 24))
DISC = 827
PLACES = ((64.0, "064"), (157.1, "157"))
ON_RAYS = {
    64.0: ("okey / otey", "otey / dkedar", "okeey / eeety", "o k / tedar"),
    157.1: ("okey / dal", "otey / otey", "okeey / lkeeol", "o k / k"),
}


def main() -> None:
    pack = json.loads(PACK.read_text())
    items = reading.joined(turntable.ring_items())
    scan = Image.open(turntable.SCAN).convert("RGB")
    cx, cy = turntable.CENTRE
    square = scan.crop((cx - turntable.OUTER, cy - turntable.OUTER, cx + turntable.OUTER, cy + turntable.OUTER))

    stairs(pack, square, items)
    after_marks(pack, square, items)
    plain = figures.overlaid(square, items, [])
    for turn, name in PLACES:
        place(pack, plain, turn, name)


def stairs(pack: dict, square: Image.Image, items: dict) -> None:
    shapes = []
    inner, outer = figures.RING_INK["prstenec3"]
    for number, series in enumerate(SERIES):
        for index in series:
            item = pack["ring3"][index]
            count = curves(item["text"])
            dash = ' stroke-dasharray="14 8"' if number else ""
            shapes.append(f'<polygon points="{said(band(item["start"], item["end"], inner - 22, outer + 30))}" fill="{COUNT_INK[count]}" fill-opacity="0.42" stroke="{COUNT_INK[count]}" stroke-width="5"{dash}/>')
            x, y = point(item["middle"], 652)
            shapes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="27" fill="white" stroke="{COUNT_INK[count]}" stroke-width="5"/>')
            shapes.append(f'<text x="{x:.1f}" y="{y + 14:.1f}" font-size="42" font-family="DejaVu Sans Mono" font-weight="bold" text-anchor="middle" fill="black">{count}</text>')
    picture = figures.overlaid(square, items, shapes)

    rows = [
        ("Třetí prstenec říká tutéž řadu", "title"),
        ("šesti slov dvakrát", "title"),
        ("", "gap"),
        ("Číslo je počet obloučků ve slově:", "text"),
        ("e je jeden, lavice (ch, sh) dva.", "text"),
        ("Po směru hodin jde 3 3 2 2 1 0.", "text"),
        ("", "gap"),
        ("plná čára        čárkovaná čára", "head"),
        ("první řada       druhá řada", "head"),
        ("ofchey   3       chedaiin 3", 3),
        ("shes     3       eeety    3", 3),
        ("okeeod   2       deeodal  2", 2),
        ("lkeeol   2       tchor    2", 2),
        ("dkedar   1       tedar    1", 1),
        ("aros     0       dal      0", 0),
        ("", "gap"),
        ("První řada má vysoký znak k (a f),", "text"),
        ("druhá t. Slovo, které přepis čte", "text"),
        ("kedar (na obrázku tak popsané), má na", "text"),
        ("skenu dvě smyčky jako tchor: tedar.", "text"),
        ("", "gap"),
        ("Mimo řady: daiin 0, otey 1 na začátku,", "text"),
        ("daiin aiin otal daro (0) na konci.", "text"),
        ("", "gap"),
        ("Na skenu nejisté: eeety má před třemi", "text"),
        ("obloučky čtvrtý bledý; lkeeol má", "text"),
        ("možná tři.", "text"),
    ]
    save(picture, rows, "pocty_schody.jpg")


def after_marks(pack: dict, square: Image.Image, items: dict) -> None:
    shapes = []
    long_after_marks = single = 0
    listed = []
    for ring, name in (("ring1", "prstenec1"), ("ring3", "prstenec3")):
        inner, outer = figures.RING_INK[name]
        found = pack[ring]
        for index, item in enumerate(found):
            if item["kind"] != "word":
                continue
            run = max((len(part) for part in re.findall(r"e+", item["text"])), default=0)
            if run >= 2:
                shapes.append(f'<polygon points="{said(band(item["start"], item["end"], inner - 22, outer + 30))}" fill="#d81b60" fill-opacity="0.45" stroke="#d81b60" stroke-width="5"/>')
                before = index - 1
                marks = []
                while found[before]["kind"] == "mark":
                    marks.append(found[before])
                    before -= 1
                if marks:
                    long_after_marks += 1
                    shapes.append(f'<polygon points="{said(band(marks[-1]["start"], marks[0]["end"], inner - 22, outer + 30))}" fill="#2e7d32" fill-opacity="0.45" stroke="#2e7d32" stroke-width="5"/>')
                listed.append((" ".join(mark["text"] for mark in reversed(marks)) or "(slovo)", item["text"]))
            elif run == 1:
                single += 1
                shapes.append(f'<polygon points="{said(band(item["start"], item["end"], inner - 22, outer + 30))}" fill="none" stroke="#1e88e5" stroke-width="5"/>')
    picture = figures.overlaid(square, items, shapes)
    rows = [
        ("Volný běh ee nebo eee stojí", "title"),
        ("v prstencích 1 a 3 jen po značkách", "title"),
        ("", "gap"),
        ("růžově: slovo s ee nebo eee", "text"),
        ("zeleně: skupina značek před ním", "text"),
        ("modrý obrys: slovo s jedním e", "text"),
        ("", "gap"),
        ("značky          slovo", "head"),
    ]
    rows += [(f"{marks:<15} {word}", "text") for marks, word in listed]
    rows += [
        ("", "gap"),
        (f"Po značkách stojí {long_after_marks} z {len(listed)} slov s ee/eee.", "text"),
        ("Slov s jedním e je 13, po značkách 5:", "text"),
        ("rkedam, shkeal, sher, chedaiin, kedar.", "text"),
        ("Po značkách stojí 20 ze 48 slov", "text"),
        ("obou prstenců.", "text"),
        ("", "gap"),
        ("Po dvojici značek má slovo ee nebo ii", "text"),
        ("u 8 dvojic z 11; ne u l m sos,", "text"),
        ("f o rkedam, o k sher.", "text"),
    ]
    save(picture, rows, "pocty_po_znackach.jpg")


def place(pack: dict, plain: Image.Image, turn: float, name: str) -> None:
    size = plain.size[0]
    scale = size / (2 * turntable.OUTER)
    radius = round(DISC * scale)
    middle = size // 2
    disc = plain.crop((middle - radius, middle - radius, middle + radius, middle + radius)).rotate(-turn, resample=Image.BICUBIC)
    mask = Image.new("L", disc.size, 0)
    ImageDraw.Draw(mask).ellipse((0, 0, disc.size[0] - 1, disc.size[1] - 1), fill=255)
    picture = plain.copy()
    picture.paste(disc, (middle - radius, middle - radius), mask)
    pen = ImageDraw.Draw(picture)
    pen.ellipse((middle - radius, middle - radius, middle + radius, middle + radius), outline="#ff8c00", width=4)
    font = ImageFont.truetype(figures.MONO, 26)
    for number, sign in enumerate(item for item in pack["row"] if item["sign"] == "171"):
        angle = math.radians(sign["middle"])
        start = (middle + 520 * scale * math.sin(angle), middle - 520 * scale * math.cos(angle))
        end = (middle + 1215 * scale * math.sin(angle), middle - 1215 * scale * math.cos(angle))
        pen.line([start, end], fill="#d81b60", width=4)
        at = (middle + 1290 * scale * math.sin(angle), middle - 1290 * scale * math.cos(angle))
        pen.text(at, str(number + 1), font=font, fill="#d81b60", anchor="mm", stroke_width=3, stroke_fill="white")

    rows = [
        (f"Vnitřní kotouč otočený o {str(turn).replace('.', ',')}°", "title"),
        ("po směru hodin", "title"),
        ("", "gap"),
        ("Oranžová kružnice je řez mezi kotouči:", "text"),
        ("uvnitř prstence 3 a 4 se středem,", "text"),
        ("vně řada a prstenec 1.", "text"),
        ("Zobáček v, kterým končí 3. prstenec,", "text"),
        ("stojí pod 169v řady.", "text"),
        ("", "gap"),
        ("Růžové paprsky jdou znakem 171 řady.", "text"),
        ("Na nich: 1. prstenec / 3. prstenec", "head"),
    ]
    rows += [(f"{number + 1}  {said_pair}", "text") for number, said_pair in enumerate(ON_RAYS[turn])]
    if turn < 100:
        rows += [("", "gap"), ("Na všech čtyřech stojí proti sobě", "text"), ("slovo s k a slovo s t.", "text"), ("Počty: 1/1, 1/1, 2/3, 0/1.", "text")]
    else:
        rows += [
            ("", "gap"),
            ("Na třech stojí proti sobě tentýž", "text"),
            ("vysoký znak a tentýž počet (1/1, 2/2).", "text"),
            ("V téhle poloze stojí začátek", "text"),
            ("3. prstence daiin otey pod daiir otey", "text"),
            ("1. prstence, a značky pod značkami:", "text"),
            ("o d pod a r, s y pod d o l, k pod k,", "text"),
            ("x pod v, vo pod vs ar.", "text"),
        ]
    save(picture, rows, f"pocty_poloha_{name}.jpg")


def save(picture: Image.Image, rows: list[tuple[str, object]], name: str) -> None:
    side = picture.size[0]
    sheet = Image.new("RGB", (side + PANEL, side), "white")
    sheet.paste(picture, (0, 0))
    pen = ImageDraw.Draw(sheet)
    title, letters = ImageFont.truetype(figures.MONO, 29), ImageFont.truetype(figures.MONO, 25)
    left, top = side + 30, 46
    for text, kind in rows:
        if kind == "gap":
            top += 22
            continue
        if kind == "title":
            pen.text((left, top), text, font=title, fill="black")
            top += 40
            continue
        if isinstance(kind, int):
            pen.rectangle((left, top + 4, left + 26, top + 30), fill=COUNT_INK[kind])
            pen.text((left + 40, top), text, font=letters, fill="black")
        else:
            pen.text((left + (40 if kind == "head" and "řada" in text or "čára" in text else 0), top), text, font=letters, fill="#444444" if kind == "head" else "black")
        top += 36
    sheet.save(HERE / name, quality=88)
    print(f"{name}: {sheet.size[0]} x {sheet.size[1]}")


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
