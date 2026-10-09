"""
Shared helpers of the direction "quarters as four rule sets": the wheel of f57v as a table of 17 places by 4
quarters. Nothing is measured here; the functions only say what stands where.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

HERE = Path(__file__).parent
SCAN = Path("scans/f57v.jpg")
CENTRE = turntable.CENTRE
CUTS = turntable.CUTS
RINGS = ("prstenec1", "prstenec2", "prstenec3", "prstenec4")
PLACES = 17


@dataclass(frozen=True)
class Place:
    quarter: int
    place: int
    sign: str
    start: float
    end: float
    middle: float


def wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def row(made: virtual.Wheel) -> list[Place]:
    signs = made.standing("prstenec2")
    return [Place(index // PLACES + 1, index % PLACES + 1, item.text, item.start, item.end, item.middle) for index, item in enumerate(signs)]


def bounds(made: virtual.Wheel) -> list[float]:
    """
    The four bounds of the quarters: the middle of the gap before the first sign of each repetition.
    """
    places = row(made)
    out = []
    for quarter in range(4):
        first = places[quarter * PLACES]
        last = places[quarter * PLACES - 1]
        gap = (first.start - last.end) % 360
        out.append((last.end + gap / 2) % 360)
    return out


def cells(made: virtual.Wheel) -> list[tuple[Place, float, float]]:
    """
    Every place of the row with the span of angles that belongs to it: from the middle of the gap before the
    sign to the middle of the gap after it.
    """
    places = row(made)
    out = []
    for index, place in enumerate(places):
        before = places[index - 1]
        after = places[(index + 1) % len(places)]
        low = (before.end + ((place.start - before.end) % 360) / 2) % 360
        high = (place.end + ((after.start - place.end) % 360) / 2) % 360
        out.append((place, low, high))
    return out


def inside(angle: float, low: float, high: float) -> bool:
    return (angle - low) % 360 <= (high - low) % 360


def overlap(start: float, end: float, low: float, high: float) -> float:
    """
    Degrees of the item (start to end) that lie in the span low to high.
    """
    span = (high - low) % 360
    begin = (start - low) % 360
    length = (end - start) % 360
    if begin > 180:
        begin -= 360
    return max(0.0, min(begin + length, span) - max(begin, 0.0))


def under(made: virtual.Wheel, name: str, low: float, high: float, least: float = 0.25) -> list[str]:
    """
    Items of a ring that lie in the span of angles with at least the given share of their own ink or of the span.
    """
    out = []
    for item in made.standing(name):
        length = max((item.end - item.start) % 360, 0.01)
        shared = overlap(item.start, item.end, low, high)
        if shared / length >= least or shared / max((high - low) % 360, 0.01) >= 0.5:
            out.append(item.shown)
    return out
