"""
One more pairing of the columns, with a reason ("once as yo and once as oy"): the later lines of a block read
backwards, the last word of line 2 under the first word of line 1. The frozen variant, the variant named
beforehand and their free-shift forms, plus the residue, on the held-out blocks (design blocks kept, reversed too).
Counted as 5 more variants.

Run: python3 reversed_columns.py (through the project environment, needs numpy)
"""

from __future__ import annotations

import random
import kusy_engine as ke
import run_pipeline as rp

NAMES = ("SA:front0:D1", "SA:back:D1", "SA:front0:D0", "SA:back:D0", "SA:residue:D0")
DRAWS = 5000


def main() -> None:
    wheel = ke.Wheel()
    leaf = []
    for name, design, lines in ke.real_leaf():
        turned = [lines[0]]
        for sign, cells in lines[1:]:
            words = [cell for cell in cells if cell is not None][::-1]
            turned.append((sign, words + [None] * (len(cells) - len(words))))
        leaf.append((name, design, turned))
    pairs = ke.pairs_of(leaf)
    print(f"later lines of every block reversed; held-out columns {sum(not row[0] for row in pairs)}")
    for name in NAMES:
        result = rp.frozen(leaf, wheel, random.Random(21), name, DRAWS, quiet=True)
        told = "  ".join(f"null ({kind}) mean {result[kind + ' mean']:.2f} share {result[kind]:.4f}" for kind in "abc" if result[kind] is not None)
        print(f"   {name:<15} score {result['score']:>3}   {told}")


if __name__ == "__main__":
    main()
