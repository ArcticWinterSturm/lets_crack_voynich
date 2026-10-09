"""
Are the signs before the lines of f66r the letters that stand under the numbered signs of the row of f57v?
(the chapter "Kolo je dešifrovací pomůcka" of remotefox_analyza_spojeni_dokumentu.md, trial 7; RemoteFox,
9. 10. 2026: a line from the s of ring 4 through the centre ends on sh. Both stand under 171 of the row, in
the first quarter and in the third.)

In Alberti's disk four cells of the fixed ring hold numbers, and the letters of the other ring that stand
under them are the ones written at the head of a line of his table. Here the fixed ring is the row and its
numbers are 169, 170, 171 and 172.

Under     For every quarter the single signs of rings 1, 3 and 4 that stand under its four numbered signs,
          with the wheel as drawn.
Quarter   Every word of the column of the leaf with the signs before its lines, and the quarters in which
          all of them stand under a number (a numbered sign of the leaf counts in any quarter). Twice: with
          ring 4 alone, and with rings 1, 3 and 4.
Across    The observation itself: the words of which two different signs stand under the same numbered sign
          in different quarters, and those where the two quarters lie opposite each other (rings 1, 3 and 4).
Places    The same count for every sign of the row taken by itself, numbered or not: whether 171 is the only
          place of the row that does this (the two r of the row, the fourth and the doubted twelfth sign,
          count as one; f and p of the ninth place apart).
Turned    The counts with ring 4 turned to each of the other PLACES - 1 places of the row. If the wheel is
          meant as drawn, the drawn place should give more than the others.
Dealt     The counts with the signs of the leaf dealt again among its lines, DEALS times (seed SEED); and
          the same dealt only among the lines of one paragraph (the leaf has five), which keeps what kind
          of signs each paragraph has.

The measures were chosen after looking at the leaf, so the checks say how easy each is to get, not how likely
the reading is. 169 of the leaf is 169v of the row, 195 is taken as a numbered sign, a doubted r of the wheel
as r.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_signs_under_numbers.py > f66r_signs_under_numbers_run.txt
"""

from __future__ import annotations

import random
import itertools
import f66r_figure as leaf
import f57v_reading as reading
import f66r_along_rings as along
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import f66r_line_decoding as decoding
from lines import GLYPHS

ROW = virtual.ROW
INNER = "prstenec4"
ALL_RINGS = ("prstenec1", "prstenec3", "prstenec4")
VARIANTS = (("ring 4", (INNER,)), ("rings 1, 3 and 4", ALL_RINGS))
NUMBERED = ("169v", "170", "171", "172")
NUMBERS_OF_LEAF = ("169", "172", "195")
HUB = "171"
QUARTER = 17
QUARTERS = 4
PLACES = 68
OPPOSITE = 2
DEALS = 2000
SEED = 20261009

