"""
Two places that carry the same run but for one word: how does that one word differ?

Runs      Windows of four neighbouring words in one line. For each of the four places in turn that place is the
          'slot' and the other three are anchors; two windows are partners when their anchors agree (level loose)
          and they stand in different lines. The slot is free.
Counted   For every window and slot, the shares of its partners whose slot word is
             the same rest
             another rest that differs in the front piece only, in e only, in the back piece only
             another rest that differs in two pieces, in all three
             a rest outside the pattern front / e / back on one side or both
          Every window weighs one. Pieces by dvoji_rests.PIECES.
Null      The seam kept (dvoji_count_runs.seam_shuffle), SHUFFLES deals. Note that the null keeps the first and
          the last glyph of the word in every place, so a part of 'differs in one piece only' is kept by it; the
          comparison is on the safe side.
Halves    The same on the pages with an even and with an odd number in the order of the book (both windows of a
          pair in the same half), to see whether what shows in one half shows in the other.

Text      form clean; every hand.
Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > dvoji_slot_run.txt
"""

from __future__ import annotations

import random
import statistics
from collections import defaultdict

import dvoji_base as base
from dvoji_count_runs import cached_key
from dvoji_count_runs import seam_shuffle
from dvoji_rests import in_pieces

SHUFFLES = 20
SEED = 20261017
LENGTH = 4
KINDS = ("the same rest", "front piece only", "e only", "back piece only", "two pieces", "all three pieces", "outside the pattern")
PIECES: dict[str, tuple[str, str, str] | None] = {}


def main() -> None:
    lines = base.read("clean")
    order = {page: at for at, page in enumerate(dict.fromkeys(unit.page for line in lines for unit in line if unit is not None))}
    rng = random.Random(SEED)
    dealt = [seam_shuffle(lines, rng) for _ in range(SHUFFLES)]
    for name, parity in (("whole book", None), ("even pages", 0), ("odd pages", 1)):
        real = slots(lines, order, parity)
        null = [slots(deal, order, parity) for deal in dealt]
        print(f"\n########## {name}: {real['windows']:.0f} windows with a partner in the real text, {statistics.fmean(found['windows'] for found in null):.0f} in the null")
        print("   share of partners whose slot word is ... (real | null mean ± sd | z)")
        for kind in KINDS:
            share = real[kind] / real["windows"]
            shares = [found[kind] / found["windows"] for found in null]
            mean, spread = statistics.fmean(shares), statistics.pstdev(shares)
            print(f"      {kind:22} {share:6.1%} | {mean:6.1%} ± {spread:5.1%} | {(share - mean) / spread if spread else float('nan'):+5.1f}")
        different = 1 - real["the same rest"] / real["windows"]
        one = sum(real[kind] for kind in ("front piece only", "e only", "back piece only")) / real["windows"]
        null_one = [sum(found[kind] for kind in ("front piece only", "e only", "back piece only")) / (found["windows"] - found["the same rest"]) for found in null]
        print(f"   of the partners with another rest, one piece only differs in {one / different:6.1%} | null {statistics.fmean(null_one):6.1%} ± {statistics.pstdev(null_one):5.1%} | {(one / different - statistics.fmean(null_one)) / statistics.pstdev(null_one):+5.1f}")


def slots(lines: list[base.Line], order: dict[str, int], parity: int | None) -> dict[str, float]:
    groups = defaultdict(list)
    for number, line in enumerate(lines):
        first = next(unit for unit in line if unit is not None)
        if parity is not None and order[first.page] % 2 != parity:
            continue

        keys = [None if unit is None or unit.mark else cached_key(unit.text, "loose") for unit in line]
        for at in range(len(keys) - LENGTH + 1):
            row = keys[at : at + LENGTH]
            if None in row:
                continue

            for slot in range(LENGTH):
                groups[slot, tuple(key for where, key in enumerate(row) if where != slot)].append((number, row[slot]))
    out: dict[str, float] = defaultdict(float)
    for found in groups.values():
        if len({number for number, _ in found}) < 2:
            continue

        for number, rest in found:
            partners = [other for line, other in found if line != number]
            if not partners:
                continue

            out["windows"] += 1
            for other in partners:
                out[compared(rest, other)] += 1 / len(partners)
    return out


def compared(first: str, second: str) -> str:
    if first == second:
        return "the same rest"

    one, two = pieces(first), pieces(second)
    if one is None or two is None:
        return "outside the pattern"

    differing = [at for at in range(3) if one[at] != two[at]]
    if len(differing) == 1:
        return ("front piece only", "e only", "back piece only")[differing[0]]

    return "two pieces" if len(differing) == 2 else "all three pieces"


def pieces(rest: str) -> tuple[str, str, str] | None:
    if rest not in PIECES:
        PIECES[rest] = in_pieces(rest)
    return PIECES[rest]


if __name__ == "__main__":
    main()
