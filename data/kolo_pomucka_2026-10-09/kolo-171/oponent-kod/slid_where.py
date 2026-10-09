"""
Where the four cells of 171, carried together round the wheel, give five words or more; and how many single
signs stand under the cells at every setting (to see how unusual nine is).

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/slid_where.py
"""

from __future__ import annotations

import kolo
import places
from collections import Counter

STEP = 0.25
MANY = 5


def main() -> None:
    wheel = kolo.drawn_wheel()
    signs = kolo.single_signs(wheel)
    blocks = kolo.leaf_blocks()
    windows = kolo.places_of(wheel, "171")

    print(f"== settings with {MANY} words or more (degrees the cells are carried by; negative is anticlockwise) ==")
    counts = Counter()
    for step in range(-int(45 / STEP), int(45 / STEP)):
        cells = [(quarter, window.moved(step * STEP)) for quarter, window in windows]
        found = places.measured(blocks, cells, signs)
        counts[found.places] += 1
        if found.words >= MANY:
            quarters = kolo.quarters_under(cells, signs, kolo.either_middle)
            words = " ".join(block.word for block in kolo.crossing_words(blocks, quarters))
            print(f"  {step * STEP:+6.2f}  words {found.words}, pairs {found.pairs}, places {found.places}   {found.under}   {words}")
    print()

    print("== how many single signs stand under the four cells, over all settings ==")
    total = sum(counts.values())
    for size in sorted(counts):
        print(f"  {size} places: {counts[size]:>3} of {total}")


if __name__ == "__main__":
    main()
