"""
Illustrations for the pages of remotefox/ that had none (RemoteFox 14 Dec 2026: "mohla bys projit ruzny veci pod
remotefox/ a do tech clanku kde nejsou zadny ilustrace dodelat ilustrace? zacal jsem to ted vic publikovat, a dost
casto lidi nebudou chapat o cem se tam mluvi").

Each figure shows on the scan what the paragraph next to it talks about: where a word stands on the wheel f57v, what
a ruler across the wheel crosses, how a word is cut into the part the text calls a stem and the edit around it.
The wheel, its items and the angle of every glyph come from box.sources.wheel, the leaves from box.sources and
data/line_boxes; nothing is typed in by hand except the numbers quoted from the article a chart stands in (each
chart names the fact they come from).

No null: pictures for the eye.

Run from the repo root (all figures, or the named ones):
PYTHONPATH=scripts ~/voynich_venv/bin/python3 scripts/figures/article_figures.py [name ...]
"""

from __future__ import annotations

import io
import re
import json
import math
import logging
import argparse
from dataclasses import dataclass

import numpy as np
import matplotlib

matplotlib.use("Agg")

from PIL import Image
from box import sources
from PIL import ImageDraw
from PIL import ImageFont
from matplotlib import pyplot
from box.sources import paths
from box.sources import wheel
from figures.theory_page_figures import straightened_strip

FOLDER = paths.ROOT / "images" / "clanky"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
RED = "#d0021b"
BLUE = "#1f5fbf"
GREEN = "#1a8f3c"
ORANGE = "#e07b00"
GREY = "#555555"
PAPER = "#ffffff"
REACH = 1300
MARGIN = 16
LOOSE = 14
INK = "#222222"
PALE = "#eeeeee"
READ_LEAVES = {
    "f66r": ("f66r_sken_s_prepisem.jpg", (40, 170), (46, 19)),
    "f76r": ("f76r_sken_s_prepisem.jpg", (60, 70), (46, 26)),
}
UNWRITTEN = (
    (1, "soeos", ""),
    (1, "soefchees", ""),
    (1, "defo", ""),
    (1, "rkedam", "rke"),
    (1, "dkals", ""),
    (1, "pchchy", "pch"),
    (1, "shkeal", ""),
    (1, "dydas", ""),
    (1, "sher", ""),
    (3, "dkedar", "dke"),
    (3, "deeodal", "dee"),
)
ANATOMY = (
    ("qokeody", ("qo", "k", "e", "o", "dy")),
    ("qokeedy", ("qo", "k", "ee", "", "dy")),
    ("qokedy", ("qo", "k", "e", "", "dy")),
    ("sheody", ("", "sh", "e", "o", "dy")),
    ("shedy", ("", "sh", "e", "", "dy")),
    ("chedy", ("", "ch", "e", "", "dy")),
)
PARTS = (("prefix", BLUE), ("stem", RED), ("run of e", GREEN), ("inserted o", ORANGE), ("ending", BLUE))
BABBLE = (
    ("qokeeody", "qok", "ee + ody", "2"),
    ("qokeody", "qok", "e + ody", "1"),
    ("qokeody", "qok", "e + ody", "1"),
    ("qokar", "qok", "ar", "0"),
)

log = logging.getLogger("article_figures")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("names", nargs="*", help="figures to draw; all when left out")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    unknown = set(args.names) - set(FIGURES)
    if unknown:
        raise ValueError(f"unknown figures {sorted(unknown)}; known: {sorted(FIGURES)}")

    FOLDER.mkdir(parents=True, exist_ok=True)
    for name in args.names or FIGURES:
        picture = FIGURES[name]()
        target = FOLDER / f"{name}.jpg"
        picture.convert("RGB").save(target, quality=88)
        log.info("%s: %d x %d", target.relative_to(paths.ROOT), picture.width, picture.height)


