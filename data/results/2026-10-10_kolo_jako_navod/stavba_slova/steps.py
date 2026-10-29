"""
Does the first glyph of neighbouring words on a line step along the first places of the row (o, l, d, r)?

Counted: neighbouring words on one line whose first glyphs are o then l, l then d, d then r, and three in a
row o, l, d; beside each the mean of SHUFFLES orders of the same words inside the line and how many orders
give at least the count. Text as written, hands 1, 2 and 3, 4 (circles and rays); f57v and f66r left out.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this folder>/steps.py
"""

from __future__ import annotations

import random

from kinds import words_of
from wheel import glyphs

SHUFFLES = 300
ROW = ("o", "l", "d", "r")


def counted(lines: list[list[str]]) -> dict[str, int]:
    out = {"o l": 0, "l d": 0, "d r": 0, "o l d": 0, "any step": 0}
    for line in lines:
        for n in range(len(line) - 1):
            pair = (line[n], line[n + 1])
            if pair[0] in ROW and pair[1] in ROW and ROW.index(pair[1]) == ROW.index(pair[0]) + 1:
                out[f"{pair[0]} {pair[1]}"] += 1
                out["any step"] += 1
            if line[n : n + 3] == ["o", "l", "d"]:
                out["o l d"] += 1
    return out


def main() -> None:
    rng = random.Random(1757)
    for name, kind, hands in (("hand 1", "P", "1"), ("hands 2 and 3", "P", "23"), ("hand 4, circles and rays", "CR", "4")):
        lines = [[glyphs(word)[0] for word in line] for line in words_of(kind, hands)]
        seen = counted(lines)
        dealt = {key: [] for key in seen}
        for _ in range(SHUFFLES):
            shuffled = [rng.sample(line, len(line)) for line in lines]
            for key, value in counted(shuffled).items():
                dealt[key].append(value)
        print(f"{name}: " + ";  ".join(f"{key}: {value} (shuffled {sum(dealt[key]) / SHUFFLES:.1f}, at least as many in {sum(d >= value for d in dealt[key])} of {SHUFFLES})" for key, value in seen.items()))


if __name__ == "__main__":
    main()
