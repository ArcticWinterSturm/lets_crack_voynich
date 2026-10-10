"""
Is the graded likeness of Q3 the work of the block, or of the place in the line? (cracker 'kusy')

Q3 found that columns whose words are alike in line 1 tend to hold words that are alike in line 2 (likeness of the
residues, start and gallows set aside), against the cells of line 2 shuffled among the columns. If that were "the
same text read twice", it would hold for the two lines of one column word and NOT for two lines of different column
words. If it is the place in the line (the first and the last word of any line are odd), it holds for any two
lines of the leaf.

Measure   for a pair of lines: sum over pairs of columns of likeness(line 1) x likeness(line 2), less the mean of
          SHUFFLES shuffles of line 2, in spreads of the shuffles (z).
Compared  pairs of lines of one block / pairs of neighbouring lines of two blocks / all pairs of lines of two blocks.
Null      the mean z of the pairs inside blocks against the mean z of as many pairs drawn from pairs of different
          blocks (DRAWS times); and against pairs of neighbouring lines of different blocks.
Also      the same with the first and the last column of every line left out (inner columns only).
Text      f66r.50-62 transcript of RemoteFox, the rest project reading; pieces merged as everywhere.

Run: python3 graded_blocks.py
"""

from __future__ import annotations

import random
import statistics
import kusy_common as kc
from plain_questions import likeness

SHUFFLES = 300
DRAWS = 5000
UNITS = ("residue", "body", "word")


def main() -> None:
    rng = random.Random(3)
    blocks = kc.transcript_blocks() + kc.project_blocks()
    lines = []
    for at, block in enumerate(blocks):
        for line in block.lines:
            lines.append((at, block.word, line))
    extra = [line for line in kc.all_lines() if line.locus == "f66r.63"]
    print(f"lines: {len(lines)} in {len(blocks)} blocks (f66r.63 is in no block of the transcript and is left out: {bool(extra)})")
    for unit in UNITS:
        for inner in (False, True):
            run(lines, unit, inner, rng)


def run(lines: list, unit: str, inner: bool, rng: random.Random) -> None:
    tables = []
    for _, _, line in lines:
        cells = [kc.unit(cell, unit) for cell in line.cells]
        if inner:
            cells = cells[1:-1]
        tables.append([[likeness(str(a), str(b)) for b in cells] for a in cells])
    inside, neighbours, across = [], [], []
    for i in range(len(lines)):
        for j in range(i + 1, len(lines)):
            z = height(tables[i], tables[j], rng)
            if z is None:
                continue
            same = lines[i][0] == lines[j][0]
            if same:
                inside.append((z, lines[i][2].locus, lines[j][2].locus))
            else:
                across.append(z)
                if j == i + 1:
                    neighbours.append((z, lines[i][2].locus, lines[j][2].locus))
    mean_inside = statistics.mean(z for z, _, _ in inside)
    drawn = [statistics.mean(rng.sample(across, len(inside))) for _ in range(DRAWS)]
    over = sum(d >= mean_inside for d in drawn) / DRAWS
    print(f"\n{unit}{' (inner columns only)' if inner else ''}")
    print(f"   pairs of lines inside a block: {len(inside)}, mean z {mean_inside:+.2f}, positive in {sum(z > 0 for z, _, _ in inside)}")
    print(f"   pairs of neighbouring lines of two blocks: {len(neighbours)}, mean z {statistics.mean(z for z, _, _ in neighbours):+.2f}, positive in {sum(z > 0 for z, _, _ in neighbours)}")
    print(f"   all pairs of lines of two blocks: {len(across)}, mean z {statistics.mean(across):+.2f}, positive in {sum(z > 0 for z in across)} ({sum(z > 0 for z in across) / len(across):.0%})")
    print(f"   {len(inside)} pairs drawn from different blocks have a mean z at least as high as the pairs inside blocks in {over:.3f} of {DRAWS} draws")
    print("   inside: " + "  ".join(f"{a[5:]}-{b[5:]} {z:+.1f}" for z, a, b in inside))


def height(first: list[list[float]], second: list[list[float]], rng: random.Random) -> float | None:
    width = min(len(first), len(second))
    if width < 4:
        return None
    order = list(range(len(second)))

    def total(columns: list[int]) -> float:
        return sum(first[i][j] * second[columns[i]][columns[j]] for i in range(width) for j in range(i + 1, width))

    real = total(order)
    found = []
    for _ in range(SHUFFLES):
        found.append(total(rng.sample(order, len(order))))
    spread = statistics.pstdev(found)
    return (real - statistics.mean(found)) / spread if spread else 0.0


if __name__ == "__main__":
    main()