def zero_and_ruler() -> Image.Image:
    """
    The start line of the wheel and a ruler laid across its centre: what the two straight lines cross.

    The start line at 309 degrees runs through the `v` of ring 1, the first `o` of the row, `daiin` of ring 3 and
    the `v` of ring 4. The ruler from the start of `okeey` (ring 1) through the centre comes out at `okey`.
    """
    sheet = WheelSheet.opened()
    rings = wheel.rings()
    okeey = named(rings[1], "okeey")
    okey = named(rings[1], "okey")
    qokar = named(rings[1], "qokar")
    start = wheel.geometry().quarters[0]

    sheet.ray(start + 0.45, BLUE, 0, REACH - 30)
    sheet.ray(okeey.start, RED, 0, REACH - 60)
    sheet.ray(okeey.start + 180, RED, 0, REACH - 60)
    for ring in (1, 3, 4):
        crossed = next(item for item in rings[ring] if covers(item, start + 0.45))
        sheet.band(ring, crossed, BLUE)
    sheet.band(2, wheel.row()[0], BLUE)
    sheet.band(1, okeey, RED)
    sheet.band(1, okey, RED)
    sheet.band(1, qokar, GREEN)
    sheet.label("start line", REACH - 110, start - 7, BLUE)
    sheet.label("okeey", REACH - 40, middle(okeey) + 4, RED)
    sheet.label("okey", REACH - 40, middle(okey) + 5, RED)
    sheet.label("qokar: the only q", REACH - 20, middle(qokar) + 9, GREEN)
    sheet.label("ruler", 380, okeey.start - 12, RED)

    cuts = [
        ("okeey, ring 1 at 202°", item_cut(1, okeey), RED),
        ("okey, ring 1 at 22°, straight across", item_cut(1, okey), RED),
        ("qokar, ring 1 at 227°", item_cut(1, qokar), GREEN),
    ]
    return beside(sheet.finished(1500), column(cuts, 620))


def unwritten_words() -> Image.Image:
    """The eleven words of rings 1 and 3 that the text of the book never writes, numbered on the wheel and cut out."""
    sheet = WheelSheet.opened()
    rings = wheel.rings()
    cuts = []
    for number, (ring, name, left) in enumerate(UNWRITTEN, start=1):
        item = named(rings[ring], name)
        colour = RED if ring == 1 else BLUE
        inner, outer = wheel.INK_BANDS[ring]
        sheet.band(ring, item, colour)
        sheet.label(str(number), outer + 62 if ring == 1 else inner - 58, middle(item), colour, 60)
        said = f"{left} | {name[len(left):]}" if left else name
        cuts.append((f"{number}  {said}  (ring {ring})", item_cut(ring, item, 110), colour))

    half = (len(cuts) + 1) // 2
    return beside(sheet.finished(1300), beside(column(cuts[:half], 430), column(cuts[half:], 430)))


def daiin_readings() -> Image.Image:
    """`daiin` on the wheel: a whole item of ring 3, and `aiin` standing alone right after it and on ring 4."""
    rings = wheel.rings()
    first, second, alone = rings[3][0], rings[3][26], rings[3][27]
    fourth = named(rings[4], "aiin")
    before, after = rings[4][fourth.place - 1], rings[4][fourth.place + 1]
    cuts = [
        (
            "daiin as one whole item (ring 3, at the start line)",
            span_cut(3, first.start, first.end, 190, marks=[(first.start, first.end, RED)]),
            RED,
        ),
        (
            "d + aiin: the second daiin of ring 3, and aiin standing alone right after it",
            span_cut(3, second.start, alone.end, 190, marks=[(alone.start, alone.end, BLUE)]),
            BLUE,
        ),
        (
            "aiin alone among the single signs of ring 4",
            span_cut(4, before.start, after.end, 190, marks=[(fourth.start, fourth.end, BLUE)]),
            BLUE,
        ),
    ]
    return column(cuts, 1300)


