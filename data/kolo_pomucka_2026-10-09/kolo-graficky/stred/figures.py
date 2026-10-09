"""
Pictures for the notes on the centre of the wheel of f57v, drawn over the scan with the readings
(images/teorie/f57v_kolo_sken_s_prepisem.jpg, 1800 points for twice the outer radius): boxes round items as
sectors of a ring, rays, and a legend at the side. Nothing is measured.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import math
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont

BASE = Path("../images/teorie/f57v_kolo_sken_s_prepisem.jpg")
HERE = Path(__file__).parent
SIDE = 1800
SCALE = SIDE / (2 * 1340)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PLAIN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
RINGS = {"1": (1030, 1205), "2": (840, 1010), "3": (648, 818), "4": (512, 632)}
PANEL = 760
RED, BLUE, GREEN, VIOLET, GREY = (200, 20, 20), (20, 70, 200), (10, 130, 50), (140, 30, 160), (110, 110, 110)


def at(angle: float, radius: float) -> tuple[float, float]:
    turn = math.radians(angle)
    return SIDE / 2 + radius * SCALE * math.sin(turn), SIDE / 2 - radius * SCALE * math.cos(turn)


def sector(draw: ImageDraw.ImageDraw, start: float, end: float, inner: float, outer: float, colour: tuple[int, int, int], width: int = 5) -> None:
    span = (end - start) % 360
    steps = max(2, int(span))
    rim = [at(start + span * step / steps, outer) for step in range(steps + 1)]
    back = [at(start + span * step / steps, inner) for step in range(steps, -1, -1)]
    draw.line(rim + back + rim[:1], fill=colour + (255,), width=width, joint="curve")


def ray(draw: ImageDraw.ImageDraw, angle: float, inner: float, outer: float, colour: tuple[int, int, int], width: int = 4) -> None:
    draw.line((*at(angle, inner), *at(angle, outer)), fill=colour + (230,), width=width)


def canvas() -> tuple[Image.Image, ImageDraw.ImageDraw]:
    base = Image.open(BASE).convert("RGB")
    page = Image.new("RGB", (SIDE + PANEL, SIDE), "white")
    page.paste(base, (0, 0))
    return page, ImageDraw.Draw(page, "RGBA")


def legend(draw: ImageDraw.ImageDraw, rows: list[tuple[tuple[int, int, int] | None, str]], top: int = 40) -> None:
    bold, plain = ImageFont.truetype(FONT, 27), ImageFont.truetype(PLAIN, 24)
    y = top
    for colour, text in rows:
        if colour is None:
            draw.text((SIDE + 24, y), text, fill=(0, 0, 0, 255), font=plain)
            y += 33
            continue
        draw.rectangle((SIDE + 24, y + 5, SIDE + 50, y + 29), outline=colour + (255,), width=5)
        draw.text((SIDE + 62, y), text, fill=colour + (255,), font=bold)
        y += 40


def arcs() -> None:
    page, draw = canvas()
    for colour, boxes in (
        (RED, (("3", 267.3, 278.4), ("3", 279.8, 289.5))),
        (BLUE, (("3", 206.8, 220.7), ("4", 202.3, 224.5), ("1", 211.2, 220.5))),
        (GREEN, (("3", 48.6, 64.2), ("1", 43.4, 52.9), ("4", 43.6, 72.2))),
    ):
        for ring, start, end in boxes:
            sector(draw, start, end, *RINGS[ring], colour)
    sector(draw, 250, 309, 190, 300, RED)
    sector(draw, 195.5, 227, 345, 440, BLUE)
    sector(draw, 41.5, 72.5, 405, 505, GREEN)
    sector(draw, 122.5, 157.5, 415, 512, GREY, 3)
    legend(draw, [
        (RED, "otardaly  nad  otal | daro"),
        (None, "   o t a R d a L Y"),
        (None, "   o t a L d a R O      (3. prstenec)"),
        (None, "   l a r prohozené, na konci y za o"),
        (None, ""),
        (BLUE, "olkeedal  nad  otodal, kedar"),
        (None, "   o l K EE d a l"),
        (None, "   o   T O  d a l       (4. prstenec)"),
        (None, "       K E  d a R       (3. prstenec)"),
        (None, "   písmeno nad písmenem; k za t, ee za o"),
        (None, "   nad ním v 1. prstenci daram"),
        (None, ""),
        (GREEN, "otodaram  nad  dkedar, rkedam"),
        (None, "   o T O d a r  am"),
        (None, "   d K E d a r          (3. prstenec)"),
        (None, "   r K E d a m          (1. prstenec)"),
        (None, "   t za k, o za e: opak modrého"),
        (None, "   souhlásky t d r m stojí nad"),
        (None, "   znaky k x l r čtvrtého prstence"),
        (None, "   nejbližší dvojče ale stojí naproti:"),
        (None, "   okeey daram v 1. prstenci (obr_naproti)"),
        (None, ""),
        (GREY, "oparairdly: pod ním nic takového"),
        (None, "   (dkals, oty, pchchy; eeety, x)"),
    ])
    page.save(HERE / "obr_oblouky_dvojcata.jpg", quality=90)
    print(HERE / "obr_oblouky_dvojcata.jpg", page.size)


def cross() -> None:
    page, draw = canvas()
    arms = ((319.2, VIOLET), (56.8, GREEN), (146.2, BLUE), (226.7, RED))
    pivot = at(57.0, 40)
    for angle, colour in arms:
        sign = at(angle, 925)
        reach = 1.33
        end = (pivot[0] + (sign[0] - pivot[0]) * reach, pivot[1] + (sign[1] - pivot[1]) * reach)
        start = (pivot[0] + (sign[0] - pivot[0]) * 0.07, pivot[1] + (sign[1] - pivot[1]) * 0.07)
        draw.line((*start, *end), fill=colour + (230,), width=4)
    for colour, boxes in (
        (VIOLET, (("1", 311.2, 321.4), ("3", 316.2, 326.3), ("2", 317.6, 320.7))),
        (GREEN, (("1", 55.0, 58.9), ("1", 61.4, 67.6), ("3", 48.6, 64.2), ("4", 52.0, 57.8), ("2", 55.4, 58.3))),
        (BLUE, (("1", 143.4, 148.0), ("1", 148.2, 156.6), ("3", 146.4, 150.9), ("4", 143.8, 148.6), ("2", 144.7, 147.6))),
        (RED, (("1", 221.9, 231.8), ("3", 222.9, 231.2), ("4", 228.4, 244.2), ("2", 224.8, 228.5))),
    ):
        for ring, start, end in boxes:
            sector(draw, start, end, *RINGS[ring], colour, 4)
    sector(draw, 311.5, 323.5, 1225, 1320, VIOLET, 4)
    legend(draw, [
        (None, "Čtyři nápisy psané paprskem jsou jeden kříž."),
        (None, "Všechna čtyři ramena míří na třetí znak"),
        (None, "řady, d. Na listu f66r stojí znak d u čtyř"),
        (None, "slov sloupce; každé patří k jednomu rameni."),
        (None, ""),
        (GREEN, "aralarar  →  raral  [d]"),
        (None, "   raral je nápis čtený od okraje ke středu"),
        (None, "   na paprsku: sh ofol; ř. 67 listu: shofol"),
        (None, ""),
        (BLUE, "okeely  →  ykeol  [x air d]"),
        (None, "   táž písmena; x a d stojí na paprsku"),
        (None, "   ve 3. a 4. prstenci, air je v oblouku"),
        (None, "   1. prstenec: oty pchchy; ř. 60: qopchy qoty"),
        (None, ""),
        (RED, "ocfhor okear  →  qor  [y d o]"),
        (None, "   1. prstenec na paprsku: qokar"),
        (None, "   vedle ve 4. prstenci: sheky"),
        (None, "   ř. 54 listu: ... qokar sheky qokeeody"),
        (None, ""),
        (VIOLET, "arkaldy  →  qotesy  [d s f]"),
        (None, "   3. prstenec na paprsku: otey"),
        (None, "   vně kruhu nad paprskem: dairal"),
        (None, "   ř. 68 listu: dairal; ř. 67 a 69: qokaldy"),
        (None, "   ř. 67: cfhol (ocfhor), shofol (sh ofol)"),
    ])
    page.save(HERE / "obr_kriz_na_d.jpg", quality=90)
    print(HERE / "obr_kriz_na_d.jpg", page.size)


def main() -> None:
    arcs()
    cross()


if __name__ == "__main__":
    main()
