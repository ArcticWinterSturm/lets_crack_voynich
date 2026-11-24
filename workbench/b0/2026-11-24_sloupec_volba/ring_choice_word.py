"""
Post hoc, after ring_choice.py on f66r: the best member of the family put a sign of the row under the place of
ring 1 that holds the WORD of the block (qokar for qor, saly for saly, saiin for saiin ...). Is it the word that
names the place, whatever the signs are?

Members  the members of ring_choice_common with pair word_first | word_last only (the row's copy of the first / last
         sign of the block under the item of ring 1 that holds the word of the block or its longest piece there;
         occ, carry, hand ray | 1, row as output).
Measure  own minus others of ring_choice.py, the best member.
Nulls    the words dealt among the 15 blocks (every block gets the place of another block's word; the signs stay);
         the signs permuted over the column (the words stay); the wheel dealt matched. The best member in each draw.
No planted text and the members were picked after a look: a hint, not a test.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-24_sloupec:../workbench/b0/2026-11-24_sloupec_volba ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec_volba/ring_choice_word.py
"""

from __future__ import annotations

import random
import statistics
import dataclasses

import ring_choice as test
import column_state as state
import ring_choice_common as choice

DRAWS = 1000
DEALS = 100


def main() -> None:
    page = test.load("f66r")
    test.FAMILY = tuple(
        member for member in choice.family(choice.UNITS, choice.GEO_HANDS) if member.pair in ("word_first", "word_last")
    )
    text = state.register(page.name, page.text)
    wheel = choice.drawn()
    best, top = test.search(text, wheel, page.column, page.layout)
    print(f"f66r, {len(test.FAMILY)} members that put a sign of the row under the word of the block on ring 1")
    print(f"items of ring 1 per block: {page.layout.words}")
    print(f"true words and signs: best own-minus-others {best:+.2f}  {top[0].name()}")

    rng = random.Random(1124)
    words = []
    for _ in range(DRAWS):
        dealt = dataclasses.replace(page.layout, words=tuple(rng.sample(page.layout.words, len(page.layout.words))))
        words.append(test.search(text, wheel, page.column, dealt)[0])
    against("words dealt among the blocks", best, words)
    signs = [
        test.search(text, wheel, tuple(rng.sample(page.column, len(page.column))), page.layout)[0] for _ in range(DRAWS)
    ]
    against("signs permuted over the column", best, signs)
    wheels = [test.search(text, choice.dealt(seed), page.column, page.layout)[0] for seed in range(DEALS)]
    against("wheel dealt matched", best, wheels)


def against(title: str, value: float, null: list[float]) -> None:
    p = (1 + sum(x >= value for x in null)) / (1 + len(null))
    print(
        f"  {title}, {len(null)} draws: mean {statistics.fmean(null):+.2f}, sd {statistics.stdev(null):.2f}, max {max(null):+.2f}; draws >= true: p {p:.3f}"
    )


if __name__ == "__main__":
    main()
