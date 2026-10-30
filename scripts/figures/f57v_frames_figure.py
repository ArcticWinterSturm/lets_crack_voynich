"""
Two pictures for the hypothesis that rings 1 and 3 of f57v show frames around one core, and that a pair of
marks is a frame written apart (remotefox_analyza_kola.md, under "Prstence 1 a 3: rewrite rules";
11. 10. 2026, after the bench was read as two e and c as e).

Ring 3   The stretch of ring 3 from (sh)es to t(ch)or straightened from the scan (theory_page_figures
         .straightened_strip), under every item its reading as the project reads it, and under that the
         same with the bench written as e (ch = e e with a bar, sh = e e with a hook, c = e). In words
         that are a frame around a core, the frame is red and the core (the gallows and its run of e)
         blue; marks are red on grey.
Ring 1   The top of ring 1 from soeos to sos the same way, with brackets over the strip joining what
         stands symmetric around the pair o d: soeos with sos, vs ar with l m, okees with soef(ch)ees.

No null: pictures for the eye. Nothing is merged.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f57v_frames_figure.py > f57v_frames_figure_run.txt
"""

from __future__ import annotations

import numpy as np
import f57v_reading as reading
from PIL import Image
from lines import GLYPHS
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from figures import f57v_turntable as turntable
from figures import theory_page_figures as figures

RING3 = Path("../images/teorie/f57v_ramy_prstenec3.jpg")
RING1 = Path("../images/teorie/f57v_ramy_prstenec1.jpg")
BANDS = {"prstenec1": (1190, 1066), "prstenec3": (788, 672)}
SPARE = 1.0
STRIP_HIGH = 260
LETTERS = 34
LINE = 46
EDGE = 40
RED = "#c62828"
BLUE = "#1565c0"
GREY = "#e0e0e0"
BENCH = {"ch": "(ch)", "sh": "(sh)"}
AS_E = {"ch": "ee", "sh": "ee", "cth": "ete", "ckh": "eke", "cph": "epe", "cfh": "efe", "c": "e"}
FRAMED = {
    "okeeod": ("o", "k ee", "od"),
    "lkeeol": ("l", "k ee", "ol"),
    "dkedar": ("d", "k e", "dar"),
    "rkedam": ("r", "k e", "dam"),
    "soefchees": ("s", "o e f ee ee", "s"),
    "okees": ("o", "k ee", "s"),
    "chety": ("", "eee t", "y"),
    "deeodal": ("d", "ee o", "dal"),
    "chedaiin": ("", "ee e", "d aiin"),
    "tchor": ("", "t ee", "or"),
    "shes": ("", "ee e", "s"),
    "soeos": ("s", "o e o", "s"),
    "sos": ("s", "o", "s"),
}
MARKS = {"o", "d", "l", "m", "k", "x", "yf", "vo", "s", "y", "sh", "vs", "ar", "f", "v"}
PAIRS = (("soeos", "sos"), ("vs", "m"), ("okees", "soefchees"))


def main() -> None:
    pixels = np.asarray(Image.open(turntable.SCAN).convert("RGB"))
    items = reading.joined(turntable.ring_items())
    pages = []
    for first, last, title in (("shes", "dkedar", "Třetí prstenec od (sh)es po dkedar: nahoře čtení, dole totéž s lavicí jako dvě e; rám červeně, jádro modře"), ("yf", "tchor", "Třetí prstenec dál, od yf po t(ch)or")):
        ring3 = stretch(items["prstenec3"], first, last)
        strip3, places3 = strip_of(pixels, "prstenec3", ring3)
        pages.append(labelled(strip3, places3, ring3, title))
        print("ring 3: " + " ".join(item[0] for item in ring3))
    wide = max(page.width for page in pages)
    both = Image.new("RGB", (wide, sum(page.height for page in pages)), "white")
    top = 0
    for page in pages:
        both.paste(page, (0, top))
        top += page.height
    both.save(RING3, quality=88)

    ring1 = stretch(items["prstenec1"], "soeos", "sos")
    strip1, places1 = strip_of(pixels, "prstenec1", ring1)
    page = labelled(strip1, places1, ring1, "První prstenec od soeos po sos: souměrný kolem o d", brackets=True)
    page.save(RING1, quality=88)
    print("ring 1: " + " ".join(item[0] for item in ring1))


