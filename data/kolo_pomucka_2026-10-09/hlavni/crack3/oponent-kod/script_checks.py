"""
Three checks of the script of trial 7 (scripts/f66r_signs_under_numbers.py), counted with the opponent's code.

Turned    Ring 4 turned to the other 67 places of the row: the count over 171 alone, and over all four
          numbered signs of the row together (as the script counts it).
Lineless  The deal inside paragraphs with the sign of fary that has no line put with the line before it
          (paragraph 3, as the docstring of the script says) and with the line after it (paragraph 4, as its
          code does).
Nearest   "Under" as the sign of the row whose middle is nearest to the middle of the sign: what stands under
          171 then, and the count.

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/script_checks.py
"""

from __future__ import annotations

import kolo
import places
import random

NUMBER = "171"
ROW_PLACES = 68
DEALS = 2000
SEED = 8171


def main() -> None:
    wheel = kolo.drawn_wheel()
    signs = kolo.single_signs(wheel)
    blocks = kolo.leaf_blocks()
    windows = kolo.places_of(wheel, NUMBER)
    quarters = kolo.quarters_under(windows, signs, kolo.either_middle)

    print("== ring 4 turned to the other 67 places of the row ==")
    for said, kinds in (("171 alone", (NUMBER,)), ("all four numbered signs together", kolo.NUMBERED_OF_ROW)):
        real = over_kinds(wheel, signs, blocks, kinds, None)
        real_opposite = over_kinds(wheel, signs, blocks, kinds, kolo.OPPOSITE)
        words, opposite = [], []
        for place in range(1, ROW_PLACES):
            again = kolo.single_signs(places.turned(wheel, {"prstenec4": place * 360 / ROW_PLACES}))
            words.append(over_kinds(wheel, again, blocks, kinds, None))
            opposite.append(over_kinds(wheel, again, blocks, kinds, kolo.OPPOSITE))
        print(f"  {said}: words {kolo.as_many_or_more(real, words)}")
        print(f"  {said}: opposite {kolo.as_many_or_more(real_opposite, opposite)}")
    print()

    print("== the deal inside paragraphs, the o of fary that has no line in paragraph 3 or in paragraph 4 ==")
    for said, leaf in (("with the line before it (paragraph 3)", blocks), ("with the line after it (paragraph 4)", lineless_moved_on(blocks))):
        deals = [kolo.dealt(leaf, random.Random(SEED + number), inside_paragraphs=True) for number in range(DEALS)]
        print(f"  {said}: words {kolo.as_many_or_more(kolo.count_words(leaf, quarters), [kolo.count_words(again, quarters) for again in deals])}")
        print(f"  {said}: opposite {kolo.as_many_or_more(kolo.count_words(leaf, quarters, kolo.OPPOSITE), [kolo.count_words(again, quarters, kolo.OPPOSITE) for again in deals])}")
    deals = [kolo.dealt(blocks, random.Random(SEED + number)) for number in range(DEALS)]
    print(f"  over the whole leaf: words {kolo.as_many_or_more(kolo.count_words(blocks, quarters), [kolo.count_words(again, quarters) for again in deals])}")
    print(f"  over the whole leaf: opposite {kolo.as_many_or_more(kolo.count_words(blocks, quarters, kolo.OPPOSITE), [kolo.count_words(again, quarters, kolo.OPPOSITE) for again in deals])}")
    print(f"  over the whole leaf: pairs {kolo.as_many_or_more(kolo.count_pairs(blocks, quarters), [kolo.count_pairs(again, quarters) for again in deals])}\n")

    print("== under as the nearest sign of the row ==")
    row = kolo.row_by_quarters(wheel)
    nearest: kolo.Quarters = {}
    for item in signs:
        quarter, sign = min(row, key=lambda entry: kolo.apart(entry[1].middle, item.middle))
        if sign.text == NUMBER:
            nearest.setdefault(item.text, set()).add(quarter)
            print(f"  quarter {quarter}  {item.ring}  {item.text:<3} {item.start:7.2f} to {item.end:7.2f}")
    print(f"  words {kolo.count_words(blocks, nearest)} ({' '.join(block.word for block in kolo.crossing_words(blocks, nearest))}), opposite {kolo.count_words(blocks, nearest, kolo.OPPOSITE)}, pairs {kolo.count_pairs(blocks, nearest)}")


def over_kinds(wheel, signs: list[kolo.Placed], blocks: list[kolo.Block], kinds: tuple[str, ...], apart_by: int | None) -> int:
    """
    The words that have two different signs under the same kind of sign of the row in different quarters,
    over several kinds of signs of the row.
    """
    under = [kolo.quarters_under(kolo.places_of(wheel, kind), signs, kolo.either_middle) for kind in kinds]
    return sum(any(kolo.crosses(block.letters, quarters, apart_by) for quarters in under) for block in blocks)


def lineless_moved_on(blocks: list[kolo.Block]) -> list[kolo.Block]:
    """
    The blocks with a sign that has no line and follows the last line of a paragraph put into the next paragraph.
    """
    flat = [sign for block in blocks for sign in block.signs]
    moved = []
    for place, sign in enumerate(flat):
        after = next((other.paragraph for other in flat[place + 1 :] if other.has_line), sign.paragraph)
        moved.append(sign if sign.has_line else kolo.Sign(sign.text, False, after))

    again, at = [], 0
    for block in blocks:
        again.append(kolo.Block(block.word, moved[at : at + len(block.signs)]))
        at += len(block.signs)

    return again


if __name__ == "__main__":
    main()
