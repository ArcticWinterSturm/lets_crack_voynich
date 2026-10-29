"""
The single signs of the wheel and of the leaf read as a small cryptogram: one sign for one letter.

Question: is there a table sign > letter under which the rows of single signs read as text of the 15th century?
Measure: the sum of log shares of the four-letter runs of the decoded rows, from a model of the running text of
one language group with the spaces dropped (rows are scored one by one, no run crosses from row to row). The
best table is sought by swapping (many restarts). Three things are printed for every language:
  1. the table built on ONE part and what it gives, unchanged, on the parts it was not built on;
  2. the table built on all four parts together, against the same parts with their signs in random order
     (a table always fits something; text must fit better than its own shuffle);
  3. the same search on a true text of the language cut into parts of the same lengths, and its shuffle:
     does the search see text of this length at all.

Signs are taken as written: aiin, ar, air one sign each; p is read as f, 195 as 172, r? as its own sign.

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. python <this file> <group>
"""

from __future__ import annotations

import sys
import signs
import numpy
import random
import lm_gain
from pathlib import Path

LETTERS = "abcdefghijklmnopqrstuvwxyz"
CODE = {letter: at for at, letter in enumerate(LETTERS)}
TEXTS = 10
PER_TEXT = 60000
RESTARTS = 40
SHUFFLES = 20
CONTROLS = 6
SEED = 20261010
MERGE = {"p": "f", "195": "172"}
PARTS = {"ring 4 singles": signs.RING4_SINGLES, "ring 3 marks": signs.RING3, "ring 1 marks": signs.RING1, "leaf column": signs.COLUMN}


def main() -> None:
    group = sys.argv[1]
    rng = random.Random(SEED)
    numpy_rng = numpy.random.default_rng(SEED)
    stream, held_back = streams_of(group)
    table = model(stream)
    parts = {name: [MERGE.get(sign, sign) for sign in row] for name, row in PARTS.items()}
    print(f"language group {group}: model from {len(stream)} letters; held back for the control {len(held_back)} letters")
    print()
    print("== 1. a table built on one part, read on the others ==")
    for built_on in parts:
        key, score = solved([parts[built_on]], table, numpy_rng)
        print(f"built on {built_on} ({len(parts[built_on])} signs, {len(set(parts[built_on]))} table entries), score {score:.1f}, per sign {score / len(parts[built_on]):.2f}")
        print("   table: " + " ".join(f"{sign}>{letter}" for sign, letter in sorted(key.items())))
        for name, row in parts.items():
            mark = "built on" if name == built_on else "unseen  "
            print(f"   {mark} {name:15s}: {read(row, key)}")

    print()
    print("== 2. one table for all four parts, against the parts in random order ==")
    rows = list(parts.values())
    key, score = solved(rows, table, numpy_rng)
    print(f"all parts: {sum(map(len, rows))} signs, {len(set(sum(rows, [])))} table entries, score {score:.1f}")
    print("   table: " + " ".join(f"{sign}>{letter}" for sign, letter in sorted(key.items())))
    for name, row in parts.items():
        print(f"   {name:15s}: {read(row, key)}")

    mixed_scores = []
    for _ in range(SHUFFLES):
        mixed = [rng.sample(row, len(row)) for row in rows]
        mixed_scores.append(solved(mixed, table, numpy_rng)[1])

    print(f"   the same signs in random order inside every part: mean {numpy.mean(mixed_scores):.1f}, spread {numpy.std(mixed_scores):.1f}, at least {score:.1f} in {sum(s >= score for s in mixed_scores)} of {SHUFFLES}")
    print()
    print("== 3. does the search see a true text of this length? ==")
    lengths = [len(row) for row in rows]
    found = 0
    for at in range(CONTROLS):
        start = rng.randrange(len(held_back) - sum(lengths) - 1)
        text = held_back[start : start + sum(lengths)]
        cut = []
        for length in lengths:
            cut.append(list(text[:length]))
            text = text[length:]

        key, true_score = solved(cut, table, numpy_rng)
        recovered = sum(key[letter] == letter for row in cut for letter in row) / sum(lengths)
        shuffled_scores = [solved([rng.sample(row, len(row)) for row in cut], table, numpy_rng)[1] for _ in range(4)]
        above = true_score > max(shuffled_scores)
        found += above
        print(f"   true text {at + 1}: score {true_score:.1f}, letters read right {recovered:.0%}; its shuffles {', '.join(f'{s:.1f}' for s in shuffled_scores)}; above all: {above}")
        print(f"      {' | '.join(''.join(row) for row in cut)}")
        print(f"      {' | '.join(read(row, key, joiner='') for row in cut)}")

    print(f"   true texts standing above all their shuffles: {found} of {CONTROLS}")


