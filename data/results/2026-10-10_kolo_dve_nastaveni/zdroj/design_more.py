"""
Design phase, part three, blocks rary and qor only: the remaining shapes of the family.

Two wheels  Ring 1 and ring 3 read alternately: their words merged in one circle by angle, the inner wheel
            turned by T (0, 22.5, 89.0, 156.2, 350.3 degrees); the best run of a design line (L1 strict),
            clockwise and anticlockwise; null (c): the words of each ring dealt anew among its own places.
Buckets     Ring 3 cut in four by count (8/8/8/7 items, and 8/8/8/8 with the start bar as a cell): the best
            run of a design line inside one bucket, either direction (L1 strict and L2 graded); null (c).
Ring 4      Line f66r.54 against the words of ring 4 (the pair sheky oteeody), null (c).

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import numpy as np
import zdroj_common as common

TURNS = (0.0, 22.5, 89.0, 156.2, 350.3)
DRAWS = 1000
SEED = 20261013


def main() -> None:
    lines = [line for line in common.leaf_lines() if line.design]
    variants = 0
    print("TWO WHEELS ALTERNATELY (ring 1 and ring 3 merged by angle)")
    for line in lines:
        shares = []
        for turn in TURNS:
            for direction in (1, -1):
                variants += 1
                shares.append((merged_share(line, turn, direction), turn, direction))
        print(f"  {line.locus} sign {line.sign}: " + "  ".join(f"T={turn:5.1f} {'cw ' if direction == 1 else 'acw'} run {score:4.1f} null c {share:5.3f}" for (score, share), turn, direction in sorted(shares, key=lambda found: found[0][1])[:3]))

    print("\nBUCKETS OF RING 3 BY COUNT")
    for field in ("quarter_by_count", "quarter_by_count_with_start_bar"):
        print(f"  {field}: " + " | ".join(" ".join(item["text"] for item in common.ring_words("ring3") if item[field] == quarter) for quarter in range(4)))
        for line in lines:
            found = []
            for form, weighing in (("L1", "strict"), ("L2", "graded")):
                variants += 1
                found.append(bucket_share(line, field, form, weighing))
            print(f"    {line.locus} sign {line.sign}: " + "   ".join(f"{form} {weighing}: best bucket {bucket + 1} run {score:4.1f} null c {share:5.3f}" for (score, share, bucket), (form, weighing) in zip(found, (("L1", "strict"), ("L2", "graded")))))

    print("\nRING 4 AND LINE f66r.54")
    variants += 1
    line = lines[2]
    words = common.ring_words("ring4")
    table = common.gains([item["text"] for item in words], line.words, "L1", "strict")
    dealt = common.run_scores(common.dealt_tables(table, DRAWS, SEED))
    _, direction, pairs = common.run_pairs(table)
    print(f"  {line.locus}: run {dealt[0]:4.1f} {'cw' if direction == 1 else 'acw'} null c {common.share_at_least(dealt[1:], dealt[0]):5.3f}  " + "; ".join(f"{words[place]['text']}>{line.words[word]}" for place, word in pairs))
    print(f"\nvariants in this script: {variants}")


def merged_share(line: common.Line, turn: float, direction: int) -> tuple[float, float]:
    inner = common.ring_words("ring3")
    outer = common.ring_words("ring1")
    table = np.vstack([common.gains([item["text"] for item in ring], line.words, "L1", "strict") for ring in (inner, outer)])
    places = sorted([((item["middle"] + turn) % 360, 0, at) for at, item in enumerate(inner)] + [(item["middle"], 1, at) for at, item in enumerate(outer)])
    generator = np.random.default_rng(SEED)
    rows = []
    for draw in range(DRAWS + 1):
        orders = (np.arange(len(inner)), np.arange(len(outer))) if draw == 0 else (generator.permutation(len(inner)), generator.permutation(len(outer)))
        rows.append([orders[ring][at] + (len(inner) if ring else 0) for _, ring, at in places])
    scores = common.run_scores(table[np.array(rows)], (direction,))
    return float(scores[0]), common.share_at_least(scores[1:], scores[0])


def bucket_share(line: common.Line, field: str, form: str, weighing: str) -> tuple[float, float, int]:
    words = common.ring_words("ring3")
    tables = common.dealt_tables(common.gains([item["text"] for item in words], line.words, form, weighing), DRAWS, SEED)
    best = np.zeros(DRAWS + 1)
    which = 0
    for bucket in range(4):
        inside = [at for at, item in enumerate(words) if item[field] == bucket]
        scores = common.run_scores(tables[:, inside, :], circular=False)
        if scores[0] > best[0]:
            which = bucket
        best = np.maximum(best, scores)
    return float(best[0]), common.share_at_least(best[1:], best[0]), which


if __name__ == "__main__":
    main()
