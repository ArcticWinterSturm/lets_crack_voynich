"""
The sheet as one thing: the wheel of f57v on the left half and the leaf f66r on the right half, registered
by the top edge at the spine (both scans have the edge at 95 to 100 points and the same scale). Places of
the 34 signs and 15 words of the two columns of the leaf are read by eye from leaf_ruler_*.jpg.

Imported by the play scripts of this folder. Nothing is measured against chance here.
"""
from __future__ import annotations
import math
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

CENTRE = (1728, 1459)
SPINE_WHEEL, SPINE_LEAF = 2930, 100
RINGS = ("prstenec1", "prstenec2", "prstenec3", "prstenec4")
RADII = {"prstenec1": 1180, "prstenec2": 923, "prstenec3": 733, "prstenec4": 572}
BANDS = {"prstenec4": (505, 639), "prstenec3": (639, 827), "prstenec2": (827, 1020), "prstenec1": (1020, 1340)}
SHORT = {"prstenec1": "1", "prstenec2": "R", "prstenec3": "3", "prstenec4": "4"}

SIGNS = [
    ("y", 277, 372), ("o", 280, 432), ("s", 290, 488), ("sh", 295, 555), ("y", 285, 625), ("d", 290, 678), ("o", 302, 743),
    ("f", 300, 783), ("169", 310, 865), ("x", 312, 917), ("air", 330, 992), ("d", 298, 1068), ("sh", 305, 1133),
    ("y", 300, 1235), ("f", 302, 1300), ("f", 300, 1378), ("y", 310, 1443),
    ("o", 310, 1530), ("d", 325, 1607), ("s", 315, 1677), ("f", 325, 1733),
    ("c", 340, 1802), ("172", 347, 1872), ("x", 347, 1943), ("t", 350, 2005), ("o", 347, 2073), ("172", 358, 2128), ("l", 363, 2178),
    ("r", 360, 2235), ("t", 355, 2310), ("o", 352, 2386), ("x", 355, 2435), ("p", 350, 2510), ("d", 342, 2580),
]
WORDS = [
    ("rary", 158, 358, "y o"), ("sals", 150, 492, "s sh"), ("qor", 160, 630, "y d o"), ("dary", 167, 795, "f 169"),
    ("ykeol", 185, 935, "x air d"), ("saly", 197, 1112, "sh y"), ("salf", 165, 1288, "f f"), ("fary", 165, 1455, "y o"),
    ("qotesy", 205, 1630, "d s f"), ("ykaly", 190, 1790, "c 172"), ("doly", 178, 1960, "x t"), ("saiin", 210, 2083, "o 172 l"),
    ("qokal", 205, 2245, "r t"), ("qolsa", 200, 2405, "o x p"), ("raral", 205, 2545, "d"),
]
# sign number (1-based) -> line of text it stands at (None: no line of its own)
LINE_OF_SIGN = {**{n: n for n in range(1, 18)}, 18: None, **{n: n - 1 for n in range(19, 26)}, 26: 24, 27: 25, 28: 26, 29: 27, 30: 28, 31: 29, 32: 30, 33: 31, 34: 32}


def wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def on_sheet(x_leaf: float, y_leaf: float) -> tuple[float, float]:
    return SPINE_WHEEL + (x_leaf - SPINE_LEAF), y_leaf


def thread(x_leaf: float, y_leaf: float) -> float:
    """
    Clock angle (0 up, clockwise) of the straight thread from the centre of the wheel to a point of the leaf.
    """
    x, y = on_sheet(x_leaf, y_leaf)
    return math.degrees(math.atan2(x - CENTRE[0], CENTRE[1] - y)) % 360


def level(y_leaf: float, radius: float) -> float | None:
    """
    Clock angle at which a horizontal line at the height of a point of the leaf crosses a circle of the
    given radius on the right side of the wheel; None when it passes above or below the circle.
    """
    up = CENTRE[1] - y_leaf
    if abs(up) > radius:
        return None
    return math.degrees(math.acos(up / radius))


def standing_at(made: virtual.Wheel, name: str, angle: float, reach: float = 1.0) -> str:
    """
    What a ring has at an angle: the item whose ink covers it; else an item whose ink ends or begins within
    reach, in round brackets; else the gap with its two neighbours.
    """
    items = made.standing(name)
    covering = [item for item in items if item.covers(angle)]
    if covering:
        return covering[0].shown
    def distance(item) -> float:
        return min(virtual.apart(item.start, angle), virtual.apart(item.end, angle))
    near = min(items, key=distance)
    if distance(near) <= reach:
        return f"({near.shown})"
    after = min(range(len(items)), key=lambda place: (items[place].start - angle) % 360)
    return f"[{items[after - 1].shown}|{items[after].shown}]"
