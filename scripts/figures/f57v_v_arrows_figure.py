"""
The sign `v` of the wheel of f57v read as an arrow and as a variable: two pictures and two lists for the chapter
"Sémantické teorie" of remotefox_analyza_kola.md. (RemoteFox, 9 Oct 2026: `v` is not a letter; it may be an
arrow out of the wheel, or something like `?` or `*` of a regular expression: `v` `r` = "anything, then r".)

Arrows    Every `v` that stands by itself (an item that is `v` and nothing more: the marks of rings 1, 3 and 4
          and the fifth place of the row in each quarter) with a ring round it, an arrow beyond its label
          pointing out of the wheel, and a line from the centre through it to the rim. Printed: what the line
          crosses further out (the item of every outer ring whose ink holds the angle of the `v`, and
          `dairal` outside the wheel when the line of a `v` of ring 1 passes through its ink, DAIRAL_INK).
Pairs     A `v` that stands in a pair with a sign is not taken as an arrow (RemoteFox, 9 Oct 2026: "the v
          of a pair is not to be considered"): `vs` and the `v` before `r` in ring 1, `vo` in ring 3 (PAIRED,
          the sign after the `v`). It has a ring of another colour and a question mark beside it, no line
          and no arrow. The four `169v` of the row are left unmarked (his decision).
Inserted  The start of ring 1 set upright, with nothing marked but `dairal` outside the wheel, the `v` under
          it and an arrow from the word to the `v`: RemoteFox reads `dairal` as a word that did not fit into
          the ring, written above it and pointed at by a caret, which is our `v`. DAIRAL_INK is where the ink
          of the word lies, read from the scan by eye; f57v_drawing.OUTSIDE has one angle, the end of the word.
Beside    The `v` that stand in a pair with a sign (PAIRED: `vs`, `v` `r`, `vo`), each cut from the scan with
          its neighbours and set upright, all at one scale; the `v` that stand alone and the `169v` of the
          row are left out (RemoteFox, 9 Oct 2026: "this only in pairs"). Printed: the item before and after
          each pair, and the words of rings 1, 3 and 4 that end in the sign of the pair and that begin with
          it (what "anything, then the sign" would pick on the wheel itself).
As `a`     The same pairs with the `v` read as an `a` that came out wrong (RemoteFox, 9 Oct 2026: `vs ar`
          would rather be `as ar`): what each pair then spells, how often the book writes that as a word
          alone and at the end of a word (the text as written, every kind of locus), and where the wheel
          has it already.
Doubted   The `v` of ring 4 is the one `v` of the wheel for which the transliteration offers another reading:
          it writes `[v:a]`. The start of ring 4 cut from the scan with our reading over it, wide enough to
          hold the `a` of `aiin` four items on, for the two to be compared by eye.
Reading   f57v_reading.joined (ours, not the transliteration); the angle of a `v` inside an item of two signs
          is its share of the item, not measured ink (f57v_quarters.places_of_sign).

Nothing is measured against a null: pictures and lists for two hypotheses.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f57v_v_arrows_figure.py > f57v_v_arrows_figure_run.txt
"""

from __future__ import annotations

import math
import corpus
import metrics
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from f57v_reading import Item
from collections import Counter
from f57v_reading import joined
from dataclasses import dataclass
from figures.theory_page_figures import at
from figures import f57v_turntable as wheel
from figures.theory_page_figures import MONO
from figures.theory_page_figures import code
from figures import f57v_quarters as quarters
from figures.theory_page_figures import RINGS
from figures.theory_page_figures import FOLDER
from figures.theory_page_figures import single
from figures.theory_page_figures import RING_INK
from figures.theory_page_figures import overlaid

ARROWS = FOLDER / "f57v_v_sipky.jpg"
BESIDE = FOLDER / "f57v_v_sousede.jpg"
INKS = {"značka": "#00a651", "řada sedmnácti": "#e6007e"}
PAIRED = {"prstenec1": ("s", "r"), "prstenec3": ("o",)}
PAIRED_INK = "#ff8c00"
QUESTION = 62
ROUND = 44
RIM = 1330
BEYOND_LABEL = 34
LONGEST = 78
SHAFT = 11
HEAD = 34
INSERTION = FOLDER / "f57v_dairal_vsuvka.jpg"
RING_FOUR = FOLDER / "f57v_v_ctvrty_prstenec.jpg"
FOUR_AT = 322.0
FOUR_ZOOM = 3
FOUR_BELOW = 64
DAIRAL_INK = (309.5, 316.9, 1198, 1272)
UPRIGHT = 313.0
SHOWN_HALF = 330
SHOWN_RADII = (1022, 1322)
UNDER_AT = 1108
SHOWN_ZOOM = 2
MARKED = "#00a651"
PLAIN = "#555555"
TEXT_RINGS = ("prstenec1", "prstenec3", "prstenec4")
HALF = 270
ABOVE = 50
BELOW = 28
ENLARGED = 1.5
COLUMNS = 1
CAPTION = 40


