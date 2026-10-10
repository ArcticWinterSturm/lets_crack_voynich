"""
The end of ring 3 on f86v6, against two looser nulls than the one that keeps the seam.

Ring 3 ends 'daiin aiin otal daro', outside the wheel stands 'dairal'. Line f86v6.40 begins 'daiin ar qotal',
line f86v6.36 begins 'dairal daiin'; the page beside it, f86v5, holds the opening of ring 3 (f86v5.7).
Counted, at level loose (rows 'N N kal' and 'Nal N'):
   null A  the words of page f86v6 dealt freely among the places of the page (nothing kept but the page)
   null B  the words of hand 2 (paragraph text) dealt freely among all its places (nothing kept but the hand)
in how many of DEALS deals does a line of f86v6 begin with the row, with the pair, with both; and for null B
also: any page of the two neighbours f86v5 and f86v6.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > dvoji_third_place_run.txt
"""

from __future__ import annotations

import random
from collections import Counter

import dvoji_base as base

DEALS = 2000
SEED = 20261018
ROW = tuple(base.key(word, "loose") for word in ("daiin", "aiin", "otal"))
PAIR = tuple(base.key(word, "loose") for word in ("dairal", "daiin"))


def main() -> None:
    lines = [line for line in base.read("clean") if all(unit is not None for unit in line[:3]) and line[0].kind == "P"]
    page = [[base.key(unit.text, "loose") for unit in line if unit is not None] for line in lines if line[0].page == "f86v6"]
    hand = [(line[0].page, [base.key(unit.text, "loose") for unit in line if unit is not None]) for line in lines if line[0].hand == "2"]
    rng = random.Random(SEED)
    print(f"f86v6: {len(page)} lines, {sum(map(len, page))} words; N {sum(key == 'N' for line in page for key in line)}, kal {sum(key == 'kal' for line in page for key in line)}, Nal {sum(key == 'Nal' for line in page for key in line)}")
    print(f"real: lines of f86v6 beginning with the row {sum(tuple(line[:3]) == ROW for line in page)}, with the pair {sum(tuple(line[:2]) == PAIR for line in page)}")

    counts = Counter()
    for _ in range(DEALS):
        words = [key for line in page for key in line]
        rng.shuffle(words)
        dealt, at = [], 0
        for line in page:
            dealt.append(words[at : at + len(line)])
            at += len(line)
        row, pair = any(tuple(line[:3]) == ROW for line in dealt), any(tuple(line[:2]) == PAIR for line in dealt)
        counts["row"] += row
        counts["pair"] += pair
        counts["both"] += row and pair
    print(f"null A (words of f86v6 dealt inside the page), {DEALS} deals: a line begins with the row {counts['row']}, with the pair {counts['pair']}, both {counts['both']}")

    counts = Counter()
    for _ in range(DEALS):
        words = [key for _, line in hand for key in line]
        rng.shuffle(words)
        at = 0
        found = Counter()
        for name, line in hand:
            dealt = words[at : at + len(line)]
            at += len(line)
            if name in ("f86v5", "f86v6"):
                found[name, "row"] += tuple(dealt[:3]) == ROW
                found[name, "pair"] += tuple(dealt[:2]) == PAIR
        counts["f86v6 row"] += found["f86v6", "row"] > 0
        counts["f86v6 pair"] += found["f86v6", "pair"] > 0
        counts["f86v6 both"] += found["f86v6", "row"] > 0 and found["f86v6", "pair"] > 0
        counts["either page row"] += found["f86v6", "row"] + found["f86v5", "row"] > 0
        counts["either page pair"] += found["f86v6", "pair"] + found["f86v5", "pair"] > 0
        counts["either page both"] += found["f86v6", "row"] + found["f86v5", "row"] > 0 and found["f86v6", "pair"] + found["f86v5", "pair"] > 0
    print(f"null B (words of hand 2 dealt inside the hand, {len(hand)} lines), {DEALS} deals: " + ", ".join(f"{name} {times}" for name, times in counts.items()))


if __name__ == "__main__":
    main()
