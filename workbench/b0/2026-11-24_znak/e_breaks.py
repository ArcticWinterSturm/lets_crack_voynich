"""
Where S8 breaks: the pairs of neighbours (unit before _ unit after) of the runs of `e` that are longer than the
bound of the row of f57v (place 16 = e or c, orientation left, sum), with their share of all the scored runs. No
null: a description of the rows measured by e_placeholder.py.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_znak/e_breaks.py
"""

from __future__ import annotations

import sys
import collections
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))

import common
import e_placeholder as ep

TOP = 10


def main() -> None:
    for reading in common.READINGS:
        for place16 in ("e", "c"):
            variant = ep.Variant(place16, "left", "sum")
            after, before = ep.bounds_of(ep.row_arrangement(), common.written(place16), variant)
            print(f"\n===== {reading}, 16={place16}, left sum")
            for name in ("his pages", "ZL A", "ZL B"):
                bad, scored = collections.Counter(), 0
                for w in common.text_set(name, reading).words():
                    units = w.units
                    k = 0
                    while k < len(units):
                        if units[k] != "e":
                            k += 1
                            continue

                        start = k
                        while k < len(units) and units[k] == "e":
                            k += 1
                        left = units[start - 1] if start else "^"
                        right = units[k] if k < len(units) else "$"
                        sides = [x for x in (after.get(common.sign_of(left), np.nan), before.get(common.sign_of(right), np.nan)) if not np.isnan(x)]
                        if not sides:
                            continue

                        scored += 1
                        if k - start > sum(sides):
                            bad[(left, right, k - start, int(sum(sides)))] += 1
                total = sum(bad.values())
                print(f"  {name}: {total} of {scored} scored runs over the bound ({total / scored:.3f}); the commonest:")
                print("    " + ", ".join(f"{a}_{b} {'e' * n} (bound {m}) {c}" for (a, b, n, m), c in bad.most_common(TOP)))


if __name__ == "__main__":
    main()
