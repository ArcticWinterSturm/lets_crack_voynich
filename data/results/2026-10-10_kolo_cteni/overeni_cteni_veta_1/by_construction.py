"""
Check 2 of the reading 'veta', one number for the recount: does the table compress anything?

A table 'by construction' has one rule for every kind of change between the source and the line. The proposal
has 4 rules for 5 changes (+p, +e, +d twice, f>p). The same table is built here from the first three words of
ring 3 (daiin otey ofchey) to the first three words of every other line of the leaf f66r, lines that do not
copy the ring, and to the three neighbouring words of each line that need the fewest changes. Printed: changes,
kinds of change (= rules), rules per change. If lines that are not copies give the same rules per change, the
four rules are a list of what happened in three words and not a rule that says more than it was given.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> > by_construction_run.txt
"""

from __future__ import annotations

import sys

from common import book
from common import edits
from common import glyphs

SOURCE = ("daiin", "otey", "ofchey")


def main() -> None:
    lines = [line for line in book().values() if line.page == "f66r" and line.kind == "P" and len(line.words) >= 3]
    first, best = [], []
    print("line       first three words                    changes rules   fewest-change three words            changes rules")
    for line in lines:
        head = built(line.words[:3])
        least = min((built(line.words[at : at + 3]) + (at,) for at in range(len(line.words) - 2)), key=lambda item: item[0])
        words = line.words[least[2] : least[2] + 3]
        print(f"{line.key:10s} {' '.join(line.words[:3]):36s} {head[0]:4d} {head[1]:5d}     {' '.join(words):36s} {least[0]:4d} {least[1]:5d}")
        if line.key != "f66r.50":
            first.append(head)
            best.append(least[:2])
    for name, rows in (("first three words", first), ("fewest-change three words", best)):
        changes = sorted(row[0] for row in rows)
        ratios = sorted(row[1] / row[0] for row in rows)
        print(
            f"other {len(rows)} lines, {name}: changes median {changes[len(changes) // 2]}, least {changes[0]};"
            f" rules per change median {ratios[len(ratios) // 2]:.2f}, least {ratios[0]:.2f}; lines with rules per change at most 0.80: {sum(r <= 0.8 for r in ratios)}"
        )
    print("f66r.50: 5 changes, 4 rules, 0.80 rules per change")


def built(words: tuple[str, ...]) -> tuple[int, int]:
    kinds = [edit for source, word in zip(SOURCE, words) for edit in edits(glyphs(source), glyphs(word))]
    return len(kinds), len(set(kinds))


if __name__ == "__main__":
    sys.exit(main())
