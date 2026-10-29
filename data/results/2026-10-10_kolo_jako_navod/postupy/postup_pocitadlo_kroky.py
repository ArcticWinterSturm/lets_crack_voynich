"""
The steps of the count of curves between neighbouring words of the lines of f66r, beside the same lines with
their words in a shuffled order (information next to the look of postup_pocitadlo.py, not a test).

Curves as in postup_pocitadlo.py (e one, a bench two, a tall sign set in a bench two). A step is the count of a
word minus the count of the word before it in the same line. Also: after a word with no curve, how often the next
word has two curves or more (the series of ring 3 starts again at three after its word with none).

Run: python3 postup_pocitadlo_kroky.py > postup_pocitadlo_kroky_run.txt
"""

from __future__ import annotations

import random
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))

import kolo  # noqa: E402
from postup_pocitadlo import dials  # noqa: E402

DEALS = 2000


def tally(lines: list[list[int]]) -> Counter:
    found = Counter()
    for counts in lines:
        for before, after in zip(counts, counts[1:]):
            step = after - before
            found["one down" if step == -1 else "same" if step == 0 else "one up" if step == 1 else "jump up" if step > 1 else "jump down"] += 1
            if before == 0:
                found["after none: two or more" if after >= 2 else "after none: none or one"] += 1
    return found


def main() -> None:
    lines = [[dials(word)["curves"] for word in line["words"]] for block in kolo.pack()["leaf_project"] for line in block["lines"] if line["words"]]
    seen = tally(lines)
    rng = random.Random(66)
    dealt = Counter()
    reached = Counter()
    for _ in range(DEALS):
        shuffled = [rng.sample(counts, len(counts)) for counts in lines]
        found = tally(shuffled)
        dealt.update(found)
        for name in seen:
            reached[name] += found[name] >= seen[name]
    pairs = sum(len(counts) - 1 for counts in lines)
    print(f"f66r: {len(lines)} lines, {pairs} neighbouring pairs of words\n")
    print(f"  {'step':26} {'seen':>5} {'shuffled, mean':>15} {'deals as many or more':>22}")
    for name in ("one down", "same", "one up", "jump up", "jump down", "after none: two or more", "after none: none or one"):
        print(f"  {name:26} {seen[name]:>5} {dealt[name] / DEALS:>15.1f} {reached[name]:>22} of {DEALS}")


if __name__ == "__main__":
    main()