def streams_of(group: str) -> tuple[str, str]:
    names = sorted(path.stem for path in Path("period").glob(f"{group}_*.txt"))
    kept = [name for name in names if not name.startswith("MANIFEST")][: TEXTS + 2]
    texts = ["".join(letter for word in lm_gain.read_text(name)[:PER_TEXT] for letter in word if letter in CODE) for name in kept]

    return "".join(texts[:-2]), "".join(texts[-2:])


def model(stream: str) -> numpy.ndarray:
    codes = numpy.array([CODE[letter] for letter in stream], dtype=numpy.int64)
    index = ((codes[:-3] * 26 + codes[1:-2]) * 26 + codes[2:-1]) * 26 + codes[3:]
    counts = numpy.bincount(index, minlength=26**4).astype(float)

    return numpy.log((counts + 0.01) / (counts.sum() + 0.01 * 26**4))


def solved(rows: list[list[str]], table: numpy.ndarray, rng: numpy.random.Generator) -> tuple[dict[str, str], float]:
    names = sorted(set(sum(rows, [])))
    number = {sign: at for at, sign in enumerate(names)}
    flat = numpy.array([number[sign] for row in rows for sign in row])
    starts = []
    offset = 0
    for row in rows:
        starts.extend(range(offset, offset + len(row) - 3))
        offset += len(row)

    starts = numpy.array(starts)
    best_key, best_score = None, -numpy.inf
    for _ in range(RESTARTS):
        key = rng.permutation(26)
        score = scores(key[None, :], flat, starts, table)[0]
        while True:
            candidates = neighbours(key, len(names))
            found = scores(candidates, flat, starts, table)
            top = int(found.argmax())
            if found[top] <= score + 1e-9:
                break

            key, score = candidates[top], found[top]

        if score > best_score:
            best_key, best_score = key.copy(), float(score)

    return {sign: LETTERS[best_key[at]] for sign, at in number.items()}, best_score


def neighbours(key: numpy.ndarray, used: int) -> numpy.ndarray:
    """
    Every table one swap away: two signs change letters, or a sign takes a letter no sign has.
    """
    pairs = [(first, second) for first in range(used) for second in range(first + 1, 26)]
    candidates = numpy.tile(key, (len(pairs), 1))
    first = numpy.array([pair[0] for pair in pairs])
    second = numpy.array([pair[1] for pair in pairs])
    rows = numpy.arange(len(pairs))
    candidates[rows, first], candidates[rows, second] = key[second], key[first]

    return candidates


def scores(keys: numpy.ndarray, flat: numpy.ndarray, starts: numpy.ndarray, table: numpy.ndarray) -> numpy.ndarray:
    decoded = keys[:, flat]
    index = ((decoded[:, starts] * 26 + decoded[:, starts + 1]) * 26 + decoded[:, starts + 2]) * 26 + decoded[:, starts + 3]

    return table[index].sum(axis=1)


def read(row: list[str], key: dict[str, str], joiner: str = " ") -> str:
    return joiner.join(key.get(sign, "?") for sign in row)


if __name__ == "__main__":
    main()
