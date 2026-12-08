"""
Two beats and two pointers (beat_common): the tables over the counts of beat_measure.py. Differences against the
nulls, not bare counts; for a difference the words that carry it; the books that were learned; the tutorial line by
line; how much of a table reads back as more than one symbol. A description, no verdict on a reading.

Question  as beat_measure.py.
Measure   words written at the best setting of every stretch; "above" = the draws of a null the drawn wheel (the
          text as it is) stands strictly above.
Null      beat_common.NULLS.
Control   none of its own (beat_measure.py).
Merged    nothing.

Run from data/:
    PYTHONPATH=../scripts:../workbench/b0/2026-12-08_slozeni ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_slozeni/beat_describe.py results/2026-12-08_two_beats_two_pointers/sums_a results/2026-12-08_two_beats_two_pointers/sums_b > results/2026-12-08_two_beats_two_pointers/describe_run.txt
"""

from __future__ import annotations

import json
import argparse
import collections
from pathlib import Path

import numpy as np

import beat_common as common
import beat_measure as measure
from box.wheel import two_discs
from box.wheel import two_beats

HELD = ("hand 2 held", "hand 3 held")
CARRIED_VIEWS = ("none | free", "none | searched", "none | width 3", f"none | anchor {measure.QOKAR}")
CARRIED_NULLS = ("matched", "slip", "inner slip", "borders")
LINE_VIEWS = ("none | free", "none | searched", f"none | anchor {measure.QOKAR} width 3 whole")
LINE_NULLS = ("matched", "slip", "inner matched", "inner slip", "borders")
SHOWN_WORDS = 12


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("parts", nargs="+", help="the --out of the parts of beat_measure.py")
    args = parser.parse_args()

    rows, sums, slots = loaded(args.parts)
    kinds = [kind for kind in common.NULLS if kind in rows]
    every = measure.views()
    print(f"views {len(every)}, nulls {', '.join(f'{kind} {len(rows[kind])}' for kind in kinds)}")
    print_sizes(rows)
    print_differences(rows, kinds, every)
    print_books(rows, kinds, every)
    print_carried(rows, sums, every)
    print_lines(slots, every)
    print_ambiguity(rows)


def loaded(parts: list[str]) -> tuple[dict, dict, dict]:
    """rows[kind][draw][view] of the .jsonl; sums[kind] and slots[kind] of the .npz as means over the draws."""
    rows: dict[str, dict[int, dict[str, dict]]] = collections.defaultdict(lambda: collections.defaultdict(dict))
    sums, slots = {}, {}
    for part in parts:
        for line in Path(part + ".jsonl").read_text().splitlines():
            row = json.loads(line)
            rows[row["kind"]][row["draw"]][row["view"]] = row
        with np.load(part + ".npz") as store:
            for key in store.files:
                group, kind = key.split("/")
                if group == "sums":
                    sums[kind] = store[key] / float(store[f"draws/{kind}"])
                elif group == "slots":
                    slots[kind] = store[key] / float(store[f"draws/{kind}"])
    return rows, sums, slots


def drawn_of(rows: dict, view: str) -> dict:
    return rows[measure.DRAWN][0][view]


def null_totals(rows: dict, kind: str, view: str, text: str) -> np.ndarray:
    return np.array([found[view]["totals"][text][0] for _, found in sorted(rows[kind].items())])


def print_sizes(rows: dict) -> None:
    print("\n== words counted (the first line of a paragraph out; in for the view `first line in`) ==")
    for view in ("none | free", "none | first line in"):
        totals = drawn_of(rows, view)["totals"]
        print(f"  {view:22} " + "  ".join(f"{text} {totals[text][1]}" for text in measure.TEXTS))


def print_differences(rows: dict, kinds: list[str], every: dict[str, common.Axes]) -> None:
    for text in measure.TEXTS:
        print(
            f"\n== {text}: words written, drawn wheel and text; per null: drawn minus mean (mean / max, above of draws) =="
        )
        print(f"{'view':38} {'of':>5} {'drawn':>5}  " + "  ".join(f"{kind:>24}" for kind in kinds))
        for view in every:
            mine, of = drawn_of(rows, view)["totals"][text]
            line = f"{view:38} {of:5d} {mine:5d}  "
            for kind in kinds:
                null = null_totals(rows, kind, view, text)
                line += f"  {mine - null.mean():+7.1f} ({null.mean():6.1f}/{null.max():4d},{common_above(mine, null):2d}/{len(null)})"
            print(line)


def common_above(value: float, nulls: np.ndarray) -> int:
    return int((value > nulls).sum())


