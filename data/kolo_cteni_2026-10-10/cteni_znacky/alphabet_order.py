"""
Is the row of seventeen the scribe's own abc, written in order with some letters left out?

If it is, there is a rising run of 17 letters of the alphabet (place 1 of the row takes the earliest letter)
under which the single signs of the wheel and of the leaf read as text. Every rising run is tried, upwards and
downwards from the start bar, and scored by the three-letter runs of the decoded rows (model of the running text
of one language group, spaces dropped, j read as i and v as u). Signs that are not on the row (s, sh, a, ar,
aiin, air) are left unread and every run of three that holds one is left out.

Null: the same search with the 17 signs of the row in a random order. If the true order is an abc, its best run
must stand above the best runs of random orders.

Printed too: the table that is best on ring 4 alone and what it gives, unchanged, on the marks of rings 3 and 1
and on the leaf column.

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. python <this file> <group> <alphabet>
"""

from __future__ import annotations

import sys
import signs
import numpy
import random
import lm_gain
import itertools
from pathlib import Path

TEXTS = 10
PER_TEXT = 60000
ORDERS = 20
CHUNK = 40000
SEED = 20261010
MERGE = {"p": "f", "195": "172"}
FOLD = {"j": "i", "v": "u"}
PARTS = {"ring 4 singles": signs.RING4_SINGLES, "ring 3 marks": signs.RING3, "ring 1 marks": signs.RING1, "leaf column": signs.COLUMN}


def main() -> None:
    group, letters = sys.argv[1], sys.argv[2]
    rng = random.Random(SEED)
    table = model(group, letters)
    runs = numpy.array(list(itertools.combinations(range(len(letters)), len(signs.ROW))), dtype=numpy.int16)
    parts = {name: [MERGE.get(sign, sign) for sign in row] for name, row in PARTS.items()}
    rows = list(parts.values())
    print(f"language group {group}, alphabet {letters} ({len(letters)} letters), rising runs of 17: {len(runs)}")
    for direction, order in (("upwards from the bar", signs.ROW), ("downwards from the bar", signs.ROW[::-1])):
        score, run = best(order, rows, runs, table, len(letters))
        key = dict(zip(order, (letters[at] for at in run)))
        print()
        print(f"== {direction}: best run scores {score:.1f} ==")
        print("   table: " + " ".join(f"{sign}>{key[sign]}" for sign in signs.ROW))
        for name, row in parts.items():
            print(f"   {name:15s}: {' '.join(key.get(sign, '?') for sign in row)}")

        dealt = []
        for _ in range(ORDERS):
            mixed = order[:]
            rng.shuffle(mixed)
            dealt.append(best(mixed, rows, runs, table, len(letters))[0])

        print(f"   row in random order, best run of each: mean {numpy.mean(dealt):.1f}, spread {numpy.std(dealt):.1f}, at least {score:.1f} in {sum(d >= score for d in dealt)} of {ORDERS}")

    print()
    print("== built on ring 4 alone (upwards), read on the rest ==")
    score, run = best(signs.ROW, [parts["ring 4 singles"]], runs, table, len(letters))
    key = dict(zip(signs.ROW, (letters[at] for at in run)))
    print(f"   score {score:.1f}; table: " + " ".join(f"{sign}>{key[sign]}" for sign in signs.ROW))
    for name, row in parts.items():
        mark = "built on" if name == "ring 4 singles" else "unseen  "
        print(f"   {mark} {name:15s}: {' '.join(key.get(sign, '?') for sign in row)}")


def model(group: str, letters: str) -> numpy.ndarray:
    code = {letter: at for at, letter in enumerate(letters)}
    names = sorted(path.stem for path in Path("period").glob(f"{group}_*.txt"))[:TEXTS]
    stream = [code[FOLD.get(letter, letter)] for name in names for word in lm_gain.read_text(name)[:PER_TEXT] for letter in word if FOLD.get(letter, letter) in code]
    codes = numpy.array(stream, dtype=numpy.int64)
    size = len(letters)
    index = (codes[:-2] * size + codes[1:-1]) * size + codes[2:]
    counts = numpy.bincount(index, minlength=size**3).astype(float)

    return numpy.log((counts + 0.01) / (counts.sum() + 0.01 * size**3))


def best(order: list[str], rows: list[list[str]], runs: numpy.ndarray, table: numpy.ndarray, size: int) -> tuple[float, numpy.ndarray]:
    place = {sign: at for at, sign in enumerate(order)}
    flat = []
    starts = []
    for row in rows:
        offset = len(flat)
        numbers = [place.get(sign, -1) for sign in row]
        flat.extend(numbers)
        starts.extend(offset + at for at in range(len(row) - 2) if min(numbers[at : at + 3]) >= 0)

    flat_array = numpy.array(flat)
    start_array = numpy.array(starts)
    first, second, third = flat_array[start_array], flat_array[start_array + 1], flat_array[start_array + 2]
    top_score, top_run = -numpy.inf, None
    for at in range(0, len(runs), CHUNK):
        chunk = runs[at : at + CHUNK].astype(numpy.int64)
        index = (chunk[:, first] * size + chunk[:, second]) * size + chunk[:, third]
        found = table[index].sum(axis=1)
        winner = int(found.argmax())
        if found[winner] > top_score:
            top_score, top_run = float(found[winner]), chunk[winner]

    return top_score, top_run


if __name__ == "__main__":
    main()
