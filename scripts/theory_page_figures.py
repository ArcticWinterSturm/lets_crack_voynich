"""
The pictures and tables of the wheel of f57v for the pages remotefox_teorie.md and remotefox_analyza_kola.md.

Three pictures: the wheel as it stands on the scan; the same wheel in the transliteration on white (the
layers of the turnable wheel, f57v_turntable.py, in one drawing); and the scan with the transliteration
written over it, every item in the blank band just outside its ring (the ink of the rings lies 530 to 600,
700 to 750, 890 to 960 and 1090 to 1160 points from the centre, measured on the scan); and the sixteenth
sign of the row of seventeen from all four quarters side by side; and the scan of f66r, the other leaf of
the sheet of the wheel, made smaller. The eight inscriptions of the centre are written into the scan too, each
beside its ink (CENTRE_INK: three points of every inscription read off the scan against a grid of angles and
distances) and listed in a table. Rings 2 and 4 (the rings of single signs) are shown straightened: for
every quarter of the row of seventeen one picture, the strip of ring 2 over the strip of ring 4 at one scale
of angle, with the readings under them (f57v_pasy_N.jpg). And the tables, printed as markdown: the row of
seventeen once (where the four repetitions differ, both signs); the full transliteration of rings 1, 3 and 4,
cut at the quarters of the row, single marks set apart from words. An item that starts up to LEEWAY degrees
before the first sign of a quarter goes with that quarter: the rings of text start a little before the row.
One more picture for the chapter on the graphic relations of the wheel: the scan with the transliteration
again, the words that stand in the rings more than once marked over (RING_INK, the ink of the rings as
above) and joined by a line, each word in a colour of its own (f57v_kolo_stejna_slova.jpg), and a table of
them.

Angles    From data/f57v_prstence.tsv (the ink of every item, measured on the scan; 0 degrees at the top,
          clockwise).
Readings  Where RemoteFox reads otherwise than the transliteration (words joined and split, signs read
          otherwise, items of two glyphs read as marks), the readings come from f57v_reading.py (joined, CENTRE,
          RED), shared with f57v_drawing.py. Only here: the table of angles keeps the items of the
          transliteration.
Signs     A rare sign of the transliteration with no letter of its own is shown by its number (169v, 170,
          171, 172), in the pictures in a colour of its own (NUMBERED). A table of the four with a picture of
          each and how often and where it stands in the whole transliteration is printed too.

Sign v    The letter v of the transliteration (the fifth sign of the row) is counted over the whole
          transliteration by page, and the one line outside f57v where it stands (ELSEWHERE: the scan and the
          box of the line on it) is cut out enlarged (f3r_vor.jpg). Beside it stand words that could be
          meant there instead (CANDIDATES: the word, its locus, the scan and the box of the word on it,
          found by eye), all at one scale of the script (f3r_vor_kandidati.jpg), and a table of how often
          each stands in the paragraphs of language A and how often right after a word that ends in o, as
          vor does.
Other     FOUR_FIGURES: the leaf f85r2, a circle with four figures round its centre, cut from the scan of the
          foldout it stands on (the scan and the box of the leaf, found by eye), made smaller (f85r2_kruh.jpg).

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/theory_page_figures.py > theory_page_figures_run.txt
"""

from __future__ import annotations

import io
import re
import math
import corpus
import q_marker
import cairosvg
import numpy as np
import f57v_drawing
import f57v_turntable as wheel
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path
from f57v_reading import RED
from f57v_reading import Item
from f57v_reading import CENTRE
from f57v_reading import joined
from collections import Counter
from f57v_reading import NUMBERED