def pieces_of_word() -> Image.Image:
    """
    One word of f66r taken apart into pieces that stand on the wheel (the only worked example, I290): `qokeeody` is
    the start of `qokar` (ring 1) and the end of `oteeody` (ring 4).
    """
    sheet = WheelSheet.opened()
    rings = wheel.rings()
    qokar = named(rings[1], "qokar")
    oteeody = named(rings[4], "oteeody")
    sheet.band(1, qokar, RED)
    sheet.band(4, oteeody, BLUE)
    sheet.label("qokar", REACH - 30, middle(qokar) + 9, RED)
    sheet.label("oteeody", 400, middle(oteeody), BLUE)
    cuts = [
        ("qok | ar, ring 1: the word takes the start", item_cut(1, qokar, 190), RED),
        ("ot | eeody, ring 4: and the end", item_cut(4, oteeody, 190), BLUE),
    ]
    line = titled(
        leaf_cut("f66r", "f66r.54", 1800),
        "The word as the scribe wrote it: qokeeody opens line 5 of the text of f66r (and returns twice, shorter by one e)",
    )
    return stacked(beside(sheet.finished(1100), column(cuts, 700)), line)


def eod_on_wheel() -> Image.Image:
    """The four items of the wheel that carry `e o d`: two on ring 3, two on ring 4; ring 1 has only `-ody`."""
    sheet = WheelSheet.opened()
    rings = wheel.rings()
    cuts = []
    for ring, name, colour, radius in (
        (3, "okeeod", BLUE, 830),
        (3, "deeodal", BLUE, 830),
        (4, "teodar", RED, 440),
        (4, "oteeody", RED, 440),
    ):
        item = named(rings[ring], name)
        sheet.band(ring, item, colour)
        sheet.label(name, radius, middle(item), colour, 50)
        cuts.append((f"{name} (ring {ring})", item_cut(ring, item, 170), colour))

    karody = named(rings[1], "karody")
    sheet.band(1, karody, GREY)
    sheet.label("karody: only -ody", REACH - 40, middle(karody) + 10, GREY, 46)
    return beside(sheet.finished(1300), column(cuts, 640))


def babble_line() -> Image.Image:
    """Line 3 of f76r with its reading: four almost identical words side by side."""
    return titled(
        leaf_cut("f76r", "f76r.3", 1800, share=0.58),
        "f76r, the start of line 3: qokeey · qokey · qokeed · okedy, four neighbours that differ by one sign",
    )


def sign_before_line() -> Image.Image:
    """The top of f66r: a column of words, a column of single signs, and the lines of text they stand before."""
    name, (_, top), _ = READ_LEAVES["f66r"]
    frame = line_frame("f66r", [f"f66r.{line}" for line in range(50, 59)])
    picture = Image.open(paths.ROOT / "images" / "teorie" / name).convert("RGB")
    cut = picture.crop((0, frame[1] - top - 70, 1500, frame[3] - top + 14))
    sheet = Image.new("RGB", (cut.width, cut.height + 96), PAPER)
    sheet.paste(cut, (0, 96))
    pen = ImageDraw.Draw(sheet)
    letters = ImageFont.truetype(BOLD, 30)
    for said, start, end, colour, row in (
        ("column of words", 20, 215, BLUE, 0),
        ("column of signs", 222, 330, RED, 1),
        ("lines of text", 345, 1480, INK, 0),
    ):
        pen.line((start, 84, end, 84), fill=colour, width=6)
        pen.text((start, 22 + 36 * row), said, fill=colour, font=letters, anchor="lm")
    return sheet


