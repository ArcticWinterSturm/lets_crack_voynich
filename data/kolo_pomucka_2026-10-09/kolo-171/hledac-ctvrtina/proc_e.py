"""
Procedure (e): the signs of f66r that do not stand under 171 (x, c, t, p, air, 169, 172, 195, r). Where do
they stand on the wheel of f57v, can a quarter be given to them another way, and is the order of the quarters
down the leaf regular in anything?

Places    Every sign of the column: its places in the row (1 to 17) and where it stands by itself on rings
          1, 3 and 4, with the quarter.
Otherwise A sign left aside gets a quarter when it stands by itself on ring 3 or 4 in one quarter only
          (c, t, 172); r gets the third, where it stands under 171 on ring 1. The rest (x, p, air, 169, 195)
          stays without.
Order     The quarters down the leaf, with the hypothesis alone and with the signs given a quarter
          otherwise: the steps between the quarters of two signs of one word of the column (0, one on
          clockwise, one back, across), and the same between every two lines running.
Row       The signs as places of the row: words of the column with two signs running that are neighbours
          in the row (f 169, c 172, r t, o l).
Halves    The half of the wheel the quarter lies in (the ninth place of the row is f in quarters 1 and 2,
          p in 3 and 4) against the f or p of the line, and against the f or p of its paragraph (trial 9:
          paragraphs 1 and 2 write p, 3 and 4 f, the fifth f in its first line and p after).

Every count against the signs dealt again among their places (DEALS times); inside the paragraphs where said.

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/proc_e.py
"""

from __future__ import annotations

import re
import random
import common
import statistics
from typing import Callable

ROW_NAMES = {"169": "169v"}
OTHERWISE = {"c": (1,), "t": (2,), "172": (4,), "r": (3,)}
STEPS = {0: "the same quarter", 1: "one on, clockwise", 3: "one back", 2: "across"}
LETTER_OF_PARAGRAPH = {1: "p", 2: "p", 3: "f", 4: "f"}
FIFTH = 5
LOOPED = {"p": ("p", "cph"), "f": ("f", "cfh")}
HALF = {1: "f", 2: "f", 3: "p", 4: "p"}

Signs = list[tuple[str, int, int, common.TextLine]]


def main() -> None:
    drawn = common.wheel()
    found = common.items(drawn)
    lines = common.lines_of_leaf()

    places(drawn, found, lines)
    for said, given in (("the hypothesis alone", common.QUARTER_OF_SIGN), ("with the signs given a quarter otherwise", common.QUARTER_OF_SIGN | OTHERWISE)):
        print(f"==== {said} ====")
        order(lines, given)
        halves(lines, given)
    row_neighbours(drawn, lines)


def places(drawn: common.virtual.Wheel, found: list[common.Item], lines: list[common.TextLine]) -> None:
    row = common.row_of(drawn)
    print("== where every sign of the column stands ==")
    for sign in dict.fromkeys(line.sign for line in lines):
        in_row = sorted({place % common.QUARTER + 1 for place, item in enumerate(row) if item.text == ROW_NAMES.get(sign, sign)})
        alone = [f"ring {item.ring[-1]} q{item.quarter} under place {item.place} ({item.start:.0f}-{item.end:.0f})" for item in found if item.text == sign]
        count = sum(1 for line in lines if line.sign == sign)
        print(f"  {sign:<4} {count}x  row place {', '.join(str(place) for place in in_row) or '-':<6} by itself: {'; '.join(alone) or '-'}")
    print()


def order(lines: list[common.TextLine], given: dict[str, tuple[int, ...]]) -> None:
    quarters = [given.get(line.sign, (0,))[0] for line in lines]
    print("  down the leaf: " + " ".join(f"{line.sign}:{quarter or '?'}" for line, quarter in zip(lines, quarters)))
    words = [line.word for line in lines]

    def inside(order: list[int]) -> dict[int, int]:
        return steps([(one, other) for one, other, word, after in zip(order, order[1:], words, words[1:]) if word == after])

    def running(order: list[int]) -> dict[int, int]:
        return steps(list(zip(order, order[1:])))

    for said, count in (("between two signs of one word of the column", inside), ("between every two signs running", running)):
        real = count(quarters)
        print(f"  steps {said}:")
        for step, name in STEPS.items():
            usual, as_many = against(quarters, lambda order: count(order)[step])
            print(f"    {name:<20} {real[step]:>2}   dealt again usually {usual:g} (as many or more in {as_many} of {common.DEALS})")
    print()


def steps(pairs: list[tuple[int, int]]) -> dict[int, int]:
    found = {step: 0 for step in STEPS}
    for one, other in pairs:
        if one and other:
            found[(other - one) % common.QUARTERS] += 1
    return found


def against(values: list[int], count: Callable[[list[int]], int]) -> tuple[float, int]:
    real = count(values)
    counts = []
    for number in range(common.DEALS):
        again = list(values)
        random.Random(common.SEED + number).shuffle(again)
        counts.append(count(again))
    return statistics.median(counts), sum(found >= real for found in counts)


