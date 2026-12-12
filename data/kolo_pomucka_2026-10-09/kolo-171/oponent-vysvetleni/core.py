"""
The wheel of f57v and the column of f66r as plain data, for the opponent's checks of trial 7 (the chapter
"The wheel is a decipherment aid" of remotefox_analyza_spojeni_dokumentu.md).

The measure is that of scripts/f66r_signs_under_numbers.py: a single sign of rings 1, 3 and 4 stands under a
sign of the row when one covers the middle of the other; a word of the column counts at a place of the row
when two different signs before its lines stand under that place in different quarters. Here the count is
taken for each of the seventeen places of the row by itself (a place is its four copies, one in each
quarter), so that "is there some place of the row" can be asked of a wheel laid out anew.

Nothing is run from here.
"""

from __future__ import annotations

import itertools
import numpy as np
import f57v_reading as reading
import f66r_along_rings as along
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import f66r_line_decoding as decoding
import f66r_signs_under_numbers as under

RINGS = under.ALL_RINGS
QUARTER = under.QUARTER
QUARTERS = under.QUARTERS
OPPOSITE = under.OPPOSITE
PLACES = 68

Item = tuple[str, float, float]
Ring = list[Item]
Groups = list[tuple[str, list[str]]]
Cells = dict[str, set[int]]


def drawn_wheel() -> tuple[Ring, dict[str, Ring]]:
    """
    The row from the drawn start (sixty-eight signs, seventeen to a quarter) and rings 1, 3 and 4 as drawn.
    """
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    row = sorted(wheel.standing(virtual.ROW), key=lambda item: (item.middle - along.DRAWN_START) % 360)
    rings = {name: [(item.text, item.start, item.end) for item in wheel.standing(name)] for name in RINGS}
    return [(item.text, item.start, item.end) for item in row], rings


def column_of_leaf() -> Groups:
    return [(block.word, block.signs) for block in decoding.blocks_of_leaf()]


def middle(item: Item) -> float:
    return (item[1] + (item[2] - item[1]) % 360 / 2) % 360


def covers(item: Item, angle: float) -> bool:
    return (angle - item[1]) % 360 <= (item[2] - item[1]) % 360


def stands_under(item: Item, sign: Item) -> bool:
    return covers(item, middle(sign)) or covers(sign, middle(item))


def singles_of(rings: dict[str, Ring]) -> Ring:
    return [item for name in RINGS for item in rings[name] if under.is_single(item[0])]


def cells_by_place_slowly(row: Ring, singles: Ring) -> list[Cells]:
    """
    For each of the seventeen places of the row the single signs standing under it, each with its quarters
    (1 to 4). Item by item with the test of the repository's script; kept to check cells_by_place.
    """
    cells: list[Cells] = [{} for _ in range(QUARTER)]
    for at, sign in enumerate(row):
        for item in singles:
            if stands_under(item, sign):
                cells[at % QUARTER].setdefault(item[0], set()).add(at // QUARTER + 1)

    return cells


def cells_by_place(row: Ring, singles: Ring) -> list[Cells]:
    """
    The same as cells_by_place_slowly, all pairs at once.
    """
    cells: list[Cells] = [{} for _ in range(QUARTER)]
    for which, at in zip(*np.nonzero(standing_under(row, singles))):
        cells[at % QUARTER].setdefault(singles[which][0], set()).add(int(at) // QUARTER + 1)

    return cells


def standing_under(row: Ring, singles: Ring) -> np.ndarray:
    """
    A table of single signs by signs of the row: whether the one stands under the other.
    """
    sign_start, sign_span, sign_middle = measured(row)
    start, span, centre = measured(singles)
    over_sign = (sign_middle[None, :] - start[:, None]) % 360 <= span[:, None]
    under_sign = (centre[:, None] - sign_start[None, :]) % 360 <= sign_span[None, :]
    return over_sign | under_sign


def measured(items: Ring) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    start = np.array([item[1] for item in items])
    span = (np.array([item[2] for item in items]) - start) % 360
    return start, span, (start + span / 2) % 360


def pairs_of(groups: Groups) -> list[list[tuple[str, str]]]:
    """
    For every word of the column the pairs of different signs before its lines (numbered signs left out).
    """
    return [list(itertools.combinations(sorted(set(under.letters_of(signs))), 2)) for _, signs in groups]


def across(pairs: list[tuple[str, str]], cells: Cells, apart: int | None) -> bool:
    for one, other in pairs:
        for quarter in cells.get(one, ()):
            for other_quarter in cells.get(other, ()):
                if quarter == other_quarter:
                    continue

                if apart is None or abs(quarter - other_quarter) == apart:
                    return True

    return False


def counts_by_place(pairs: list[list[tuple[str, str]]], cells: list[Cells]) -> list[tuple[int, int]]:
    """
    For each place of the row: the words with two different signs under it in different quarters, and those
    of them with the quarters opposite.
    """
    return [(sum(across(word, place, None) for word in pairs), sum(across(word, place, OPPOSITE) for word in pairs)) for place in cells]


def most(counts: list[tuple[int, int]]) -> tuple[int, int]:
    """
    The largest count of words at one place of the row, and the largest count of words with opposite quarters.
    """
    return max(found for found, _ in counts), max(opposite for _, opposite in counts)


def turned(ring: Ring, degrees: float) -> Ring:
    return [(text, (start + degrees) % 360, (end + degrees) % 360) for text, start, end in ring]