def word_anatomy() -> Image.Image:
    """Six frequent words cut the way the article cuts them: prefix, stem, run of `e`, inserted `o`, ending."""
    cell, tall, first = 250, 86, 330
    sheet = Image.new("RGB", (first + cell * len(PARTS) + MARGIN, 150 + tall * len(ANATOMY) + MARGIN), PAPER)
    pen = ImageDraw.Draw(sheet)
    head = ImageFont.truetype(BOLD, 32)
    small = ImageFont.truetype(SANS, 22)
    mono = ImageFont.truetype(MONO, 46)
    for column_index, (said, colour) in enumerate(PARTS):
        across = first + cell * column_index + cell / 2
        pen.text((across, 44), said, fill=colour, font=head, anchor="mm")
    pen.text((first + cell * 1.5, 86), "a sign of the wheel's row", fill=RED, font=small, anchor="mm")
    pen.text((first + cell * 2.5, 86), "one e, two, three", fill=GREEN, font=small, anchor="mm")
    pen.text((first + cell * 3.5, 86), "there or not", fill=ORANGE, font=small, anchor="mm")
    for row, (word, pieces) in enumerate(ANATOMY):
        down = 130 + tall * row
        pen.text((MARGIN + 10, down + tall / 2), word, fill=INK, font=mono, anchor="lm")
        for column_index, piece in enumerate(pieces):
            colour = PARTS[column_index][1]
            box = (first + cell * column_index + 8, down + 8, first + cell * (column_index + 1) - 8, down + tall - 8)
            pen.rectangle(
                box,
                outline=colour if piece else "#cccccc",
                width=4 if piece else 2,
                fill=tinted(colour) if piece else PAPER,
            )
            pen.text(
                ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2),
                piece or "–",
                fill=colour if piece else "#bbbbbb",
                font=mono,
                anchor="mm",
            )
    return sheet


def babble_as_digits() -> Image.Image:
    """
    The reading proposed in section 7 of the article, on the first four words of line 5 of f66r: the stem `qok`
    stays, only the edit changes, and each edit is read as a small digit. A hypothesis, drawn so it can be followed.
    """
    line = leaf_cut("f66r", "f66r.54", 1800)
    wide, tall = 1800 // len(BABBLE), 330
    grid = Image.new("RGB", (1800, tall), PAPER)
    pen = ImageDraw.Draw(grid)
    mono = ImageFont.truetype(MONO, 44)
    digit = ImageFont.truetype(BOLD, 96)
    small = ImageFont.truetype(SANS, 24)
    for place, (word, stem, edit, number) in enumerate(BABBLE):
        left = place * wide + 20
        pen.text((left + (wide - 40) / 2, 30), word, fill=INK, font=mono, anchor="mm")
        split = left + (wide - 40) * 0.36
        pen.rectangle((left, 66, split - 4, 150), outline=GREY, width=4, fill=PALE)
        pen.text(((left + split) / 2, 108), stem, fill=GREY, font=mono, anchor="mm")
        pen.rectangle((split + 4, 66, left + wide - 40, 150), outline=ORANGE, width=4, fill=tinted(ORANGE))
        pen.text(((split + left + wide - 36) / 2, 108), edit, fill=ORANGE, font=mono, anchor="mm")
        pen.text(((left + split) / 2, 172), "stem: stays", fill=GREY, font=small, anchor="mm")
        pen.text(((split + left + wide - 36) / 2, 172), "edit: changes", fill=ORANGE, font=small, anchor="mm")
        pen.text((left + (wide - 40) / 2, 260), number, fill=ORANGE, font=digit, anchor="mm")
    return stacked(
        titled(line, "f66r, line 5: qokeeody · qokeody · qokeody · qokar"),
        titled(
            grid, "The proposal: the finger stays on the stem, each edit is one small digit; two digits make one letter"
        ),
    )