def main() -> None:
    items = joined(wheel.ring_items())
    scan = quarters.wheel_square(Image.open(wheel.SCAN).convert("RGB"))
    places = [Place(*found) for found in quarters.places_of_sign(items, "v")]
    paired = [place for place in places if sign_after(items, place) in PAIRED.get(place.ring, ())]
    alone = [place for place in places if place.item == "v" and place not in paired]

    shapes = [shape for place in alone for shape in arrow_through(place)] + [shape for place in paired for shape in questioned(place)]
    overlaid(scan, items, shapes).save(ARROWS, quality=88)
    print(f"`v` on the wheel: {len(places)}; standing by itself: {len(alone)} ({sum(place.kind == 'značka' for place in alone)} marks, {sum(place.kind == 'řada sedmnácti' for place in alone)} places of the row); in a pair with a sign, not taken as an arrow: {len(paired)} ({', '.join(f'{place.item} + {sign_after(items, place)}' if place.item == 'v' else place.item for place in paired)})")
    print("\n| prstenec | úhel | co to je | co čára protne dál od středu |")
    print("|---|---|---|---|")
    for place in alone:
        print(f"| {place.ring[-1]} | {place.angle:.1f}° | {place.kind} | {', '.join(crossed_further(items, place)) or '–'} |")

    under = next(place for place in alone if place.ring == "prstenec1")
    insertion(scan, items, under).save(INSERTION, quality=92)
    print(f"\nthe ink of `dairal`: {DAIRAL_INK[0]:.1f} to {DAIRAL_INK[1]:.1f} degrees, {DAIRAL_INK[2]} to {DAIRAL_INK[3]} points from the centre (by eye); the `v` under it: {under.angle:.1f} degrees")

    whole = overlaid(scan, items, [], 2 * wheel.OUTER)
    sheet_of(whole, [(place, *neighbours(items, place)) for place in paired]).save(BESIDE, quality=90)
    start_of_ring_four(whole).save(RING_FOUR, quality=92)
    print("\n| prstenec | úhel | před | položka s `v` | za |")
    print("|---|---|---|---|---|")
    for place in paired:
        before, after = neighbours(items, place)
        print(f"| {place.ring[-1]} | {place.angle:.1f}° | {code(before)} | {code(place.item)} | {code(after)} |")

    words = [text for name in TEXT_RINGS for text, _, _ in items[name] if not single(text) and not quarters.is_mark(name, text)]
    print(f"\nwords of rings 1, 3 and 4: {len(words)}")
    for sign in [sign_after(items, place) for place in paired]:
        ending = [word for word in words if corpus.glyphs_of(word, False)[-1] == sign]
        beginning = [word for word in words if corpus.glyphs_of(word, False)[0] == sign]
        print(f"`v` + `{sign}`: words ending in `{sign}`: {len(ending)} ({' '.join(ending)}); beginning with `{sign}`: {len(beginning)} ({' '.join(beginning)})")

    book = Counter("".join(word) for token in corpus.tokens() for word in corpus.words_of(token, metrics.STACKS["written"]))
    on_wheel = [(name, text) for name in RINGS for text, _, _ in items[name]]
    print(f"\nthe `v` of a pair read as `a`; the book: {sum(book.values())} words")
    for place in paired:
        spelled = "a" + sign_after(items, place)
        ending = sum(count for word, count in book.items() if word.endswith(spelled))
        standing = [f"ring {name[-1]}" for name, text in on_wheel if text == spelled]
        print(f"{place.item}{'' if len(place.item) > 1 else ' ' + sign_after(items, place)} -> `{spelled}`: a word alone {book[spelled]} times, ends a word {ending} times; on the wheel as an item: {', '.join(standing) or 'nowhere'}")

    print(f"\nwritten: {ARROWS}, {INSERTION}, {BESIDE}, {RING_FOUR}")