def halves(lines: list[common.TextLine], given: dict[str, tuple[int, ...]]) -> None:
    written = [line for line in lines if line.number]
    named = [line for line in written if given.get(line.sign) or line.sign in HALF.values()]
    sides = [half_of(line.sign, given) for line in named]
    for said, letter in (("the f or p the line writes", letter_of_line), ("the f or p of the paragraph", letter_of_paragraph)):
        letters = [letter(line) for line in named]
        fits = lambda order, letters=letters: sum(side == wanted for side, wanted in zip(order, letters) if wanted)
        real = fits(sides)
        usual, as_many = against_sides(sides, fits, None)
        kept, kept_many = against_sides(sides, fits, [line.paragraph for line in named])
        print(f"  the half of the sign against {said}:")
        print("    " + " ".join(f"{line.sign}:{side}{'=' if side == wanted else '/' if wanted else ' '}{wanted or '-'}" for line, side, wanted in zip(named, sides, letters)))
        print(f"    fits at {real} of {sum(1 for wanted in letters if wanted)}; dealt again usually {usual:g} (as many or more in {as_many} of {common.DEALS}); dealt inside paragraphs usually {kept:g} ({kept_many} of {common.DEALS})")
    print()


def half_of(sign: str, given: dict[str, tuple[int, ...]]) -> str:
    if sign in HALF.values():
        return sign

    return HALF[given[sign][0]]


def letter_of_line(line: common.TextLine) -> str:
    """
    The one of f and p the line writes more often, the gallows that opens a paragraph left out.
    """
    words = line.written[1:] + [line.written[0][1:]] if line.in_paragraph == 1 else line.written
    count = {letter: sum(glyph in kinds for word in words for glyph in word) for letter, kinds in LOOPED.items()}
    if count["p"] == count["f"]:
        return ""

    return max(count, key=count.get)


def letter_of_paragraph(line: common.TextLine) -> str:
    if line.paragraph == FIFTH:
        return "f" if line.in_paragraph == 1 else "p"

    return LETTER_OF_PARAGRAPH[line.paragraph]


def against_sides(sides: list[str], fits: Callable[[list[str]], int], groups: list[int] | None) -> tuple[float, int]:
    real = fits(sides)
    counts = []
    for number in range(common.DEALS):
        rng = random.Random(common.SEED + number)
        again = list(sides)
        for group in set(groups or [0]):
            where = [place for place in range(len(sides)) if not groups or groups[place] == group]
            moved = [sides[place] for place in where]
            rng.shuffle(moved)
            for place, side in zip(where, moved):
                again[place] = side
        counts.append(fits(again))
    return statistics.median(counts), sum(found >= real for found in counts)


def row_neighbours(drawn: common.virtual.Wheel, lines: list[common.TextLine]) -> None:
    row = [item.text for item in common.row_of(drawn)[: common.QUARTER]]
    signs = [ROW_NAMES.get(line.sign, "f" if line.sign == "p" else line.sign) for line in lines]
    words = [line.word for line in lines]

    def neighbours(order: list[str]) -> int:
        blocks = {}
        for sign, word in zip(order, words):
            blocks.setdefault(word, []).append(sign)
        return sum(any(beside(one, other, row) for one, other in zip(group, group[1:])) for group in blocks.values())

    def skipping(order: list[str]) -> int:
        blocks = {}
        for sign, word in zip(order, words):
            blocks.setdefault(word, []).append(sign)
        return sum(any(beside(one, other, row) for one, other in zip(in_row(group, row), in_row(group, row)[1:])) for group in blocks.values())

    print("== signs of one word of the column that are neighbours in the row ==")
    print("  the row: " + " ".join(row))
    blocks = {}
    for sign, word in zip(signs, words):
        blocks.setdefault(word, []).append(sign)
    for word, group in blocks.items():
        pairs = [f"{one} {other}" for one, other in zip(in_row(group, row), in_row(group, row)[1:]) if beside(one, other, row)]
        print(f"  {word:<8} {' '.join(group):<12} {'; '.join(pairs)}")
    for said, count in (("two signs running", neighbours), ("two signs running, signs the row does not have skipped", skipping)):
        real = count(signs)
        counts = []
        for number in range(common.DEALS):
            again = list(signs)
            random.Random(common.SEED + number).shuffle(again)
            counts.append(count(again))
        print(f"  {said}: {real} of {len(blocks)} words; signs dealt again usually {statistics.median(counts):g} (as many or more in {sum(found >= real for found in counts)} of {common.DEALS})")


def in_row(group: list[str], row: list[str]) -> list[str]:
    return [sign for sign in group if sign in row]


def beside(one: str, other: str, row: list[str]) -> bool:
    if one not in row or other not in row or one == other:
        return False

    return any((first - second) % len(row) in (1, len(row) - 1) for first, sign in enumerate(row) if sign == one for second, sign in enumerate(row) if sign == other)


if __name__ == "__main__":
    main()
