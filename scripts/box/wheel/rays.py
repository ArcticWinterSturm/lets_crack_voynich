"""
What lies on a RAY of the wheel of f57v as it is drawn: a ray is the line from the centre through the middle of an
item of the row of seventeen on ring 2 (a quarter 0..3 and a place 0..16 of the row), and on every ring the ray
crosses one sign. The reading of "the stem says the ray, the adjustment says the ring".

Ray       ray_angles(): per quarter and place the middle of that item of ring 2 in degrees (box.sources.wheel).
Sign      under(items, angle): the unit of the canon (its EVA: `o`, `ch`, `aiin`, a numbered sign ...) of a ring
          whose arc holds the angle; in a gap between two units the one whose edge is nearer (ties: the earlier on
          the ring). Units, not glyphs: the family of `a` is one sign, as in the text.
Table     table(rings): per (quarter, place, ring) the sign on that ray. Ring 2 is the row itself (the sign of the
          place), rings 1, 3, 4 are read under the ray. Given no rings, the wheel as drawn; given the rings of
          box.wheel.dealt_items.dealt_rings, the same rays over a dealt wheel (the null: a fixed position of the
          discs is a fixed table, so only a dealt wheel says whether the drawn one matters).
Merged    nothing: the position of the discs is the drawn one, no disc is turned.
"""

from __future__ import annotations

import functools
from collections.abc import Mapping
from collections.abc import Sequence

import numpy as np

from box.sources import wheel as data

QUARTERS = data.ROW_ITEMS // data.ROW_PLACES
READ_RINGS = (1, 3, 4)
RINGS = (1, 2, 3, 4)

Rings = Mapping[int, Sequence[data.GlyphItem]]


@functools.cache
def ray_angles() -> np.ndarray:
    """The angle of every ray, shape (quarters, places)."""
    middles = [item.middle for item in data.items(data.ROW_RING)]
    return np.array(middles).reshape(QUARTERS, data.ROW_PLACES)


@functools.cache
def row_signs() -> tuple[str, ...]:
    return tuple(item.text for item in data.row()[: data.ROW_PLACES])


def drawn_rings() -> dict[int, tuple[data.GlyphItem, ...]]:
    """Rings 1, 3 and 4 as drawn, in the shape box.wheel.dealt_items.dealt_rings takes and gives."""
    return {ring: tuple(data.glyphs(ring)) for ring in READ_RINGS}


def under(items: Sequence[data.GlyphItem], angle: float) -> str:
    """
    The sign of a ring under an angle (module, Sign).

    Raises:
        ValueError: A ring with no unit.
    """
    best = None
    nearest = np.inf
    for item in items:
        for unit in item.units:
            width = (unit.end - unit.start) % 360
            if (angle - unit.start) % 360 <= width:
                return unit.eva

            away = min(circle_distance(angle, unit.start), circle_distance(angle, unit.end))
            if away < nearest:
                best, nearest = unit.eva, away
    if best is None:
        raise ValueError("a ring with no unit has no sign under a ray")
    return best


def circle_distance(a: float, b: float) -> float:
    return min((a - b) % 360, (b - a) % 360)


def table(rings: Rings | None = None) -> dict[tuple[int, int, int], str]:
    """Per (quarter, place, ring) the sign on that ray (module, Table)."""
    rings = drawn_rings() if rings is None else rings
    angles = ray_angles()
    out = {}
    for quarter in range(QUARTERS):
        for place in range(data.ROW_PLACES):
            out[quarter, place, data.ROW_RING] = row_signs()[place]
            for ring in READ_RINGS:
                out[quarter, place, ring] = under(rings[ring], float(angles[quarter, place]))
    return out
