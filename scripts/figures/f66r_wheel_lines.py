"""
The words of the column of words of f66r joined by lines to the places of the wheel of f57v that stand nearest to
them, for remotefox_analyza_kola.md (images/teorie/f66r_slova_cary_na_kolo.jpg). The wheel with its reading
stands on the left and the leaf with its reading on the right, as the two halves of the sheet lie, so the
column of words faces the wheel.

Links     LINKS, to be edited by hand: for every word of the column how near the wheel comes to it (KINDS)
          and the places it is joined with, each a ring and the items that stand there side by side in the
          order of the ring. A word with no place gets no line. The table is that of theory 22 of
          remotefox_analyza_spojeni_dokumentu.md (measured by f66r_words_from_wheel.py, FAKTA I84) with the
          start of ring 1 read `saly`; nothing is measured here. A place named must stand on its ring just
          once, otherwise the script stops. Kind "before": the place was near only on the reading till 2 Nov 2026
          (`y` `dar` is now `y` `d` `as`, `o` `r?` is now `o` `s?`, f57v_reading.SPLIT and DOUBTED_AS); the line
          stays, in its own drawing, so that the picture does not claim the nearness and does not lose it.
Colours   Words joined with the same place share a colour, and all the places of a word have its colour
          (COLOURS, in the order the words come up in LINKS). The ink of the place on the wheel and the ink
          of the word on the leaf are marked over in it; a word with no place is marked grey.
Wheel     theory_page_figures.overlaid: the scan with the reading as RemoteFox reads the wheel
          (f57v_reading.py), the marks over the ink lying under the labels. A line ends in the middle of the
          ink of its place.
Leaf      The picture of f66r_figure.py as it lies on the disk (run that script first), made LEAF_HEIGHT
          points high. Where the ink of a word of the column starts and ends is found as there (extent), in
          the paler ink (PALE): most of `rary` has faded.
Lines     Straight, with a white edge, drawn over both pictures; how a kind is drawn is in KINDS (width,
          dash and gap in points; no dash is a full line).

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f66r_wheel_lines.py > f66r_wheel_lines_run.txt
"""

from __future__ import annotations

import math
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from f57v_reading import Item
from f57v_reading import joined
from figures import f66r_figure as leaf
from figures import f57v_turntable as wheel
from figures import theory_page_figures as figures

PICTURE = figures.FOLDER / "f66r_slova_cary_na_kolo.jpg"
KINDS = {
    "whole": ("celé slovo", 10, None),
    "letter": ("o písmeno vedle", 6, None),
    "part": ("ze dvou třetin", 6, (26, 16)),
    "before": ("jen při čtení do 2. 11. (y dar, o r)", 4, (8, 14)),
}
LINKS = (
    ("rary", "before", (("prstenec4", ("y", "d", "as")),)),
    ("sals", "letter", (("prstenec1", ("saly",)),)),
    ("qor", "before", (("prstenec4", ("o", "s")),)),
    ("dary", "before", (("prstenec4", ("y", "d", "as")),)),
    ("ykeol", "part", (("prstenec3", ("lkeeol",)),)),
    ("saly", "whole", (("prstenec1", ("saly",)),)),
    ("salf", "letter", (("prstenec1", ("saly",)),)),
    ("fary", "before", (("prstenec4", ("y", "d", "as")),)),
    ("qotesy", "part", (("prstenec1", ("otey",)), ("prstenec3", ("otey",)))),
    ("ykaly", None, ()),
    ("doly", "letter", (("prstenec1", ("d", "o", "l")),)),
    ("saiin", "whole", (("prstenec1", ("saiin",)),)),
    ("qokal", "letter", (("prstenec1", ("qokar",)),)),
    ("qolsa", None, ()),
    ("raral", None, ()),
)
COLOURS = ("#e6007e", "#00a651", "#ff8c00", "#00a0c6", "#7b2cbf", "#8b4513", "#c8a400", "#111111")
UNJOINED = "#777777"
LEAF_HEIGHT = 2200
GAP = 70
PAPER = "#ffffff"
EDGE = 5
MARK = 85
SOLID = 235
LEGEND = (40, 24)
LEGEND_LETTER = 30
LEGEND_LINE = 150
LEGEND_ROW = 46

Place = tuple[str, Item]


