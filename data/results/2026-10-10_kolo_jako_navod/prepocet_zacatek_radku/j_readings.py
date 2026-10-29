"""
The three readings of the wheel along a ring that the report lists (a single mark and the item after it, two
after it, before it), counted again from the project's reading of the wheel. A pair is a cell of the table
'sign before a word x start of the word' by the two lists of cells the first count used (taken over as the
definition; the pairs are found by this script).

Null: the starts of the second members dealt anew among the pairs of the reading, 20 000 times.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python j_readings.py
"""

from __future__ import annotations

import random
import common

STRICT = {("y", "ch"), ("d", "ch"), ("d", "sh"), ("y", "sh"), ("d", "a"), ("s", "o"), ("s", "a"), ("y", "k"), ("y", "t"), ("y", "d"), ("d", "y"), ("p", "ch"), ("p", "o"), ("p", "a"), ("t", "sh"), ("t", "a"), ("t", "o")}
WIDE = STRICT | {("t", "ch"), ("s", "ch"), ("s", "sh"), ("p", "sh"), ("k", "o"), ("k", "ch"), ("k", "sh"), ("o", "k"), ("o", "t"), ("o", "d"), ("o", "y"), ("o", "l"), ("o", "r"), ("t", "e")}
SINGLE = {"o", "l", "d", "r", "k", "m", "f", "t", "y", "s", "p", "a", "sh"}
DEALS = 20000


def start_of(text: str) -> str:
    if any(char.isdigit() for char in text) or text in ("v", "vo", "vs", "x", "r?", "c"):
        return text

    return common.glyphs(text)[0]


def main() -> None:
    rng = random.Random(10)
    for name, step in (("the item after the mark", 1), ("the item two after", 2), ("the item before", -1)):
        pairs = []
        for ring in common.RING_NAMES:
            items = [item.shown for item in common.ring(ring)]
            for at, text in enumerate(items):
                if text not in SINGLE:
                    continue

                other = items[(at + step) % len(items)]
                pairs.append(("p" if text == "f" else text, start_of(other), f"{ring[-1]}: {text} {other}"))
        for label, cells in (("strict", STRICT), ("wide", WIDE)):
            hits = [said for sign, start, said in pairs if (sign, start) in cells]
            seconds = [start for _, start, _ in pairs]
            as_many = 0
            for _ in range(DEALS):
                rng.shuffle(seconds)
                as_many += sum((sign, start) in cells for (sign, _, _), start in zip(pairs, seconds)) >= len(hits)
            print(f"{name}, {label}: {len(hits)} of {len(pairs)} pairs are cells; dealt anew as many or more in {as_many} of {DEALS} ({as_many / DEALS:.0%}): " + "; ".join(hits))


if __name__ == "__main__":
    main()
