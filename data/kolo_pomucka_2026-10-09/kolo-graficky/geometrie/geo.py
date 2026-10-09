"""
Helpers of the direction "geometry and drawing" of the play with the wheel of f57v: what stands on a ray,
across the centre, and mirrored over the axis of a quarter. Nothing is measured here.

Imported by the play scripts of this folder; run from data/ with PYTHONPATH=../scripts:<zobacky>:<this folder>.
"""
from __future__ import annotations
import sys
from pathlib import Path
from dataclasses import dataclass

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "zobacky"))

import zob
import f57v_virtual_wheel as virtual

RINGS = ("prstenec1", "prstenec2", "prstenec3", "prstenec4")
ROW = "prstenec2"
PLACES = 17
AXIS = 9
SHORT = {"prstenec1": "1", "prstenec2": "R", "prstenec3": "3", "prstenec4": "4"}
SPOKES = {"aralarar": 57.2, "okeely": 134.6, "ocfhor okear": 225.5, "arkaldy": 327.2}
ARCS = {"otodaram": (43, 72), "oparairdly": (124, 156), "olkeedal": (196, 226), "otardaly": (255, 306)}
LEAF = {"rary": "y o", "sals": "s sh", "qor": "y d o", "dary": "f 169", "ykeol": "x air d", "saly": "sh y", "salf": "f f", "fary": "y o", "qotesy": "d s f", "ykaly": "c 172", "doly": "x t", "saiin": "o 172 l", "qokal": "r t", "qolsa": "o x p", "raral": "d"}
MARKED = {
    "prstenec3": [("o d", "okeeod"), ("l o", "lkeeol"), ("yf", "aros"), ("s y", "chedaiin"), ("k", "eeety"), ("x", "deeodal"), ("vo", "tchor"), ("sh", "kedar"), ("172", "daiin")],
    "prstenec1": [("v", "saly"), ("vs ar", "okees"), ("o d", "soefchees"), ("l g", "sos"), ("f o", "rkedam"), ("sh", "ofol"), ("s y", "daiir"), ("a r", "opaiin"), ("v r", "okeey"), ("d o l", "shkeal"), ("o k", "sher")],
}


@dataclass(frozen=True)
class Place:
    quarter: int
    place: int
    sign: str
    start: float
    end: float
    middle: float


@dataclass(frozen=True)
class Item:
    ring: str
    text: str
    start: float
    end: float

    @property
    def middle(self) -> float:
        return (self.start + (self.end - self.start) % 360 / 2) % 360

    @property
    def length(self) -> float:
        return (self.end - self.start) % 360


def wheel() -> virtual.Wheel:
    return zob.build()


def row(made: virtual.Wheel) -> list[Place]:
    return [Place(index // PLACES + 1, index % PLACES + 1, item.text, item.start, item.end, item.middle) for index, item in enumerate(made.standing(ROW))]


def items(made: virtual.Wheel, rings: tuple[str, ...] = RINGS) -> list[Item]:
    return [Item(name, item.shown, item.start, item.end) for name in rings for item in made.standing(name)]


def overlap(start: float, end: float, low: float, high: float) -> float:
    """
    Degrees of the span start..end that lie in the span low..high.
    """
    span = (high - low) % 360
    begin = (start - low) % 360
    length = (end - start) % 360
    if begin > 180:
        begin -= 360
    return max(0.0, min(begin + length, span) - max(begin, 0.0))


def within(made: virtual.Wheel, name: str, low: float, high: float, least: float = 0.3) -> list[Item]:
    """
    Items of a ring that share with the span at least the given part of their own ink or of the span.
    """
    out = []
    width = max((high - low) % 360, 0.01)
    for item in made.standing(name):
        shared = overlap(item.start, item.end, low, high)
        if shared <= 0:
            continue
        own = max((item.end - item.start) % 360, 0.01)
        if shared / own >= least or shared / width >= least:
            out.append(Item(name, item.shown, item.start, item.end))
    return out


def place_at(made: virtual.Wheel, angle: float, reach: float = 2.6) -> Place | None:
    best = min(row(made), key=lambda place: virtual.apart(place.middle, angle))
    return best if virtual.apart(best.middle, angle) <= reach else None


def places_over(made: virtual.Wheel, low: float, high: float) -> list[Place]:
    """
    Places of the row whose sign has its middle in the span.
    """
    return [place for place in row(made) if (place.middle - low) % 360 <= (high - low) % 360]


def mirrored(place: int) -> int:
    return 2 * AXIS - place


def cell(made: virtual.Wheel, quarter: int, place: int) -> Place:
    return row(made)[(quarter - 1) * PLACES + place - 1]


def cell_span(made: virtual.Wheel, quarter: int, place: int) -> tuple[float, float]:
    """
    The span of angles that belongs to a place of the row: from the middle of the gap before the sign to the
    middle of the gap after it.
    """
    places = row(made)
    index = (quarter - 1) * PLACES + place - 1
    here, before, after = places[index], places[index - 1], places[(index + 1) % len(places)]
    low = (before.end + ((here.start - before.end) % 360) / 2) % 360
    high = (here.end + ((after.start - here.end) % 360) / 2) % 360
    return low, high


def said(found: list[Item]) -> str:
    return " ".join(item.text for item in found) or "·"