def stem_shift() -> Image.Image:
    """One copy of the row of seventeen straightened from the scan: the stem names a place, the edit a short step from it."""
    row = wheel.row()[:17]
    inner, outer = wheel.INK_BANDS[2]
    first = row[0].start - 3.2
    span = (row[-1].end + 3.2 - first) % 360
    strip = straightened_strip(
        np.asarray(Image.open(paths.F57V_SCAN).convert("RGB")), first, span, outer + LOOSE, inner - LOOSE
    )
    strip = strip.resize((1800, round(strip.height * 1800 / strip.width)), Image.LANCZOS)
    sheet = Image.new("RGB", (1800, strip.height + 250), PAPER)
    sheet.paste(strip, (0, 90))
    pen = ImageDraw.Draw(sheet)
    letters = ImageFont.truetype(MONO, 30)
    small = ImageFont.truetype(BOLD, 28)

    def across(angle: float) -> float:
        return (angle - first) % 360 / span * 1800

    stem = next(index for index, item in enumerate(row) if item.text == "k")
    for index, item in enumerate(row):
        said = item.text.replace("@", "").replace(";", "")
        pen.text(
            (across(middle(item)), 30), str(index + 1), fill="#888888", font=ImageFont.truetype(SANS, 22), anchor="mm"
        )
        pen.text((across(middle(item)), 64), said, fill=RED if index == stem else INK, font=letters, anchor="mm")
        step = index - stem
        if step and abs(step) <= 3:
            pen.text((across(middle(item)), strip.height + 128), f"{step:+d}", fill=ORANGE, font=small, anchor="mm")
            pen.line(
                (across(middle(row[stem])), strip.height + 100, across(middle(item)), strip.height + 100),
                fill=ORANGE,
                width=5,
            )
            pen.line(
                (across(middle(item)), strip.height + 92, across(middle(item)), strip.height + 108),
                fill=ORANGE,
                width=5,
            )

    pen.rectangle((across(row[stem].start) - 8, 92, across(row[stem].end) + 8, 88 + strip.height), outline=RED, width=6)
    pen.text((across(middle(row[stem])), strip.height + 128), "stem", fill=RED, font=small, anchor="mm")
    pen.text(
        (900, strip.height + 200),
        "place written = place of the stem + the step the edit says (a hypothesis of the article, not a result)",
        fill=INK,
        font=ImageFont.truetype(SANS, 28),
        anchor="mm",
    )
    return sheet


def eod_shares() -> Image.Image:
    """Two bar charts with the numbers the article quotes from FAKTA I416 to I418: how often `e…d` and how often with `o`."""
    figure, (density, share) = pyplot.subplots(1, 2, figsize=(15, 4.6), gridspec_kw={"width_ratios": [1, 1.5]})
    density.barh(["language A", "language B"], [2.8, 22.7], color=[BLUE, RED])
    density.set_title("Words with a run of e followed by (o) d\nshare of all words, %", fontsize=13)
    for down, value in enumerate((2.8, 22.7)):
        density.text(value + 0.5, down, f"{value} %", va="center", fontsize=13)
    density.set_xlim(0, 30)
    density.invert_yaxis()

    names = ["language A", "language B", "hand 2 (baths)", "hand 3 (stars)", "hand 5 (the wheel's leaves)"]
    values = [89.3, 9.0, 3.9, 12.0, 30.2]
    share.barh(names, values, color=[BLUE, RED, "#c98a8a", "#c98a8a", ORANGE])
    share.set_title("Of those words, how many have the o inserted, %", fontsize=13)
    for down, value in enumerate(values):
        share.text(value + 1, down, f"{value} %", va="center", fontsize=13)
    share.set_xlim(0, 105)
    share.invert_yaxis()
    for axis in (density, share):
        axis.spines[["top", "right"]].set_visible(False)
        axis.tick_params(labelsize=13)
    figure.tight_layout(rect=(0, 0.05, 1, 1))
    figure.text(0.99, 0.01, "numbers: FAKTA I416, I417, I418", ha="right", fontsize=10, color="#666666")
    held = io.BytesIO()
    figure.savefig(held, format="png", dpi=120)
    pyplot.close(figure)
    return Image.open(held).convert("RGB")


