"""
Small look-ups for the report of the reading 'dvoji': where the rows of the end of ring 3 stand, how many lines
the two pages have, and the commonest loose rests with their spellings.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > dvoji_lookup_run.txt
"""

from __future__ import annotations

from collections import Counter
from collections import defaultdict

import dvoji_base as base

ROWS = (("daiin", "aiin", "otal"), ("dairal", "daiin"), ("daiin", "otey", "ofchey"), ("aiin", "otal", "daro"), ("otal", "daro"))


def main() -> None:
    lines = base.read("clean")
    total = sum(1 for line in lines if sum(unit is not None for unit in line) >= 3)
    for page in ("f86v5", "f86v6", "f66r"):
        mine = [line for line in lines if next(unit for unit in line if unit is not None).page == page]
        print(f"{page}: {len(mine)} lines, {sum(1 for line in mine for unit in line if unit is not None)} words; hand {mine[0][0].hand}, sheet {mine[0][0].sheet}")
    print(f"lines of three words or more in the book: {total}")
    for words in ROWS:
        row = tuple(base.key(word, "loose") for word in words)
        print(f"\nrow {' '.join(row)} (as on the wheel: {' '.join(words)})")
        for line in lines:
            keys = [None if unit is None or unit.mark else base.key(unit.text, "loose") for unit in line]
            for at in range(len(keys) - len(row) + 1):
                if tuple(keys[at : at + len(row)]) == row:
                    unit = line[at]
                    print(f"   {unit.where:10} hand {unit.hand} sheet {unit.sheet:3} {unit.kind} place {at + 1:2} of {len(line):2}: {' '.join(piece.written for piece in line[max(0, at - 1) : at + len(row) + 1] if piece is not None)}")

    units = [unit for line in lines for unit in line if unit is not None and not unit.mark]
    rests = Counter(base.key(unit.text, "loose") for unit in units)
    spellings = defaultdict(Counter)
    for unit in units:
        spellings[base.key(unit.text, "loose")][unit.text] += 1
    print(f"\nthe 40 commonest loose rests of {len(rests)} ({len(units)} words)")
    running = 0
    for at, (rest, times) in enumerate(rests.most_common(40), 1):
        running += times
        shown = ", ".join(f"{word} {count}" for word, count in spellings[rest].most_common(6))
        print(f"   {at:2} {rest:8} {times:5} ({running / len(units):5.1%} so far) in {len(spellings[rest]):3} spellings: {shown}")


if __name__ == "__main__":
    main()
