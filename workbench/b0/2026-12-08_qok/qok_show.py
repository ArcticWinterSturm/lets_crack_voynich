"""
Lines of the manuscript word by word under `qok-` as one fixed place of the wheel: the turns of the inner disc that
write the word, the path the disc would take through the line and how the word on the path is put together.

Per word: the turns that write it from the spokes of qokar (fixed), the turns that write it from any stem of ring 1
(any), the turn of the best path of the line with a step of at most --step places (qok_common.best_path: most words,
then least movement), the step from the word before, and one way the word is written at that turn. A description.

Run from data/:
    PYTHONPATH=../scripts:../workbench/b0/2026-12-07_disky:../workbench/b0/2026-12-08_vynech:../workbench/b0/2026-12-08_qok ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_qok/qok_show.py > results/2026-12-08_qok_fixed_place/show_lines_run.txt
"""

from __future__ import annotations

import argparse

import skip_common
import qok_common as common
from box.wheel import two_discs

LINES = (*(f"f66r.{line}" for line in range(50, 56)), *(f"f57r.{line}" for line in range(3, 7)))
SHOWN_LEVELS = (3, common.WIDEST)
MOST_TURNS = 12


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--lines", default=",".join(LINES))
    parser.add_argument("--step", type=int, default=2)
    args = parser.parse_args()

    frame = common.Frame(skip_common.layout((("tutorial", 3),)))
    discs = two_discs.Discs.drawn()
    ways = common.ways_of(discs, frame.vocabulary)
    fixed = {n for n, item in enumerate(discs.items(two_discs.OUTER_RING)) if "".join(item) == common.FIXED}
    for number in SHOWN_LEVELS:
        level = common.LEVELS[number]
        print(f"==== level `{level.name}`, a step of at most {args.step} places between two words")
        for locus in args.lines.split(","):
            show_line(locus, frame, ways, discs, fixed, level, args.step)


def show_line(
    locus: str,
    frame: common.Frame,
    ways: dict[str, set[common.Way]],
    discs: two_discs.Discs,
    fixed: set[int],
    level: common.Level,
    step: int,
) -> None:
    tokens = [token for token in frame.tokens if token.locus == locus]
    found = [
        [way for reading in token.readings for way in ways.get(reading, ()) if level.allows(way)] for token in tokens
    ]
    sets = [frozenset(way.turn for way in mine) for mine in found]
    path = common.best_path(sets, step)
    written = sum(turn in mine for turn, mine in zip(path, sets))
    print(f"\n{locus}: {len(tokens)} words, {sum(map(bool, sets))} with a turn, {written} on the path")
    print(f"  {'word':12s} {'fixed turns':24s} {'any turns':40s} {'path':>4s} {'step':>5s}  written as")
    before = None
    for token, mine, turns, turn in zip(tokens, found, sets, path):
        fixed_turns = sorted({way.turn for way in mine if way.outer in fixed and way.stem in common.CUTS})
        moved = "" if before is None else f"{signed_step(before, turn):+d}"
        here = sorted(
            (way for way in mine if way.turn == turn), key=lambda way: (way.outer not in fixed, way.slid, way)
        )
        how = spelled(here[0], discs) if here else "-"
        print(
            f"  {token.written:12s} {listed(fixed_turns):24s} {listed(sorted(turns)):40s} {turn:4d} {moved:>5s}  {how}"
        )
        before = turn


def signed_step(before: int, turn: int) -> int:
    places = two_discs.PLACES
    return (turn - before + places // 2) % places - places // 2


def listed(turns: list[int]) -> str:
    if not turns:
        return "-"
    shown = ",".join(str(turn) for turn in turns[:MOST_TURNS])
    return shown if len(turns) <= MOST_TURNS else f"{shown},.. ({len(turns)})"


def spelled(way: common.Way, discs: two_discs.Discs) -> str:
    outer = "".join(discs.items(two_discs.OUTER_RING)[way.outer])
    inner = "".join(discs.items(way.ring)[way.inner])
    place = f"{discs.row[way.place]} q{way.place // two_discs.LETTERS + 1}"
    piece = f"{common.KINDS[way.kind]}{' o-' if way.skip else ''}"
    return f"{way.stem}<{outer} + {piece}<{inner} r{way.ring} @{way.place} {place}{' slid' if way.slid else ''}"


if __name__ == "__main__":
    main()