def two_paragraphs() -> Image.Image:
    """
    The eleven lines of f57r: the scan and next to it the transliteration, a word with `e…od` in red and a word
    with `e…d` without the `o` in blue. The first paragraph (lines 1 to 5) is red, the second blue.
    """
    box = (330, 150, 2330, 1030)
    scale = 0.6
    scan = Image.open(paths.DATA / "scans" / "f57r.jpg").convert("RGB").crop(box)
    scan = scan.resize((round(scan.width * scale), round(scan.height * scale)), Image.LANCZOS)
    sheet = Image.new("RGB", (scan.width + 1060, scan.height + 70), PAPER)
    sheet.paste(scan, (0, 0))
    pen = ImageDraw.Draw(sheet)
    mono = ImageFont.truetype(MONO, 22)
    lines = sources.page("f57r").lines()
    middles = line_middles("f57r")
    for line in lines:
        down = (middles[line[0].locus] - box[1]) * scale
        across = scan.width + 24
        pen.text((across, down), line[0].locus.split(".")[1].rjust(2), fill="#888888", font=mono, anchor="lm")
        across += 44
        for word in line:
            colour = RED if re.search(r"e+od", word.written) else BLUE if re.search(r"e+d", word.written) else "#777777"
            pen.text((across, down), word.written, fill=colour, font=mono, anchor="lm")
            across += pen.textlength(word.written + " ", font=mono)

    gap = ((middles["f57r.5"] + middles["f57r.6"]) / 2 - box[1]) * scale
    pen.line((scan.width + 16, gap, sheet.width - 16, gap), fill="#999999", width=2)
    legend = ImageFont.truetype(BOLD, 24)
    pen.text((scan.width + 24, scan.height + 30), "red: run of e + o + d", fill=RED, font=legend, anchor="lm")
    pen.text((scan.width + 360, scan.height + 30), "blue: run of e + d, no o", fill=BLUE, font=legend, anchor="lm")
    pen.text(
        (24, scan.height + 30),
        "f57r, the leaf behind the wheel: paragraph 1 (lines 1–5), paragraph 2 (lines 6–11)",
        fill=INK,
        font=ImageFont.truetype(SANS, 24),
        anchor="lm",
    )
    return sheet


@dataclass
class WheelSheet:
    """The wheel cut square from the scan, with a pen that draws by distance from the centre and angle."""

    picture: Image.Image
    veil: Image.Image

    @classmethod
    def opened(cls) -> WheelSheet:
        cx, cy = wheel.SCAN_CENTRE
        scan = Image.open(paths.F57V_SCAN).convert("RGB")
        picture = Image.new("RGB", (2 * REACH, 2 * REACH), PAPER)
        picture.paste(scan, (REACH - cx, REACH - cy))
        return cls(picture, Image.new("RGBA", picture.size, (0, 0, 0, 0)))

    def point(self, radius: float, angle: float) -> tuple[float, float]:
        return REACH + radius * math.sin(math.radians(angle)), REACH - radius * math.cos(math.radians(angle))

    def ray(self, angle: float, colour: str, inner: float, outer: float, width: int = 7) -> None:
        ImageDraw.Draw(self.veil).line((self.point(inner, angle), self.point(outer, angle)), fill=colour, width=width)

    def band(self, ring: int, item: wheel.Item, colour: str) -> None:
        """A frame around the item on its ring, lightly filled."""
        inner, outer = wheel.INK_BANDS[ring]
        span = (item.end - item.start) % 360
        angles = [item.start - 0.6 + (span + 1.2) * step / 40 for step in range(41)]
        outline = [self.point(outer + LOOSE, angle) for angle in angles] + [
            self.point(inner - LOOSE, angle) for angle in reversed(angles)
        ]
        pen = ImageDraw.Draw(self.veil)
        red, green, blue = (int(colour[k : k + 2], 16) for k in (1, 3, 5))
        pen.polygon(outline, fill=(red, green, blue, 46))
        pen.line(outline + outline[:1], fill=colour, width=7, joint="curve")

    def label(self, text: str, radius: float, angle: float, colour: str, size: int = 54) -> None:
        """The text centred at the point, moved inside the sheet when it would run over its edge."""
        letters = ImageFont.truetype(BOLD, size)
        pen = ImageDraw.Draw(self.veil)
        across, down = self.point(radius, angle)
        half = pen.textlength(text, font=letters) / 2 + 14
        across = min(max(across, half), self.veil.width - half)
        down = min(max(down, size), self.veil.height - size)
        pen.text((across, down), text, fill=colour, font=letters, anchor="mm", stroke_width=7, stroke_fill=PAPER)

    def finished(self, size: int) -> Image.Image:
        merged = Image.alpha_composite(self.picture.convert("RGBA"), self.veil)
        return merged.convert("RGB").resize((size, size), Image.LANCZOS)


def item_cut(
    ring: int,
    item: wheel.Item,
    tall: int = 150,
    marks: list[tuple[float, float, str]] | None = None,
    cuts: list[float] | None = None,
) -> Image.Image:
    """The item straightened from the scan, with a little of its neighbours, at a height of `tall` points."""
    return span_cut(ring, item.start, item.end, tall, marks, cuts)


