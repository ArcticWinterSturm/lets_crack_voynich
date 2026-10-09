"""
The sheet of f57v and f66r as the opponent measured it, independently of the seeker's sheet.py.

Places of the 15 words and 34 signs of f66r are read off the opponent's own strips of the scan
(p02_leaf_strip_*.jpg, middle of the ink of the bodies of the letters). The gutter is read off both scans:
on f57v the dark strip of the binding runs at x 2900 to 2925 at the height of the wheel (p03_wheel_gutter_3.jpg),
on f66r the fold runs at x 85 to 100 (p02_leaf_strip_*.jpg). Both scans are photographs of the bound book,
so what is hidden in the binding is not known: `hidden` adds it to the distance.

thread(x, y, hidden, lift) is the clock angle (0 up, clockwise) of the straight line from the centre of the
wheel to a point of the leaf.
"""
from __future__ import annotations

import math
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

CENTRE = (1728, 1459)
GUTTER_WHEEL = 2912
GUTTER_LEAF = 94
SEEKER = {"gutter_wheel": 2930, "gutter_leaf": 100}

WORDS = [
    ("rary", 162, 360), ("sals", 150, 490), ("qor", 161, 635), ("dary", 167, 793), ("ykeol", 187, 930),
    ("saly", 199, 1108), ("salf", 170, 1288), ("fary", 160, 1468), ("qotesy", 205, 1635), ("ykaly", 188, 1787),
    ("doly", 180, 1957), ("saiin", 216, 2080), ("qokal", 208, 2240), ("qolsa", 201, 2400), ("raral", 205, 2547),
]
SEEKER_WORDS = [
    ("rary", 158, 358), ("sals", 150, 492), ("qor", 160, 630), ("dary", 167, 795), ("ykeol", 185, 935),
    ("saly", 197, 1112), ("salf", 165, 1288), ("fary", 165, 1455), ("qotesy", 205, 1630), ("ykaly", 190, 1790),
    ("doly", 178, 1960), ("saiin", 210, 2083), ("qokal", 205, 2245), ("qolsa", 200, 2405), ("raral", 205, 2545),
]
SIGNS = [
    ("y", 277, 372), ("o", 280, 432), ("s", 290, 488), ("sh", 295, 555), ("y", 285, 625), ("d", 290, 678), ("o", 302, 743),
    ("f", 300, 783), ("169", 310, 865), ("x", 312, 917), ("air", 330, 992), ("d", 298, 1068), ("sh", 305, 1133),
    ("y", 300, 1235), ("f", 302, 1300), ("f", 300, 1378), ("y", 310, 1443),
    ("o", 310, 1530), ("d", 325, 1607), ("s", 315, 1677), ("f", 325, 1733),
    ("c", 340, 1802), ("172", 347, 1872), ("x", 347, 1943), ("t", 350, 2005), ("o", 347, 2073), ("172", 358, 2128), ("l", 363, 2178),
    ("r", 360, 2235), ("t", 355, 2310), ("o", 352, 2386), ("x", 355, 2435), ("p", 350, 2510), ("d", 342, 2580),
]
PARAGRAPHS = {"P1": range(1, 8), "P2": range(8, 14), "P3": range(14, 18), "o": range(18, 19), "P4": range(19, 22), "P5": range(22, 35)}


def wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def thread(x: float, y: float, hidden: float = 0.0, lift: float = 0.0, gutter_wheel: float = GUTTER_WHEEL, gutter_leaf: float = GUTTER_LEAF) -> float:
    across = gutter_wheel + hidden + (x - gutter_leaf) - CENTRE[0]
    return math.degrees(math.atan2(across, CENTRE[1] - (y + lift))) % 360


def off(item: virtual.Standing, angle: float) -> float:
    """
    How far the angle is from the ink of the item (0 inside it).
    """
    return 0.0 if item.covers(angle) else min(virtual.apart(item.start, angle), virtual.apart(item.end, angle))


def quarter_row(made: virtual.Wheel, number: int = 2) -> list[virtual.Standing]:
    """
    The seventeen places of one quarter of the row, as they stand.
    """
    row = made.standing("prstenec2")
    return row[17 * (number - 1) : 17 * number]


def place_of(row: list[virtual.Standing], angle: float) -> tuple[int, float, float]:
    """
    The place (from 1) of the quarter whose ink is nearest to the angle, how far it is from the ink, and
    how far the second nearest place is.
    """
    ranked = sorted(range(len(row)), key=lambda place: off(row[place], angle))
    return ranked[0] + 1, off(row[ranked[0]], angle), off(row[ranked[1]], angle)