def print_books(rows: dict, kinds: list[str], every: dict[str, common.Axes]) -> None:
    print("\n== the books learned on the learning pages: the anchor of the window and the steps of the bench ==")
    print("   (a step of 0 is no step: the same turn before and after a bench writes most)")
    for view, axes in every.items():
        mine = drawn_of(rows, view)
        line = f"{view:38} drawn: anchor {mine['anchor']:2d} steps {mine['steps']}"
        if axes.bench in ("step", "sign"):
            for kind in kinds:
                steps = [tuple(found[view]["steps"]) for found in rows[kind].values()]
                still = sum(not any(one) for one in steps)
                line += f" | {kind}: no step in {still}/{len(steps)}"
        print(line)
    print("\n   anchors learned by the draws of the nulls (view `none | free`): ")
    for kind in kinds:
        anchors = sorted(found["none | free"]["anchor"] for found in rows[kind].values())
        print(f"   {kind:14} {anchors}")


def print_carried(rows: dict, sums: dict, every: dict[str, common.Axes]) -> None:
    names, _ = measure.word_ids(common.frame())
    order = list(every)
    print("\n== which words carry a difference: times written on the drawn wheel minus the mean of a null ==")
    for view in CARRIED_VIEWS:
        for text in HELD + ("f66r",):
            at = measure.TEXTS.index(text)
            mine = sums[measure.DRAWN][order.index(view), at]
            for kind in CARRIED_NULLS:
                if kind not in sums:
                    continue
                null = sums[kind][order.index(view), at]
                difference = mine - null
                top = np.argsort(-difference)[:SHOWN_WORDS]
                bottom = np.argsort(difference)[:SHOWN_WORDS]
                print(
                    f"\n  {view} | {text} | against {kind}: {mine.sum():.0f} - {null.sum():.1f} = {difference.sum():+.1f}"
                )
                print(
                    "    more: "
                    + "  ".join(
                        f"{names[word]} {mine[word]:.0f}/{null[word]:.1f}" for word in top if difference[word] > 0
                    )
                )
                print(
                    "    less: "
                    + "  ".join(
                        f"{names[word]} {mine[word]:.0f}/{null[word]:.1f}" for word in bottom if difference[word] < 0
                    )
                )


def print_lines(slots: dict, every: dict[str, common.Axes]) -> None:
    text = common.frame()
    tutorial = np.flatnonzero(text.select("tutorial"))
    order = list(every)
    lines = text.line[tutorial]
    starts = np.flatnonzero(np.diff(lines, prepend=-1))
    for view in LINE_VIEWS:
        at = order.index(view)
        kinds = [kind for kind in LINE_NULLS if kind in slots]
        print(f"\n== the tutorial line by line, view `{view}`: words, written on the drawn wheel, mean of each null ==")
        print(
            f"{'line':10} {'stretch':18} {'words':>5} {'drawn':>5} "
            + " ".join(f"{kind:>13}" for kind in kinds)
            + "   written"
        )
        mine = np.add.reduceat(slots[measure.DRAWN][at], starts)
        nulls = {kind: np.add.reduceat(slots[kind][at], starts) for kind in kinds}
        sizes = np.diff(np.append(starts, len(tutorial)))
        for number, start in enumerate(starts):
            here = tutorial[start : start + sizes[number]]
            got = " ".join(
                text.written[word]
                for word, on in zip(here, slots[measure.DRAWN][at][start : start + sizes[number]])
                if on
            )
            first = " (first line)" if text.first[here[0]] else ""
            print(
                f"{text.locus[here[0]]:10} {text.stretch_names[text.stretch[here[0]]]:18} {sizes[number]:5d} {mine[number]:5.0f} "
                + " ".join(f"{nulls[kind][number]:13.1f}" for kind in kinds)
                + f"   {got}{first}"
            )
        print(
            f"{'sum':29} {sizes.sum():5d} {mine.sum():5.0f} " + " ".join(f"{nulls[kind].sum():13.1f}" for kind in kinds)
        )


def print_ambiguity(rows: dict) -> None:
    discs = two_discs.Discs.drawn()
    learned = drawn_of(rows, "none | free")["anchor"]
    print(
        "\n== reading back, the drawn wheel, mean over the 68 turns: of the words of a table the share with more than one symbol =="
    )
    print(f"{'window':34} {'outer: letters':>15} {'window: cuts':>13} {'in both tables':>15}")
    for anchor in (learned, measure.QOKAR, 0):
        for width in two_beats.WIDTHS:
            for bare in (False, True):
                cipher = two_beats.Cipher(discs, two_beats.Window(anchor, width, bare))
                outer, window, both = common.ambiguity(cipher)
                name = f"anchor {anchor} width {width} {'with bare tails' if bare else 'ch / sh only'}"
                print(f"{name:34} {outer:15.3f} {window:13.3f} {both:15.3f}")


if __name__ == "__main__":
    main()