def span_cut(
    ring: int,
    start: float,
    end: float,
    tall: int,
    marks: list[tuple[float, float, str]] | None = None,
    cuts: list[float] | None = None,
) -> Image.Image:
    """
    The stretch of a ring between two angles straightened from the scan.

    Args:
        ring: The ring, 1 to 4.
        start: The angle the stretch starts at; 1.5 degrees are added on both sides.
        end: The angle it ends at.
        tall: The height of the strip in points.
        marks: Stretches to frame, each (from, to, colour) in angles.
        cuts: Angles to draw a cut at.

    Returns:
        The strip, the angle running to the right.
    """
    inner, outer = wheel.INK_BANDS[ring]
    first = start - 1.5
    span = (end - start) % 360 + 3.0
    pixels = np.asarray(Image.open(paths.F57V_SCAN).convert("RGB"))
    strip = straightened_strip(pixels, first, span, outer + LOOSE, inner - LOOSE)
    strip = strip.resize((round(strip.width * tall / strip.height), tall), Image.LANCZOS)
    pen = ImageDraw.Draw(strip)
    for begun, ended, colour in marks or []:
        pen.rectangle(
            (
                (begun - first) % 360 / span * strip.width - 5,
                5,
                (ended - first) % 360 / span * strip.width + 5,
                tall - 6,
            ),
            outline=colour,
            width=5,
        )
    for angle in cuts or []:
        across = (angle - first) % 360 / span * strip.width
        for down in range(0, tall, 18):
            pen.line((across, down, across, down + 10), fill=RED, width=5)
    return strip


def line_frame(leaf: str, loci: list[str]) -> tuple[int, int, int, int]:
    """The box around the frames of these lines on the scan of the leaf (data/line_boxes)."""
    points = [
        point
        for line in line_polygons(leaf)
        if line["locus"] in loci
        for polygon in line["polygons"]
        for point in polygon
    ]
    if not points:
        raise ValueError(f"no frames of {loci} on {leaf}")
    return min(x for x, _ in points), min(y for _, y in points), max(x for x, _ in points), max(y for _, y in points)


def line_middles(leaf: str) -> dict[str, float]:
    """For every line of the leaf the middle height of its frame."""
    return {
        line["locus"]: float(np.mean([y for polygon in line["polygons"] for _, y in polygon]))
        for line in line_polygons(leaf)
    }


def line_polygons(leaf: str) -> list[dict]:
    return json.loads((paths.DATA / "line_boxes" / f"{leaf}.json").read_text(encoding="utf-8"))["pages"][0]["lines"]


def leaf_cut(leaf: str, locus: str, wide: int, share: float = 1.0) -> Image.Image:
    """
    One line cut from the picture of the leaf with its reading written over the words, laid level.

    The lines of the leaves sink or rise along the page, so a box around a line would take its neighbours too:
    every column of the picture is taken around the middle of the line's frame at that column.

    Args:
        leaf: The leaf, a key of READ_LEAVES.
        locus: The line.
        wide: The width of the result in points.
        share: The part of the line to take, from its left end.

    Returns:
        The line as a level strip.
    """
    name, (left, top), (above, below) = READ_LEAVES[leaf]
    points = np.array(
        [
            point
            for line in line_polygons(leaf)
            if line["locus"] == locus
            for polygon in line["polygons"]
            for point in polygon
        ],
        dtype=float,
    )
    if not len(points):
        raise ValueError(f"no frame of {locus} on {leaf}")

    pixels = np.asarray(Image.open(paths.ROOT / "images" / "teorie" / name).convert("RGB"))
    start = max(int(points[:, 0].min()) - left - 30, 0)
    end = min(int(points[:, 0].max()) - left + 30, pixels.shape[1])
    across = np.arange(start, start + round((end - start) * share))
    middle_of = np.polyval(np.polyfit(points[:, 0] - left, points[:, 1] - top, 2), across)
    down = np.clip(np.rint(middle_of[None, :] + np.arange(-above, below)[:, None]).astype(int), 0, pixels.shape[0] - 1)
    cut = Image.fromarray(pixels[down, across[None, :]])
    return cut.resize((wide, round(cut.height * wide / cut.width)), Image.LANCZOS)


