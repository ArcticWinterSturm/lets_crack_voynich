"""
Shared pieces of the opponent's check of the direction "frame and fill": the wheel of f57v built from the
project modules (nothing of the searcher's ramlib is imported), the quarters of the row, the examples T1
(column of f66r, typed from the task) and T2 (marks and word on rings 3 and 1, read off the wheel), and what
stands under a place of the row in another ring.

Nothing is merged: glyphs are the EVA glyphs of the reading (ch, sh, benched gallows, runs of i as one).
"""

from __future__ import annotations

import re
import random
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from dataclasses import dataclass

GLYPHS = re.compile(r"1\d\dv?|c[ktpf]h|ch|sh|i+|.")
ROW = "prstenec2"
INNER = "prstenec4"
RED = {"vs", "ar", "yf", "vo"}
GALLOWS = {"k", "t", "p", "f", "ckh", "cth", "cph", "cfh"}
REACH = 3.0
T1 = [
    ("rary", ("y", "o")),
    ("sals", ("s", "sh")),
    ("qor", ("y", "d", "o")),
    ("dary", ("f", "169")),
    ("ykeol", ("x", "air", "d")),
    ("saly", ("sh", "y")),
    ("salf", ("f", "f")),
    ("fary", ("y", "o")),
    ("qotesy", ("d", "s", "f")),
    ("ykaly", ("c", "172")),
    ("doly", ("x", "t")),
    ("saiin", ("o", "172", "l")),
    ("qokal", ("r", "t")),
    ("qolsa", ("o", "x", "p")),
    ("raral", ("d",)),
]


@dataclass(frozen=True)
class MarkedWord:
    ring: str
    quarter: int
    marks: tuple[str, ...]
    word: str
    angle: float


def new_wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def glyphs(text: str) -> list[str]:
    return GLYPHS.findall(text)


def plain(text: str) -> str:
    return text.removesuffix("v") if text.startswith("1") else text


def quarter_bounds(wheel: virtual.Wheel) -> list[float]:
    """
    The four angles where a quarter of the row starts: halfway between the last sign of one copy of the row
    and the first sign of the next.
    """
    row = wheel.standing(ROW)
    bounds = []
    for quarter in range(4):
        last, first = row[17 * quarter - 1], row[17 * quarter]
        bounds.append((last.end + ((first.start - last.end) % 360) / 2) % 360)
    return bounds


def quarter_of(angle: float, bounds: list[float]) -> int:
    """
    The quarter (1 to 4) an angle lies in.
    """
    return 1 + min(range(4), key=lambda quarter: (angle - bounds[quarter]) % 360)


def is_mark(text: str) -> bool:
    return text in RED or len(glyphs(text)) == 1


def marked_words(wheel: virtual.Wheel) -> list[MarkedWord]:
    """
    T2: every run of marks of rings 3 and 1 with the word that follows it.
    """
    bounds = quarter_bounds(wheel)
    found = []
    for name in ("prstenec3", "prstenec1"):
        marks: list[str] = []
        for item in wheel.standing(name):
            if is_mark(item.text):
                marks += glyphs(item.text)
                continue

            if marks:
                found.append(MarkedWord(name[-1], quarter_of(item.middle, bounds), tuple(marks), item.text, item.middle))
            marks = []
    return found


def under(wheel: virtual.Wheel, angle: float, name: str = INNER, loose: bool = True) -> list[str]:
    """
    The items of a ring on a ray: those whose ink covers the angle and, when loose, those whose middle is
    within REACH degrees of it.
    """
    return [item.text for item in wheel.standing(name) if item.covers(angle) or (loose and virtual.apart(item.middle, angle) <= REACH)]


def shuffled_ring(wheel: virtual.Wheel, name: str, rng: random.Random) -> virtual.Wheel:
    """
    The wheel with the texts of one ring dealt anew among the places (angles) of that ring.
    """
    items = wheel.rings[name]
    texts = [text for text, _, _ in items]
    rng.shuffle(texts)
    rings = dict(wheel.rings)
    rings[name] = [(text, start, end) for text, (_, start, end) in zip(texts, items)]
    other = virtual.Wheel(rings)
    other.turned = dict(wheel.turned)
    return other
