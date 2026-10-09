"""
Are the signs before the lines of f66r the letters that stand under the numbered signs of the row of f57v?
(the chapter "Kolo je dešifrovací pomůcka" of remotefox_analyza_spojeni_dokumentu.md, trial 7; RemoteFox,
9. 10. 2026: a line from the s of ring 4 through the centre ends on sh. Both stand under 171 of the row.)

In Alberti's disk four cells of the fixed ring hold numbers, and the letters of the other ring that stand
under them are the ones written at the head of a line of his table. Here the fixed ring is the row and its
numbers are 169, 170, 171 and 172.

Under     For every quarter the single signs of rings 1, 3 and 4 that stand under its four numbered signs,
          with the wheel as drawn.
Words     Every word of the column of the leaf with the signs before its lines, and the quarters in which
          all of them stand under a number (a numbered sign of the leaf counts in any quarter). Twice: with
          ring 4 alone, and with rings 1, 3 and 4.
Turned    The same count of words with ring 4 turned to each of the other PLACES - 1 places of the row. If
          the wheel is meant as drawn, the drawn place should give more than the others.
Dealt     The same count with the signs of the leaf dealt again among its lines, DEALS times (seed SEED).

The measure was chosen after looking at the leaf, so the two checks say how easy it is to get, not how
likely the reading is. 169 of the leaf is 169v of the row, 195 is taken as a numbered sign, a doubted r of
the wheel as r.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_signs_under_numbers.py > f66r_signs_under_numbers_run.txt
"""

from __future__ import annotations

import random
import f57v_reading as reading
import f66r_along_rings as along
import f57v_turntable as turntable
import f66r_line_decoding as decoding
import f57v_virtual_wheel as virtual
from lines import GLYPHS

ROW = virtual.ROW
INNER = "prstenec4"
ALL_RINGS = ("prstenec1", "prstenec3", "prstenec4")
NUMBERED = ("169v", "170", "171", "172")
NUMBERS_OF_LEAF = ("169", "172", "195")
QUARTER = 17
PLACES = 68
DEALS = 2000
SEED = 20261009

Under = dict[int, set[str]]


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    blocks = [(block.word, block.signs) for block in decoding.blocks_of_leaf()]

    print("== the single signs under the numbered signs of the row, the wheel as drawn ==")
    for said, rings in (("ring 4", (INNER,)), ("rings 1, 3 and 4", ALL_RINGS)):
        under = under_numbers(wheel, rings)
        print(f"  {said}: " + "   ".join(f"quarter {quarter}: {' '.join(sorted(signs)) or '-'}" for quarter, signs in under.items()))
    print()

    for said, rings in (("ring 4", (INNER,)), ("rings 1, 3 and 4", ALL_RINGS)):
        under = under_numbers(wheel, rings)
        print(f"== the words of the column, {said} ==")
        for word, signs in blocks:
            quarters = quarters_of(signs, under)
            print(f"  {word:<8} {' '.join(signs):<12} {'quarter ' + ', '.join(str(quarter) for quarter in quarters) if quarters else '-'}")
        print(f"  words with all their signs under the numbers of one quarter: {explained(blocks, under)} of {len(blocks)}\n")

    print("== the same count with ring 4 turned by so many places of the row (0 is the wheel as drawn) ==")
    counts = []
    for places in range(PLACES):
        turned = wheel.copy()
        turned.turn(INNER, places * 360 / PLACES)
        counts.append(explained(blocks, under_numbers(turned, (INNER,))))
    print("  " + " ".join(str(count) for count in counts))
    print(f"  as drawn {counts[0]}; of the other {PLACES - 1} places {sum(count >= counts[0] for count in counts[1:])} give as many or more\n")

    print(f"== the same count with the signs of the leaf dealt again among its lines, {DEALS} times ==")
    for said, rings in (("ring 4", (INNER,)), ("rings 1, 3 and 4", ALL_RINGS)):
        under = under_numbers(wheel, rings)
        real = explained(blocks, under)
        dealt = [explained(deal(blocks, rng), under) for rng in generators()]
        print(f"  {said}: as written {real}; dealt again {sum(dealt) / DEALS:.2f} on average, as many or more in {sum(count >= real for count in dealt)} of {DEALS}")


def under_numbers(wheel: virtual.Wheel, rings: tuple[str, ...]) -> Under:
    """
    For every quarter of the row the single signs of the given rings standing under its numbered signs.
    """
    under: Under = {quarter: set() for quarter in range(1, PLACES // QUARTER + 1)}
    row = sorted(wheel.standing(ROW), key=lambda item: (item.middle - along.DRAWN_START) % 360)
    for at, sign in enumerate(row):
        if sign.text not in NUMBERED:
            continue

        for name in rings:
            for item in wheel.standing(name):
                if is_single(item.text) and stands_under(item, sign):
                    under[at // QUARTER + 1].add(item.text)

    return under


def is_single(text: str) -> bool:
    return len(GLYPHS.findall(text)) == 1 and not text.isdigit()


def stands_under(item: virtual.Standing, sign: virtual.Standing) -> bool:
    return item.covers(sign.middle) or sign.covers(item.middle)


def quarters_of(signs: list[str], under: Under) -> list[int]:
    letters = [sign for sign in signs if sign not in NUMBERS_OF_LEAF]
    if not letters:
        return []

    return [quarter for quarter, standing in under.items() if all(sign in standing for sign in letters)]


def explained(blocks: list[tuple[str, list[str]]], under: Under) -> int:
    return sum(bool(quarters_of(signs, under)) for _, signs in blocks)


def generators() -> list[random.Random]:
    return [random.Random(SEED + number) for number in range(DEALS)]


def deal(blocks: list[tuple[str, list[str]]], rng: random.Random) -> list[tuple[str, list[str]]]:
    signs = [sign for _, group in blocks for sign in group]
    rng.shuffle(signs)
    dealt, at = [], 0
    for word, group in blocks:
        dealt.append((word, signs[at : at + len(group)]))
        at += len(group)

    return dealt


if __name__ == "__main__":
    main()
