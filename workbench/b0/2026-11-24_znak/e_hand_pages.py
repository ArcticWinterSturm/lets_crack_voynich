"""
Beside the repeat of I380 by hands: one page of hand 1 and one of hand 2 side by side, every run of `e` with its
neighbours, the bound of the row of f57v (place 16 = e, orientation left, sum of the sides) and whether it breaks.
The page of a hand is chosen before anything is measured: the page of that hand with the most words of paragraph
text (ZL). Read in canon and in the bench of its hand (hand 1: `cXh` = X; hand 2: `cXh` = e X e; bench_choice,
Doplnek 2). No null: a description.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_znak/e_hand_pages.py
"""

from __future__ import annotations

import sys
import collections
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))

import common
import e_placeholder as ep
from box import sources

HANDS = {"1": "X", "2": "eXe"}


def main() -> None:
    after, before = ep.bounds_of(ep.row_arrangement(), common.written("e"), ep.Variant("e", "left", "sum"))
    for hand, form in HANDS.items():
        text = sources.pages("zl", hands=hand)
        sizes = {page.name: len(page.words()) for page in text}
        chosen = max(sizes, key=lambda name: (sizes[name], name))
        page = sources.pages("zl", hands=hand, only=frozenset({chosen}))
        print(sources.banner(page))
        print(f"\n===== hand {hand}: page {chosen} ({sizes[chosen]} words, the most of the {len(sizes)} pages of the hand)")
        for label, convert in (("canon", lambda u: u), (f"bench {form}", lambda u, f=form: common.bench_as(u, f))):
            rows, breaks = [], collections.Counter()
            for line in page.lines():
                for w in line:
                    units = convert(tuple(w.readings()[0]))
                    for left, right, length in ep.runs_of(units):
                        sides = [x for x in (after.get(left, np.nan) if left else np.nan, before.get(right, np.nan) if right else np.nan) if not np.isnan(x)]
                        bound = sum(sides) if sides else None
                        broken = bound is not None and length > bound
                        rows.append((w.locus, w.written, left or "·", right or "·", length, bound, broken))
                        if broken:
                            breaks[(left or "·", right or "·", length)] += 1
            scored = [r for r in rows if r[5] is not None]
            bad = sum(r[6] for r in scored)
            print(f"\n  {label}: {len(rows)} runs, {len(scored)} scored, {bad} over the bound ({bad / max(1, len(scored)):.3f}); breaks: " + ", ".join(f"{a}_{b} {'e' * n} {c}" for (a, b, n), c in breaks.most_common(8)))
            for locus, written, left, right, length, bound, broken in rows:
                mark = "  BREAK" if broken else ""
                print(f"    {locus:9} {written:14} {left}[{'e' * length}]{right}  bound {'-' if bound is None else f'{bound:.0f}'}{mark}")


if __name__ == "__main__":
    main()
