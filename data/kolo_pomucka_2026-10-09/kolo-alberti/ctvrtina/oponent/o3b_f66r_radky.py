"""
Opponent's control of candidate 1 on f66r with the line as the unit: every line of the text that carries f
or p gets the kind most of its signs have; the kinds are dealt again among those lines (every dealing, not a
sample) and the best block is looked for each time. Also: how many of the f and p of the text stand in the
first line of a paragraph.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import itertools
import o3_f66r_f_p as leaf
from collections import Counter
from collections import defaultdict


def main() -> None:
    kept, _ = leaf.in_text("f66r")
    by_line = defaultdict(list)
    for line, kind, _ in kept:
        by_line[line].append(kind)
    lines = sorted(by_line)
    kinds = [Counter(by_line[line]).most_common(1)[0][0] for line in lines]
    print("lines of the text with f or p and the kind most of their signs have: " + "  ".join(f"{line}:{kind}" for line, kind in zip(lines, kinds)))
    last = max(lines)
    real = leaf.best_block(list(zip(lines, kinds)), last)[0]
    count = kinds.count("f")
    every = as_good = 0
    for chosen in itertools.combinations(range(len(lines)), count):
        dealt = ["f" if place in chosen else "p" for place in range(len(lines))]
        every += 1
        as_good += leaf.best_block(list(zip(lines, dealt)), last)[0] >= real
    print(f"real leaf: the best block fits {real} of {len(lines)} lines; of the {every} ways to deal {count} f-lines among {len(lines)} lines, as good in {as_good}")
    opening = leaf.first_lines("f66r")
    in_first = sum(1 for line, _, _ in kept if line in opening)
    print(f"f and p of the text standing in the first line of a paragraph: {in_first} of {len(kept)} (the first lines are {sorted(opening)})")


if __name__ == "__main__":
    main()
