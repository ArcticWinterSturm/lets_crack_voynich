"""
The frame of a rest taken finer, as two places: the head of its first unit with its run of e, and the tail of
its last unit (kinds.units). What that frame says about the frame of the next rest, what the tail says about
the next head with its run (across two rests), and what the head with its run says about the tail of the
same rest (inside one rest). Bits over the rests of every line in shuffled order (inside one rest: over tails
dealt anew). Every hand in every one of the six forms, the first SIZE rests, free variants not merged.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > order_fine_run.txt
"""

from __future__ import annotations

import glue
import corpus
import random
import metrics
from kinds import units
from seam_left import mutual
from collections import Counter

HANDS = ("1", "2", "3")
SIZE = 10000
SHUFFLES = 10
SEED = 20261014


def main() -> None:
    rng = random.Random(SEED)
    print(f"{'corpus':9} {'hand':4} {'rests':>6} {'frames':>6} | {'frame -> frame':>14} | {'tail -> next head with run':>26} | {'inside: head with run ~ tail':>28}")
    for stack, layers in metrics.STACKS.items():
        for hand in HANDS:
            lines, taken = [], 0
            for paragraph in corpus.paragraphs(layers, hands=hand):
                for line in paragraph:
                    frames = [frame_of("".join(word)) for word in line]
                    frames = [frame for frame in frames if frame is not None]
                    if taken + len(frames) <= SIZE:
                        lines.append(frames)
                        taken += len(frames)
            whole = over(lines, rng, lambda rows: mutual(Counter((a, b) for line in rows for a, b in zip(line, line[1:]))))
            across = over(lines, rng, lambda rows: mutual(Counter((a[1], b[0]) for line in rows for a, b in zip(line, line[1:]))))
            fronts = [frame[0] for line in lines for frame in line]
            tails = [frame[1] for line in lines for frame in line]
            real = mutual(Counter(zip(fronts, tails)))
            dealt = []
            for _ in range(SHUFFLES):
                rng.shuffle(tails)
                dealt.append(mutual(Counter(zip(fronts, tails))))
            print(f"{stack:9} {hand:4} {taken:6} {len({frame for line in lines for frame in line}):6} | {whole:14.3f} | {across:26.3f} | {real - sum(dealt) / SHUFFLES:28.3f}")


def frame_of(word: str) -> tuple[str, str] | None:
    rest = glue.start_and_rest(word)[1]
    if not rest:
        return None

    found = units(rest)
    return found[0][0] + found[0][1], found[-1][2]


def over(lines: list, rng: random.Random, measure) -> float:
    dealt = [measure([rng.sample(line, len(line)) for line in lines]) for _ in range(SHUFFLES)]
    return measure(lines) - sum(dealt) / SHUFFLES


if __name__ == "__main__":
    main()
