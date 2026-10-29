"""
Planted control of cracker 'kusy' over several leaves: is a leaf written by the family found by the whole search?

For every seed and share of errors: kusy_engine.planted_leaf writes the leaf on the real wheel (two discs of 17
pieces, shift = distance of the two signs on the row, line lengths of the real leaf); the design step chooses a
variant on blocks rary and qor (DESIGN_DRAWS draws); the chosen variant is run on the held-out blocks with
FROZEN_DRAWS draws of nulls (a), (b), (c). Found = the largest of the three shares times VARIANTS is at most 0.01
(for a variant with free shift only null (a) applies).

Run: python3 planted_power.py ERROR [ERROR ...] (through the project environment, needs numpy)
"""

from __future__ import annotations

import sys
import time
import random
import kusy_engine as ke
import run_pipeline as rp

SEEDS = range(1, 9)
DESIGN_DRAWS = 300
MS_DRAWS = 100
FROZEN_DRAWS = 20000
VARIANTS = 64


def main() -> None:
    wheel = ke.Wheel()
    real = ke.real_leaf()
    for error in map(float, sys.argv[1:]):
        found = 0
        for seed in SEEDS:
            began = time.time()
            leaf, _ = ke.planted_leaf(real, wheel, random.Random(seed), error)
            rng = random.Random(1000 + seed)
            chosen, row = rp.design(leaf, wheel, rng, DESIGN_DRAWS, MS_DRAWS, quiet=True)
            result = rp.frozen(leaf, wheel, rng, chosen, FROZEN_DRAWS, quiet=True)
            worst = max(result[kind] for kind in "abc" if result[kind] is not None)
            ok = worst * VARIANTS <= 0.01
            found += ok
            print(f"error {error:.2f} seed {seed}: chosen {chosen} (design share a {row['a']:.3f}); held-out score {result['score']}, null means a {result['a mean']:.1f} b {result['b mean']:.1f} c {result['c mean']:.1f}; shares a {result['a']:.5f} b {result['b']} c {result['c']}; corrected {min(1.0, worst * VARIANTS):.4f}; found {ok}; {time.time() - began:.0f} s", flush=True)
        print(f"error {error:.2f}: found {found} of {len(SEEDS)}\n", flush=True)


if __name__ == "__main__":
    main()
