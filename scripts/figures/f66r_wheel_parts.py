"""
The words of the column of words of f66r cut into their parts by the rules of the project, and every part joined
by a line to the places of the wheel of f57v where it stands, for remotefox_analyza_kola.md
(images/teorie/f66r_casti_slov_cary_na_kolo.jpg). The same sheet as f66r_wheel_lines.py (the wheel on the
left, the leaf on the right), but nothing is chosen by hand: the parts and the places follow from the rules.

Parts     A word is first cut where the corpus cuts it as two words written without a space
          (data/corpus/tokens.tsv: the careful cut, and the loose one where the careful one leaves the word
          whole). The second word of the column stands in the transliteration as `rals`; we read `sals` and
          cut it at the same glyph. Every piece is then parted by word_parts into start, core and ending.
Alone     A part stands on the wheel by itself where an item of rings 1, 3 and 4 reads it, or two to four
          single signs side by side do (the forms of FAKTA I84). The row of seventeen (ring 2) is left out:
          it is the alphabet, every sign of it stands there four times. The whole word is looked for the
          same way.
Inside    A part of two glyphs or more that stands nowhere by itself and lies, as a run of whole glyphs,
          inside just one item of rings 1, 3 and 4 or one inscription of the centre is joined with that
          one; where in its ink the run lies is estimated from the order of the glyphs. A part that lies
          inside several gets no line, and neither does a part the wheel has nowhere.
Lines     KINDS: the whole word, a part of two glyphs or more standing by itself, a part inside one item
          (width, dash and gap, how solid). One part has one colour through the picture (COLOURS, in the
          order the parts with a line come up); a part with no line is grey.
Signs     A part of one glyph gets no line. Every such sign stands on the wheel as a mark in two to eight
          places, and the lines to all of them (106) hid the other 19 and said nothing. Such a part is
          marked in a colour of its own (SIGN) and its places are in the printout.
Leaf      The ink of every word of the column is marked over part by part, each part as wide as its share of
          the glyphs (glyphs are not equally wide, so the bounds are approximate), and the parts are written
          under the word.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f66r_wheel_parts.py > f66r_wheel_parts_run.txt
"""

from __future__ import annotations

import csv
import lines
import word_parts
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from f57v_reading import Item
from f57v_reading import CENTRE
from f57v_reading import joined
from dataclasses import dataclass
from figures import f66r_figure as leaf
from figures import f57v_turntable as wheel
from figures import f66r_wheel_lines as sheet_of
from figures import theory_page_figures as figures

PICTURE = figures.FOLDER / "f66r_casti_slov_cary_na_kolo.jpg"
TOKENS = Path("corpus/tokens.tsv")
CUTS = ("careful", "loose")
RINGS = ("prstenec1", "prstenec3", "prstenec4")
LONGEST_RUN = 4
KINDS = {
    "whole": ("celé slovo stojí na kole", 10, None, 235),
    "part": ("část slova stojí na kole sama", 6, None, 235),
    "inside": ("část je jen uvnitř jednoho slova kola", 5, (22, 14), 235),
}
WHOLE = "#111111"
COLOURS = ("#e6007e", "#00a651", "#ff8c00", "#00a0c6", "#7b2cbf", "#8b4513", "#c8a400", "#d62c2c", "#1c5fd4", "#2e9e44", "#b0127a", "#5f6b00", "#00776b", "#9a4dff")
UNJOINED = "#777777"
SIGN = "#4a90d9"
MARK = 95
LETTER = 22
LEGEND_LETTER = 30
LEGEND_LINE = 150
LEGEND_ROW = 46
LEGEND = (40, 24)


@dataclass
class Part:
    text: str
    first: int
    glyphs: int


@dataclass
class Target:
    kind: str
    shown: str
    radius: float
    angle: float
    ring: str | None = None
    item: Item | None = None


