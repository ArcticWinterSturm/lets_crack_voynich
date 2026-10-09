"""
What does the slip in paragraphs_of_signs of scripts/f66r_signs_under_numbers.py change? (the opponent's
check of the code of trial 7)

The docstring of that function says a sign without a line goes with the line before it; the code raises the
paragraph right after the last line of a paragraph, so the o of fary, which has no line and follows the last
line of the third paragraph, is dealt with the signs of the fourth. Here the three measures of the page are
counted with the signs dealt inside the paragraphs both ways, with the seeds of the page.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/page_fix.py
"""

from __future__ import annotations

import random
import shuffled_wheel as laid
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import f66r_line_decoding as decoding
import f66r_signs_under_numbers as under


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    blocks = [(block.word, block.signs) for block in decoding.blocks_of_leaf()]
    inner, every = under.cells_of(wheel, (under.INNER,)), under.cells_of(wheel, under.ALL_RINGS)
    measures = (
        ("all signs under the numbers of one quarter, ring 4", under.one_quarter),
        ("two signs under the same number in different quarters", under.another_quarter),
        ("two signs under the same number in opposite quarters", under.opposite_quarter),
    )

    signs = [sign for _, group in blocks for sign in group]
    for name, paragraphs in (("as the script of the page", under.paragraphs_of_signs()), ("the sign without a line with the line before it", laid.paragraphs_of_signs())):
        print(f"== {name} ==")
        print("  paragraphs of the signs: " + " | ".join(" ".join(sign for sign, of_sign in zip(signs, paragraphs) if of_sign == paragraph) for paragraph in sorted(set(paragraphs))))
        deals = [under.deal(blocks, random.Random(under.SEED + number), paragraphs) for number in range(under.DEALS)]
        for said, count in measures:
            real = count(blocks, inner, every)
            dealt = [count(again, inner, every) for again in deals]
            print(f"  {said}: as written {real}; dealt again {sum(dealt) / under.DEALS:.2f} on average, as many or more in {sum(found >= real for found in dealt)} of {under.DEALS}")
        print()


if __name__ == "__main__":
    main()
