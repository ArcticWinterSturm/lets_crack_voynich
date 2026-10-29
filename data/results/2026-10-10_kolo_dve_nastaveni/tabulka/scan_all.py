"""
Exploratory, after the frozen test: every variant on every block of the leaf (transcript blocks and the project blocks after them),
judged by the best-of-variants distribution: in every draw the columns of the second lines are dealt anew, the same deal for all variants.
"""

from __future__ import annotations

import sys
import random
import engine
import tab_common as tc

DRAWS = int(sys.argv[1]) if len(sys.argv) > 1 else 500


def main() -> None:
    rng = random.Random(77)
    blocks = engine.transcript_blocks() + engine.project_blocks()
    pairs = engine.pairs_of(blocks)
    tables = {how: engine.Tables(how) for how in ("N", "B")}
    variants = engine.variants()
    real = [engine.score(variant, tables[variant.how], pairs) for variant in variants]
    judged = [at for at, (hits, both, columns) in enumerate(real) if both >= 10 and hits > 0]
    print(f"{len(blocks)} blocks, {len(pairs)} pairs of lines, {sum(min(len(a.columns), len(b.columns)) for a, b in pairs)} columns; {len(variants)} variants, {len(judged)} of them read at least ten columns in both lines and have a hit")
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
    ranked = sorted(judged, key=lambda at: (shares[at], -real[at][0]))
    for at in ranked[:15]:
        hits, both, columns = real[at]
        print(f"  share {shares[at]:.4f}  hits {hits:3} of {both:3} read in both ({columns} columns), dealt mean {sum(null[at]) / DRAWS:.2f}   {variants[at].name()}")
    lowest = shares[ranked[0]]
    best_of = []
    for draw in range(DRAWS):
        best = 1.0
        for at in judged:
            value = null[at][draw]
            best = min(best, sum(other >= value for other in null[at]) / DRAWS)
        best_of.append(best)
    print(f"lowest share of a variant: {lowest:.4f}; in {sum(value <= lowest for value in best_of) / DRAWS:.3f} of the draws the best variant of a column-dealt leaf has a share as low")
    print(f"variants with share at most 0.05: {sum(share <= 0.05 for share in shares.values())} of {len(judged)} (chance gives about {0.05 * len(judged):.1f})")
    by_family: dict[str, list[float]] = {}
    for at in judged:
        by_family.setdefault(variants[at].family, []).append(shares[at])
    for family, values in sorted(by_family.items()):
        print(f"  family {family}: {len(values)} judged, lowest share {min(values):.3f}, at most 0.05: {sum(value <= 0.05 for value in values)}")


if __name__ == "__main__":
    main()