def main() -> None:
    items = joined(wheel.ring_items())
    rows = leaf.read_rows()["slovo"]
    if [row.text for row in rows] != [word for word, _, _ in LINKS]:
        raise ValueError(f"LINKS names {[word for word, _, _ in LINKS]}, the column has {[row.text for row in rows]}")

    joins = [(word, kind, [(ring, place_of(items[ring], texts)) for ring, texts in places]) for word, kind, places in LINKS]
    colours = colours_of(joins)

    marks = [figures.marked_over(ring, item, colour) for (ring, _), (item, colour) in colours.items()]
    sheet, wheel_at, leaf_at, shrunk = laid_out(items, marks)
    ink = leaf.inked(Image.open(leaf.SCAN).convert("RGB"), leaf.PALE)
    over = Image.new("RGBA", sheet.size, (0, 0, 0, 0))
    pen = ImageDraw.Draw(over)
    for row, (word, kind, places) in zip(rows, joins):
        left, right = leaf.extent(ink, row, leaf.WORDS_COLUMN, leaf.WORD_ENDS, widest=True)
        box = [on_leaf(left, row.top, shrunk, leaf_at), on_leaf(right, row.bottom, shrunk, leaf_at)]
        colour = colours[(places[0][0], places[0][1][0])][1] if places else UNJOINED
        pen.rectangle(box, fill=tinted(colour, MARK))
        for ring, item in places:
            _, width, dashes = KINDS[kind]
            line(pen, on_wheel(ring, item, wheel_at), on_leaf(left - 8, row.middle, shrunk, leaf_at), colour, width, dashes)

    legend(pen, sheet.height)
    Image.alpha_composite(sheet.convert("RGBA"), over).convert("RGB").save(PICTURE, quality=88)
    report(joins)


