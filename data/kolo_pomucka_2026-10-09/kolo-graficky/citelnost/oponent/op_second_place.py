"""
Opponent of direction "citelnost", candidate K1: is there a second place where the leaf writes what the wheel
writes, once both are read as skeletons?

The seeker names as the thing that would kill K1 "a second place where the wheel and the leaf write the same
thing and the skeleton does not come out the same". Here the other way round: every place where two or three
words standing one after another on a ring of the wheel (marks between them skipped) stand one after another
in a line of f66r with the same skeleton. The same is counted with the words of each ring dealt again among
their places (SHUFFLES times): the real wheel so many, a shuffled one usually so many.

Three readings of "the same": the word as written, the skeleton of K1 (every e out, d between e and the last
y out, p as f), and the skeleton with k = t and sh = ch. The extra sign before the first word of a line is
taken off (the column stem of the corpus).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/op_second_place.py
"""

from __future__ import annotations

import random
import op_set
import f57v_turntable as turntable
from collections import Counter

RINGS = ("prstenec1", "prstenec3", "prstenec4")
SHUFFLES = 200
SEED = 9102026


def main() -> None:
    rng = random.Random(SEED)
    lines = {locus: words for (page, locus), words in op_set.read_lines().items() if page == "f66r"}
    wheel = op_set.new_wheel()
    rings = {name: [item.text for item in wheel.standing(name) if is_word(name, item.text)] for name in RINGS}
    for name, words in rings.items():
        print(f"{name}: {len(words)} words: {' '.join(words)}")
    print(f"leaf f66r: {len(lines)} lines, {sum(map(len, lines.values()))} words\n")

    readings = {
        "as written": lambda word: (word,),
        "skeleton of K1": lambda word: tuple(op_set.skeleton(op_set.glyphs_of(word))),
        "skeleton, k=t sh=ch": lambda word: tuple(op_set.skeleton_merged(op_set.glyphs_of(word))),
    }
    for title, read in readings.items():
        print(f"## {title}")
        for run in (3, 2):
            real = places(rings, lines, read, run)
            dealt = []
            for _ in range(SHUFFLES):
                mixed = {name: rng.sample(words, len(words)) for name, words in rings.items()}
                dealt.append(len(places(mixed, lines, read, run)))
            usual = " or ".join(str(value) for value, _ in Counter(dealt).most_common(2))
            print(f"  {run} words in a row: real wheel {len(real)}, shuffled usually {usual} ({sum(found >= len(real) for found in dealt)} of {SHUFFLES} as many or more)")
            for name, at, locus, index, wheel_words, leaf_words in real:
                print(f"      {name[-1]}: {' '.join(wheel_words)}   |   leaf line {locus - 49}, word {index + 1}: {' '.join(leaf_words)}")
        print()


def is_word(name: str, text: str) -> bool:
    return len(op_set.glyphs_of(text)) >= 2 and not text.isdigit() and not turntable.is_mark(name, text)


def places(rings: dict[str, list[str]], lines: dict[int, list[str]], read, run: int) -> list[tuple]:
    """
    Every place where a run of words of a ring (round the ring) stands in a line of the leaf word for word.
    """
    found = []
    for name, words in rings.items():
        ring = [read(word) for word in words]
        for locus, line in lines.items():
            leaf = [read(word) for word in line]
            for at in range(len(ring)):
                wanted = [ring[(at + step) % len(ring)] for step in range(run)]
                for index in range(len(leaf) - run + 1):
                    if leaf[index : index + run] == wanted:
                        found.append((name, at, locus, index, [words[(at + step) % len(words)] for step in range(run)], line[index : index + run]))
    return found


if __name__ == "__main__":
    main()