def stretch(ring: list[reading.Item], first: str, last: str) -> list[reading.Item]:
    start = next(place for place, item in enumerate(ring) if item[0] == first)
    end = next(place for place, item in enumerate(ring) if place > start and item[0] == last)
    return ring[start : end + 1]


def strip_of(pixels: np.ndarray, name: str, shown: list[reading.Item]) -> tuple[Image.Image, list[float]]:
    first = shown[0][1] - SPARE
    span = (shown[-1][2] + SPARE - first) % 360
    outer, inner = BANDS[name]
    strip = figures.straightened_strip(pixels, first, span, outer, inner)
    strip = strip.resize((round(strip.width * STRIP_HIGH / strip.height), STRIP_HIGH), Image.LANCZOS)
    places = [(figures.middle(item) - first) % 360 / span * strip.width for item in shown]
    return strip, places


def as_e(text: str) -> str:
    return "".join(AS_E.get(glyph, glyph) for glyph in GLYPHS.findall(text))


def with_bench(text: str) -> str:
    return "".join(BENCH.get(glyph, glyph) for glyph in GLYPHS.findall(text))


def labelled(strip: Image.Image, places: list[float], shown: list[reading.Item], title: str, brackets: bool = False) -> Image.Image:
    letters = ImageFont.truetype(figures.MONO, LETTERS)
    top = LINE * 2 + (LINE * 2 if brackets else 0)
    page = Image.new("RGB", (strip.width + 2 * EDGE, top + STRIP_HIGH + LINE * 3), "white")
    pen = ImageDraw.Draw(page)
    pen.text((EDGE, LINE / 2), title, font=letters, fill="black", anchor="lm")
    page.paste(strip, (EDGE, top))
    for item, across in zip(shown, places):
        x = EDGE + across
        text = item[0]
        mark = text in MARKS or text.isdigit() or text == "vs"
        if mark:
            wide = letters.getlength(text) + 12
            pen.rectangle((x - wide / 2, top + STRIP_HIGH + 4, x + wide / 2, top + STRIP_HIGH + LINE - 4), fill=GREY)
            pen.text((x, top + STRIP_HIGH + LINE / 2), text, font=letters, fill=RED, anchor="mm")
            continue

        pen.text((x, top + STRIP_HIGH + LINE / 2), with_bench(text), font=letters, fill="black", anchor="mm")
        framed = FRAMED.get(text)
        if framed:
            front, core, back = framed
            pieces = [(front, RED), (core.replace(" ", ""), BLUE), (back, RED)]
        else:
            pieces = [(as_e(text), "black")]
        total = sum(letters.getlength(piece) for piece, _ in pieces)
        at = x - total / 2
        for piece, ink in pieces:
            pen.text((at, top + STRIP_HIGH + LINE * 3 / 2), piece, font=letters, fill=ink, anchor="lm")
            at += letters.getlength(piece)
    if brackets:
        where = {item[0]: EDGE + across for item, across in zip(shown, places)}
        for depth, (left, right) in enumerate(PAIRS):
            y = LINE + depth * (LINE * 2 / 3) + 10
            pen.line([(where[left], y), (where[right], y)], fill=RED, width=3)
            pen.line([(where[left], y), (where[left], y + 14)], fill=RED, width=3)
            pen.line([(where[right], y), (where[right], y + 14)], fill=RED, width=3)
        centre = (where["o"] + where["d"]) / 2 if "d" in where else where["o"]
        pen.line([(centre, LINE + 8), (centre, top - 4)], fill=RED, width=2)
    return page


if __name__ == "__main__":
    main()
