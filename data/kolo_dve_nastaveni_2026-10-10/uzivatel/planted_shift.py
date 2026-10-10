"""
Planted control for way R (the row against itself) and for the constant-shift test D: synthetic leaves
written by R/last (unit = place of the last sign of the word minus place of the sign of the line), 15 % slips,
then (1) the agreement test of R/last with its three nulls on the held-out blocks, (2) the test D/last/row
(columns sharing the commonest shift that is not zero, null a) on the held-out blocks.

Run: python3 planted_shift.py [leaves] [draws]
"""

from __future__ import annotations

import sys
import random
from common import DESIGN
from wheel import Wheel, PLACE
from ways import variants, name
from planted import pool, written, shares
from way_delta import pairs_of, modal


def main() -> None:
    leaves = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    draws = int(sys.argv[2]) if len(sys.argv) > 2 else 500
    planted = next(variant for variant in variants() if name(variant) == "R/last/-/-")
    words, weights = pool()
    rng = random.Random(1717)
    wheel = Wheel()
    found_r = found_d = 0
    for number in range(leaves):
        leaf, how = written(wheel, planted, rng, words, weights)
        held = [block for block in leaf if block["word"] not in DESIGN]
        agree, usable, share = shares(leaf, held, planted, draws, rng)
        pairs = pairs_of(held, "last", "in", dict(PLACE))
        real = sum(modal(first, second, 17) for first, second in pairs)
        beaten = 0
        for _ in range(draws):
            total = 0
            for first, second in pairs:
                mixed = second[:]
                rng.shuffle(mixed)
                total += modal(first, mixed, 17)
            beaten += total >= real
        found_r += max(share.values()) <= 0.01
        found_d += beaten / draws <= 0.01
        print(f"leaf {number + 1}: written by the way {how['placed']}, slips {how['slips']}, no word fitted {how['forced']}, cannot be set {how['unset']}; R/last on held-out: agree {agree} of {usable}, shares a {share['a']:.3f} b {share['b']:.3f} c {share['c']:.3f}; D/last/row: {real}, null a share {beaten / draws:.3f}", flush=True)
    print(f"R/last found (all three shares at most 0.01) in {found_r} of {leaves}; D/last/row at most 0.01 in {found_d} of {leaves}")


if __name__ == "__main__":
    main()
