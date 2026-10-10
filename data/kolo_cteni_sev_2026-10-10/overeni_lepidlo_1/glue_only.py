"""
Is the manuscript a text whose starts are glue only? The measure of own_rest.py (bits the rest of a word adds to
the guess of its start, out of sample) on every hand as it is and on the same hand with the starts dealt anew
among the words of one cell, DEALS times: under 'every start is set by its cell and by nothing of its own word'
the hand as it is would lie inside the dealt values.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > glue_only_run.txt
"""

from __future__ import annotations

import random
import own_rest
import statistics
from rest_checks import rewritten
from rest_checks import rest_adds

DEALS = 40
SEED = 20261012
HANDS = ("1", "2", "3")


def main() -> None:
    rng = random.Random(SEED)
    print(f"{'hand':5} | {'as it is':>8} | glue only, {DEALS} deals: mean, lowest, highest | deals at or above the hand as it is")
    for hand in HANDS:
        halves = own_rest.page_halves(hand)
        real = rest_adds(halves)
        dealt = [rest_adds(rewritten(halves, 0.0, rng)) for _ in range(DEALS)]
        print(f"{hand:5} | {real:+8.3f} | {statistics.mean(dealt):+.3f} {min(dealt):+.3f} {max(dealt):+.3f} | {sum(one >= real for one in dealt)}")


if __name__ == "__main__":
    main()
