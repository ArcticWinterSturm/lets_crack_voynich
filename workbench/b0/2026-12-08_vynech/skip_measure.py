"""
The sums of skip_common for the drawn wheel and for every draw of its nulls, written to one file that
skip_describe.py prints from. A description, no verdict and no reader.

Question  With a step that leaves a sign of the inner piece out, how many words of a stretch does its best turn of
          the inner disc write, and how many of them end in `edy` or `eody`?
Measure   skip_common, Sum and Pair: per wheel, dial, mode, rule and stretch the best turn and the words of every
          class written at it; per pair of neighbouring stretches the most words one common turn writes.
Null      matched, ring, slip (wheels) and shift (borders), skip_common.DRAWS draws each, by the same code.
Control   none of its own: tests/box/wheel/test_two_discs.py holds the step to the wheel, test_skip_common.py the
          map and the sums to the tables of the component.
Merged    nothing.

Run from data/ (--only and --dials cut the work into parts, the file is updated):
    PYTHONPATH=../scripts:../workbench/b0/2026-12-07_disky:../workbench/b0/2026-12-08_vynech ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_vynech/skip_measure.py --out results/2026-12-08_skip_step_two_discs/sums.npz
"""

from __future__ import annotations

import sys
import time
import argparse
from pathlib import Path

import numpy as np

import skip_common as common
from box.wheel import two_discs
from box.control import streams

SHIFTS_AT_ONCE = 5


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--dials", default="drawn")
    parser.add_argument("--draws", type=int, default=common.DRAWS)
    parser.add_argument("--only", default=",".join(("drawn", *common.WHEEL_NULLS, common.SHIFT)))
    args = parser.parse_args()

    where = common.layout()
    store = dict(np.load(args.out)) if args.out.exists() else {}
    started = time.time()
    for dial in args.dials.split(","):
        for kind in args.only.split(","):
            if kind == common.SHIFT:
                found = shifted(where, dial, args.draws)
            else:
                found = dealt(kind, where, dial, 1 if kind == "drawn" else args.draws)
            for draw, sums in enumerate(found):
                store |= sums.stored(f"{kind}/{dial}/{draw}")
            np.savez_compressed(args.out, **store)
            print(f"{kind} {dial}: {len(found)} draws, {time.time() - started:.0f} s", file=sys.stderr, flush=True)


def dealt(kind: str, where: common.Layout, dial: str, draws: int) -> list[common.Sums]:
    return [common.sums_of(common.counted_wheel(common.wheel(kind, draw), where, dial), where) for draw in range(draws)]


def shifted(where: common.Layout, dial: str, draws: int) -> list[common.Sums]:
    """
    The drawn wheel with the borders of the stretches moved. The map of words is made turn by turn and counted for
    SHIFTS_AT_ONCE draws at a time, so neither the map nor the counts of all draws are ever held whole.
    """
    discs = two_discs.Discs.drawn()
    rng = streams.np_rng(common.SEED, "borders", common.SHIFT, dial)
    orders = [common.shifted_order(where, rng) for _ in range(draws)]
    out = []
    for first in range(0, draws, SHIFTS_AT_ONCE):
        batch = orders[first : first + SHIFTS_AT_ONCE]
        counts: list[list[np.ndarray]] = [[] for _ in batch]
        for turn in range(two_discs.PLACES):
            written = common.written_by_turn(discs, where.text, dial, turn)
            for found, order in zip(counts, batch):
                found.append(common.counted(written, where, order))
        out += [common.sums_of(np.stack(found, axis=1), where) for found in counts]
    return out


if __name__ == "__main__":
    main()