def laid_out(items: dict[str, list[Item]], marks: list[str]) -> tuple[Image.Image, tuple[int, int], tuple[int, int], float]:
    """
    The sheet with the wheel on the left (the scan with the reading, `marks` under the labels) and the picture
    of the leaf on the right, the corners of the two on it and how much the leaf was shrunk.
    """
    scan = Image.open(wheel.SCAN).convert("RGB")
    cx, cy = wheel.CENTRE
    drawn = figures.overlaid(scan.crop((cx - wheel.OUTER, cy - wheel.OUTER, cx + wheel.OUTER, cy + wheel.OUTER)), items, marks)
    written = Image.open(leaf.PICTURE).convert("RGB")
    shrunk = LEAF_HEIGHT / written.height
    sheet = Image.new("RGB", (drawn.width + GAP + round(written.width * shrunk), LEAF_HEIGHT), PAPER)
    wheel_at = (0, (LEAF_HEIGHT - drawn.height) // 2)
    leaf_at = (drawn.width + GAP, 0)
    sheet.paste(drawn, wheel_at)
    sheet.paste(written.resize((round(written.width * shrunk), LEAF_HEIGHT), Image.LANCZOS), leaf_at)
    return sheet, wheel_at, leaf_at, shrunk


def place_of(ring: list[Item], texts: tuple[str, ...]) -> Item:
    """
    The items of a ring that stand side by side and read `texts`, as one item from the start of the first to
    the end of the last.
    """
    runs = [[ring[(first + step) % len(ring)] for step in range(len(texts))] for first in range(len(ring))]
    found = [run for run in runs if tuple(text for text, _, _ in run) == texts]
    if len(found) != 1:
        raise ValueError(f"{' '.join(texts)} stands on the ring {len(found)} times")

    return " ".join(texts), found[0][0][1], found[0][-1][2]


def colours_of(joins: list[tuple[str, str | None, list[Place]]]) -> dict[tuple[str, str], tuple[Item, str]]:
    """
    The colour of every place of the wheel that some word is joined with: that of the first place of the
    word, a new one when the place has none yet.
    """
    left = list(COLOURS)
    places = {}
    for word, _, found in joins:
        if not found:
            continue

        first = (found[0][0], found[0][1][0])
        if first not in places and not left:
            raise ValueError(f"no colour left for {word}: {len(COLOURS)} colours")

        colour = places[first][1] if first in places else left.pop(0)
        for ring, item in found:
            places.setdefault((ring, item[0]), (item, colour))

    return places


def on_wheel(ring: str, item: Item, corner: tuple[int, int]) -> tuple[float, float]:
    inner, outer = figures.RING_INK[ring]
    return wheel_point((inner + outer) / 2, figures.middle(item), corner)


def wheel_point(radius: float, angle: float, corner: tuple[int, int]) -> tuple[float, float]:
    x, y = figures.at(radius, angle)
    return corner[0] + x * figures.OVERLAID / (2 * wheel.OUTER), corner[1] + y * figures.OVERLAID / (2 * wheel.OUTER)


def on_leaf(across: float, down: float, shrunk: float, corner: tuple[int, int]) -> tuple[float, float]:
    return corner[0] + (across - leaf.SHOWN[0]) * shrunk, corner[1] + (down - leaf.SHOWN[1]) * shrunk


def line(pen: ImageDraw.ImageDraw, start: tuple[float, float], end: tuple[float, float], colour: str, width: int, dashes: tuple[int, int] | None, solid: int = SOLID) -> None:
    """
    A line with a white edge; with `dashes` (the length of a dash and of a gap) it is cut into dashes. `solid`
    is how much of what lies under it the line covers, of 255.
    """
    length = math.dist(start, end)
    dash, gap = dashes or (length, 0)
    pieces = []
    done = 0.0
    while done < length:
        pieces.append((done / length, min(done + dash, length) / length))
        done += dash + gap

    for wider, fill in ((2 * EDGE, tinted("#ffffff", solid)), (0, tinted(colour, solid))):
        for first, last in pieces:
            pen.line([between(start, end, first), between(start, end, last)], fill=fill, width=width + wider)

    for point in (start, end):
        pen.ellipse([point[0] - width, point[1] - width, point[0] + width, point[1] + width], fill=tinted(colour, 255), outline="#ffffff", width=2)


def between(start: tuple[float, float], end: tuple[float, float], share: float) -> tuple[float, float]:
    return start[0] + (end[0] - start[0]) * share, start[1] + (end[1] - start[1]) * share


def tinted(colour: str, alpha: int) -> tuple[int, int, int, int]:
    return int(colour[1:3], 16), int(colour[3:5], 16), int(colour[5:7], 16), alpha


def legend(pen: ImageDraw.ImageDraw, height: int) -> None:
    """
    What the kinds of lines and the grey mark mean, in the corner under the wheel.
    """
    letters = ImageFont.truetype(figures.MONO, LEGEND_LETTER)
    across = LEGEND[0]
    down = height - LEGEND[1] - LEGEND_ROW * (len(KINDS) + 1)
    for name, width, dashes in KINDS.values():
        line(pen, (across, down), (across + LEGEND_LINE, down), "#111111", width, dashes)
        pen.text((across + LEGEND_LINE + 24, down), name, font=letters, fill="#111111", anchor="lm")
        down += LEGEND_ROW

    pen.rectangle([across, down - 14, across + LEGEND_LINE, down + 14], fill=tinted(UNJOINED, MARK))
    pen.text((across + LEGEND_LINE + 24, down), "na kole nic blízkého", font=letters, fill="#111111", anchor="lm")


def report(joins: list[tuple[str, str | None, list[Place]]]) -> None:
    print("### Slova sloupce f66r a místa kola, se kterými jsou spojená\n")
    print("| slovo | jak blízko | na kole | kde |")
    print("|---|---|---|---|")
    for word, kind, places in joins:
        near = KINDS[kind][0] if kind else "nic blízkého"
        stands = "; ".join(figures.code(item[0]) for _, item in places) or "–"
        where = "; ".join(f"prstenec {ring[-1]}, {figures.middle(item):.0f}°" for ring, item in places) or "–"
        print(f"| {figures.code(word)} | {near} | {stands} | {where} |")

    counts = {name: sum(1 for _, kind, _ in joins if kind == key) for key, (name, _, _) in KINDS.items()}
    print("\n" + ", ".join(f"{name}: {count}" for name, count in counts.items()) + f", nic blízkého: {sum(1 for _, kind, _ in joins if kind is None)}.")
    print(f"Čar: {sum(len(places) for _, _, places in joins)}, míst na kole: {len({(ring, item[0]) for _, _, places in joins for ring, item in places})}.")


if __name__ == "__main__":
    main()