Blocks = list[tuple[str, list[str]]]
Cells = dict[str, set[tuple[str, int]]]


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    blocks = [(block.word, block.signs) for block in decoding.blocks_of_leaf()]

    print("== the single signs under the numbered signs of the row, the wheel as drawn ==")
    for said, rings in VARIANTS:
        cells = cells_of(wheel, rings)
        print(f"  {said}: " + "   ".join(f"quarter {quarter}: {' '.join(sorted(in_quarter(cells, quarter))) or '-'}" for quarter in range(1, QUARTERS + 1)))
    print("  by sign, rings 1, 3 and 4: " + "   ".join(f"{sign}: {', '.join(f'{number} q{quarter}' for number, quarter in sorted(places))}" for sign, places in sorted(cells_of(wheel, ALL_RINGS).items())))
    print()

    for said, rings in VARIANTS:
        cells = cells_of(wheel, rings)
        print(f"== all signs of a word under the numbers of one quarter, {said} ==")
        for word, signs in blocks:
            quarters = quarters_of(signs, cells)
            print(f"  {word:<8} {' '.join(signs):<12} {'quarter ' + ', '.join(str(quarter) for quarter in quarters) if quarters else '-'}")
        print(f"  words: {in_one_quarter(blocks, cells)} of {len(blocks)}\n")

    cells = cells_of(wheel, ALL_RINGS)
    print("== two different signs of a word under the same numbered sign in different quarters, rings 1, 3 and 4 ==")
    for word, signs in blocks:
        print(f"  {word:<8} {' '.join(signs):<12} {'opposite' if across(signs, cells, OPPOSITE) else 'other quarter' if across(signs, cells, None) else '-'}")
    print(f"  words: {count_across(blocks, cells, None)} of {len(blocks)}, of them with the quarters opposite: {count_across(blocks, cells, OPPOSITE)}\n")

    print("== the same for every sign of the row by itself: is 171 the only such place? ==")
    for sign in row_signs(wheel):
        alone = cells_of(wheel, ALL_RINGS, (sign,))
        print(f"  {sign:<5} words {count_across(blocks, alone, None)}, opposite {count_across(blocks, alone, OPPOSITE)}   under it: {' '.join(sorted(alone)) or '-'}")
    print()

    measures = (
        ("all signs under the numbers of one quarter, ring 4", one_quarter),
        ("two signs under the same number in different quarters", another_quarter),
        ("two signs under the same number in opposite quarters", opposite_quarter),
        (f"two signs under {HUB} in different quarters", another_quarter_of_hub),
        (f"two signs under {HUB} in opposite quarters", opposite_quarter_of_hub),
    )

    print("== the counts with ring 4 turned by so many places of the row (0 is the wheel as drawn) ==")
    turned = [turned_by(wheel, places) for places in range(PLACES)]
    settings = [(cells_of(setting, (INNER,)), cells_of(setting, ALL_RINGS)) for setting in turned]
    for said, count in measures:
        counts = [count(blocks, inner, every) for inner, every in settings]
        print(f"  {said}: " + " ".join(str(found) for found in counts))
        print(f"    as drawn {counts[0]}; of the other {PLACES - 1} places {sum(found >= counts[0] for found in counts[1:])} give as many or more")
    print()

    print(f"== the counts with the signs of the leaf dealt again among its lines, {DEALS} times ==")
    inner, every = settings[0]
    deals = [deal(blocks, random.Random(SEED + number)) for number in range(DEALS)]
    for said, count in measures:
        real = count(blocks, inner, every)
        dealt = [count(again, inner, every) for again in deals]
        print(f"  {said}: as written {real}; dealt again {sum(dealt) / DEALS:.2f} on average, as many or more in {sum(found >= real for found in dealt)} of {DEALS}")
    print()

    print(f"== the same with the signs dealt again only inside their paragraph, {DEALS} times ==")
    paragraphs = paragraphs_of_signs()
    deals = [deal(blocks, random.Random(SEED + number), paragraphs) for number in range(DEALS)]
    for said, count in measures:
        real = count(blocks, inner, every)
        dealt = [count(again, inner, every) for again in deals]
        print(f"  {said}: as written {real}; dealt again {sum(dealt) / DEALS:.2f} on average, as many or more in {sum(found >= real for found in dealt)} of {DEALS}")


def one_quarter(blocks: Blocks, inner: Cells, every: Cells) -> int:
    return in_one_quarter(blocks, inner)


def another_quarter(blocks: Blocks, inner: Cells, every: Cells) -> int:
    return count_across(blocks, every, None)


def opposite_quarter(blocks: Blocks, inner: Cells, every: Cells) -> int:
    return count_across(blocks, every, OPPOSITE)


def another_quarter_of_hub(blocks: Blocks, inner: Cells, every: Cells) -> int:
    return count_across(blocks, under_hub(every), None)


def opposite_quarter_of_hub(blocks: Blocks, inner: Cells, every: Cells) -> int:
    return count_across(blocks, under_hub(every), OPPOSITE)


def under_hub(cells: Cells) -> Cells:
    return {sign: {place for place in places if place[0] == HUB} for sign, places in cells.items()}


