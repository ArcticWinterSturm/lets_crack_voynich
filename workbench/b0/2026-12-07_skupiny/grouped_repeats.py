"""
Beside the registration, a description without any search: how often is a group of k digits the same symbol as the
group before it in its segment? The manuscript, the mean of 20 draws of each null of grouped_run.py and the clean
plant of the form `words`, per hand and view, groups from word 0 of every line. A code that writes a language gives
few doubled letters; babbling lines give the same group several times running.

Run from data/:
    PYTHONPATH=../scripts:../workbench/b0/2026-12-07_skupiny ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_skupiny/grouped_repeats.py > results/2026-12-07_grouped_edit_reader/repeats_run.txt
"""

from __future__ import annotations

import numpy as np

import grouped_run as grouped
from box.battery import edit_digits
from box.control import streams

RESET = "line"
DRAWS = 20


def main() -> None:
    print("share of groups equal to the group before in the line (reset by line, phase 0)")
    print(
        f"{'hand':<8}{'view':<10}{'manuscript':>11}{'null stem':>11}{'null line':>11}{'plant words':>13}{'above stem':>12}{'above line':>12}"
    )
    for hand in grouped.HANDS:
        shape = grouped.manuscript(hand)
        for name, view in grouped.hand_views(hand).items():
            own = repeated(shape, view)
            nulls = {
                kind: [
                    repeated(grouped.null_text(shape, kind, streams.np_rng(1, hand, name, kind, draw)), view)
                    for draw in range(DRAWS)
                ]
                for kind in grouped.NULLS
            }
            plant = repeated(grouped.planted(shape, view, RESET, 0.0, 1, "words").text, view)
            above = [sum(own > found for found in nulls[kind]) for kind in grouped.NULLS]
            print(
                f"{hand:<8}{name:<10}{own:>11.3f}{np.mean(nulls['stem']):>11.3f}{np.mean(nulls['line']):>11.3f}{plant:>13.3f}"
                f"{above[0]:>9}/{DRAWS}{above[1]:>9}/{DRAWS}"
            )


def repeated(text: grouped.Text, view: edit_digits.View) -> float:
    digits = view.digits(text.edits)
    same = pairs = 0
    for segments in text.segments(RESET):
        for segment in segments:
            symbols, _ = edit_digits.grouped([digits[segment]], view.k, view.states, 0)
            same += int((symbols[1:] == symbols[:-1]).sum())
            pairs += max(0, len(symbols) - 1)
    return same / max(1, pairs)


if __name__ == "__main__":
    main()
