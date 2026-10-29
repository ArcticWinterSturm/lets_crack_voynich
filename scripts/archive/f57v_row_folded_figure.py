"""
The row of seventeen of the wheel of f57v folded at its ninth place: every place beside the place that
mirrors it (1 and 17, 2 and 16, up to 8 and 10), cut from the scan in all four quarters (the chapter "Kolo je
dešifrovací pomůcka" of remotefox_analyza_spojeni_dokumentu.md, trial 19). An instruction of the papal
chancery of the 15th century writes the seventeen consonants backwards under themselves and gives the middle,
ninth one a sign of its own (Meister 1906, p. 18): a key that needs one row and no second wheel.

Picture   images/teorie/f57v_rada_prelozena.jpg: nine rows, a place and its mirror place in the four
          quarters; the ninth place stands alone.
Mirrored  Where the two signs of a mirror pair stand together elsewhere: among the pairs of signs before the
          lines of f66r (paired as in f66r_sign_pairs.py), among neighbouring single signs of ring 4 (ar and
          aiin count as signs there) and among neighbouring marks of rings 1 and 3 (the letters of a mark of
          two letters count as neighbours). Beside each count the same count with the signs dealt again
          DEALS times: the signs of the column into new pairs, the signs of a ring into a new order over
          their own places.

The fold itself has stood on the page since 8. 10. 2026 (section "Geometrie kola", f57v_geometry_figure.py).
New here are the cut signs side by side and the three counts. The counts were made after the fold was seen
and say only whether mirror pairs are written together elsewhere, not whether the fold is meant.

169 of the leaf is 169v of the row, 195 is taken as 172, p as f; the doubted r of ring 4 is taken as the sign
of the twelfth place.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_row_folded_figure.py > f57v_row_folded_figure_run.txt
"""

from __future__ import annotations

import random
import f66r_figure as leaf
import f57v_reading as reading
import f66r_sign_pairs as pairs
import f66r_wheel_match as match
import f57v_turntable as turntable
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from lines import GLYPHS

PICTURE = "f57v_rada_prelozena.jpg"
ROW = "prstenec2"
INNER = "prstenec4"
WORD_RINGS = ("prstenec1", "prstenec3")
PLACES = 17
MIDDLE = 9
DOUBTED = "r?"
AS_IN_ROW = {"169": "169v", "195": "172", "p": "f"}
UNITS = ("ar", "aiin")
DEALS = 2000
SEED = 20261010
SMALLER = 0.42
LABEL = 190
GAP = 26
HEAD = 64


def main() -> None:
    items = reading.joined(turntable.ring_items())
    row = [key(ROW, item) for item in items[ROW][:PLACES]]
    mirror = {row[place]: row[PLACES - 1 - place] for place in range(PLACES) if place != MIDDLE - 1}

    print("== the row folded at its ninth place ==")
    for place in range(MIDDLE - 1):
        print(f"  {place + 1:>2} {row[place]:<5} {PLACES - place:>2} {row[PLACES - 1 - place]}")
    print(f"  {MIDDLE:>2} {row[MIDDLE - 1]} (p in the third and the fourth quarter) stands alone\n")

    rows = leaf.read_rows()
    signs = [as_in_row(match.shown(sign.text)) for sign in rows["znak"]]
    kept, taken = pairs.column_pairs(rows)
    column = [(signs[first], signs[second]) for first, second in taken]
    pool = [sign for pair in column for sign in pair]
    dealt = [found(in_twos(shuffled(pool, number)), mirror) for number in range(DEALS)]
    said("the pairs of signs before the lines of f66r", column, mirror, dealt)

    for name in (INNER,) + WORD_RINGS:
        sequence = entries(name, items[name])
        dealt = [found(neighbours(over_own_places(sequence, number)), mirror) for number in range(DEALS)]
        said(f"neighbouring signs of {name}", neighbours(sequence), mirror, dealt)

    folded(items[ROW], row).save(figures.FOLDER / PICTURE, quality=90)


def key(name: str, item: reading.Item) -> str:
    return DOUBTED if reading.doubted(name, item) else as_in_row(match.shown(item[0]))


def as_in_row(text: str) -> str:
    return AS_IN_ROW.get(text, text)


