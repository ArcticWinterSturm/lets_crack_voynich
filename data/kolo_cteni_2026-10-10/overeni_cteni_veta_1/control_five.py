"""
Check 3, a count for control.py: of the control readings 'as good as the proposal' (at least 3 changes
source > place 1, at most 4 rules, at least 15/17 of signs right at place 2), how many have at least 5 changes,
as the proposal has; and how many of those have their source in one hand and both places in other hands.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> > control_five_run.txt
"""

from __future__ import annotations

import sys
from collections import Counter

from common import book
from common import loose
from common import strict
from control import LEFT_OUT
from control import index
from control import judged
from control import windows


def main() -> None:
    lines = book()
    every = windows(lines)
    text_of = {(key, at): three for key, at, three in every}
    order = {key: at for at, key in enumerate(lines)}
    for level, norm in (("strict", strict), ("loose", loose)):
        table = index(every, norm)
        for label, hands in (("hand 1", "1"), ("hands 2 and 3", "23")):
            good = five = other_hands = 0
            sources = 0
            for key, at, three in every:
                line = lines[key]
                if line.kind != "P" or line.hand not in hands or line.page in LEFT_OUT:
                    continue
                sources += 1
                found = sorted(set(table.get(tuple(norm(w) for w in three), [])), key=lambda place: order[place[0]] * 100 + place[1])
                found = [place for place in found if place[0] != key]
                if len(found) < 2:
                    continue
                verdict = judged(three, found, text_of)
                if verdict[0]:
                    good += 1
                    if verdict[1] >= 5:
                        five += 1
                        other_hands += lines[found[0][0]].hand != line.hand and lines[found[1][0]].hand != line.hand
            print(f"{level}, {label}: {sources} runs; as good as the proposal {good}; of them with five or more changes {five}; of those with both places in another hand {other_hands}")


if __name__ == "__main__":
    sys.exit(main())
