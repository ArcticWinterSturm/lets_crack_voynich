"""
Does the count go down along the line, and do neighbouring words step by one?

Curves of a word: e is one, a bench (ch, sh, cth, ckh, cph, cfh) two. Printed by hand: the mean count by the
place of the word from the start and from the end of the line; the steps between neighbours against the same
words in shuffled order inside the line; the share of lines whose inner words never rise.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import random
import sys
from collections import Counter

import label_pages
from curves import curves, longest_e

SHUFFLES = 200


def main() -> None:
    pages = label_pages.read()
    rng = random.Random(7)
    for hands in (("1",), ("2",), ("3",), ("5",)):
        lines = [["".join(word) for word in line.words] for page in pages.values() if page.hand in hands for line in page.lines if line.kind.startswith("P")]
        lines = [line for line in lines if len(line) >= 6]
        print(f"\n================ hand {'+'.join(hands)}: {len(lines)} lines of six and more words")
        for name, measure in (("curves", curves), ("run of e", longest_e)):
            counted = [[measure(word) for word in line] for line in lines]
            print(f"\n-- {name}: mean by place from the start (1 to 6) | from the end (6 to 1 back)")
            print("   " + " ".join(f"{mean([line[i] for line in counted]):.2f}" for i in range(6)) + "   |   " + " ".join(f"{mean([line[-i] for line in counted]):.2f}" for i in range(6, 0, -1)))
            steps(counted, rng, name)


def mean(values: list[int]) -> float:
    return sum(values) / len(values)


def steps(counted: list[list[int]], rng: random.Random, name: str) -> None:
    found = step_counts(counted)
    total = sum(found.values())
    shuffled = Counter()
    falls_found = monotone(counted)
    falls_shuffled = 0
    for _ in range(SHUFFLES):
        dealt = [rng.sample(line, len(line)) for line in counted]
        shuffled.update(step_counts(dealt))
        falls_shuffled += monotone(dealt)
    print(f"   steps between neighbours ({total} pairs): found, and the mean of {SHUFFLES} orders shuffled inside the line")
    for step in (-3, -2, -1, 0, 1, 2, 3):
        print(f"      {step:+d}: {100 * found[step] / total:5.1f} %   shuffled {100 * shuffled[step] / (total * SHUFFLES):5.1f} %")
    print(f"   runs of three neighbours going down by one each time (c, c-1, c-2): {falls_found}, shuffled {falls_shuffled / SHUFFLES:.1f}")
    rises_found = staircases(counted, 1)
    rises_shuffled = sum(staircases([rng.sample(line, len(line)) for line in counted], 1) for _ in range(SHUFFLES)) / SHUFFLES
    print(f"   runs of three neighbours going up by one each time (c, c+1, c+2): {rises_found}, shuffled {rises_shuffled:.1f}")


def step_counts(counted: list[list[int]]) -> Counter:
    return Counter(max(-3, min(3, second - first)) for line in counted for first, second in zip(line, line[1:]))


def monotone(counted: list[list[int]]) -> int:
    return staircases(counted, -1)


def staircases(counted: list[list[int]], direction: int) -> int:
    return sum(1 for line in counted for a, b, c in zip(line, line[1:], line[2:]) if b - a == direction and c - b == direction)


if __name__ == "__main__":
    sys.exit(main())
