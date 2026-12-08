"""
How much text would the stretch f57r + f66r need for a planted key to be read? The plant of the anchor-and-shift
reader (I422, axis `sum near`, the anchor from the wheel) on the stretch laid TIMES times one after another: the
same pages, the same words as the stock, a longer Latin text written over them, so the classes and their shares are
those of the stretch and only the length grows. A check of the tool, nothing about the manuscript.

Question  at 87 held-out letters the key comes back whole and the battery does not stand above its nulls; from how
          many letters does it?
Measure   per length and seed of the search: letters back, C and E of the plant on the held-out pages, and the
          draws of `line` (of 20) under them; READ here = C and E above all 20 draws of `line` (the probe of the
          gate; the other nulls of the axis are not run here).
Null      `line` of anchor_run.py, each draw searched anew with the same search (staged_common, SEARCH of the gate).
Control   the plant is the control.
Merged    what anchor_common says.

Run from data/ (W=../workbench/b0, X as in staged_gate.py):
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_hledani/staged_stretch.py --times 2 >> results/2026-12-08_undecided_views_staged_search/stretch_run.txt
"""

from __future__ import annotations

import argparse

import anchor_run
import staged_gate as gate
import staged_common as staged
import anchor_common as anchor
import homofon_common as homofon
from box import sources

PAGES = ("f66r", "f57r")
AXES = (anchor.Axis("sum", "near", False, "tall"), anchor.Axis("sum", "near", False, "first"))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--times", type=int, required=True)
    parser.add_argument("--banner", action="store_true")
    args = parser.parse_args()
    if args.banner:
        print(sources.banner([sources.page(name)[0] for name in PAGES]))
        print("f66r learning, f57r held out, the pair laid `times` times; over = draws of `line` (of 20) under C / E\n")

    unit = f"f57r+f66r x{args.times}"
    homofon.UNITS[unit] = PAGES * args.times
    for axis in AXES:
        cell = anchor_run.Cell(unit, len(PAGES) * args.times, axis, "latin", True)
        for seed in gate.SEEDS:
            with staged.searching(gate.SEARCH, seed):
                text = anchor_run.text_row(cell)
                line = anchor_run.null_row(cell, "line")
            over = tuple(gate.above(text[key], line[key]) for key in gate.MEASURES)
            print(
                f"x{args.times} | {axis} | seed {seed} | held-out letters {text['held_letters']:>4} | back {text['back']:.2f}"
                f" | C {text['c']:.3f} E {text['e']:.3f} | over {over[0]:>2} / {over[1]:>2}"
                f" | READ {over == (gate.DRAWS, gate.DRAWS)}",
                flush=True,
            )


if __name__ == "__main__":
    main()