def main() -> None:
    items = joined(wheel.ring_items())
    rows = leaf.read_rows()["slovo"]
    cuts = corpus_cuts(len(rows))
    words = [(row, parts_of(row.text, cuts[number])) for number, row in enumerate(rows)]
    targets = {text: targets_of(text, items, whole=False) for _, parts in words for text in dict.fromkeys(part.text for part in parts)}
    wholes = {row.text: targets_of(row.text, items, whole=True) for row, _ in words}
    lined = [text for text, found in targets.items() if any(target.kind in KINDS for target in found)]
    if len(lined) > len(COLOURS):
        raise ValueError(f"{len(lined)} parts with a line, {len(COLOURS)} colours")

    colours = dict(zip(lined, COLOURS))
    marks = [figures.marked_over(target.ring, target.item, colours[text]) for text in lined for target in targets[text] if target.ring]
    marks += [figures.marked_over(target.ring, target.item, WHOLE) for found in wholes.values() for target in found]
    sheet, wheel_at, leaf_at, shrunk = sheet_of.laid_out(items, marks)

    ink = leaf.inked(Image.open(leaf.SCAN).convert("RGB"), leaf.PALE)
    over = Image.new("RGBA", sheet.size, (0, 0, 0, 0))
    pen = ImageDraw.Draw(over)
    letters = ImageFont.truetype(figures.MONO, LETTER)
    for row, parts in words:
        left, right = leaf.extent(ink, row, leaf.WORDS_COLUMN, leaf.WORD_ENDS, widest=True)
        count = sum(part.glyphs for part in parts)
        for target in wholes[row.text]:
            draw(pen, target, wheel_at, sheet_of.on_leaf(left - 8, row.middle, shrunk, leaf_at), WHOLE)

        for part in parts:
            start = left + (right - left) * part.first / count
            end = left + (right - left) * (part.first + part.glyphs) / count
            colour = colours.get(part.text, SIGN if targets[part.text] else UNJOINED)
            pen.rectangle([sheet_of.on_leaf(start, row.top, shrunk, leaf_at), sheet_of.on_leaf(end, row.bottom, shrunk, leaf_at)], fill=sheet_of.tinted(colour, MARK), outline="#ffffff")
            for target in targets[part.text]:
                if target.kind in KINDS:
                    draw(pen, target, wheel_at, sheet_of.on_leaf((start + end) / 2, row.bottom, shrunk, leaf_at), colour)

        under = sheet_of.on_leaf(left, row.bottom + 6, shrunk, leaf_at)
        pen.text(under, "·".join(part.text for part in parts), font=letters, fill="#111111", anchor="lt", stroke_width=3, stroke_fill="#ffffff")

    legend(pen, sheet.height)
    Image.alpha_composite(sheet.convert("RGBA"), over).convert("RGB").save(PICTURE, quality=88)
    report(words, cuts, targets, wholes)


def corpus_cuts(count: int) -> list[list[int]]:
    """
    For every word of the column the numbers of glyphs of the pieces the corpus cuts it into: the first of
    CUTS that cuts the word, one piece when none does.
    """
    with TOKENS.open(encoding="utf-8") as table:
        column = {int(row["locus"]): row for row in csv.DictReader(table, delimiter="\t") if row["page"] == leaf.LEAF and row["kind"] == "L" and row["locus"].isdigit()}

    cuts = []
    for number in range(1, count + 1):
        cut = next((column[number][layer] for layer in CUTS if " " in column[number][layer]), column[number]["written"])
        cuts.append([len(glyphs_of(piece)) for piece in cut.split()])

    return cuts


def parts_of(word: str, cut: list[int]) -> list[Part]:
    """
    The parts of a word: the pieces of the cut, each parted into start, core and ending.
    """
    glyphs = glyphs_of(word)
    if sum(cut) != len(glyphs):
        raise ValueError(f"{word}: the corpus cuts {sum(cut)} glyphs, the word has {len(glyphs)}")

    parts = []
    done = 0
    for length in cut:
        for text in word_parts.parts(glyphs[done : done + length]):
            if text != "-":
                parts.append(Part(text, done, len(glyphs_of(text))))
                done += len(glyphs_of(text))

    return parts


def glyphs_of(text: str) -> tuple[str, ...]:
    return tuple(lines.GLYPHS.findall(text))


def targets_of(text: str, items: dict[str, list[Item]], whole: bool) -> list[Target]:
    """
    The places of the wheel a part (or a whole word) is joined with: where it stands by itself, and failing
    that the one item or inscription it lies inside.
    """
    alone = [Target("whole" if whole else "part" if len(glyphs_of(text)) > 1 else "sign", span(run)[0], ring_radius(name), figures.middle(span(run)), name, span(run)) for name in RINGS for run in runs(items[name]) if "".join(found for found, _, _ in run) == text]
    if alone or whole or len(glyphs_of(text)) < 2:
        return alone

    inside = [target for name in RINGS for item in items[name] for target in within(text, item[0], name, item)]
    inside += [target for written, ink, _, _ in wheel.CENTRE_INK for target in within(text, CENTRE.get(written, written), None, None, ink)]
    return inside if len(inside) == 1 else []


def runs(ring: list[Item]) -> list[list[Item]]:
    """
    Every item of a ring by itself and every two to LONGEST_RUN single signs standing side by side.
    """
    found = [[item] for item in ring]
    for first in range(len(ring)):
        for length in range(2, LONGEST_RUN + 1):
            run = [ring[(first + step) % len(ring)] for step in range(length)]
            if all(len(glyphs_of(text)) == 1 for text, _, _ in run):
                found.append(run)

    return found


def span(run: list[Item]) -> Item:
    return " ".join(text for text, _, _ in run), run[0][1], run[-1][2]