def arrow_through(place: Place) -> list[str]:
    """
    The ring round a `v`, the line from the centre through it to the rim and the arrow beyond its label.
    """
    ink = INKS[place.kind]
    radius = sum(RING_INK[place.ring]) / 2
    rings = list(RINGS)
    outer = RING_INK[rings[rings.index(place.ring) - 1]][0] - 6 if rings.index(place.ring) else RIM
    start = wheel.LABELS[place.ring] + BEYOND_LABEL
    tip = min(outer, start + LONGEST)
    shapes = [line(0, radius - ROUND, place.angle, "#ffffff", 11, ""), line(0, radius - ROUND, place.angle, ink, 5, "")]
    shapes.append(line(radius + ROUND, RIM, place.angle, ink, 3, ' stroke-dasharray="14 10"'))
    (x, y) = at(radius, place.angle)
    shapes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{ROUND}" fill="none" stroke="{ink}" stroke-width="7"/>')
    for colour, wide, edge in (("#ffffff", SHAFT + 9, 9), (ink, SHAFT, 0)):
        shapes.append(line(start, tip - HEAD, place.angle, colour, wide, ""))
        shapes.append(head(tip, place.angle, colour, edge))

    return shapes


def questioned(place: Place) -> list[str]:
    """
    The ring round a `v` that stands in a pair with a sign, and a question mark beside it, further on round
    its ring.
    """
    radius = sum(RING_INK[place.ring]) / 2
    (x, y), (qx, qy) = at(radius, place.angle), at(radius - ROUND - 34, place.angle)
    mark = f'<text x="{qx:.1f}" y="{qy:.1f}" font-family="DejaVu Sans, sans-serif" font-weight="bold" font-size="{QUESTION}" text-anchor="middle" dominant-baseline="central" stroke-linejoin="round"'
    return [
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{ROUND}" fill="none" stroke="{PAIRED_INK}" stroke-width="7"/>',
        f'{mark} stroke="#ffffff" stroke-width="10" fill="#ffffff">?</text>',
        f'{mark} fill="{PAIRED_INK}">?</text>',
    ]


def sign_after(items: dict[str, list[Item]], place: Place) -> str:
    """
    The sign that stands right after a `v`: the second sign of its item, or the item after it.
    """
    return place.item[1:] if place.item.startswith("v") and len(place.item) > 1 else neighbours(items, place)[1]


def line(first: float, last: float, angle: float, colour: str, wide: float, more: str) -> str:
    (x1, y1), (x2, y2) = at(first, angle), at(last, angle)
    return f'<path d="M {x1:.1f} {y1:.1f} L {x2:.1f} {y2:.1f}" fill="none" stroke="{colour}" stroke-width="{wide}" stroke-linecap="round"{more}/>'


def head(tip: float, angle: float, colour: str, edge: float) -> str:
    """
    The head of an arrow that points out of the wheel along a ray: its tip at `tip` from the centre, with an
    edge of the same colour `edge` wide (the white one under the coloured one).
    """
    back = tip - HEAD
    aside = math.degrees(0.6 * HEAD / back)
    points = " ".join(f"{x:.1f},{y:.1f}" for x, y in (at(tip, angle), at(back, angle - aside), at(back, angle + aside)))
    return f'<polygon points="{points}" fill="{colour}" stroke="{colour}" stroke-width="{edge}" stroke-linejoin="round"/>'


def crossed_further(items: dict[str, list[Item]], place: Place) -> list[str]:
    rings = list(RINGS)
    found = []
    for name in reversed(rings[: rings.index(place.ring)]):
        crossed = quarters.crossed_item(items[name], place.angle)
        found.append(f"prstenec {name[-1]}: {code(crossed[0]) if crossed else 'mezera'}")

    first, last, _, _ = DAIRAL_INK
    if not rings.index(place.ring) and first - 1 <= place.angle <= last + 1:
        found.append(f"vně kola: {code(wheel.OUTSIDE[0])} (inkoust slova {first:.1f}° až {last:.1f}°)")

    return found


