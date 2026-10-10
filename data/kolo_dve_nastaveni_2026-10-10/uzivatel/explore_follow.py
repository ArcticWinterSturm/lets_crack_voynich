"""
Exploration 1: does a line of the leaf follow a stretch of ring 1 or ring 3, clockwise or
counter-clockwise, better than it follows a ring with its words dealt anew?

Measure: best monotone alignment of the words of the line with the words of a ring stretch
(marks skipped); a pair counts by its likeness above 0.5. Likeness = 1 - edit distance over
glyphs / longer length, free variants merged (k~t, p~f, ch~sh, ain~aiin), the better of the
word as written and the word without its optional start.
Null: the words of each ring dealt anew among its word places; the same maximum over rings,
starts and directions. Merged: see common.merged.

Run: python3 explore_follow.py [draws]
"""

from __future__ import annotations

import sys
import random
from common import PACK, glyphs, merged, stripped, all_blocks, flat

THRESHOLD = 0.5
SPAN = 1.7


def shape(word: str) -> tuple[str, ...]:
    return tuple(merged(glyph) for glyph in glyphs(word))


def distance(first: tuple[str, ...], second: tuple[str, ...]) -> int:
    previous = list(range(len(second) + 1))
    for at, one in enumerate(first, 1):
        current = [at]
        for to, other in enumerate(second, 1):
            current.append(min(previous[to] + 1, current[to - 1] + 1, previous[to - 1] + (one != other)))
        previous = current
    return previous[-1]


CACHE: dict[tuple[str, str], float] = {}


def likeness(first: str, second: str) -> float:
    key = (first, second)
    if key in CACHE:
        return CACHE[key]

    best = 0.0
    for one in {first, stripped(first)}:
        for other in {second, stripped(second)}:
            left, right = shape(one), shape(other)
            best = max(best, 1 - distance(left, right) / max(len(left), len(right)))
    CACHE[key] = best
    return best


def aligned(line: list[str], stretch: list[str]) -> tuple[float, list[tuple[int, int]]]:
    """
    Best monotone alignment; returns the score and the matched pairs (line index, stretch index).
    """
    rows, columns = len(line), len(stretch)
    best = [[0.0] * (columns + 1) for _ in range(rows + 1)]
    step = [[None] * (columns + 1) for _ in range(rows + 1)]
    for row in range(1, rows + 1):
        for column in range(1, columns + 1):
            gain = likeness(line[row - 1], stretch[column - 1]) - THRESHOLD
            options = [(best[row - 1][column], "up"), (best[row][column - 1], "left")]
            if gain > 0:
                options.append((best[row - 1][column - 1] + gain, "pair"))
            best[row][column], step[row][column] = max(options, key=lambda option: option[0])

    pairs = []
    row, column = rows, columns
    while row and column:
        move = step[row][column]
        if move == "pair":
            pairs.append((row - 1, column - 1))
            row, column = row - 1, column - 1
        elif move == "up":
            row -= 1
        else:
            column -= 1
    return best[rows][columns], pairs[::-1]


def best_stretch(line: list[str], rings: dict[str, list[str]]) -> tuple[float, str, int, int, list]:
    """
    Maximum over rings, starts and both directions; the stretch is at most SPAN times the line.
    """
    top = (0.0, "", 0, 1, [])
    length = int(len(line) * SPAN) + 1
    for name, words in rings.items():
        count = len(words)
        for direction in (1, -1):
            for start in range(count):
                stretch = [words[(start + direction * at) % count] for at in range(min(length, count))]
                score, pairs = aligned(line, stretch)
                if score > top[0]:
                    top = (score, name, start, direction, [(line[one], stretch[other]) for one, other in pairs])
    return top


def main() -> None:
    draws = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    rng = random.Random(57)
    rings = {name: [item["text"] for item in PACK[name] if item["kind"] == "word"] for name in ("ring1", "ring3")}
    print("ring words:", {name: len(words) for name, words in rings.items()})
    lines = []
    for block in all_blocks():
        for line in block["lines"]:
            lines.append((block["word"], line["sign"], flat(line)))

    real = [best_stretch(words, rings) for _, _, words in lines]
    beaten = [0] * len(lines)
    for _ in range(draws):
        dealt = {name: rng.sample(words, len(words)) for name, words in rings.items()}
        for at, (_, _, words) in enumerate(lines):
            if best_stretch(words, dealt)[0] >= real[at][0] - 1e-9:
                beaten[at] += 1

    for (block, sign, words), (score, name, start, direction, pairs), count in zip(lines, real, beaten):
        way = "clockwise" if direction == 1 else "counter-clockwise"
        print(f"{block:7s} {sign:4s} score {score:5.2f}  null share {count / draws:5.3f}  {name} word {start} {way}: " + ", ".join(f"{one}~{other}" for one, other in pairs))


if __name__ == "__main__":
    main()
