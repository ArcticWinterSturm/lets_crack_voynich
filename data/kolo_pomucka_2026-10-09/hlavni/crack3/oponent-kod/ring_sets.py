"""
The rule of trial 7 with every choice of rings from which the sign under 171 may be taken, and for every word
that counts the rings its two signs come from.

Ring 1 lies outside the row, rings 3 and 4 inside it; "under" in the plain sense is rings 3 and 4.

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/ring_sets.py
"""

from __future__ import annotations

import kolo
import random
import itertools

NUMBER = "171"
DEALS = 1000
SEED = 9171


def main() -> None:
    wheel = kolo.drawn_wheel()
    blocks = kolo.leaf_blocks()
    windows = kolo.places_of(wheel, NUMBER)
    deals = [kolo.dealt(blocks, random.Random(SEED + number)) for number in range(DEALS)]

    for size in (1, 2, 3):
        for rings in itertools.combinations(kolo.SIGN_RINGS, size):
            quarters = kolo.quarters_under(windows, kolo.single_signs(wheel, rings), kolo.either_middle)
            words = kolo.crossing_words(blocks, quarters)
            said = "rings " + ", ".join(name[-1] for name in rings)
            print(f"{said:<14} words {len(words)} ({' '.join(block.word for block in words) or '-'}); dealt: {kolo.as_many_or_more(len(words), [kolo.count_words(again, quarters) for again in deals])}")
    print()

    under = kolo.standing_under(windows, kolo.single_signs(wheel), kolo.either_middle)
    quarters = kolo.quarters_under(windows, kolo.single_signs(wheel), kolo.either_middle)
    for block in kolo.crossing_words(blocks, quarters):
        for one, other in itertools.combinations(sorted(set(block.letters)), 2):
            ways = sorted({(item.ring[-1], quarter, facing.ring[-1], other_quarter) for quarter, item in under for other_quarter, facing in under if item.text == one and facing.text == other and quarter != other_quarter})
            for ring, quarter, other_ring, other_quarter in ways:
                print(f"{block.word:<6} {one} of ring {ring} (quarter {quarter}) with {other} of ring {other_ring} (quarter {other_quarter})")


if __name__ == "__main__":
    main()