def titled(picture: Image.Image, title: str) -> Image.Image:
    """The picture under one line of title."""
    sheet = Image.new("RGB", (picture.width, picture.height + 56), PAPER)
    sheet.paste(picture, (0, 56))
    ImageDraw.Draw(sheet).text((MARGIN, 28), title, fill=INK, font=ImageFont.truetype(BOLD, 28), anchor="lm")
    return sheet


def stacked(upper: Image.Image, lower: Image.Image) -> Image.Image:
    """Two pictures one under the other on white, both centred."""
    sheet = Image.new("RGB", (max(upper.width, lower.width), upper.height + lower.height + MARGIN), PAPER)
    sheet.paste(upper, ((sheet.width - upper.width) // 2, 0))
    sheet.paste(lower, ((sheet.width - lower.width) // 2, upper.height + MARGIN))
    return sheet


def tinted(colour: str) -> str:
    """The colour mixed far into white, for the fill of a cell."""
    red, green, blue = (int(colour[k : k + 2], 16) for k in (1, 3, 5))
    return "#{:02x}{:02x}{:02x}".format(*(round(255 - (255 - part) * 0.12) for part in (red, green, blue)))


def column(cuts: list[tuple[str, Image.Image, str]], wide: int) -> Image.Image:
    """Cuts one under another, each under its caption in its colour, on a sheet `wide` points wide."""
    letters = ImageFont.truetype(BOLD, 30)
    fitted = [
        (
            caption,
            (
                cut
                if cut.width <= wide - 2 * MARGIN
                else cut.resize((wide - 2 * MARGIN, round(cut.height * (wide - 2 * MARGIN) / cut.width)), Image.LANCZOS)
            ),
            colour,
        )
        for caption, cut, colour in cuts
    ]
    sheet = Image.new("RGB", (wide, sum(cut.height + 80 for _, cut, _ in fitted) + MARGIN), PAPER)
    pen = ImageDraw.Draw(sheet)
    top = MARGIN
    for caption, cut, colour in fitted:
        pen.text((MARGIN, top + 20), caption, fill=colour, font=letters, anchor="lm")
        sheet.paste(cut, (MARGIN, top + 44))
        pen.rectangle((MARGIN - 2, top + 42, MARGIN + cut.width + 1, top + 45 + cut.height), outline=colour, width=3)
        top += cut.height + 80
    return sheet


def beside(left: Image.Image, right: Image.Image) -> Image.Image:
    """Two pictures side by side on white, the right one centred by height."""
    sheet = Image.new("RGB", (left.width + right.width, max(left.height, right.height)), PAPER)
    sheet.paste(left, (0, (sheet.height - left.height) // 2))
    sheet.paste(right, (left.width, (sheet.height - right.height) // 2))
    return sheet


def named(items: list[wheel.Item], text: str, nth: int = 0) -> wheel.Item:
    """The nth item of a ring with this reading."""
    return [item for item in items if item.text == text][nth]


def covers(item: wheel.Item, angle: float) -> bool:
    return (angle - item.start) % 360 <= (item.end - item.start) % 360


def middle(item: wheel.Item) -> float:
    return (item.start + ((item.end - item.start) % 360) / 2) % 360


FIGURES = {
    "zero_and_ruler": zero_and_ruler,
    "unwritten_words": unwritten_words,
    "daiin_readings": daiin_readings,
    "pieces_of_word": pieces_of_word,
    "eod_on_wheel": eod_on_wheel,
    "babble_line": babble_line,
    "sign_before_line": sign_before_line,
    "word_anatomy": word_anatomy,
    "babble_as_digits": babble_as_digits,
    "stem_shift": stem_shift,
    "eod_shares": eod_shares,
    "two_paragraphs": two_paragraphs,
}


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        log.error("%s", error)
        raise SystemExit(1) from error