def ring_radius(name: str) -> float:
    inner, outer = figures.RING_INK[name]
    return (inner + outer) / 2


def within(text: str, holder: str, name: str | None, item: Item | None, ink: tuple[tuple[float, float], ...] = ()) -> list[Target]:
    """
    The places where `text` lies inside `holder` as a run of whole glyphs, each at the share of the ink of
    the holder its glyphs have: along the ring for an item, along the three points of the ink for an
    inscription of the centre.
    """
    part, whole = glyphs_of(text), glyphs_of(holder.replace(" ", ""))
    found = []
    for first in range(len(whole) - len(part) + 1):
        if whole[first : first + len(part)] != part or part == whole:
            continue

        share = (first + len(part) / 2) / len(whole)
        if item:
            found.append(Target("inside", holder, ring_radius(name), (item[1] + (item[2] - item[1]) % 360 * share) % 360, name, item))
            continue

        (a1, r1), (a2, r2), (a3, r3) = ink
        angle, radius = (a1 + (a2 - a1) * share * 2, r1 + (r2 - r1) * share * 2) if share < 0.5 else (a2 + (a3 - a2) * (share - 0.5) * 2, r2 + (r3 - r2) * (share - 0.5) * 2)
        found.append(Target("inside", holder, radius, angle))

    return found


def draw(pen: ImageDraw.ImageDraw, target: Target, wheel_at: tuple[int, int], start: tuple[float, float], colour: str) -> None:
    _, width, dashes, solid = KINDS[target.kind]
    sheet_of.line(pen, sheet_of.wheel_point(target.radius, target.angle, wheel_at), start, colour, width, dashes, solid)


def legend(pen: ImageDraw.ImageDraw, height: int) -> None:
    letters = ImageFont.truetype(figures.MONO, LEGEND_LETTER)
    across = LEGEND[0]
    down = height - LEGEND[1] - LEGEND_ROW * (len(KINDS) + 2)
    for name, width, dashes, solid in KINDS.values():
        sheet_of.line(pen, (across, down), (across + LEGEND_LINE, down), "#111111", width, dashes, solid)
        pen.text((across + LEGEND_LINE + 24, down), name, font=letters, fill="#111111", anchor="lm")
        down += LEGEND_ROW

    for colour, name in ((SIGN, "jeden znak: na kole je značkou na více místech, bez čar"), (UNJOINED, "část na kole sama nestojí")):
        pen.rectangle([across, down - 14, across + LEGEND_LINE, down + 14], fill=sheet_of.tinted(colour, MARK))
        pen.text((across + LEGEND_LINE + 24, down), name, font=letters, fill="#111111", anchor="lm")
        down += LEGEND_ROW


def report(words: list[tuple[leaf.Row, list[Part]]], cuts: list[list[int]], targets: dict[str, list[Target]], wholes: dict[str, list[Target]]) -> None:
    print("### Slova sloupce f66r po částech a kde části stojí na kole\n")
    print("| slovo | řez korpusu | části | celé slovo na kole | části na kole |")
    print("|---|---|---|---|---|")
    for (row, parts), cut in zip(words, cuts):
        glyphs = glyphs_of(row.text)
        pieces = " + ".join(figures.code("".join(glyphs[sum(cut[:k]) : sum(cut[: k + 1])])) for k in range(len(cut))) if len(cut) > 1 else "–"
        stands = "; ".join(placed(target) for target in wholes[row.text]) or "–"
        joined_parts = "; ".join(f"{figures.code(part.text)}: " + (", ".join(placed(target) for target in targets[part.text]) or "–") for part in parts)
        print(f"| {figures.code(row.text)} | {pieces} | {' + '.join(figures.code(part.text) for part in parts)} | {stands} | {joined_parts} |")

    drawn = [target for row, parts in words for part in parts for target in targets[part.text]] + [target for found in wholes.values() for target in found]
    lines_drawn = [target for target in drawn if target.kind in KINDS]
    print("\nČar: " + ", ".join(f"{name} {sum(1 for target in drawn if target.kind == kind)}" for kind, (name, _, _, _) in KINDS.items()) + f"; celkem {len(lines_drawn)}.")
    print("Jednotlivé znaky (bez čar), kolikrát stojí na kole samy: " + ", ".join(f"{figures.code(text)} {len(found)}" for text, found in targets.items() if found and found[0].kind == "sign") + f"; čar by bylo {len(drawn) - len(lines_drawn)}.")
    print("Části, které na kole samy nestojí: " + ", ".join(figures.code(text) for text, found in targets.items() if not found) + ".")


def placed(target: Target) -> str:
    where = f"prstenec {target.ring[-1]}" if target.ring else "střed"
    inside = "uvnitř " if target.kind == "inside" else ""
    return f"{inside}{figures.code(target.shown)} ({where}, {target.angle:.0f}°)"


if __name__ == "__main__":
    main()
