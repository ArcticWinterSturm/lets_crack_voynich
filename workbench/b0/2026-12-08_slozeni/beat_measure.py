"""
Two beats and two pointers (beat_common): the counts. For every view of VIEWS and every wheel or text (the drawn
one and DRAWS draws of every null) the book is learned on the learning pages, every stretch takes its best setting,
and the words written are counted on the held-out pages of either hand, on f57r, f88v and f66r, and on the learning
pages. A description: no reader, no verdict on a reading.

Question  Does the composition of 8 Dec 2026 (beat_common, module) write more words than the same search writes on
          wheels with dealt items, with the borders of the stretches moved and with the benches laid elsewhere?
Measure   words written at the best setting of every stretch, summed over a text; per word of the text how often it
          is among them (to say which words carry a difference).
Null      beat_common.NULLS, by the same code; every draw learns its own book.
Control   test_beat_common.py holds the search to the component word by word; tests/box/wheel/test_two_beats.py
          the component to the wheel.
Merged    nothing.

Rows are appended to <out>.jsonl, one per view of a wheel; the sums over the draws of a null go to <out>.npz.
Run from data/ (a part is its kinds; about 25 s a draw, half an hour a part):
    X="PYTHONPATH=../scripts:../workbench/b0/2026-12-08_slozeni"
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_slozeni/beat_measure.py --kinds "drawn,borders,benches,order,inner matched" --out results/2026-12-08_two_beats_two_pointers/sums_a
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_slozeni/beat_measure.py --kinds "matched,slip,ring,inner slip" --out results/2026-12-08_two_beats_two_pointers/sums_b
"""

from __future__ import annotations

import sys
import json
import time
import argparse
from pathlib import Path

import numpy as np

import beat_common as common
from box.wheel import two_beats

ORDERS = (("free", False), ("searched", False), ("searched", True), ("given", False), ("given", True))
SIGN_ORDERS = ORDERS[:2]
SIDE_BENCHES = ("none", "step")
QOKAR = two_beats.QOKAR_SPOKE
TEXTS = ("f57r", "f88v", "f66r", "hand 2 held", "hand 3 held", "learning")
DRAWN = "drawn"


def views() -> dict[str, common.Axes]:
    """The views: the grid of what a bench does by the order of the beats, then one axis at a time off the base."""
    out = {}
    for bench in two_beats.BENCH_KINDS:
        for order, flips in SIGN_ORDERS if bench == "sign" else ORDERS:
            out[f"{bench} | {order}{' flips' if flips else ''}"] = common.Axes(bench=bench, order=order, flips=flips)
    for bench in SIDE_BENCHES:
        out[f"{bench} | width 2"] = common.Axes(bench=bench, width=2)
        out[f"{bench} | width 3"] = common.Axes(bench=bench, width=3)
        out[f"{bench} | first line in"] = common.Axes(bench=bench, first=True)
        out[f"{bench} | bench split"] = common.Axes(bench=bench, split=True)
        out[f"{bench} | third aside"] = common.Axes(bench=bench, third="aside")
        out[f"{bench} | third aside searched"] = common.Axes(bench=bench, third="aside", order="searched")
        out[f"{bench} | whole"] = common.Axes(bench=bench, whole=True)
        out[f"{bench} | anchor {QOKAR}"] = common.Axes(bench=bench, anchor=QOKAR)
        out[f"{bench} | anchor 0"] = common.Axes(bench=bench, anchor=0)
        out[f"{bench} | anchor {QOKAR} width 3 whole"] = common.Axes(bench=bench, anchor=QOKAR, width=3, whole=True)
    return out


def text_masks(text: common.Frame) -> dict[str, np.ndarray]:
    return {
        "f57r": text.select("tutorial", pages=("f57r",)),
        "f88v": text.select("tutorial", pages=("f88v",)),
        "f66r": text.select("tutorial", pages=("f66r",)),
        "hand 2 held": text.select("hand 2", held=True),
        "hand 3 held": text.select("hand 3", held=True),
        "learning": ~text.held,
    }


def word_ids(text: common.Frame) -> tuple[tuple[str, ...], dict[str, int]]:
    """The written words of the text, numbered (the same numbers for every null: a null moves words, makes none)."""
    names = tuple(sorted(set(text.written)))
    return names, {name: number for number, name in enumerate(names)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--kinds", required=True, help=f"comma separated, of {DRAWN} and {common.NULLS}")
    parser.add_argument("--draws", type=int, default=common.DRAWS)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    plain = common.frame()
    names, number_of = word_ids(plain)
    every = views()
    tutorial = np.flatnonzero(plain.select("tutorial"))
    drawn_maps = None
    sums, slots, draws = {}, {}, {}
    started = time.time()
    with Path(args.out + ".jsonl").open("w") as rows:
        for kind in args.kinds.split(","):
            sums[kind] = np.zeros((len(every), len(TEXTS), len(names)), dtype=np.float32)
            slots[kind] = np.zeros((len(every), len(tutorial)), dtype=np.float32)
            draws[kind] = 1 if kind == DRAWN else args.draws
            for draw in range(draws[kind]):
                text = common.null_frame(plain, kind, draw) if kind in common.TEXT_NULLS else plain
                if kind in common.WHEEL_NULLS or drawn_maps is None:
                    maps = common.maps_of(common.wheel(kind, draw), plain.types)
                    drawn_maps = maps if kind not in common.WHEEL_NULLS else drawn_maps
                else:
                    maps = drawn_maps

                masks = text_masks(text)
                written_as = np.array([number_of[word] for word in text.written])
                anchors: dict[common.Axes, int] = {}
                for view, (name, axes) in enumerate(every.items()):
                    static = axes.static()
                    if static not in anchors:
                        anchors[static] = common.learned_anchor(text, maps, masks["learning"], axes)
                    anchor = anchors[static]
                    book = common.Book(anchor, common.learned_bench(text, maps, masks["learning"], axes, anchor))
                    body, found = common.read(text, maps, axes, book, np.ones(len(text.mark), dtype=bool))
                    covered = np.zeros(len(text.mark), dtype=bool)
                    covered[body.words] = found.covered
                    counted = np.zeros(len(text.mark), dtype=bool)
                    counted[body.words] = True
                    totals = {}
                    for at, (part, mask) in enumerate(masks.items()):
                        totals[part] = [int((covered & mask).sum()), int((counted & mask).sum())]
                        sums[kind][view, at] += np.bincount(written_as[covered & mask], minlength=len(names))
                    slots[kind][view] += covered[tutorial]
                    stretches = np.unique(text.stretch[body.words])
                    settings = [
                        [int(found.turn[at]), int(found.skip[at]), int(found.counts[at])]
                        for at, stretch in enumerate(stretches)
                        if stretch < len(set(text.stretch[tutorial]))
                    ]
                    rows.write(
                        json.dumps(
                            {
                                "kind": kind,
                                "draw": draw,
                                "view": name,
                                "anchor": book.anchor,
                                "steps": list(book.bench.steps),
                            }
                            | {"totals": totals, "tutorial": settings}
                        )
                        + "\n"
                    )
                rows.flush()
                print(f"{kind} {draw}: {time.time() - started:.0f} s", file=sys.stderr, flush=True)

    stored = {f"sums/{kind}": found for kind, found in sums.items()} | {
        f"slots/{kind}": found for kind, found in slots.items()
    }
    np.savez_compressed(
        args.out + ".npz", **stored, **{f"draws/{kind}": np.array(count) for kind, count in draws.items()}
    )


if __name__ == "__main__":
    main()