FOLDER = Path("../images/teorie")
SHOWN = 1100
ROW = 17
PLACE = 16
DIFFERING = 9
CENTRE_CUT = 520
FOUR_FIGURES = (Path("scans/c_85r_part_86v_part_part_of_85_86_foldout.jpg"), (610, 330, 3030, 3560))
ENLARGED = 3
SIGN = 0.5
INK = 120
EDGE = 8
GUTTER = 18
RINGS = ("prstenec1", "prstenec2", "prstenec3", "prstenec4")
PAPER = "#fbf7ee"
CENTRE_INK = (
    ("otodaram", ((43, 447), (57, 455), (70.6, 466)), "in", 60),
    ("oparairdly", ((126, 472), (141, 468), (155, 463)), "in", 42),
    ("olkeedal", ((197.5, 398), (212, 392), (225.5, 385)), "in", 60),
    ("otardaly", ((252, 273), (280, 242), (307, 214)), "in", 66),
    ("ara?arar", ((57, 122), (58, 230), (58.6, 336)), "cw", 42),
    ("okeely", ((133, 117), (135.5, 175), (137.6, 230)), "cw", 42),
    ("ocfhor okear", ((219, 84), (223.5, 211), (227, 338)), "cw", 66),
    ("arkaldy", ((332, 118), (329, 190), (325.7, 266)), "cw", 42),
)
COMPARED = (("prstenec3", "ch'", 725), ("prstenec1", "sh", 1125), ("prstenec3", "shes", 725), ("prstenec3", "chedaiin", 725), ("prstenec1", "sher", 1125))
NUMBERS = ("169", "170", "171", "172")
TRANSLITERATION = Path("ZL3b-n.txt")
OPPOSITE = Path("scans/f66r.jpg")
LEAF = 1500
LABELS = {"prstenec4": 618, "prstenec3": 798, "prstenec2": 1000, "prstenec1": 1168}
OUTSIDE = 1300
OUTSIDE_ANGLE = 312.5
LETTER = 40
INNER = 34
LONGER = 26
WIDE = 0.602
ROOM = 14
OVERLAID = 1800
LEEWAY = 4.0
STRIPS = (("prstenec2", 982, 866), ("prstenec4", 620, 510))
STRIP = 1500
SPARE = 3.2
BRIM = 24
PLACES = 28
WRITTEN = 46
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
MARKED_INK = "#c00000"
WORD_INK = "#0a2f9c"
RING_INK = {"prstenec1": (1090, 1160), "prstenec2": (890, 960), "prstenec3": (700, 750), "prstenec4": (530, 600)}
LINK_COLOURS = ("#e6007e", "#00a651", "#ff8c00", "#00a0c6", "#ffd400", "#111111")
BOW = 0.2
ELSEWHERE = (Path("scans/f3r.jpg"), (380, 1150, 1420, 1275))
CANDIDATES = (
    ("vor", "f3r.9", "scans/f3r.jpg", (555, 1185, 665, 1275)),
    ("ror", "f90v1.6", "scans/c_90v_part.jpg", (470, 580, 540, 628)),
    ("lor", "f6v.11", "scans/f6v.jpg", (575, 1275, 700, 1350)),
    ("lor", "f45r.4", "scans/f45r.jpg", (155, 362, 232, 412)),
    ("sor", "f16v.6", "scans/f16v.jpg", (570, 945, 700, 1030)),
    ("sor", "f19v.2", "scans/f19v.jpg", (1285, 540, 1405, 625)),
    ("sor", "f37r.7", "scans/f37r.jpg", (195, 592, 262, 640)),
)
FULL_WIDTH = 2800
TILE_ZOOM = 3
TILES_A_ROW = 4