def insertion(scan: Image.Image, items: dict[str, list[Item]], under: Place) -> Image.Image:
    """
    The start of ring 1 cut from the scan and set upright: a frame round `dairal`, a ring round the `v` under
    it and an arrow from the word down to the `v`; the readings of the three items of the ring in small
    letters under their ink.
    """
    upright = scan.rotate(UPRIGHT, resample=Image.BICUBIC, center=(wheel.OUTER, wheel.OUTER))
    cut = upright.crop((wheel.OUTER - SHOWN_HALF, wheel.OUTER - SHOWN_RADII[1], wheel.OUTER + SHOWN_HALF, wheel.OUTER - SHOWN_RADII[0]))
    cut = cut.resize((cut.width * SHOWN_ZOOM, cut.height * SHOWN_ZOOM), Image.LANCZOS)
    pen = ImageDraw.Draw(cut)
    first, last, inner, outer = DAIRAL_INK
    left, right = shown(inner, first)[0] - 22, shown(inner, last)[0] + 22
    top, bottom = (SHOWN_RADII[1] - outer) * SHOWN_ZOOM - 14, (SHOWN_RADII[1] - inner) * SHOWN_ZOOM + 14
    pen.rounded_rectangle((left, top, right, bottom), radius=18, outline=MARKED, width=7)
    x, y = shown(UNDER_AT, under.angle)
    pen.ellipse((x - 56, y - 56, x + 56, y + 56), outline=MARKED, width=7)
    for colour, edge in (("#ffffff", 7), (MARKED, 0)):
        pen.line((x, bottom + 8 - edge, x, y - 100), fill=colour, width=12 + 2 * edge)
        pen.polygon(((x, y - 62 + 2 * edge), (x - 26 - 1.5 * edge, y - 104 - edge), (x + 26 + 1.5 * edge, y - 104 - edge)), fill=colour)

    font = ImageFont.truetype(MONO, 40)
    pen.text(((left + right) / 2, top - 8), wheel.OUTSIDE[0], fill=MARKED, font=font, anchor="mb", stroke_width=5, stroke_fill="#ffffff")
    for text, start, end in items[under.ring]:
        middle = (start + ((end - start) % 360) / 2) % 360
        if abs((middle - UPRIGHT + 180) % 360 - 180) < 12:
            pen.text(shown(RING_INK[under.ring][0] - 38, middle), text, fill=MARKED if text == "v" else PLAIN, font=font, anchor="mm", stroke_width=5, stroke_fill="#ffffff")

    return cut


def shown(radius: float, angle: float) -> tuple[float, float]:
    """
    Where a point of the wheel lies in the upright cut of insertion().
    """
    turn = math.radians(angle - UPRIGHT)
    return (radius * math.sin(turn) + SHOWN_HALF) * SHOWN_ZOOM, (SHOWN_RADII[1] - radius * math.cos(turn)) * SHOWN_ZOOM


def neighbours(items: dict[str, list[Item]], place: Place) -> tuple[str, str]:
    ring = items[place.ring]
    at_place = next(number for number, (_, start, end) in enumerate(ring) if (place.angle - start) % 360 <= (end - start) % 360)
    return ring[at_place - 1][0], ring[(at_place + 1) % len(ring)][0]


def sheet_of(whole: Image.Image, shown: list[tuple[Place, str, str]]) -> Image.Image:
    """
    The shown `v` cut from the scan with our reading over it, the ray of the `v` set upright, one tile for
    each, all at one scale; above a tile its ring, angle and the items before, at and after the `v`.
    """
    font = ImageFont.truetype(MONO, 24)
    tiles = []
    for place, before, after in shown:
        upright = whole.rotate(place.angle, resample=Image.BICUBIC, center=(wheel.OUTER, wheel.OUTER))
        top = wheel.OUTER - wheel.LABELS[place.ring] - ABOVE
        bottom = wheel.OUTER - RING_INK[place.ring][0] + BELOW
        cut = upright.crop((wheel.OUTER - HALF, top, wheel.OUTER + HALF, bottom))
        tiles.append((f"prstenec {place.ring[-1]}, {place.angle:.0f}°: {plain(before)}  {plain(place.item)}  {plain(after)}", cut.resize((int(cut.width * ENLARGED), int(cut.height * ENLARGED)), Image.LANCZOS)))

    wide = max(tile.width for _, tile in tiles)
    tall = max(tile.height for _, tile in tiles) + CAPTION
    rows = -(-len(tiles) // COLUMNS)
    sheet = Image.new("RGB", (COLUMNS * (wide + 20) + 20, rows * (tall + 16) + 16), "white")
    pen = ImageDraw.Draw(sheet)
    for number, (caption, tile) in enumerate(tiles):
        left = 20 + (number // rows) * (wide + 20)
        down = 16 + (number % rows) * (tall + 16)
        pen.text((left, down + 6), caption, fill="black", font=font)
        sheet.paste(tile, (left, down + CAPTION))

    return sheet


def start_of_ring_four(whole: Image.Image) -> Image.Image:
    """
    The start of ring 4 set upright, from its first sign to `aiin`, with our reading over it.
    """
    upright = whole.rotate(FOUR_AT, resample=Image.BICUBIC, center=(wheel.OUTER, wheel.OUTER))
    top = wheel.OUTER - wheel.LABELS["prstenec4"] - ABOVE
    cut = upright.crop((wheel.OUTER - HALF, top, wheel.OUTER + HALF, wheel.OUTER - RING_INK["prstenec4"][0] + FOUR_BELOW))
    return cut.resize((cut.width * FOUR_ZOOM, cut.height * FOUR_ZOOM), Image.LANCZOS)


def plain(text: str) -> str:
    return text.replace("@", "").replace(";", "")


@dataclass
class Place:
    ring: str
    item: str
    kind: str
    angle: float


if __name__ == "__main__":
    main()