def entries(name: str, items: list[reading.Item]) -> list[str | None]:
    """
    The signs of a ring in its order, a word as a gap (None): a single sign as itself, a mark of two letters
    as its two letters, and on ring 4 the units ar and aiin as signs of their own.
    """
    sequence: list[str | None] = []
    for item in items:
        text = match.shown(item[0])
        if "@" in item[0] or len(GLYPHS.findall(text)) == 1 or (name == INNER and text in UNITS):
            sequence.append(key(name, item))
        elif (name, text) in reading.RED:
            sequence += [as_in_row(glyph) for glyph in GLYPHS.findall(text)]
        else:
            sequence.append(None)
    return sequence


def neighbours(sequence: list[str | None]) -> list[tuple[str, str]]:
    return [(one, other) for one, other in zip(sequence, sequence[1:] + sequence[:1]) if one is not None and other is not None]


def in_twos(signs: list[str]) -> list[tuple[str, str]]:
    return [(signs[at], signs[at + 1]) for at in range(0, len(signs) - 1, 2)]


def shuffled(signs: list[str], number: int) -> list[str]:
    dealt = signs[:]
    random.Random(SEED + number).shuffle(dealt)
    return dealt


def over_own_places(sequence: list[str | None], number: int) -> list[str | None]:
    dealt = iter(shuffled([sign for sign in sequence if sign is not None], number))
    return [None if sign is None else next(dealt) for sign in sequence]


def found(together: list[tuple[str, str]], mirror: dict[str, str]) -> list[tuple[str, str]]:
    return [(one, other) for one, other in together if mirror.get(one) == other]


def said(title: str, together: list[tuple[str, str]], mirror: dict[str, str], dealt: list[list[tuple[str, str]]]) -> None:
    real = found(together, mirror)
    counts = [len(pairs_found) for pairs_found in dealt]
    print(f"== {title} ==")
    print(f"  {len(together)} pairs; mirror pairs among them {len(real)}: {', '.join(f'{one} {other}' for one, other in real) or '-'}")
    print(f"  dealt again {sum(counts) / DEALS:.2f} on average, as many or more in {sum(count >= len(real) for count in counts)} of {DEALS}\n")


def folded(row_items: list[reading.Item], row: list[str]) -> Image.Image:
    scan = Image.open(turntable.SCAN).convert("RGB")
    letters, small = ImageFont.truetype(figures.MONO, 30), ImageFont.truetype(figures.MONO, 24)
    cut = {place: shrunk(figures.sign_in_all_quarters(scan, row_items, place)) for place in range(1, PLACES + 1)}
    wide, tall = cut[1].size
    sheet = Image.new("RGB", (2 * (LABEL + wide) + GAP, HEAD + MIDDLE * (tall + 14) + 6), "white")
    pen = ImageDraw.Draw(sheet)
    pen.text((10, 8), "místo řady, znak a jeho podoba v 1. až 4. čtvrtině", font=small, fill="black")
    pen.text((LABEL + wide + GAP, 8), "místo naproti přes devátý znak", font=small, fill="black")
    for number, place in enumerate(range(1, MIDDLE + 1)):
        top = HEAD + number * (tall + 14)
        pen.text((10, top + tall // 2 - 18), f"{place:>2} {row[place - 1]}" + (" / p" if place == MIDDLE else ""), font=letters, fill="black")
        sheet.paste(cut[place], (LABEL, top))
        if place == MIDDLE:
            pen.text((LABEL + wide + GAP, top + tall // 2 - 34), "prostřední místo: jediné,", font=small, fill="black")
            pen.text((LABEL + wide + GAP, top + tall // 2), "které se mezi čtvrtinami mění", font=small, fill="black")
            continue

        other = PLACES + 1 - place
        sheet.paste(cut[other], (LABEL + wide + GAP, top))
        pen.text((LABEL + 2 * wide + GAP + 12, top + tall // 2 - 18), f"{other:>2} {row[other - 1]}", font=letters, fill="black")

    return sheet


def shrunk(picture: Image.Image) -> Image.Image:
    return picture.resize((int(picture.width * SMALLER), int(picture.height * SMALLER)), Image.LANCZOS)


if __name__ == "__main__":
    main()
