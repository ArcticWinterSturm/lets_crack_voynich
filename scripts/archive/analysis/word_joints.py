"""
Is the real space in front of the core of the next word? (RemoteFox, 4 Oct 2026)

The end of a word says something about the beginning of the next one (the seam). If the beginning (q, o, d, y, s)
belonged to the word before it, the space would really stand in front of the core, and the beginning would be
tied to the ending before it more than to its own core. Counted on the three parts of the word
(word_parts.parts: beginning, core, ending), languages A and B, as written and cut carefully: how much one part
says about another, in bits above the same parts shuffled.

inside the word     beginning ~ core, core ~ ending, beginning ~ ending
across the space    ending ~ next beginning, ending ~ next core, core ~ next beginning, core ~ next core

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/word_joints.py > word_joints_run.txt
"""

from __future__ import annotations

import math
import corpus
import random
import statistics
from metrics import STACKS
from word_parts import parts
from collections import Counter

SHUFFLES = 20
SHOWN = ("written", "careful")
JOINTS = {
    "beginning ~ core": lambda a, b: (a[0], a[1]),
    "core ~ ending": lambda a, b: (a[1], a[2]),
    "beginning ~ ending": lambda a, b: (a[0], a[2]),
    "ending ~ next beginning": lambda a, b: (a[2], b[0]),
    "ending ~ next core": lambda a, b: (a[2], b[1]),
    "core ~ next beginning": lambda a, b: (a[1], b[0]),
    "core ~ next core": lambda a, b: (a[1], b[1]),
}


def main() -> None:
    rng = random.Random(4)
    print(f"{'':<26}" + "".join(f"{stack + ' ' + language:>12}" for stack in SHOWN for language in "AB"))
    columns = []
    for stack in SHOWN:
        for language in "AB":
            lines = [[tuple("".join(piece) for piece in parts(w)) for w in line] for paragraph in corpus.paragraphs(STACKS[stack] + ("merged",), language=language) for line in paragraph]
            neighbours = [(a, b) for line in lines for a, b in zip(line, line[1:])]
            columns.append({name: above([pick(a, b) for a, b in neighbours], rng) for name, pick in JOINTS.items()})
    for name in JOINTS:
        print(f"{name:<26}" + "".join(f"{column[name]:>12.3f}" for column in columns))


def above(pairs: list[tuple[str, str]], rng: random.Random) -> float:
    left, right = [a for a, _ in pairs], [b for _, b in pairs]
    return information(pairs) - statistics.fmean(information(list(zip(left, rng.sample(right, len(right))))) for _ in range(SHUFFLES))


def information(pairs: list[tuple[str, str]]) -> float:
    seen, whole = Counter(pairs), len(pairs)
    first, second = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    return sum(n / whole * math.log2(n * whole / (first[a] * second[b])) for (a, b), n in seen.items())


if __name__ == "__main__":
    main()
