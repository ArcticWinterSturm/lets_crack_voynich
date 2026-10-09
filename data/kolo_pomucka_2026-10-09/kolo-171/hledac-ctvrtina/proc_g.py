"""
Procedure (g), a try of my own: one sign of a word of the column names the quarter (it stands under 171, the
hypothesis of trial 7), the other signs of the word are places of the row in that quarter, and the word of
the wheel that stands under that place is written into the line.

Most signs of the column of f66r are signs of the row itself (o l d r x f/p 169 t y c 172), so every line
whose sign the row has gives a place of the row; the row repeats, so the place is four rays, one in each
quarter.

Cells     For every line whose sign is a sign of the row and every quarter: the words of rings 1, 3 and 4
          whose ink stands under the ink of that sign of the row (words of WORD glyphs and more), and those
          of them the line writes: a word of the line holds the word of the wheel whole, or is at least
          CLOSE alike to it.
Any       Lines that write a word of a cell of their sign in any quarter, against the signs dealt again
          among the lines.
Named     For the words of the column that have a sign under 171 (s, y, sh, o, l) and another sign that is a
          place of the row: the cell of that place in the quarter the first sign names. A line fits when it
          writes a word of that cell. Against it the same lines with the cell of the same place in the other
          three quarters, and the named quarters dealt again among those lines.

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/proc_g.py
"""

from __future__ import annotations

import random
import common
import statistics
import f66r_along_rings as along

CLOSE = 0.8
ROW_NAMES = {"169": ("169v",), "f": ("f", "p"), "p": ("f", "p"), "r": ("r",)}
QUARTERS = range(1, common.QUARTERS + 1)

Cells = dict[tuple[str, int], list[common.Item]]


def main() -> None:
    drawn = common.wheel()
    found = common.items(drawn)
    row = common.row_of(drawn)
    lines = [line for line in common.lines_of_leaf() if line.number]
    in_row = {item.text for item in row}
    placed = [line for line in lines if any(name in in_row for name in ROW_NAMES.get(line.sign, (line.sign,)))]
    cells = {(sign, quarter): cell(row, found, sign, quarter) for sign in dict.fromkeys(line.sign for line in placed) for quarter in QUARTERS}

    print("== the cells: the words under every sign of the row the column uses, quarter by quarter ==")
    for sign in dict.fromkeys(line.sign for line in placed):
        print(f"  {sign:<4} " + "   ".join(f"q{quarter}: {' '.join(item.text for item in cells[sign, quarter]) or '-'}" for quarter in QUARTERS))
    print()

    print("== every line whose sign is a sign of the row: the words of its cells it writes ==")
    for line in placed:
        print(f"  line {line.number:>2} {line.word:<7} {line.sign:<4} " + "   ".join(f"q{quarter}: {' '.join(written(line, cells[line.sign, quarter])) or '-'}" for quarter in QUARTERS))
    signs = [line.sign for line in placed]
    any_quarter = lambda line, sign: any(written(line, cells[sign, quarter]) for quarter in QUARTERS)
    real = sum(any_quarter(line, sign) for line, sign in zip(placed, signs))
    counts = []
    for number in range(common.DEALS):
        again = list(signs)
        random.Random(common.SEED + number).shuffle(again)
        counts.append(sum(any_quarter(line, sign) for line, sign in zip(placed, again)))
    print(f"  lines that write a word of a cell of their sign in some quarter: {real} of {len(placed)}; signs dealt again usually {statistics.median(counts):g} (as many or more in {sum(count >= real for count in counts)} of {common.DEALS})\n")

    print("== the quarter named by a sign under 171 of the same word of the column ==")
    named = []
    for line in placed:
        if line.sign in common.UNDER_171:
            continue

        quarters = sorted({common.QUARTER_OF_SIGN[other.sign][0] for other in lines if other.word == line.word and other.sign in common.UNDER_171})
        if len(quarters) != 1:
            continue

        named.append((line, quarters[0]))
        print(f"  line {line.number:>2} {line.word:<7} {line.sign:<4} named q{quarters[0]}   " + "   ".join(f"q{quarter}: {' '.join(written(line, cells[line.sign, quarter])) or '-'}" for quarter in QUARTERS) + f"   {'fits' if written(line, cells[line.sign, quarters[0]]) else 'no'}")
    fits = lambda line, quarter: bool(written(line, cells[line.sign, quarter]))
    real = sum(fits(line, quarter) for line, quarter in named)
    print(f"  fits at {real} of {len(named)}")
    for by in (1, 2, 3):
        print(f"    with the quarter {by} further round: {sum(fits(line, (quarter - 1 + by) % common.QUARTERS + 1) for line, quarter in named)} of {len(named)}")
    every = [sum(fits(line, quarter) for line, _ in named) for quarter in QUARTERS]
    print(f"    with every line put into one quarter: " + " ".join(f"q{quarter}: {count}" for quarter, count in zip(QUARTERS, every)))


def cell(row: list[common.virtual.Standing], found: list[common.Item], sign: str, quarter: int) -> list[common.Item]:
    """
    The words of rings 1, 3 and 4 whose ink stands under the ink of the sign of the row in the quarter.
    """
    places = [item for place, item in enumerate(row) if place // common.QUARTER + 1 == quarter and item.text in ROW_NAMES.get(sign, (sign,))]
    return [item for item in found if item.is_word and any(overlap(item, place) for place in places)]


def overlap(item: common.Item, place: common.virtual.Standing) -> bool:
    return (place.start - item.start) % 360 <= (item.end - item.start) % 360 or (item.start - place.start) % 360 <= (place.end - place.start) % 360


def written(line: common.TextLine, items: list[common.Item]) -> list[str]:
    out = []
    for item in items:
        for word in line.written:
            if holds(word, item.glyphs) or along.likeness("".join(word), item.text) >= CLOSE:
                out.append(f"{''.join(word)}={item.text}")
    return list(dict.fromkeys(out))


def holds(longer: common.Glyphs, piece: common.Glyphs) -> bool:
    return any(longer[at : at + len(piece)] == piece for at in range(len(longer) - len(piece) + 1))


if __name__ == "__main__":
    main()
