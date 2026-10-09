"""
Shared pieces of the "frame and fill" play: the wheel of f57v, its quarters, the examples T1 (column of
f66r) and T2 (marks and word on rings 1 and 3), and what a sign becomes when it is taken through the disc
(row over ring 4) in either direction.
"""

from __future__ import annotations

import re
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from dataclasses import dataclass

GLYPHS = re.compile(r"1\d\dv?|c[ktpf]h|ch|sh|i+|.")
RED = {"vs", "ar", "yf", "vo"}
ROW = "prstenec2"
INNER = "prstenec4"
PLACE = 360 / 68
REACH = 3.0
T1 = [
    ("rary", ["y", "o"]),
    ("sals", ["s", "sh"]),
    ("qor", ["y", "d", "o"]),
    ("dary", ["f", "169"]),
    ("ykeol", ["x", "air", "d"]),
    ("saly", ["sh", "y"]),
    ("salf", ["f", "f"]),
    ("fary", ["y", "o"]),
    ("qotesy", ["d", "s", "f"]),
    ("ykaly", ["c", "172"]),
    ("doly", ["x", "t"]),
    ("saiin", ["o", "172", "l"]),
    ("qokal", ["r", "t"]),
    ("qolsa", ["o", "x", "p"]),
    ("raral", ["d"]),
]


@dataclass(frozen=True)
class Example:
    source: str
    quarter: int
    marks: tuple[str, ...]
    word: str
    mark_angles: tuple[float, ...] = ()
    word_span: tuple[float, float] = (0.0, 0.0)

    @property
    def glyphs(self) -> list[str]:
        return glyphs(self.word)


def new_wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def glyphs(text: str) -> list[str]:
    return GLYPHS.findall(text)


def quarter_bounds(wheel: virtual.Wheel) -> list[float]:
    row = wheel.standing(ROW)
    return [((row[17 * q - 1].end + ((row[17 * q].start - row[17 * q - 1].end) % 360) / 2) % 360) for q in range(4)]


def quarter_of(angle: float, bounds: list[float]) -> int:
    return min(range(4), key=lambda q: (angle - bounds[q]) % 360)


def is_mark(text: str) -> bool:
    return text in RED or len(glyphs(text)) == 1


def ring_examples(wheel: virtual.Wheel) -> list[Example]:
    """
    The items "marks and word" of rings 3 and 1 (T2), in the order of the task.
    """
    bounds = quarter_bounds(wheel)
    out = []
    for name in ("prstenec3", "prstenec1"):
        marks: list[virtual.Standing] = []
        for item in wheel.standing(name):
            if is_mark(item.text):
                marks.append(item)
                continue

            if marks:
                signs = tuple(glyph for mark in marks for glyph in glyphs(mark.text))
                angles = tuple(mark.middle for mark in marks for _ in glyphs(mark.text))
                out.append(Example(name[-1], quarter_of(item.middle, bounds) + 1, signs, item.text, angles, (item.start, item.end)))
            marks = []
    return out


def leaf_examples() -> list[Example]:
    return [Example("L", 0, tuple(signs), word) for word, signs in T1]


def under(wheel: virtual.Wheel, angle: float, name: str = INNER) -> list[str]:
    """
    The items of a ring that stand on a ray.
    """
    return [item.text for item in wheel.standing(name) if item.covers(angle) or virtual.apart(item.middle, angle) <= REACH]


def out_to_in(wheel: virtual.Wheel, sign: str) -> list[tuple[int, str]]:
    """
    A sign taken as a sign of the row: the items of ring 4 under each of its places, with the quarter.
    """
    row = wheel.standing(ROW)
    wanted = row_names(sign)
    return [(place // 17 + 1, text) for place, item in enumerate(row) if item.text in wanted for text in under(wheel, item.middle)]


def in_to_out(wheel: virtual.Wheel, sign: str) -> list[tuple[int, str]]:
    """
    A sign taken as an item of ring 4: the signs of the row over each of its places, with the quarter.
    """
    row = wheel.standing(ROW)
    found = []
    for item in wheel.standing(INNER):
        if item.text != sign:
            continue

        for place, above in enumerate(row):
            if item.covers(above.middle) or virtual.apart(item.middle, above.middle) <= REACH:
                found.append((place // 17 + 1, plain(above.text)))
    return found


def row_names(sign: str) -> tuple[str, ...]:
    return {"169": ("169v",), "f": ("f", "p"), "p": ("f", "p")}.get(sign, (sign,))


def plain(text: str) -> str:
    return text.removesuffix("v") if text.startswith("1") else text


def frame(word: str) -> tuple[str, str]:
    """
    The first and the last glyph of a word; q before o is passed over (q is not on the wheel).
    """
    found = glyphs(word)
    first = found[1] if found[0] == "q" and len(found) > 1 else found[0]
    return first, found[-1]


def carries(item: str, glyph: str) -> bool:
    """
    Does an item of the wheel give a glyph of a frame: itself, or a word of ring 4 that ends in it (aiin for n,
    ar and dar for r).
    """
    return item == glyph or (len(glyphs(item)) > 1 and glyphs(item)[-1] == glyph)
