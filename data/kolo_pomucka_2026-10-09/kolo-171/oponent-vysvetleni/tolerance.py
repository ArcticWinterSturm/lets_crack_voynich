"""
Does trial 7 stand on what "under" means? (the opponent's check)

The page takes a single sign as standing under a sign of the row when one covers the middle of the other, so
a wide sign of the row has more under it; 171 is the widest. Here "under" is taken in other ways and the
count is made again, on the wheel as drawn and on the wheel laid out anew.

Ways      as the page        one covers the middle of the other
          middle under sign  the middle of the single sign lies in the span of the sign of the row
          sign over item     the middle of the sign of the row lies in the span of the single sign
          within N degrees   the two middles are at most N degrees apart, whatever the widths (1.5, 2, 2.5, 3
                             and 4 degrees)
Drawn     For each way the single signs under 171, the words under 171 and the largest count over the
          seventeen places of the row (with the place that has it).
Laid out  For each way the rings turned by an angle and with their items in a new order, DEALS times each:
          how often some place of the row has as many words as the best place of the wheel as drawn.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/tolerance.py
"""

from __future__ import annotations

import core
import random
import numpy as np
import shuffled_wheel as laid

DEALS = 2000
SEED = 20261009
INDEX = 13
WITHIN = (1.5, 2.0, 2.5, 3.0, 4.0)


def main() -> None:
    row, rings = core.drawn_wheel()
    column = core.column_of_leaf()
    pairs = core.pairs_of(column)

    ways = [("as the page", as_the_page), ("middle under sign", middle_under_sign), ("sign over item", sign_over_item)]
    ways += [(f"within {reach} degrees", within(reach)) for reach in WITHIN]
    for name, standing in ways:
        cells = cells_by_place(row, core.singles_of(rings), standing)
        counts = core.counts_by_place(pairs, cells)
        best = max(found for found, _ in counts)
        where = [laid.said(row, place) for place, (found, _) in enumerate(counts) if found == best]
        under_index = "  ".join(f"{sign} q{','.join(str(quarter) for quarter in sorted(quarters))}" for sign, quarters in sorted(cells[INDEX].items()))
        words = " ".join(word for (word, _), of_word in zip(column, pairs) if core.across(of_word, cells[INDEX], None))
        print(f"== {name} ==")
        print(f"  under 171: {under_index}")
        print(f"  words under 171: {counts[INDEX][0]} ({words or '-'}); largest over the places {best} (at {', '.join(where)})")
        for way, laid_out in (("angle", laid.angle_turned), ("order", laid.reordered)):
            rng = random.Random(SEED)
            largest = [max(found for found, _ in core.counts_by_place(pairs, cells_by_place(row, core.singles_of(laid_out(rings, rng)), standing))) for _ in range(DEALS)]
            print(f"  laid out anew, {way}: usually {sorted(largest)[DEALS // 2]}; {best} or more at some place in {sum(found >= best for found in largest)} of {DEALS}; six or more in {sum(found >= 6 for found in largest)}")
        print()


def cells_by_place(row: core.Ring, singles: core.Ring, standing) -> list[core.Cells]:
    cells: list[core.Cells] = [{} for _ in range(core.QUARTER)]
    for which, at in zip(*np.nonzero(standing(row, singles))):
        cells[at % core.QUARTER].setdefault(singles[which][0], set()).add(int(at) // core.QUARTER + 1)

    return cells


def as_the_page(row: core.Ring, singles: core.Ring) -> np.ndarray:
    return core.standing_under(row, singles)


def middle_under_sign(row: core.Ring, singles: core.Ring) -> np.ndarray:
    sign_start, sign_span, _ = core.measured(row)
    _, _, centre = core.measured(singles)
    return (centre[:, None] - sign_start[None, :]) % 360 <= sign_span[None, :]


def sign_over_item(row: core.Ring, singles: core.Ring) -> np.ndarray:
    _, _, sign_middle = core.measured(row)
    start, span, _ = core.measured(singles)
    return (sign_middle[None, :] - start[:, None]) % 360 <= span[:, None]


def within(reach: float):
    def standing(row: core.Ring, singles: core.Ring) -> np.ndarray:
        _, _, sign_middle = core.measured(row)
        _, _, centre = core.measured(singles)
        return np.abs((centre[:, None] - sign_middle[None, :] + 180) % 360 - 180) <= reach

    return standing


if __name__ == "__main__":
    main()
