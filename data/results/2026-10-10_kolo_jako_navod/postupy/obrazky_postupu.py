"""
Two pictures of the hand runs of the four procedures of use, for the lines f66r.50 and f66r.51.

postupy_na_kole.jpg       the wheel of f57v on the scan with our reading (theory_page_figures.overlaid): where the
                          finger is in each procedure when the two lines are written
postupy_radky_50_51.jpg   the top of the leaf f66r with its reading (images/teorie/f66r_sken_s_prepisem.jpg) and
                          under it every word of the two lines taken apart: what stands before it, the start it
                          gets, the body, the number of curves, the tall sign

Nothing is measured here; the numbers in the legends are copied from the run files of this folder and from the
reports of the seven agents. Nothing is changed in the repository; the pictures are written next to this script.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import f57v_reading as reading
import f57v_turntable as turntable
import theory_page_figures as figures
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
PACK = HERE.parent.parent / "isolog" / "pack.json"
LEAF = Path("../images/teorie/f66r_sken_s_prepisem.jpg")
PANEL = 860
GLUE = "#2e7d32"
STATE = "#1b5e20"
RULER = "#1565c0"
CLOSING = "#c62828"
COUNT = "#ef6c00"
ADDRESS = "#7b1fa2"
RING = {"ring1": "prstenec1", "row": "prstenec2", "ring3": "prstenec3", "ring4": "prstenec4"}
GLUED = (("ring3", None, 0), ("ring3", 0, 1), ("ring3", 1, 2), ("ring3", 27, 28), ("ring1", 0, 1), ("ring1", 39, 40), ("ring1", 40, 41))
SEAM_WORDS = (1, 16, 27, 38)
SERIES = {2: 3, 3: 3, 6: 2, 9: 2, 10: 1, 12: 0, 15: 3, 17: 3, 19: 2, 21: 2, 23: 1, 24: 0}
TOP = (0, 60, 2380, 470)
ROWS = (
    ("pdaiin", "nic (začátek odstavce)", "p + d", "aiin", "0", "-"),
    ("oteedy", "-n", "o", "teedy", "2", "t"),
    ("opchedy", "-y", "o", "pchedy", "3", "p"),
    ("", "", "", "", "", ""),
    ("sair", "nic (začátek řádku)", "s", "air", "0", "-"),
    ("shekey", "-r", "nic", "shekey", "4", "k"),
    ("qokeedar", "-y", "qo", "keedar", "2", "k"),
    ("okal", "-r", "o", "kal", "0", "k"),
    ("okedy", "-l", "o", "kedy", "1", "k"),
    ("qokeedy", "-y", "qo", "keedy", "2", "k"),
    ("qokal", "-y", "qo", "kal", "0", "k"),
    ("okedy", "-l", "o", "kedy", "1", "k"),
    ("qokshd", "-y", "qo", "kshd", "2", "k"),
)


def main() -> None:
    pack = json.loads(PACK.read_text())
    on_wheel(pack)
    on_leaf()


def on_wheel(pack: dict) -> None:
    items = reading.joined(turntable.ring_items())
    scan = Image.open(turntable.SCAN).convert("RGB")
    cx, cy = turntable.CENTRE
    square = scan.crop((cx - turntable.OUTER, cy - turntable.OUTER, cx + turntable.OUTER, cy + turntable.OUTER))
    shapes = []

    for sign in pack["row"]:
        place = sign["place"] + 1
        if place in (15, 16, 17, 9):
            shapes.append(boxed("row", sign, CLOSING, fill=0.0, width=4, dash="10 6"))
    for index in SEAM_WORDS:
        shapes.append(boxed("ring1", pack["ring1"][index], CLOSING, fill=0.22, width=5))

    for ring, before, word in GLUED:
        shapes.append(boxed(ring, pack[ring][word], GLUE, fill=0.38, width=5))
        if before is not None:
            shapes.append(boxed(ring, pack[ring][before], STATE, fill=0.0, width=5, dash="4 6"))

    for index, count in SERIES.items():
        x, y = point(pack["ring3"][index]["middle"], 652)
        shapes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="25" fill="white" stroke="{COUNT}" stroke-width="5"/>')
        shapes.append(f'<text x="{x:.1f}" y="{y + 13:.1f}" font-size="40" font-family="DejaVu Sans Mono" font-weight="bold" text-anchor="middle" fill="{COUNT}">{count}</text>')

    shapes.append(arc(pack["ring3"][0]["start"] - 2, pack["ring3"][6]["end"] + 1, 792, ADDRESS))
    shapes.append(arc(pack["ring1"][39]["start"] - 1, pack["ring1"][50]["end"], 1210, ADDRESS))

    signs = {(sign["quarter"], sign["place"]): sign for sign in pack["row"]}
    shapes.append(boxed("row", signs[(3, 0)], ADDRESS, fill=0.4, width=5))
    shapes.append(boxed("row", signs[(3, 14)], RULER, fill=0.45, width=5))
    shapes.append(boxed("row", signs[(0, 0)], RULER, fill=0.45, width=5))
    shapes.append(pointer(signs[(3, 14)]["middle"], signs[(0, 0)]["middle"], 1000, RULER))

    picture = figures.overlaid(square, items, shapes)
    rows = [
        ("Čtyři postupy: kde je prst,", "title", None),
        ("když se píšou řádky f66r.50 a 51", "title", None),
        ("", "gap", None),
        ("1. Lepič krajů (kolo stojí)", "head", GLUE),
        ("zeleně plně: slovo, jehož začátek je", "text", None),
        ("vzor; čárkovaně: konec, po kterém stojí.", "text", None),
        ("čára > daiin (d), daiin > otey (o),", "text", None),
        ("otey > ofchey (o), aiin > otal (o):", "text", None),
        ("pdaiin oteedy opchedy.", "text", None),
        ("v > saly (s), qokar > okal (o),", "text", None),
        ("okal > okal (o): sair, okal, okedy.", "text", None),
        ("Čtyři qo řádku 51 záznam nemají.", "text", None),
        ("", "gap", None),
        ("2. Řada jako pravítko hranic", "head", RULER),
        ("modře: místo řady, kde stojí ukazatel:", "text", None),
        ("y před řádkem 50, o před řádkem 51", "text", None),
        ("(o tři místa dál, přes čáru).", "text", None),
        ("červeně čárkovaně: místa 15 až 17 a 9;", "text", None),
        ("jen na řádcích s jejich znakem končí", "text", None),
        ("řádek zavřeným tvarem: f66r a f49v", "text", None),
        ("11 z 27, s jiným znakem 0 z 31.", "text", None),
        ("červeně plně: slova 1. prstence na", "text", None),
        ("švech řady (saly, rkedam, dkals, daram).", "text", None),
        ("", "gap", None),
        ("3. Počítadlo (prst jde po slovech)", "head", COUNT),
        ("oranžové číslo: obloučky slova 3. prstence", "text", None),
        ("(e jeden, lavice dva): 3 3 2 2 1 0 dvakrát.", "text", None),
        ("Řádek 51 tiká 0 1 2, 0 1 2, řádek 54", "text", None),
        ("2 1 1 0, 3 2 1 0; celý list ne.", "text", None),
        ("", "gap", None),
        ("4. Adresa (znak říká místo kola)", "head", ADDRESS),
        ("fialový oblouk u 3. prstence: úsek od čáry,", "text", None),
        ("který nese řádek 50 (za y čtvrté kopie).", "text", None),
        ("fialový oblouk u 1. prstence: čtvrtá", "text", None),
        ("čtvrtina mezi o (fialově) a y čtvrté kopie", "text", None),
        ("řady, slovník řádku 51 (celé jen okal).", "text", None),
        ("Přes všech 32 řádků znak adresou není:", "text", None),
        ("do 12 stupňů 7 řádků z 21, znaky rozdané", "text", None),
        ("znovu dají 6,9.", "text", None),
    ]
    save(picture, rows, "postupy_na_kole.jpg")


def on_leaf() -> None:
    leaf = Image.open(LEAF).convert("RGB").crop(TOP)
    width = 2380
    title, letters = ImageFont.truetype(figures.MONO, 34), ImageFont.truetype(figures.MONO, 30)
    line = 44
    height = leaf.size[1] + 70 + line * (len(ROWS) + 8)
    sheet = Image.new("RGB", (width, height), "white")
    sheet.paste(leaf, (0, 0))
    pen = ImageDraw.Draw(sheet)
    top = leaf.size[1] + 24
    pen.text((40, top), "Začátek řádku f66r.50 a řádek f66r.51 slovo po slovu", font=title, fill="black")
    top += 58
    columns = ((40, "slovo"), (300, "co stojí před ním"), (800, "začátek"), (1040, "tělo"), (1300, "obloučků"), (1540, "vysoký znak"))
    for left, name in columns:
        pen.text((left, top), name, font=letters, fill="#444444")
    top += line
    pen.line((40, top - 6, width - 40, top - 6), fill="#888888", width=2)
    for row in ROWS:
        if not row[0]:
            top += line // 2
            continue
        inks = ("black", "#444444", GLUE, "black", COUNT, "black")
        for (left, _), text, ink in zip(columns, row, inks):
            pen.text((left, top), text, font=letters, fill=ink)
        top += line
    top += 14
    notes = (
        "Začátek (zeleně) dává tabulka švu: po -n a po -r před vysokým znakem o, po -y qo, před lavicí nic; na začátku řádku s nebo d.",
        "Bez začátků zbude: aiin teedy pchedy | air shekey keedar kal kedy keedy kal kedy kshd.",
        "Obloučky (oranžově; e jeden, lavice dva): řádek 51 jde od třetího slova 2, 0, 1, 2, 0, 1, 2 a vysoký znak je osmkrát k.",
        "Znak před řádkem 50 je y (15. místo řady) a řádek končí okedals; před řádkem 51 je o (1. místo) a konec zavřený není.",
    )
    for note in notes:
        pen.text((40, top), note, font=ImageFont.truetype(figures.MONO, 26), fill="black")
        top += 38
    sheet.crop((0, 0, width, top + 20)).save(HERE / "postupy_radky_50_51.jpg", quality=88)
    print(f"postupy_radky_50_51.jpg: {width} x {top + 20}")


def boxed(ring: str, item: dict, ink: str, fill: float, width: int, dash: str = "") -> str:
    inner, outer = figures.RING_INK[RING[ring]]
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polygon points="{said(band(item["start"], item["end"], inner - 22, outer + 30))}" fill="{ink}" fill-opacity="{fill}" stroke="{ink}" stroke-width="{width}"{dashes}/>'


def arc(start: float, end: float, radius: float, ink: str) -> str:
    span = (end - start) % 360
    points = [point(start + span * step / 60, radius) for step in range(61)]
    return f'<polyline points="{said(points)}" fill="none" stroke="{ink}" stroke-width="12" stroke-opacity="0.85" stroke-linecap="round"/>'


def pointer(start: float, end: float, radius: float, ink: str) -> str:
    span = (end - start) % 360
    points = [point(start + span * step / 20, radius) for step in range(21)]
    tip_x, tip_y = points[-1]
    back_x, back_y = point(end - 2.2, radius + 22)
    side_x, side_y = point(end - 2.2, radius - 22)
    return (
        f'<polyline points="{said(points)}" fill="none" stroke="{ink}" stroke-width="7"/>'
        f'<polygon points="{tip_x:.1f},{tip_y:.1f} {back_x:.1f},{back_y:.1f} {side_x:.1f},{side_y:.1f}" fill="{ink}"/>'
    )


def band(start: float, end: float, inner: float, outer: float) -> list[tuple[float, float]]:
    span = (end - start) % 360
    angles = [start + span * step / 24 for step in range(25)]
    return [point(angle, outer) for angle in angles] + [point(angle, inner) for angle in reversed(angles)]


def point(angle: float, radius: float) -> tuple[float, float]:
    return turntable.OUTER + radius * math.sin(math.radians(angle)), turntable.OUTER - radius * math.cos(math.radians(angle))


def said(points: list[tuple[float, float]]) -> str:
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in points)


def save(picture: Image.Image, rows: list[tuple[str, str, str | None]], name: str) -> None:
    side = picture.size[0]
    sheet = Image.new("RGB", (side + PANEL, side), "white")
    sheet.paste(picture, (0, 0))
    pen = ImageDraw.Draw(sheet)
    title, letters = ImageFont.truetype(figures.MONO, 30), ImageFont.truetype(figures.MONO, 25)
    left, top = side + 30, 46
    for text, kind, ink in rows:
        if kind == "gap":
            top += 20
            continue

        if kind == "title":
            pen.text((left, top), text, font=title, fill="black")
            top += 42
            continue

        if kind == "head":
            pen.rectangle((left, top + 4, left + 26, top + 30), fill=ink)
            pen.text((left + 40, top), text, font=letters, fill="black")
            top += 40
            continue

        pen.text((left, top), text, font=letters, fill="black")
        top += 35
    sheet.save(HERE / name, quality=88)
    print(f"{name}: {sheet.size[0]} x {sheet.size[1]}")


if __name__ == "__main__":
    main()