def main() -> None:
    plain = wheel.ring_items()
    items = joined(plain)
    scan = Image.open(wheel.SCAN).convert("RGB")
    cx, cy = wheel.CENTRE
    scan.crop((cx - wheel.OUTER, cy - wheel.OUTER, cx + wheel.OUTER, cy + wheel.OUTER)).resize((SHOWN, SHOWN), Image.LANCZOS).save(FOLDER / "f57v_kolo_sken.jpg", quality=86)
    (FOLDER / "f57v_kolo_prepis.svg").write_text(drawing(items))
    scan.crop((cx - CENTRE_CUT, cy - CENTRE_CUT, cx + CENTRE_CUT, cy + CENTRE_CUT)).save(FOLDER / "f57v_stred_sken.jpg", quality=90)
    overlaid(scan.crop((cx - wheel.OUTER, cy - wheel.OUTER, cx + wheel.OUTER, cy + wheel.OUTER)), items, []).save(FOLDER / "f57v_kolo_sken_s_prepisem.jpg", quality=88)
    repeated = repeated_words(items)
    overlaid(scan.crop((cx - wheel.OUTER, cy - wheel.OUTER, cx + wheel.OUTER, cy + wheel.OUTER)), items, links_between(repeated)).save(FOLDER / "f57v_kolo_stejna_slova.jpg", quality=88)
    sign_in_all_quarters(scan, items["prstenec2"], PLACE).save(FOLDER / "f57v_sestnacty_znak.jpg", quality=90)
    sign_in_all_quarters(scan, items["prstenec2"], DIFFERING).save(FOLDER / "f57v_devaty_znak.jpg", quality=90)
    numbered(scan, items["prstenec2"])
    benches(scan, plain).save(FOLDER / "f57v_sh_srovnani.jpg", quality=90)
    opposite = Image.open(OPPOSITE).convert("RGB")
    opposite.resize((LEAF, round(opposite.height * LEAF / opposite.width)), Image.LANCZOS).save(FOLDER / "f66r_sken.jpg", quality=86)

    row = items["prstenec2"]
    for quarter in range(len(row) // ROW):
        unrolled(scan, items, quarter).save(FOLDER / f"f57v_pasy_{quarter + 1}.jpg", quality=90)

    print("### Řada sedmnácti\n")
    print("| místo | " + " | ".join(str(place + 1) for place in range(ROW)) + " |")
    print("|---|" + "---|" * ROW)
    print("| znak | " + " | ".join(" / ".join(dict.fromkeys(pictured(row[quarter * ROW + place][0]) for quarter in range(len(row) // ROW))) for place in range(ROW)) + " |\n")

    print("### Číslované znaky\n")
    print("| znak | číslo v přepisu | kolikrát v celém rukopisu | kde |")
    print("|---|---|---|---|")
    for number in NUMBERS:
        found = Counter(locus.split(".")[0] for locus in loci(number))
        print(f"| ![znak {number}](images/teorie/znak_{number}.jpg) | {number} | {sum(found.values())} | " + ", ".join(f"{page} {count}×" for page, count in found.items()) + " |")
    found = Counter(locus.split(".")[0] for locus in loci_of_letter("v"))
    print(f"| ![znak v](images/teorie/znak_v.jpg) | písmeno `v` | {sum(found.values())} | " + ", ".join(f"{page} {count}×" for page, count in found.most_common()) + " |")
    print()

    leaf, line_box = ELSEWHERE
    line = Image.open(leaf).convert("RGB").crop(line_box)
    line.resize((line.width * 2, line.height * 2), Image.LANCZOS).save(FOLDER / "f3r_vor.jpg", quality=90)
    with_v = loci_of_letter("v")
    by_page = Counter(locus.split(".")[0] for locus in with_v)
    print("### Znak v\n")
    print(f"V celém přepisu {len(with_v)}×: " + ", ".join(f"{page} {count}×" for page, count in by_page.most_common()) + ". Mimo f57v: " + ", ".join(locus for locus in with_v if not locus.startswith("f57v.")) + ".\n")

    candidate_words().save(FOLDER / "f3r_vor_kandidati.jpg", quality=92)
    foldout, leaf_box = FOUR_FIGURES
    other_circle = Image.open(foldout).convert("RGB").crop(leaf_box)
    other_circle.resize((SHOWN, round(other_circle.height * SHOWN / other_circle.width)), Image.LANCZOS).save(FOLDER / "f85r2_kruh.jpg", quality=86)
    counts, after_o, share = counts_after_o(tuple(dict.fromkeys(word for word, *_ in CANDIDATES)))
    print("### Kandidáti místo vor\n")
    print("| slovo | kolikrát v podobě A | z toho hned po slově na `-o` | kolikrát by se po `-o` čekalo |")
    print("|---|---|---|---|")
    for word, count in counts.items():
        print(f"| {code(word)} | {count} | {after_o[word]} | {count * share:.1f} |")
    print()

    print("### Střed\n")
    print("| nápis | jak je psaný | kde (hodiny) |")
    print("|---|---|---|")
    for text, start, end, _ in f57v_drawing.ALONG:
        print(f"| {code(CENTRE.get(text, text))} | obloukem kolem postavy | {clock((start + end) / 2)} |")
    for text, angle, _, _ in f57v_drawing.RAYS:
        print(f"| {code(CENTRE.get(text, text))} | paprskem od středu ven | {clock(angle)} |")
    print()

    bounds = [row[quarter * ROW][1] - LEEWAY for quarter in range(len(row) // ROW)]
    ring_by_quarters(scan, items, "prstenec4", bounds).save(FOLDER / "f57v_prstenec4_ctvrtiny.jpg", quality=90)
    print("### Stejná slova\n")
    print("| slovo | kde stojí | o kolik stupňů od sebe |")
    print("|---|---|---|")
    for text, places in repeated.items():
        angles = [middle(item) for _, item in places]
        print(f"| {code(text)} | " + "; ".join(f"prstenec {name[-1]}, {quarter_of(item, bounds) + 1}. čtvrtina, {angle:.0f}°" for (name, item), angle in zip(places, angles)) + " | " + ", ".join(f"{apart(first, second):.0f}°" for first, second in zip(angles, angles[1:])) + " |")
    elsewhere = [CENTRE.get(text, text) for text, *_ in f57v_drawing.ALONG + f57v_drawing.RAYS] + [wheel.OUTSIDE[0]]
    ring_words = {text for name in RINGS for text, _, _ in items[name]}
    print("\nSlova středu a slovo vně kruhu, která stojí i v prstencích: " + (", ".join(code(word) for text in elsewhere for word in text.split() if word in ring_words) or "žádné") + "\n")

    for name, title in (("prstenec1", "Prstenec 1 (vnější)"), ("prstenec3", "Prstenec 3"), ("prstenec4", "Prstenec 4 (u středu)")):
        print(f"### {title}\n")
        print("| čtvrtina | přepis po směru hodinových ručiček | položek | znaků i se slovy |")
        print("|---|---|---|---|")
        for quarter, found in enumerate(quartered(items[name], bounds)):
            signs = sum(1 if "@" in text else len(corpus.glyphs_of(text.replace("'", ""), False)) for text, _, _ in found)
            print(f"| {quarter + 1}. | " + " ".join(f"**{code(text)}**" if single(text) or (name, text) in RED else code(text) for text, _, _ in found) + f" | {len(found)} | {signs} |")
        print()


def pictured(text: str) -> str:
    """
    The item as it is written in the tables, a sign written by a number with its picture beside it.
    """
    number = re.match(r"@(\d+);", text)
    return f"{code(text)} ![znak {number[1]}](images/teorie/znak_{number[1]}.jpg)" if number else code(text)


def unrolled(scan: Image.Image, items: dict[str, list[Item]], quarter: int) -> Image.Image:
    """
    One quarter of the row of seventeen with ring 4 under it, both rings straightened from the scan into
    strips at one scale of angle: what stands at the same angle on the wheel stands one above the other.
    Over the row the numbers of its places, under each strip its reading; faint lines run down from the
    gaps of the row.
    """
    row = items["prstenec2"]
    first = row[quarter * ROW][1] - SPARE
    span = (row[(quarter + 1) * ROW % len(row)][1] + SPARE - first) % 360
    pixels = np.asarray(scan)
    cx, cy = wheel.CENTRE
    strips = []
    for name, outer, inner in STRIPS:
        strips.append((name, straightened_strip(pixels, first, span, outer, inner)))

    sheet = Image.new("RGB", (STRIP, PLACES + sum(strip.height + WRITTEN for _, strip in strips)), "#ffffff")
    pen = ImageDraw.Draw(sheet)
    letters = ImageFont.truetype(MONO, 25)
    small = ImageFont.truetype(MONO, 17)
    top = PLACES
    for name, strip in strips:
        sheet.paste(strip, (0, top))
        for text, start, end in items[name]:
            where = (middle((text, start, end)) - first) % 360
            if not BRIM <= where / span * STRIP <= STRIP - BRIM:
                continue

            colour = NUMBERED if "@" in text else MARKED_INK if single(text) or (name, text) in RED else WORD_INK
            pen.text((where / span * STRIP, top + strip.height + WRITTEN / 2), code(text).strip("`"), fill=colour, font=letters, anchor="mm")
        top += strip.height + WRITTEN

    for place in range(ROW):
        item = row[quarter * ROW + place]
        pen.text(((middle(item) - first) % 360 / span * STRIP, PLACES / 2), str(place + 1), fill="#666666", font=small, anchor="mm")
        if place:
            before = row[quarter * ROW + place - 1]
            gap = ((before[2] + ((item[1] - before[2]) % 360) / 2 - first) % 360) / span * STRIP
            pen.line((gap, PLACES + strips[0][1].height, gap, sheet.height), fill="#d9d9d9", width=1)
    return sheet


def straightened_strip(pixels: np.ndarray, first: float, span: float, outer: float, inner: float) -> Image.Image:
    """
    The band of the wheel between two distances from the centre, from the angle `first` over `span` degrees,
    straightened into a strip STRIP points wide; the angle runs to the right, the outer edge is at the top.
    """
    cx, cy = wheel.CENTRE
    tall = round((outer - inner) * STRIP / (math.radians(span) * (outer + inner) / 2))
    angle = np.radians(first + span * (np.arange(STRIP) + 0.5) / STRIP)[None, :]
    radius = (outer - (outer - inner) * (np.arange(tall) + 0.5) / tall)[:, None]
    across = np.clip(np.rint(cx + radius * np.sin(angle)).astype(int), 0, pixels.shape[1] - 1)
    down = np.clip(np.rint(cy - radius * np.cos(angle)).astype(int), 0, pixels.shape[0] - 1)
    return Image.fromarray(pixels[down, across])


def ring_by_quarters(scan: Image.Image, items: dict[str, list[Item]], name: str, bounds: list[float]) -> Image.Image:
    """
    One ring straightened from the scan, a strip a quarter, the four one under the other, each with the
    number of its quarter over it and the readings of its items under it. The quarters are those of the
    tables: an item goes with the quarter its start falls into.
    """
    outer, inner = next((outer, inner) for ring, outer, inner in STRIPS if ring == name)
    pixels = np.asarray(scan)
    letters = ImageFont.truetype(MONO, 25)
    small = ImageFont.truetype(MONO, 17)
    rows = []
    for quarter, found in enumerate(quartered(items[name], bounds)):
        span = (bounds[(quarter + 1) % len(bounds)] - bounds[quarter]) % 360
        rows.append((bounds[quarter], span, found, straightened_strip(pixels, bounds[quarter], span, outer, inner)))

    sheet = Image.new("RGB", (STRIP, sum(PLACES + strip.height + WRITTEN for *_, strip in rows)), "#ffffff")
    pen = ImageDraw.Draw(sheet)
    top = 0
    for quarter, (first, span, found, strip) in enumerate(rows):
        pen.text((6, top + PLACES / 2), f"{quarter + 1}. čtvrtina", fill="#666666", font=small, anchor="lm")
        sheet.paste(strip, (0, top + PLACES))
        for item in found:
            colour = NUMBERED if "@" in item[0] else MARKED_INK if single(item[0]) or (name, item[0]) in RED else WORD_INK
            pen.text(((middle(item) - first) % 360 / span * STRIP, top + PLACES + strip.height + WRITTEN / 2), code(item[0]).strip("`"), fill=colour, font=letters, anchor="mm")
        top += PLACES + strip.height + WRITTEN

    return sheet


def drawing(items: dict[str, list[Item]]) -> str:
    shapes = [f'<rect width="{wheel.SIDE}" height="{wheel.SIDE}" fill="#ffffff"/>']
    for name in RINGS:
        ring = wheel.drawn_ring(name, items[name])
        for number, (text, _, _) in enumerate(items[name]):
            if (name, text) in RED:
                ring = re.sub(rf'font-size="\d+" fill="#111111"(><textPath href="#a{number}")', r'font-size="21" fill="#b00000"\1', ring)
        shapes.append(inside(ring).replace('id="a', f'id="{name}a').replace('href="#a', f'href="#{name}a'))
    shapes.append(inside(wheel.drawn_centre()))
    drawn = wheel.svg(shapes).replace(PAPER, "#ffffff")
    for old, new in CENTRE.items():
        drawn = drawn.replace(f">{old}<", f">{new}<")
    return re.sub(r'fill="#b00000"(><textPath [^>]*>\d{3})', rf'fill="{NUMBERED}"\1', drawn)


def overlaid(scan: Image.Image, items: dict[str, list[Item]], beneath: list[str]) -> Image.Image:
    """
    The scan with the transliteration of every item written in the blank band just outside its ring, on the
    ray of the item; single marks red, words blue, both with a white edge. A label wider than the ink of its
    item (a letter of the fixed-width face is WIDE of its size) is set smaller, so that it does not run into
    the label next to it. The shapes of `beneath` are drawn over the scan and under the labels.
    """
    side = 2 * wheel.OUTER
    shapes = list(beneath)
    labels = [(name, number, text, start, end, LABELS[name]) for name in RINGS for number, (text, start, end) in enumerate(items[name])]
    labels.append(("outside", 0, wheel.OUTSIDE[0], OUTSIDE_ANGLE - 5, OUTSIDE_ANGLE + 5, OUTSIDE))
    for name, number, text, start, end, radius in labels:
        span = (end - start) % 360
        (x1, y1), (x2, y2) = at(radius, start - 8), at(radius, start + span + 8)
        shapes.append(f'<path id="{name}{number}" d="M {x1:.1f} {y1:.1f} A {radius} {radius} 0 0 1 {x2:.1f} {y2:.1f}" fill="none"/>')
        colour = NUMBERED if "@" in text else "#c00000" if single(text) or (name, text) in RED else "#0a2f9c"
        shown = text.replace("@", "").replace(";", "")
        room = math.radians(span) * radius + ROOM
        size = min(LETTER * 0.72 if "@" in text else LETTER, room / (WIDE * len(shown)))
        for edge in (f'stroke="#ffffff" stroke-width="11" stroke-linejoin="round" fill="#ffffff"', f'fill="{colour}"'):
            shapes.append(f'<text font-family="DejaVu Sans Mono, monospace" font-weight="bold" font-size="{size:.0f}" {edge}><textPath href="#{name}{number}" startOffset="50%" text-anchor="middle">{shown}</textPath></text>')

    for number, (text, ink, where, apart) in enumerate(CENTRE_INK):
        shapes.append(f'<path id="centre{number}" d="{beside(ink, where, apart)}" fill="none"/>')
        shapes += lettered(f"centre{number}", CENTRE.get(text, text))

    drawn = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {side} {side}">' + "".join(shapes).replace("href=", "xlink:href=") + "</svg>"
    layer = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=drawn.encode(), output_width=OVERLAID, output_height=OVERLAID))).convert("RGBA")
    under = scan.resize((OVERLAID, OVERLAID), Image.LANCZOS).convert("RGBA")
    return Image.alpha_composite(under, layer).convert("RGB")


def repeated_words(items: dict[str, list[Item]]) -> dict[str, list[tuple[str, Item]]]:
    """
    The words that stand in the rings more than once, each with the ring and the item of every place it
    stands at. A word is an item of two glyphs or more, whether RemoteFox reads it as a word or as a mark.
    """
    found: dict[str, list[tuple[str, Item]]] = {}
    for name in RINGS:
        for item in items[name]:
            if not single(item[0]):
                found.setdefault(item[0], []).append((name, item))

    return {text: places for text, places in found.items() if len(places) > 1}


def links_between(repeated: dict[str, list[tuple[str, Item]]]) -> list[str]:
    """
    The repeated words shown on the scan: the ink of every place of a word marked over in the colour of the
    word, and a line from every place to the next place of the same word.
    """
    if len(repeated) > len(LINK_COLOURS):
        raise ValueError(f"{len(repeated)} repeated words, {len(LINK_COLOURS)} colours")

    shapes = []
    for colour, places in zip(LINK_COLOURS, repeated.values()):
        shapes += [marked_over(name, item, colour) for name, item in places]
        for first, second in zip(places, places[1:]):
            shapes += link(first, second, colour)

    return shapes


def marked_over(name: str, item: Item, colour: str) -> str:
    inner, outer = RING_INK[name]
    radius = (inner + outer) / 2
    _, start, end = item
    (x1, y1), (x2, y2) = at(radius, start), at(radius, start + (end - start) % 360)
    return f'<path d="M {x1:.1f} {y1:.1f} A {radius} {radius} 0 0 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{colour}" stroke-width="{outer - inner}" stroke-opacity="0.35"/>'


def link(first: tuple[str, Item], second: tuple[str, Item], colour: str) -> list[str]:
    """
    A line between two places of one word, coloured with a white edge. It ends at the edge of the ink that
    faces the other place; between two places of one ring it bows toward the centre, so that it does not run
    along the ink of the ring.
    """
    (first_ring, first_item), (second_ring, second_item) = first, second
    x1, y1 = at(facing_edge(first_ring, second_ring), middle(first_item))
    x2, y2 = at(facing_edge(second_ring, first_ring), middle(second_item))
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    if first_ring == second_ring:
        chord = math.hypot(x2 - x1, y2 - y1)
        inward = math.hypot(wheel.OUTER - mx, wheel.OUTER - my)
        mx, my = mx + (wheel.OUTER - mx) / inward * BOW * chord, my + (wheel.OUTER - my) / inward * BOW * chord

    path = f'd="M {x1:.1f} {y1:.1f} Q {mx:.1f} {my:.1f} {x2:.1f} {y2:.1f}" fill="none" stroke-linecap="round"'
    return [f'<path {path} stroke="#ffffff" stroke-width="13" stroke-opacity="0.85"/>', f'<path {path} stroke="{colour}" stroke-width="7"/>']


def facing_edge(name: str, other: str) -> float:
    inner, outer = RING_INK[name]
    return outer if RING_INK[other][0] > inner else inner


def sign_in_all_quarters(scan: Image.Image, row: list[Item], place: int) -> Image.Image:
    """
    The sign at one place of the row of seventeen from each of the four quarters, every one turned upright,
    side by side from the first quarter to the fourth.
    """
    cx, cy = wheel.CENTRE
    tiles = []
    for quarter in range(len(row) // ROW):
        turned = scan.rotate(middle(row[quarter * ROW + place - 1]), center=(cx, cy), resample=Image.BICUBIC)
        tile = turned.crop((cx - 75, cy - 990, cx + 75, cy - 860))
        tiles.append(tile.resize((tile.width * ENLARGED, tile.height * ENLARGED), Image.LANCZOS))

    sheet = Image.new("RGB", (sum(tile.width for tile in tiles) + GUTTER * (len(tiles) - 1), tiles[0].height), "#ffffff")
    for number, tile in enumerate(tiles):
        sheet.paste(tile, (number * (tile.width + GUTTER), 0))
    return sheet


def benches(scan: Image.Image, items: dict[str, list[Item]]) -> Image.Image:
    """
    The odd sign of ring 3 that the transliteration writes `{ch'}` next to `sh` and `ch` of the same wheel
    (COMPARED), every item turned upright, all at one scale.
    """
    cx, cy = wheel.CENTRE
    tiles = []
    for name, text, radius in COMPARED:
        item = next(found for found in items[name] if found[0] == text)
        half = math.radians((item[2] - item[1]) % 360) / 2 * radius + 14
        turned = scan.rotate(middle(item), center=(cx, cy), resample=Image.BICUBIC)
        tile = turned.crop((int(cx - half), cy - radius - 62, int(cx + half), cy - radius + 62))
        tiles.append(tile.resize((tile.width * 2, tile.height * 2), Image.LANCZOS))

    sheet = Image.new("RGB", (sum(tile.width for tile in tiles) + GUTTER * (len(tiles) - 1), tiles[0].height), "#ffffff")
    across = 0
    for tile in tiles:
        sheet.paste(tile, (across, 0))
        across += tile.width + GUTTER
    return sheet


def numbered(scan: Image.Image, row: list[Item]) -> None:
    """
    The signs of the row that the transliteration writes by a number, and the sign v, each cut upright from
    the second quarter of the row, one picture a sign, cut close to its ink and kept at the size of the scan.
    """
    cx, cy = wheel.CENTRE
    for text, start, end in row[ROW : 2 * ROW]:
        if "@" not in text and text != "v":
            continue

        half = math.radians((end - start) % 360) / 2 * 925 + 16
        turned = scan.rotate(middle((text, start, end)), center=(cx, cy), resample=Image.BICUBIC)
        tile = turned.crop((int(cx - half), cy - 972, int(cx + half), cy - 862))
        dark = tile.convert("L").point(lambda value: 255 if value < INK else 0).getbbox()
        if dark:
            tile = tile.crop((max(dark[0] - EDGE, 0), max(dark[1] - EDGE, 0), min(dark[2] + EDGE, tile.width), min(dark[3] + EDGE, tile.height)))
        tile.resize((round(tile.width * SIGN), round(tile.height * SIGN)), Image.LANCZOS).save(FOLDER / f"znak_{text[1:4] if '@' in text else text}.jpg", quality=92)


def loci(number: str) -> list[str]:
    """
    The loci of the transliteration where the sign of that number stands, once for every time it stands.
    """
    out = []
    for line in TRANSLITERATION.read_text(encoding="latin-1").splitlines():
        locus = re.match(r"<(f\w+\.\d+)", line)
        if locus:
            out += [locus[1]] * len(re.findall(rf"@{number};", line))
    return out


def candidate_words() -> Image.Image:
    """
    The word vor of f3r and the words that could be meant there, each cut from its scan and brought to one
    scale of the script, with its reading and locus under it.
    """
    letters = ImageFont.truetype(MONO, 26)
    tiles = []
    for word, locus, leaf, box in CANDIDATES:
        scan = Image.open(leaf).convert("RGB")
        zoom = TILE_ZOOM * FULL_WIDTH / scan.width
        tile = scan.crop(box)
        tiles.append((f"{word}  {locus}", tile.resize((round(tile.width * zoom), round(tile.height * zoom)), Image.LANCZOS)))

    rows = [tiles[first : first + TILES_A_ROW] for first in range(0, len(tiles), TILES_A_ROW)]
    wide = max(sum(tile.width + GUTTER for _, tile in row) for row in rows) + GUTTER
    sheet = Image.new("RGB", (wide, sum(max(tile.height for _, tile in row) + WRITTEN + GUTTER for row in rows) + GUTTER), "#ffffff")
    pen = ImageDraw.Draw(sheet)
    top = GUTTER
    for row in rows:
        left = GUTTER
        tall = max(tile.height for _, tile in row)
        for caption, tile in row:
            sheet.paste(tile, (left, top + tall - tile.height))
            pen.text((left + tile.width / 2, top + tall + WRITTEN / 2), caption, fill=WORD_INK, font=letters, anchor="mm")
            left += tile.width + GUTTER
        top += tall + WRITTEN + GUTTER

    return sheet


def counts_after_o(words: tuple[str, ...]) -> tuple[dict[str, int], dict[str, int], float]:
    """
    For every word how often it stands in the paragraphs of language A and how often right after a word
    that ends in o; and the share of all words with a word before them that follow a word ending in o.
    """
    lines = [line.words for line in q_marker.read_lines(TRANSLITERATION) if line.locus_type == "P" and line.language == "A"]
    pairs = [(before, word) for line in lines for before, word in zip(line, line[1:])]
    counts = {word: sum(line.count(word) for line in lines) for word in words}
    after_o = {word: sum(1 for before, found in pairs if found == word and before.endswith("o")) for word in words}
    return counts, after_o, sum(1 for before, _ in pairs if before.endswith("o")) / len(pairs)


def loci_of_letter(letter: str) -> list[str]:
    """
    The loci of the transliteration where the letter stands in the text, once for every time it stands;
    comments in angle brackets and the numbers of rare signs are not read.
    """
    out = []
    for line in TRANSLITERATION.read_text(encoding="latin-1").splitlines():
        locus = re.match(r"<(f\w+\.\d+)[^>]*>(.*)", line)
        if locus:
            out += [locus[1]] * re.sub(r"<[^>]*>|@\d+;", " ", locus[2]).count(letter)
    return out


def beside(ink: tuple[tuple[float, float], ...], side: str, apart: float) -> str:
    """
    A path beside an inscription of the centre: through three points of its ink (angle and distance from the
    centre, read off the scan in the order of reading), moved `apart` points to the side named (toward the
    centre, away from it, clockwise or anticlockwise) and made a little longer at both ends.
    """
    points = [at(radius, angle) for angle, radius in ink]
    (x1, y1), (x3, y3) = points[0], points[-1]
    length = math.hypot(x3 - x1, y3 - y1)
    along = ((x3 - x1) / length, (y3 - y1) / length)
    best = None
    for sign in (1, -1):
        normal = (-along[1] * sign, along[0] * sign)
        mx, my = points[1][0] + normal[0] * apart, points[1][1] + normal[1] * apart
        radius = math.hypot(mx - wheel.OUTER, my - wheel.OUTER)
        angle = (math.degrees(math.atan2(mx - wheel.OUTER, wheel.OUTER - my)) - ink[1][0] + 180) % 360 - 180
        score = {"in": -radius, "out": radius, "cw": angle, "ccw": -angle}[side]
        if best is None or score > best[0]:
            best = (score, normal)

    normal = best[1]
    moved = [(x + normal[0] * apart, y + normal[1] * apart) for x, y in points]
    (sx, sy), (mx, my), (ex, ey) = moved
    sx, sy, ex, ey = sx - along[0] * LONGER, sy - along[1] * LONGER, ex + along[0] * LONGER, ey + along[1] * LONGER
    cx, cy = 2 * mx - (sx + ex) / 2, 2 * my - (sy + ey) / 2
    return f"M {sx:.1f} {sy:.1f} Q {cx:.1f} {cy:.1f} {ex:.1f} {ey:.1f}"


def lettered(path: str, text: str) -> list[str]:
    """
    A word of the centre of the wheel written along a path, blue with a white edge.
    """
    return [
        f'<text font-family="DejaVu Sans Mono, monospace" font-weight="bold" font-size="{INNER}" {edge}><textPath href="#{path}" startOffset="50%" text-anchor="middle">{text}</textPath></text>'
        for edge in ('stroke="#ffffff" stroke-width="11" stroke-linejoin="round" fill="#ffffff"', 'fill="#0a2f9c"')
    ]


def at(radius: float, angle: float) -> tuple[float, float]:
    turn = math.radians(angle)
    return wheel.OUTER + radius * math.sin(turn), wheel.OUTER - radius * math.cos(turn)


def inside(drawn: str) -> str:
    return re.sub(r"^<svg[^>]*>|</svg>$", "", drawn)


def quartered(items: list[Item], bounds: list[float]) -> list[list[Item]]:
    """
    The items of a ring by the quarter their start falls into, every quarter in the order of the ring from
    its own bound on.
    """
    out: list[list[Item]] = [[] for _ in bounds]
    for item in items:
        out[quarter_of(item, bounds)].append(item)
    return [sorted(found, key=lambda item: (item[1] - bounds[k]) % 360) for k, found in enumerate(out)]


def quarter_of(item: Item, bounds: list[float]) -> int:
    return max(range(len(bounds)), key=lambda k: -((item[1] - bounds[k]) % 360))


def middle(item: Item) -> float:
    return (item[1] + ((item[2] - item[1]) % 360) / 2) % 360


def apart(first: float, second: float) -> float:
    return min((first - second) % 360, (second - first) % 360)


def clock(angle: float) -> str:
    hours = angle / 30
    whole = int(hours) or 12
    return f"{whole}" if hours - int(hours) < 0.25 else f"mezi {whole} a {whole % 12 + 1}" if hours - int(hours) < 0.75 else f"{whole % 12 + 1}"


def single(text: str) -> bool:
    return "@" in text or len(corpus.glyphs_of(text.replace("'", ""), False)) == 1


def code(text: str) -> str:
    return "`" + text.replace("@", "").replace(";", "") + "`"


if __name__ == "__main__":
    main()
