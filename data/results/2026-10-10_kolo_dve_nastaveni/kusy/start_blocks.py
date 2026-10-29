"""
Is the co-repetition of starts (SA:start:D0: two columns with the same start in line 1 tend to have the same start
in line 2) the work of the block or of the place in the line?

For every pair of lines of the leaf: number of pairs of columns with the same start in line 1 and the same start in
line 2, less the mean of SHUFFLES shuffles of line 2, in spreads (z). Pairs of lines inside a block against pairs
of lines of different blocks (all, and neighbours), as in graded_blocks.py. Both readings of the leaf.
Also the same for the number of e and for the gallows.

Run: python3 start_blocks.py
"""

from __future__ import annotations

import random
import statistics
import dataclasses
import kusy_common as kc

SHUFFLES = 300
DRAWS = 5000


def main() -> None:
    rng = random.Random(5)
    readings = {
        "transcript + project": kc.transcript_blocks() + kc.project_blocks(),
        "project reading": kc.project_blocks(all_blocks=True),
    }
    for title, blocks in readings.items():
        lines = [(at, line) for at, block in enumerate(blocks) for line in block.lines]
        for unit in ("start", "e", "gallows"):
            inside, across, neighbours = [], [], []
            for i in range(len(lines)):
                for j in range(i + 1, len(lines)):
                    a = [kc.unit(c, unit) for c in lines[i][1].cells]
                    b = [kc.unit(c, unit) for c in lines[j][1].cells]
                    if min(len(a), len(b)) < 4:
                        continue
                    z = height(a, b, rng)
                    if lines[i][0] == lines[j][0]:
                        inside.append(z)
                    else:
                        across.append(z)
                        if j == i + 1:
                            neighbours.append(z)
            mean_inside = statistics.mean(inside)
            drawn = [statistics.mean(rng.sample(across, len(inside))) for _ in range(DRAWS)]
            print(f"{title}, {unit}: inside blocks {len(inside)} pairs of lines mean z {mean_inside:+.2f} (positive {sum(z > 0 for z in inside)}); different blocks {len(across)} pairs mean z {statistics.mean(across):+.2f} (positive {sum(z > 0 for z in across) / len(across):.0%}); neighbours of different blocks {len(neighbours)} pairs mean z {statistics.mean(neighbours):+.2f}; draws of {len(inside)} pairs of different blocks at least as high: {sum(d >= mean_inside for d in drawn) / DRAWS:.3f}")


def height(a: list, b: list, rng: random.Random) -> float:
    width = min(len(a), len(b))
    order = list(range(len(b)))
    total = lambda columns: sum(a[i] == a[j] and b[columns[i]] == b[columns[j]] for i in range(width) for j in range(i + 1, width))
    real = total(order)
    found = [total(rng.sample(order, len(order))) for _ in range(SHUFFLES)]
    spread = statistics.pstdev(found)
    return (real - statistics.mean(found)) / spread if spread else 0.0


if __name__ == "__main__":
    main()
