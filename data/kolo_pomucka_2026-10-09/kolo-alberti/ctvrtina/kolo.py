"""
Helpers for playing with the wheel of f57v: the row as 68 cells (quarter, place), what stands under a cell
on rings 1, 3 and 4, and where an item of a ring stands in quarters and places of the row.

Nothing is measured here. Imported by the play scripts of this folder.
"""
from __future__ import annotations
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from dataclasses import dataclass

ROW, OUTER, THIRD, INNER = "prstenec2", "prstenec1", "prstenec3", "prstenec4"
REACH = 3.0
PLACES = 17


@dataclass(frozen=True)
class Cell:
    quarter: int
    place: int
    text: str
    middle: float


def build() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def cells(wheel: virtual.Wheel) -> list[Cell]:
    row = wheel.standing(ROW)
    return [Cell(index // PLACES + 1, index % PLACES + 1, item.shown, item.middle) for index, item in enumerate(row)]


def under(wheel: virtual.Wheel, cell: Cell, ring: str, reach: float = REACH) -> list[str]:
    return [item.shown for item in wheel.standing(ring) if item.covers(cell.middle) or virtual.apart(item.middle, cell.middle) <= reach]


def over(wheel: virtual.Wheel, ring: str, reach: float = REACH) -> list[tuple[str, float, list[Cell]]]:
    """
    Every item of a ring with the cells of the row that stand over it (those whose middle the item covers,
    or the nearest one when it is within reach).
    """
    row = cells(wheel)
    out = []
    for item in wheel.standing(ring):
        above = [cell for cell in row if item.covers(cell.middle)]
        if not above:
            nearest = min(row, key=lambda cell: virtual.apart(cell.middle, item.middle))
            if virtual.apart(nearest.middle, item.middle) <= reach:
                above = [nearest]
        out.append((item.shown, item.middle, above))
    return out


def quarter_of(wheel: virtual.Wheel, angle: float) -> int:
    """
    The quarter of the row an angle falls in: the quarter of the nearest sign of the row.
    """
    row = cells(wheel)
    return min(row, key=lambda cell: virtual.apart(cell.middle, angle)).quarter
