"""
The general test for a message that keeps its order (proposed by the "coder" agent, 2 Oct 2026).

Whatever a small-table decoder reads from a word, it is a class of the word. So: let the machine look for ANY
split of the word types into K classes under which words two places apart (two, to keep the seam out) depend
on each other most, on half of the lines, and measure that dependence on the other half, above the same
lines with the words shuffled inside. The dependence is given in two parts: "same class two places on"
(an echo: similar words stand near each other) and "between different classes" (what syntax looks like).

Units: the TYPES most frequent word types on their own, the rest pooled by their ending.
Search: exchange algorithm (every type tried in every class, SWEEPS passes, RESTARTS starts).

Voynich by hand; the content-free recipe gen_e; the recipe with a Latin text planted in it (the first letter
of the plain word sets the core) at shares 1.0, 0.3 and 0.1; every period text (lines of 9 words).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/hidden_class.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from collections import Counter
from gen_e import BEST
from gen_e import generate
from lines import voynich_paragraphs
from pages import voynich_pages
from lm_gain import read_text
from multiprocessing import Pool

import numpy

TYPES = 300
CLASSES = 12
SWEEPS = 4
RESTARTS = 3
GAP = 2
SHUFFLES = 20
SIZE = 10_000


def main() -> None:
    pages = voynich_pages()
    print(f"  dependence two words apart under the best split into {CLASSES} classes, held out, above the shuffled line (mbit): total = same class + different classes")
    for hand in ("1", "2", "3"):
        lines = [["".join(w) for w in line] for p in pages if p.hand == hand for line in p.lines]
        show(f"Voynich hand {hand}", measure(lines, random.Random(137)))
    template = voynich_paragraphs("B")
    latin = read_text("latin_herbarium_egerton747")
    for label, plant in (("recipe without content", None), ("recipe, Latin planted in every word", (latin, 1.0)), ("recipe, Latin planted in 30 % of words", (latin, 0.3)), ("recipe, Latin planted in 10 % of words", (latin, 0.1))):
        for seed in (101, 7):
            text = generate(template, random.Random(seed), *BEST, plant=plant)
            show(f"{label}, seed {seed}", measure([["".join(w) for w in line] for p in text for line in p], random.Random(137)))

    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(scan, sorted(Path("period").glob("*.txt"))) if r]
    for name, pick in (("minimum", min), ("5 %", lambda c: sorted(c)[len(c) // 20]), ("median", statistics.median)):
        show(f"{len(rows)} texts, {name}", [pick([r[k] for r in rows]) for k in range(3)])


def show(label: str, values: list[float]) -> None:
    print(f"  {label:<48}{1000 * values[0]:>8.1f} ={1000 * values[1]:>8.1f} +{1000 * values[2]:>8.1f}")


def measure(lines: list[list[str]], rng: random.Random) -> list[float]:
    words = [w for line in lines for w in line][:SIZE * 3]
    counts = Counter(words)
    frequent = {w: i for i, (w, _) in enumerate(counts.most_common(TYPES))}
    pooled = {}

    def unit(word: str) -> int:
        if word in frequent:
            return frequent[word]
        key = word[-2:]
        if key not in pooled:
            pooled[key] = TYPES + len(pooled)
        return pooled[key]

    coded = [[unit(w) for w in line] for line in lines]
    size = TYPES + len(pooled)
    train, test = coded[::2], coded[1::2]
    table = numpy.zeros((size, size))
    for line in train:
        for i in range(len(line) - GAP):
            table[line[i], line[i + GAP]] += 1

    best_classes, best_value = None, -1.0
    for _ in range(RESTARTS):
        classes = numpy.array([rng.randrange(CLASSES) for _ in range(size)])
        onehot = numpy.eye(CLASSES)[classes]
        matrix = onehot.T @ table @ onehot
        for _ in range(SWEEPS):
            for t in rng.sample(range(size), size):
                a = classes[t]
                onehot[t] = 0
                row = table[t] @ onehot
                column = table[:, t] @ onehot
                own = table[t, t]
                matrix[a] -= row
                matrix[:, a] -= column
                matrix[a, a] -= own
                scores = []
                for b in range(CLASSES):
                    matrix[b] += row
                    matrix[:, b] += column
                    matrix[b, b] += own
                    scores.append(information(matrix)[0])
                    matrix[b] -= row
                    matrix[:, b] -= column
                    matrix[b, b] -= own
                b = int(numpy.argmax(scores))
                matrix[b] += row
                matrix[:, b] += column
                matrix[b, b] += own
                classes[t] = b
                onehot[t, b] = 1
        value = information(matrix)[0]
        if value > best_value:
            best_value, best_classes = value, classes.copy()

    def held_out(text: list[list[int]]) -> tuple[float, float, float]:
        matrix = numpy.zeros((CLASSES, CLASSES))
        for line in text:
            for i in range(len(line) - GAP):
                matrix[best_classes[line[i]], best_classes[line[i + GAP]]] += 1
        return information(matrix)

    written = held_out(test)
    nulls = [held_out([rng.sample(line, len(line)) for line in test]) for _ in range(SHUFFLES)]
    return [written[k] - statistics.fmean(n[k] for n in nulls) for k in range(3)]


def information(matrix: numpy.ndarray) -> tuple[float, float, float]:
    total = matrix.sum()
    if total <= 0:
        return 0.0, 0.0, 0.0
    joint = matrix / total
    expected = joint.sum(axis=1, keepdims=True) * joint.sum(axis=0, keepdims=True)
    with numpy.errstate(divide="ignore", invalid="ignore"):
        cells = numpy.where(joint > 0, joint * numpy.log2(joint / expected), 0.0)
    diagonal = float(numpy.trace(cells))
    return float(cells.sum()), diagonal, float(cells.sum()) - diagonal


def scan(path: Path) -> list[float] | None:
    words = read_text(path.stem)
    if len(words) < SIZE:
        return None
    words = words[:SIZE]
    return measure([words[i : i + 9] for i in range(0, len(words), 9)], random.Random(path.stem))


if __name__ == "__main__":
    main()
