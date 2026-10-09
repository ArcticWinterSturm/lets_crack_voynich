"""
The opponent's own reading of the wheel of f57v as a table (direction "latina", 9 Oct 2026).

Written apart from latlib.py of the finder so that the counts are recomputed, not copied. A cell is a place
of the row (ring 2) in a quarter. What stands "under" a cell on another ring is told three ways, so that a
count can be shown to hold or not to hold under each: RAY (the ray of the middle of the sign crosses the ink
of the item), INK (the ink of the item and the ink of the sign overlap) and NEAR (the item whose middle is
nearest, no farther than half a place of the row).

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

ROW = "prstenec2"
OUTER = "prstenec1"
THIRD = "prstenec3"
INNER = "prstenec4"
TEXT_RINGS = (OUTER, THIRD, INNER)
PLACE = 360 / 68
NOT_WRITTEN = ("v", "x", "c", "g", "169v", "170", "171", "172")
SAID = {OUTER: "1", ROW: "2", THIRD: "3", INNER: "4"}


def drawn_wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def shuffled_wheel(rng, rings: tuple[str, ...] = TEXT_RINGS) -> virtual.Wheel:
    """
    The wheel with the texts of every named ring dealt anew among the places of that ring (the ink spans stay).
    """
    items = reading.joined(turntable.ring_items())
    dealt = {}
    for name, found in items.items():
        if name not in rings:
            dealt[name] = found
            continue

        texts = [text for text, _, _ in found]
        rng.shuffle(texts)
        dealt[name] = [(text, start, end) for text, (_, start, end) in zip(texts, found)]
    return virtual.Wheel(dealt)


def quarter_bounds(wheel: virtual.Wheel) -> list[float]:
    """
    The four angles where a quarter of the row begins: half way between sign 17 of one and sign 1 of the next.
    """
    row = wheel.standing(ROW)
    bounds = []
    for quarter in range(4):
        before, first = row[quarter * 17 - 1], row[quarter * 17]
        gap = (first.start - before.end) % 360
        bounds.append((before.end + gap / 2) % 360)
    return bounds


def quarter_of(bounds: list[float], angle: float) -> int:
    return min(range(4), key=lambda index: (angle - bounds[index]) % 360)


def overlap(one: virtual.Standing, other: virtual.Standing) -> bool:
    return one.covers(other.start) or one.covers(other.end) or other.covers(one.start) or other.covers(one.end)


def under(wheel: virtual.Wheel, name: str, sign: virtual.Standing, how: str) -> list[virtual.Standing]:
    ring = wheel.standing(name)
    if how == "ray":
        return [item for item in ring if item.covers(sign.middle)]

    if how == "ink":
        return [item for item in ring if overlap(item, sign)]

    if how == "middle":
        return [item for item in ring if sign.covers(item.middle) or item.covers(sign.middle)]

    nearest = min(ring, key=lambda item: virtual.apart(item.middle, sign.middle))
    return [nearest] if virtual.apart(nearest.middle, sign.middle) <= PLACE / 2 else []


def cells(wheel: virtual.Wheel) -> list[tuple[int, int, virtual.Standing]]:
    row = wheel.standing(ROW)
    if len(row) != 68:
        raise ValueError(f"the row has {len(row)} signs")

    return [(index // 17, index % 17, sign) for index, sign in enumerate(row)]


def is_single(text: str) -> bool:
    """
    One glyph of the script (or sh, a bench with a hook), not a word and not a numbered sign.
    """
    from lines import GLYPHS

    return not text[0].isdigit() and len(GLYPHS.findall(text)) == 1
