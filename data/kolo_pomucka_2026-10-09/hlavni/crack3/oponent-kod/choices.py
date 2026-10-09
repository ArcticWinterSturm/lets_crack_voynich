"""
Point 2 of the opponent: how much trial 7 stands on its choices.

Under     Every meaning of "stands under" of kolo.UNDER, strict to loose.
Rings     Ring 4 alone, the marks of rings 1 and 3 alone, all three.
Leaf      The leaf as it is; without the signs that have no line; and the count of different pairs of signs
          instead of words (rary, qor and fary all count through the one pair y and o).
Readings  The wheel as RemoteFox reads it, and with the readings of the transliteration put back one by one:
          the three hooks of ring 4 it gives as [s:r] read r, its [a:?] kept a, its {ch'} not read sh.
Blocks    The two places where the nearest sign of a word of the column is a close call, moved by one sign.

For every variant: the real leaf, and the signs of the leaf dealt again among their places DEALS times,
over the whole leaf and inside paragraphs.

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/choices.py
"""

from __future__ import annotations

import kolo
import random

NUMBER = "171"
DEALS = 1000
SEED = 4171
RING_SETS = (("ring 4", ("prstenec4",)), ("rings 1 and 3", ("prstenec1", "prstenec3")), ("rings 1, 3 and 4", kolo.SIGN_RINGS))
READINGS = (
    ("as RemoteFox reads the wheel", {}),
    ("hooks of ring 4 given [s:r] read r", {("prstenec4", 22.45): "r", ("prstenec4", 135.30): "r", ("prstenec4", 280.05): "r"}),
    ("[a:?] of ring 4 kept a", {("prstenec4", 111.40): "a"}),
    ("{ch'} of ring 3 not read sh", {("prstenec3", 198.90): "ch'"}),
    ("all three as the transliteration has them first (s, a, ch')", {("prstenec4", 111.40): "a", ("prstenec3", 198.90): "ch'"}),
    ("all three the other way (r, a, ch')", {("prstenec4", 22.45): "r", ("prstenec4", 135.30): "r", ("prstenec4", 280.05): "r", ("prstenec4", 111.40): "a", ("prstenec3", 198.90): "ch'"}),
)
MOVED_BLOCKS = (("the o of saiin given to doly", "saiin", "doly"), ("the o of qolsa given to qokal", "qolsa", "qokal"))


def main() -> None:
    wheel = kolo.drawn_wheel()
    windows = kolo.places_of(wheel, NUMBER)
    blocks = kolo.leaf_blocks()
    leaves = {"the leaf as it is": blocks, "without the signs that have no line": kolo.without_lineless(blocks)}
    deals = {said: deals_of(leaf) for said, leaf in leaves.items()}

    for said_leaf, leaf in leaves.items():
        whole, inside = deals[said_leaf]
        print(f"#### {said_leaf} ({sum(len(block.signs) for block in leaf)} signs)\n")
        for said_rings, rings in RING_SETS:
            signs = kolo.single_signs(wheel, rings)
            print(f"== {said_rings} ==")
            for said_under, under in kolo.UNDER.items():
                quarters = kolo.quarters_under(windows, signs, under)
                print(f"  {said_under}")
                print(f"      under 171: {by_quarter(quarters)}")
                report(leaf, quarters, whole, inside)
            print()

    print("#### the readings of the transliteration put back (rings 1, 3 and 4, under as trial 7 has it)\n")
    whole, inside = deals["the leaf as it is"]
    for said, changes in READINGS:
        signs = [read_as(item, changes) for item in kolo.single_signs(wheel)]
        quarters = kolo.quarters_under(windows, signs, kolo.either_middle)
        print(f"  {said}")
        print(f"      under 171: {by_quarter(quarters)}")
        report(blocks, quarters, whole, inside)
    print()

    print("#### the blocks of the column cut one sign otherwise (rings 1, 3 and 4, under as trial 7 has it)\n")
    quarters = kolo.quarters_under(windows, kolo.single_signs(wheel), kolo.either_middle)
    for said, giver, taker in MOVED_BLOCKS:
        moved = first_sign_moved(blocks, giver, taker)
        again_whole, again_inside = deals_of(moved)
        print(f"  {said}: " + "  ".join(f"{block.word}: {block.said}" for block in moved if block.word in (giver, taker)))
        report(moved, quarters, again_whole, again_inside)


def deals_of(blocks: list[kolo.Block]) -> tuple[list[list[kolo.Block]], list[list[kolo.Block]]]:
    whole = [kolo.dealt(blocks, random.Random(SEED + number)) for number in range(DEALS)]
    inside = [kolo.dealt(blocks, random.Random(SEED + DEALS + number), inside_paragraphs=True) for number in range(DEALS)]
    return whole, inside


def report(blocks: list[kolo.Block], quarters: kolo.Quarters, whole: list[list[kolo.Block]], inside: list[list[kolo.Block]]) -> None:
    words = kolo.crossing_words(blocks, quarters)
    print(f"      words: {' '.join(block.word for block in words) or '-'}")
    for said, count, apart_by in (("words", kolo.count_words, None), ("opposite", kolo.count_words, kolo.OPPOSITE), ("pairs", kolo.count_pairs, None)):
        real = count(blocks, quarters, apart_by)
        print(f"      {said:<9} real {real} | dealt over the leaf: {short(real, [count(again, quarters, apart_by) for again in whole])} | dealt in paragraphs: {short(real, [count(again, quarters, apart_by) for again in inside])}")


def short(real: int, others: list[int]) -> str:
    return f"usually {sorted(others)[len(others) // 2]}, as many or more {sum(found >= real for found in others)} of {len(others)}"


def by_quarter(quarters: kolo.Quarters) -> str:
    return "   ".join(f"q{quarter}: {' '.join(sorted(text for text, found in quarters.items() if quarter in found)) or '-'}" for quarter in range(1, kolo.QUARTERS + 1))


def read_as(item: kolo.Placed, changes: dict[tuple[str, float], str]) -> kolo.Placed:
    text = changes.get((item.ring, item.start), item.text)
    return kolo.Placed(item.ring, text, item.start, item.end)


def first_sign_moved(blocks: list[kolo.Block], giver: str, taker: str) -> list[kolo.Block]:
    """
    The blocks with the first sign of one word given to the word before it as its last.
    """
    first = next(block.signs[0] for block in blocks if block.word == giver)
    moved = []
    for block in blocks:
        if block.word == giver:
            moved.append(kolo.Block(block.word, block.signs[1:]))
        elif block.word == taker:
            moved.append(kolo.Block(block.word, block.signs + [first]))
        else:
            moved.append(block)

    return moved


if __name__ == "__main__":
    main()
