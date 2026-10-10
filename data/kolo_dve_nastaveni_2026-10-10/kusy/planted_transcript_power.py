"""
Power of the search on the part of the held-out text that has the columns of RemoteFox himself (blocks sals, dary,
ykeol, saly: 35 columns; three of the four blocks have a sign that is on no ring, so only the free shift D0 can
count them). For SEEDS planted leaves at every share of errors: SA:back:D0 and SA:front0:D0 on these four blocks
(design blocks kept as known text), null (a) with DRAWS draws; and the same two measures on the real leaf.

Run: python3 planted_transcript_power.py (through the project environment, needs numpy)
"""

from __future__ import annotations

import random
import kusy_engine as ke
import run_pipeline as rp

SEEDS = range(1, 13)
DRAWS = 5000
NAMES = ("SA:back:D0", "SA:front0:D0")
TRANSCRIPT = {"sals", "dary", "ykeol", "saly"}


def main() -> None:
    wheel = ke.Wheel()
    real = ke.real_leaf()
    part = lambda leaf: [block for block in leaf if block[1] or block[0] in TRANSCRIPT]
    for name in NAMES:
        result = rp.frozen(part(real), wheel, random.Random(3), name, DRAWS, quiet=True)
        print(f"real leaf      {name}: score {result['score']}, null (a) mean {result['a mean']:.2f}, share {result['a']:.4f}")
    for error in (0.10, 0.20):
        for name in NAMES:
            shares, scores = [], []
            for seed in SEEDS:
                leaf, _ = ke.planted_leaf(real, wheel, random.Random(seed), error)
                result = rp.frozen(part(leaf), wheel, random.Random(100 + seed), name, DRAWS, quiet=True)
                shares.append(result["a"])
                scores.append(result["score"])
            print(f"planted {error:.2f}  {name}: scores {scores}; shares of null (a) {[round(s, 4) for s in shares]}; at most 0.01/68 in {sum(s <= 0.01 / 68 for s in shares)} of {len(shares)}, at most 0.01 in {sum(s <= 0.01 for s in shares)} of {len(shares)}")


if __name__ == "__main__":
    main()