def row_signs(wheel: virtual.Wheel) -> list[str]:
    row = sorted(wheel.standing(ROW), key=lambda item: (item.middle - along.DRAWN_START) % 360)
    return list(dict.fromkeys(item.text for item in row))


def cells_of(wheel: virtual.Wheel, rings: tuple[str, ...], over: tuple[str, ...] = NUMBERED) -> Cells:
    """
    For every single sign of the given rings the signs of the row it stands under (the numbered ones unless
    told otherwise), each with the quarter of the row.
    """
    cells: Cells = {}
    row = sorted(wheel.standing(ROW), key=lambda item: (item.middle - along.DRAWN_START) % 360)
    singles = [item for name in rings for item in wheel.standing(name) if is_single(item.text)]
    for at, sign in enumerate(row):
        if sign.text not in over:
            continue

        for item in singles:
            if stands_under(item, sign):
                cells.setdefault(item.text, set()).add((sign.text, at // QUARTER + 1))

    return cells


def is_single(text: str) -> bool:
    return len(GLYPHS.findall(text)) == 1 and not text.isdigit()


def stands_under(item: virtual.Standing, sign: virtual.Standing) -> bool:
    return item.covers(sign.middle) or sign.covers(item.middle)


def in_quarter(cells: Cells, quarter: int) -> set[str]:
    return {sign for sign, places in cells.items() if any(where == quarter for _, where in places)}


def quarters_of(signs: list[str], cells: Cells) -> list[int]:
    letters = letters_of(signs)
    if not letters:
        return []

    return [quarter for quarter in range(1, QUARTERS + 1) if all(sign in in_quarter(cells, quarter) for sign in letters)]


def letters_of(signs: list[str]) -> list[str]:
    return [sign for sign in signs if sign not in NUMBERS_OF_LEAF]


def in_one_quarter(blocks: Blocks, cells: Cells) -> int:
    return sum(bool(quarters_of(signs, cells)) for _, signs in blocks)


def across(signs: list[str], cells: Cells, apart: int | None) -> bool:
    """
    Whether two different signs of a word stand under the same numbered sign in different quarters; with
    apart given, in quarters that many apart.
    """
    for one, other in itertools.combinations(sorted(set(letters_of(signs))), 2):
        for number, quarter in cells.get(one, ()):
            for other_number, other_quarter in cells.get(other, ()):
                if number != other_number or quarter == other_quarter:
                    continue

                if apart is None or abs(quarter - other_quarter) == apart:
                    return True

    return False


def count_across(blocks: Blocks, cells: Cells, apart: int | None) -> int:
    return sum(across(signs, cells, apart) for _, signs in blocks)


def turned_by(wheel: virtual.Wheel, places: int) -> virtual.Wheel:
    turned = wheel.copy()
    turned.turn(INNER, places * 360 / PLACES)
    return turned


def paragraphs_of_signs() -> list[int]:
    """
    For every sign of the column, in order, the paragraph of the leaf its line belongs to; a sign without a
    line goes with the line before it.
    """
    ends = leaf.paragraph_ends()
    paragraphs, paragraph, before = [], 0, 0
    for block in decoding.blocks_of_leaf():
        for line in block.lines:
            if line.locus:
                before = paragraph
                paragraph += line.locus in ends

            paragraphs.append(before)

    return paragraphs


def deal(blocks: Blocks, rng: random.Random, paragraphs: list[int] | None = None) -> Blocks:
    """
    The words of the column with the signs dealt again among the lines; with the paragraphs of the signs
    given, only among the lines of the same paragraph.
    """
    signs = [sign for _, group in blocks for sign in group]
    groups = paragraphs or [0] * len(signs)
    for paragraph in set(groups):
        places = [place for place, group in enumerate(groups) if group == paragraph]
        moved = [signs[place] for place in places]
        rng.shuffle(moved)
        for place, sign in zip(places, moved):
            signs[place] = sign

    dealt, at = [], 0
    for word, group in blocks:
        dealt.append((word, signs[at : at + len(group)]))
        at += len(group)

    return dealt


if __name__ == "__main__":
    main()
