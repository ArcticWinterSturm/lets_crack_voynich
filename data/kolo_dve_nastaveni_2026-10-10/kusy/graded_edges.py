"""
Second look at graded_blocks.py: lines of one block mostly have the same number of words, so their last words stand
in one column; two lines of different blocks often do not. Here every pair of lines is aligned edge to edge: first
cell with first cell, last cell with last cell, the inner cells from the left (the longer inside is cut). If the
advantage of the pairs inside blocks goes away, it was the two edges of the line, not the block.
Also: only pairs of lines with the same number of cells.

Run: python3 graded_edges.py
"""

from __future__ import annotations

import random
import statistics
import kusy_common as kc
from plain_questions import likeness

SHUFFLES = 300
DRAWS = 5000


def main() -> None:
    rng = random.Random(4)
    blocks = kc.transcript_blocks() + kc.project_blocks()
    lines = [(at, line) for at, block in enumerate(blocks) for line in block.lines]
    for unit in ("residue", "body"):
        for mode in ("edge to edge", "same length only"):
            inside, across, neighbours = [], [], []
            for i in range(len(lines)):
                for j in range(i + 1, len(lines)):
                    a = [str(kc.unit(c, unit)) for c in lines[i][1].cells]
                    b = [str(kc.unit(c, unit)) for c in lines[j][1].cells]
                    if mode == "same length only":
                        if len(a) != len(b):
                            continue
                    else:
                        width = min(len(a), len(b))
                        a = a[: width - 1] + a[-1:]
                        b = b[: width - 1] + b[-1:]
                    if len(a) < 4:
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
            print(f"{unit}, {mode}: inside blocks {len(inside)} pairs mean z {mean_inside:+.2f} (positive {sum(z > 0 for z in inside)}); different blocks {len(across)} pairs mean z {statistics.mean(across):+.2f} (positive {sum(z > 0 for z in across) / len(across):.0%}); neighbours of different blocks {len(neighbours)} pairs mean z {statistics.mean(neighbours) if neighbours else float('nan'):+.2f}; draws of {len(inside)} pairs of different blocks at least as high: {sum(d >= mean_inside for d in drawn) / DRAWS:.3f}")


def height(a: list[str], b: list[str], rng: random.Random) -> float:
    first = [[likeness(x, y) for y in a] for x in a]
    second = [[likeness(x, y) for y in b] for x in b]
    width = len(a)
    order = list(range(width))
    total = lambda columns: sum(first[i][j] * second[columns[i]][columns[j]] for i in range(width) for j in range(i + 1, width))
    real = total(order)
    found = [total(rng.sample(order, width)) for _ in range(SHUFFLES)]
    spread = statistics.pstdev(found)
    return (real - statistics.mean(found)) / spread if spread else 0.0


if __name__ == "__main__":
    main()
