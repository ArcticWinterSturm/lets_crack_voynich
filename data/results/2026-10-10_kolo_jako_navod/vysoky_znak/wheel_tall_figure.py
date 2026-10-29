"""
The picture of the tall signs of the wheel of f57v: the scan with our reading (theory_page_figures.overlaid),
every tall sign marked: a circle for a sign with two legs (k, t), a square for one leg (f, p); blue for one
loop (k, f), red for two (t, p); a dashed mark where k is forced (after l, r, d, sh, qo, or first after a word
ending in l). Along every band the arc that holds its two-loop signs is drawn red and the arc of its free
one-loop signs blue.

The places are those of wheel_tall.py (legs of the signs read off enlarged cut-outs).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import wheel_tall
import f57v_turntable as wheel
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path
from f57v_reading import joined

HERE = Path(__file__).parent
ONE = "#1565c0"
TWO = "#d32f2f"
SIZE = 1800
PANEL = 760
MARK = {"ring1": 1132, "ring3": 738, "ring4": 572, "row": 925, "arcs": None, "spokes": None}
CENTRE_PLACES = {"otodaram": 470, "oparairdly": 482, "olkeedal": 402, "otardaly": 262, "arkaldy": 160, "okeely": 142, "ocfhor": 118, "okear": 258}
ARCS = (
    (1066, 90.0, 171.0, TWO), (1066, 202.0, 67.0, ONE),
    (868, 173.0, 257.0, TWO), (868, 348.0, 87.0, ONE),
    (676, 136.0, 323.0, TWO), (676, 331.0, 128.0, ONE),
    (512, 119.0, 257.0, TWO), (512, 13.0, 49.0, ONE),
)
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
PLAIN = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
LEGEND = (
    ("title", "Vysoké znaky kola: jedna smyčka, nebo dvě"),
    ("text", "Kroužek: znak se dvěma nohama (k, t)."),
    ("text", "Čtvereček: znak s jednou nohou (f, p)."),
    ("one", "modře: jedna smyčka (k, f)"),
    ("two", "červeně: dvě smyčky (t, p)"),
    ("text", "Čárkovaně: k stojí po l, r, d, sh, qo"),
    ("text", "nebo jako první po slově na -l;"),
    ("text", "tam kolo píše vždy k (10 z 10)."),
    ("gap", ""),
    ("title", "Oblouky u vnitřního okraje pásu"),
    ("text", "červený: od prvního do posledního"),
    ("text", "znaku se dvěma smyčkami;"),
    ("text", "modrý: volné znaky s jednou smyčkou."),
    ("gap", ""),
    ("text", "1. prstenec: dvě smyčky jen 92° až 169°"),
    ("text", "  (yty, otey, oty, pchchy, opaiin);"),
    ("text", "  uvnitř jen dkals, k po d."),
    ("text", "3. prstenec: jedna smyčka 333° až 126°,"),
    ("text", "  dvě smyčky 138° až 321°; bez výjimky."),
    ("text", "  Slovo na 207° až 220° čtu tedar,"),
    ("text", "  přepis má kedar."),
    ("text", "4. prstenec: dvě smyčky 121° až 254°;"),
    ("text", "  uvnitř sheky s k."),
    ("text", "Řada, 9. místo: f, f, p, p."),
    ("text", "Střed: oblouky t, p, (k po l), t;"),
    ("text", "  paprsky k, k a f v lavici."),
    ("gap", ""),
    ("text", "Volných znaků 40, v oblouku svého"),
    ("text", "druhu 39; mimo stojí sheky."),
)


def main() -> None:
    plain = wheel.ring_items()
    items = joined(plain)
    items["prstenec3"] = [("tedar" if text == "kedar" else text, start, end) for text, start, end in items["prstenec3"]]
    shapes = [arc(radius, start, end, colour) for radius, start, end, colour in ARCS]
    import json

    pack = json.loads(wheel_tall.PACK.read_text())
    pack["ring3"][23]["text"] = "tedar"
    signs = [wheel_tall.described(pack, *sign) for sign in wheel_tall.SIGNS]
    signs += [{"band": "row", "item": item["sign"], "kind": item["sign"], "angle": item["middle"], "state": "free"} for item in pack["row"] if item["sign"] in ("k", "t", "f", "p")]
    for sign in signs:
        radius = MARK[sign["band"]] or CENTRE_PLACES[sign["item"]]
        shapes.append(mark(radius, sign["angle"], sign["kind"], sign["state"] != "free", small=sign["band"] in ("arcs", "spokes")))

    scan = Image.open(wheel.SCAN).convert("RGB")
    cx, cy = wheel.CENTRE
    picture = figures.overlaid(scan.crop((cx - wheel.OUTER, cy - wheel.OUTER, cx + wheel.OUTER, cy + wheel.OUTER)), items, shapes, SIZE)
    out = Image.new("RGB", (SIZE + PANEL, SIZE), "white")
    out.paste(picture, (0, 0))
    pen = ImageDraw.Draw(out)
    down = 40
    for kind, text in LEGEND:
        if kind == "gap":
            down += 18
            continue

        font = ImageFont.truetype(BOLD if kind == "title" else PLAIN, 27 if kind == "title" else 24)
        across = SIZE + 30
        if kind in ("one", "two"):
            colour = ONE if kind == "one" else TWO
            pen.ellipse((across, down + 2, across + 26, down + 28), outline=colour, width=5)
            pen.rectangle((across + 36, down + 2, across + 62, down + 28), outline=colour, width=5)
            across += 76
        pen.text((across, down), text, font=font, fill="#111111")
        down += 40 if kind == "title" else 34
    out.save(HERE / "f57v_vysoke_znaky_smycky.jpg", quality=88)
    print("written", HERE / "f57v_vysoke_znaky_smycky.jpg", out.size)


def mark(radius: float, angle: float, kind: str, forced: bool, small: bool) -> str:
    across, down = wheel.at(radius, angle)
    colour = TWO if wheel_tall.LOOPS[kind] == 2 else ONE
    dash = ' stroke-dasharray="14 9"' if forced else ""
    reach = 30 if small else 40
    if wheel_tall.LEGS[kind] == 2:
        return f'<circle cx="{across:.1f}" cy="{down:.1f}" r="{reach}" fill="none" stroke="{colour}" stroke-width="9"{dash}/>'

    return f'<rect x="{across - reach:.1f}" y="{down - reach:.1f}" width="{2 * reach}" height="{2 * reach}" fill="none" stroke="{colour}" stroke-width="9"{dash} transform="rotate({angle:.1f} {across:.1f} {down:.1f})"/>'


def arc(radius: float, start: float, end: float, colour: str) -> str:
    x1, y1 = wheel.at(radius, start)
    x2, y2 = wheel.at(radius, end)
    large = 1 if (end - start) % 360 > 180 else 0
    return f'<path d="M {x1:.1f} {y1:.1f} A {radius} {radius} 0 {large} 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{colour}" stroke-width="16" stroke-opacity="0.55" stroke-linecap="round"/>'


if __name__ == "__main__":
    main()
