"""
Three listings the README of the skip step quotes and the other listings of its folder do not hold: the stems the row
cut gives on the drawn wheel and on the dealt wheels, the share of ambiguous words of a table per width of the spoke,
and the sums without a step with the highest draw of a null and how many draws the drawn wheel stands above.

stems      two_pointers.heads of the shape "head.row + tail.row": the different stems round the row, bare and with
           the slack, on the drawn wheel and on skip_common.DRAWS wheels of every null; on how many of them `qok`
           and `she` are stems; the words of every unit that begin with `qok`.
ambiguity  per mode of skip_common.MODES the mean over the 68 turns of the share of the words of the table of the
           row cut (dial drawn) that places of more than one letter write (two_discs.Table.ambiguous).
sums       from the sums of skip_measure.py: per unit and mode the sum without a step, b row cut, dial drawn, and
           per null its mean, its highest draw and of how many draws the drawn wheel stands above.

Run from data/:
    X="PYTHONPATH=../scripts:../workbench/b0/2026-12-07_disky:../workbench/b0/2026-12-08_vynech"
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_vynech/skip_extra.py stems > results/2026-12-08_skip_step_two_discs/stems_run.txt
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_vynech/skip_extra.py ambiguity > results/2026-12-08_skip_step_two_discs/ambiguity_run.txt
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_vynech/skip_extra.py sums --sums results/2026-12-08_skip_step_two_discs/sums.npz > results/2026-12-08_skip_step_two_discs/sums_run.txt
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np

import two_pointers
import skip_describe
import skip_common as common
from box.wheel import two_discs

ROW_CUT = common.SHAPES[skip_describe.MAIN_SHAPE]
WATCHED = ("q", "qo", "qok", "sh", "she")
NULLS = (*common.WHEEL_NULLS, common.SHIFT)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("stems", "ambiguity", "sums"))
    parser.add_argument("--sums", type=Path)
    args = parser.parse_args()

    if args.what == "stems":
        print_stems()
    elif args.what == "ambiguity":
        print_ambiguity()
    else:
        print_sums(args.sums)


def print_stems() -> None:
    where = common.layout()
    print(f"== the stems of the row cut ({ROW_CUT}) round the row ==")
    for wide in two_pointers.WIDES:
        drawn = two_pointers.heads(two_discs.Discs.drawn(), ROW_CUT, wide)
        print(f"\n{wide}: drawn wheel, {len(drawn)} different stems: {' '.join(sorted(drawn))}")
        for kind in common.WHEEL_NULLS:
            dealt = [two_pointers.heads(common.wheel(kind, draw), ROW_CUT, wide) for draw in range(common.DRAWS)]
            sizes = [len(stems) for stems in dealt]
            has = ", ".join(f"`{stem}` on {sum(stem in stems for stems in dealt)}" for stem in WATCHED)
            print(
                f"  {kind:8s} {common.DRAWS} wheels: {np.mean(sizes):.1f} stems (least {min(sizes)}, most {max(sizes)}); {has}"
            )

    print("\n== the words that begin with a stem, per unit ==")
    for stem in WATCHED:
        counts = {
            unit: sum(
                any(reading.startswith(stem) for reading in token.readings)
                for number in span
                for token in where.text.stretches[number].tokens
            )
            for unit, span in where.units.items()
        }
        sizes = {unit: sum(len(where.text.stretches[n].tokens) for n in span) for unit, span in where.units.items()}
        print(f"  `{stem}-`: " + ", ".join(f"{unit} {counts[unit]} of {sizes[unit]}" for unit in counts))


def print_ambiguity() -> None:
    discs = two_discs.Discs.drawn()
    print(f"== the words of the table of a turn that places of more than one letter write ({ROW_CUT}, dial drawn) ==")
    print(f"{'mode':12s} {'words of a table':>17s} {'ambiguous':>10s} {'share':>6s}   (means over the 68 turns)")
    for mode, axes in common.MODES.items():
        tables = [discs.standing(turn, "drawn", **axes).table(ROW_CUT) for turn in range(two_discs.PLACES)]
        sizes = [len(table.vocabulary()) for table in tables]
        ambiguous = [len(table.ambiguous()) for table in tables]
        shares = [many / max(1, size) for many, size in zip(ambiguous, sizes)]
        print(f"{mode:12s} {np.mean(sizes):17.1f} {np.mean(ambiguous):10.1f} {np.mean(shares):6.3f}")


def print_sums(path: Path) -> None:
    where = common.layout()
    found = skip_describe.loaded(path)
    dial = skip_describe.MAIN_DIAL
    never = common.rules().index(common.Rule(skip_describe.MAIN_SHAPE))
    print(
        f"== words written without a step, {skip_describe.MAIN_SHAPE}, dial {dial}: drawn | null: mean, highest, above =="
    )
    print(f"{'unit':9s} {'mode':12s} {'drawn':>6s} | " + " | ".join(f"{kind:>8s}: mean  high  >" for kind in NULLS))
    for unit in where.units:
        for r, mode in enumerate(common.MODES):
            drawn = skip_describe.unit_sums(found[("drawn", dial)][0], where, unit)[common.ALL, r, never]
            line = f"{unit:9s} {mode:12s} {drawn:6d}"
            for kind in NULLS:
                null = np.array(
                    [skip_describe.unit_sums(sums, where, unit)[common.ALL, r, never] for sums in found[(kind, dial)]]
                )
                line += f" | {'':8s} {null.mean():6.1f} {null.max():5d} {common.above(drawn, null):2d}"
            print(line)


if __name__ == "__main__":
    main()
