"""
Second look at the observation of cycles.py with a measure that needs no threshold: the mean spread over the
blocks that can be tested (smaller = the signs of a block name one position more exactly), by measured angle.
Nulls as in cycles.py: (b2) signs dealt among the lines whose sign stands on ring4 and on the row; (c) ring4
marks and row signs dealt. Also printed: the same without the two blocks from which the idea came (rary/fary
through the note 'near T=22 y stands over o and o over y', qolsa through the held-out run of A4).

Run: python3 cycles_spread.py
"""

from __future__ import annotations

import random
import common as c
import cycles

DRAWS = 3000
SEED = 5538


def mean_spread(wheel: c.Wheel, tuples: list, cache: dict | None = None) -> tuple[float, int, int]:
    found = [cycles.spread(wheel, signs, "angle", cache) for _, signs in tuples]
    found = [one[0] for one in found if one is not None]
    return (sum(found) / len(found) if found else 99.0), len(found), sum(one <= cycles.HALF_CELL for one in found)


def main() -> None:
    wheel = c.Wheel()
    blocks = c.project_leaf()
    column = c.sign_column(blocks)
    usable = {sign for sign in column if wheel.inner_places(sign) and wheel.outer_places(sign)}
    for title, skip in (("all blocks", set()), ("without rary, fary and qolsa (the blocks the idea came from)", {"rary", "fary", "qolsa"})):
        rng = random.Random(SEED)
        tuples = [one for one in cycles.tuples_of(blocks) if one[0] not in skip]
        real, tested, at_once = mean_spread(wheel, tuples)
        cache: dict = {}
        among, inner = [], []
        for _ in range(DRAWS):
            keys = [rng.random() for _ in column]
            dealt = [one for one in cycles.tuples_of(c.dealt_signs_among(blocks, usable, keys)) if one[0] not in skip]
            among.append(mean_spread(wheel, dealt, cache))
            inner.append(mean_spread(cycles.dealt_inner(rng), tuples))
        print(f"{title}: {tested} blocks can be tested, {at_once} at once, mean spread {real:.2f} degrees")
        for name, draws in (("(b2) signs dealt among usable lines", among), ("(c) ring4 marks and row signs dealt", inner)):
            enough = [one for one in draws if one[1] >= tested]
            print(f"   null {name}: mean of the mean spread {sum(one[0] for one in enough) / len(enough):.2f} over {len(enough)} deals with at least {tested} testable blocks; share with a mean spread at most the real one {sum(one[0] <= real + 1e-9 for one in enough) / len(enough):.4f}; share with all testable blocks at once {sum(one[2] == one[1] for one in enough) / len(enough):.4f}")


if __name__ == "__main__":
    main()
