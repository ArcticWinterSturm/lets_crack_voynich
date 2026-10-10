"""
Planted control, third question: does the scan of every variant over the whole leaf, judged by the best-of-variants
distribution, see the planted leaves that the two-block pipeline missed?
"""

from __future__ import annotations

import random
import engine
import planted
import tab_common as tc

DRAWS = 300


def scan(blocks: list[engine.Block], rng: random.Random) -> tuple[float, float, str]:
    pairs = engine.pairs_of(blocks)
    tables = {how: engine.Tables(how) for how in ("N", "B")}
    variants = engine.variants()
    real = [engine.score(variant, tables[variant.how], pairs) for variant in variants]
    judged = [at for at, (hits, both, columns) in enumerate(real) if both >= 10 and hits > 0]
    null = {at: [] for at in judged}
    for _ in range(DRAWS):
        orders = []
        for _, second in pairs:
            order = list(range(len(second.columns)))
            rng.shuffle(order)
            orders.append(order)
        for at in judged:
            null[at].append(engine.score(variants[at], tables[variants[at].how], pairs, orders)[0])
    shares = {at: tc.share(null[at], real[at][0]) for at in judged}
    best = min(judged, key=lambda at: (shares[at], -(real[at][0] - sum(null[at]) / DRAWS)))
    lowest = shares[best]
    best_of = []
    for draw in range(DRAWS):
        value = 1.0
        for at in judged:
            value = min(value, sum(other >= null[at][draw] for other in null[at]) / DRAWS)
        best_of.append(value)
    return lowest, sum(value <= lowest for value in best_of) / DRAWS, variants[best].name()


def main() -> None:
    seen = total = 0
    for variant in planted.PLANTS:
        if variant.family not in ("Q", "S") and not (variant.family == "A" and variant.ring == "ring1"):
            continue
        for seed in range(3):
            rng = random.Random(1000 + seed)
            blocks = planted.plant(variant, engine.transcript_blocks(), rng, 0.15) + planted.plant(variant, engine.project_blocks(), rng, 0.15)
            lowest, corrected, name = scan(blocks, rng)
            total += 1
            seen += corrected <= 0.01
            print(f"  planted {variant.name()} leaf {seed}: lowest share {lowest:.4f} ({name}); best-of-variants share {corrected:.4f}")
    print(f"whole-leaf scan sees {seen} of {total} of these planted leaves (best-of-variants share at most 0.01)")


if __name__ == "__main__":
    main()
