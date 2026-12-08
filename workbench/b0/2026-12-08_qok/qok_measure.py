"""
The statistics of qok_common for the drawn wheel and for every draw of its nulls, written to one file that
qok_describe.py prints from. A description, no verdict and no reader.

Question  Are the words on `qok` written from the spokes of qokar alone, with only the turn of the inner disc
          changing, and do the turns of the words of a line make a path of small steps?
Measure   qok_common.statistics: the q-words with a fixed turn (coverage), the words written per stem of ring 1,
          the distance of the turns of q-words that follow each other (sequences), the words on the best path of a
          line and of a paragraph with a step of at most 0, 1, 2, 4 places (paths), the words with one turn (unique).
Null      the wheels matched, slip, ring and the same with ring 1 as drawn; the text nulls order, page (paths) and
          q places (sequences); qok_common, Nulls. skip_common.DRAWS draws each, by the same code.
Control   test_qok_common.py holds the ways to the tables of box.wheel.two_discs and the path to lines made by hand.
Merged    nothing.

Run from data/:
    PYTHONPATH=../scripts:../workbench/b0/2026-12-07_disky:../workbench/b0/2026-12-08_vynech:../workbench/b0/2026-12-08_qok ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_qok/qok_measure.py --out results/2026-12-08_qok_fixed_place/sums.npz
"""

from __future__ import annotations

import sys
import time
import argparse
from pathlib import Path

import numpy as np

import skip_common
import qok_common as common
from box.wheel import two_discs
from box.control import streams


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--draws", type=int, default=skip_common.DRAWS)
    args = parser.parse_args()

    frame = common.Frame(skip_common.layout())
    started = time.time()
    drawn = written_by(two_discs.Discs.drawn(), frame)
    stems = common.stems_of_interest(drawn, frame)
    store: dict[str, np.ndarray] = {"stems": np.array(stems)}
    store |= named("drawn", 0, common.statistics(drawn, frame, stems))

    for kind in common.TEXT_NULLS:
        rng = streams.np_rng(skip_common.SEED, "qok", kind)
        for draw in range(args.draws):
            order = common.new_order(frame, kind, rng)
            if kind == "q places":
                found = {"sequences": common.sequences(drawn.fixed_turns(), frame, order)}
            else:
                found = {"paths": common.paths(drawn.turns, frame, order)}
            store |= named(kind, draw, found)
        print(f"{kind}: {time.time() - started:.0f} s", file=sys.stderr, flush=True)

    for kind in common.WHEEL_NULLS:
        for draw in range(args.draws):
            found = written_by(common.wheel(kind, draw), frame)
            store |= named(kind, draw, common.statistics(found, frame, stems))
        np.savez_compressed(args.out, **store)
        print(f"{kind}: {time.time() - started:.0f} s", file=sys.stderr, flush=True)


def written_by(discs: two_discs.Discs, frame: common.Frame) -> common.Written:
    return common.written(common.ways_of(discs, frame.vocabulary), discs, frame)


def named(kind: str, draw: int, found: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
    return {f"{kind}/{draw}/{name}": value for name, value in found.items()}


if __name__ == "__main__":
    main()
