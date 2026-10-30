"""
Which signs of the second column of f66r belong to which word of the first column: the reading of the project
and the reading of RemoteFox drawn next to the scan (images/teorie/f66r_bloky_znaku.jpg).

Question  The project gives a word the signs from the one nearest to it in height down to the one before the
          sign nearest to the next word (f66r_wheel_match.groups_of_signs). RemoteFox reads saly with d and sh
          (his transcript) and salf with y and f (10. 10. 2026). Which of the two does the leaf carry?
Measure   For every word of the column the lines of the text just above and just below it and how far they
          are, from the heights of data/f66r_sloupce.tsv, and the sign nearest to the word with the line that
          sign is paired with (f66r_figure.paired_off). A word whose nearest line is not the line of its
          nearest sign is marked: there the rule of the project and the place of the word disagree.
Picture   The stretch of the leaf from the sign of line f66r.61 to the sign of line f66r.67, cut from the
          picture of the scan with the project's reading (f66r_figure), and left of it two columns of
          brackets: the signs of every word by the project and by RemoteFox. Rows he has not spoken about
          stay without a bracket. The numbers are the lines of the text; a line that opens a paragraph has
          the paragraph sign.

No null: this is a look at one leaf. Nothing is merged.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f66r_blocks_figure.py > f66r_blocks_figure_run.txt
"""

from __future__ import annotations

from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from figures import f66r_signs
from figures import f66r_figure as leaf
from figures.theory_page_figures import MONO

READ = Path("../images/teorie/f66r_sken_s_prepisem.jpg")
PICTURE = Path("../images/teorie/f66r_bloky_znaku.jpg")
FIRST_SIGN = 11
LAST_SIGN = 18
ABOVE = 78
BELOW = 42
WIDTH = 1750
PANEL = 560
BARS = {"projekt": 235, "RemoteFox": 470}
NUMBERS = PANEL - 12
REACH = 27
TICK = 14
INKS = {"projekt": "#444444", "RemoteFox": "#1a7f37"}
PALE = "#777777"
STATED = {"saly": ["d", "sh"], "salf": ["y", "f"]}


def main() -> None:
    rows = leaf.read_rows()
    readings = leaf.read_lines()
    line_of = {sign: line for sign, line in leaf.paired_off(rows) if sign is not None and line is not None}
    report(rows, readings, line_of)

    signs = rows["znak"]
    top = signs[FIRST_SIGN].middle - ABOVE
    bottom = signs[LAST_SIGN].middle + BELOW
    upper = leaf.SHOWN[1]
    strip = Image.open(READ).convert("RGB").crop((0, top - upper, WIDTH, bottom - upper))
    sheet = Image.new("RGB", (PANEL + strip.width, strip.height), "#ffffff")
    sheet.paste(strip, (PANEL, 0))
    pen = ImageDraw.Draw(sheet)
    letters = ImageFont.truetype(MONO, 26)
    small = ImageFont.truetype(MONO, 20)

    by_project = dict(zip((word.text for word in rows["slovo"]), places_of(f66r_signs.groups_of_signs(rows))))
    by_remotefox = {name: stated_places(rows, name, texts) for name, texts in STATED.items()}
    for reading, blocks in (("projekt", by_project), ("RemoteFox", by_remotefox)):
        pen.text((BARS[reading] - 8, 8), reading, font=letters, fill=INKS[reading], anchor="ra")
        for name, places in blocks.items():
            bracket(pen, letters, name, [signs[place].middle - top for place in places if FIRST_SIGN <= place <= LAST_SIGN], places, BARS[reading], INKS[reading], sheet.height)

    opening = openers(readings)
    for place, row in enumerate(rows["radek"]):
        if 0 <= row.middle - top <= sheet.height:
            number = readings[place][0].split(".")[-1]
            pen.text((NUMBERS, row.middle - top), number + (" ¶" if place in opening else ""), font=small, fill=PALE, anchor="rm")

    sheet.save(PICTURE, quality=90)
    print(f"\npicture {PICTURE.name}: {sheet.width} x {sheet.height}, signs {FIRST_SIGN + 1} to {LAST_SIGN + 1} of the column")


def report(rows: dict[str, list[leaf.Row]], readings: list[tuple[str, list[str]]], line_of: dict[int, int]) -> None:
    signs, lines = rows["znak"], rows["radek"]
    print("| word | line above | by | line below | by | nearest sign | by | line of that sign | signs by the project | |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for word, group in zip(rows["slovo"], f66r_signs.groups_of_signs(rows)):
        above = [place for place, line in enumerate(lines) if line.middle <= word.middle]
        below = [place for place, line in enumerate(lines) if line.middle > word.middle]
        near_line = min(range(len(lines)), key=lambda place: abs(lines[place].middle - word.middle))
        near_sign = min(range(len(signs)), key=lambda place: abs(signs[place].middle - word.middle))
        cells = [word.text]
        for found, last in ((above, True), (below, False)):
            if not found:
                cells += ["-", "-"]
                continue

            place = found[-1] if last else found[0]
            cells += [readings[place][0], str(abs(lines[place].middle - word.middle))]
        own = line_of.get(near_sign)
        cells += [f66r_signs.shown(signs[near_sign].text), str(abs(signs[near_sign].middle - word.middle)), readings[own][0] if own is not None else "-", " ".join(group)]
        cells.append("the nearest line is " + readings[near_line][0] if own != near_line else "")
        print("| " + " | ".join(cells) + " |")


def places_of(groups: list[list[str]]) -> list[list[int]]:
    """
    The places in the column of signs that every group takes, the groups following each other without a gap.
    """
    out, at = [], 0
    for group in groups:
        out.append(list(range(at, at + len(group))))
        at += len(group)
    return out


def stated_places(rows: dict[str, list[leaf.Row]], name: str, texts: list[str]) -> list[int]:
    """
    Where in the column the signs RemoteFox names for a word stand: the run of those signs nearest to the word.
    """
    signs = rows["znak"]
    word = next(row for row in rows["slovo"] if row.text == name)
    runs = [start for start in range(len(signs) - len(texts) + 1) if [f66r_signs.shown(sign.text) for sign in signs[start : start + len(texts)]] == texts]
    start = min(runs, key=lambda place: abs(signs[place].middle - word.middle))
    return list(range(start, start + len(texts)))


def bracket(pen: ImageDraw.ImageDraw, letters: ImageFont.FreeTypeFont, name: str, heights: list[float], places: list[int], across: int, ink: str, floor: int) -> None:
    """
    One word with its signs: a bar from its first sign to its last with a tick at every sign; a bar that goes
    on beyond the picture runs to its edge.
    """
    if not heights:
        return

    start = 0 if places[0] < FIRST_SIGN else heights[0] - REACH
    end = floor if places[-1] > LAST_SIGN else heights[-1] + REACH
    pen.line([(across, start), (across, end)], fill=ink, width=5)
    for height in heights:
        pen.line([(across, height), (across + TICK, height)], fill=ink, width=5)
    pen.text((across - 12, (max(start, 40) + end) / 2), name, font=letters, fill=ink, anchor="rm")


def openers(readings: list[tuple[str, list[str]]]) -> set[int]:
    ends = leaf.paragraph_ends()
    return {place for place, (locus, _) in enumerate(readings) if place == 0 or readings[place - 1][0] in ends}


if __name__ == "__main__":
    main()
