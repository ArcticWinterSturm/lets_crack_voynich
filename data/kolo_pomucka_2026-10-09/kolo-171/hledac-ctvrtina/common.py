"""
Shared pieces of the seeker of "what is done with a line in its quarter" (crack3, hledac-ctvrtina).

The wheel of f57v as drawn, its row cut into four quarters of seventeen places, every item of rings 1, 3 and
4 with the quarter it stands in; the lines of f66r with the sign before each and the quarter the hypothesis
of trial 7 gives it (171 is the index: s first, y second, sh third, l or o fourth; d and f first, under 169
and 170).

Nothing here is written into the repository.
"""

from __future__ import annotations

import f66r_figure as leaf
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import f66r_line_decoding as decoding
from dataclasses import dataclass
from dataclasses import field
from lines import GLYPHS

ROW = "prstenec2"
TEXT_RINGS = ("prstenec1", "prstenec3", "prstenec4")
DRAWN_START = 304
QUARTER = 17
QUARTERS = 4
QUARTER_OF_SIGN = {"s": (1,), "y": (2,), "sh": (3,), "l": (4,), "o": (4,), "d": (1,), "f": (1,)}

Glyphs = tuple[str, ...]


@dataclass
class Item:
    ring: str
    text: str
    start: float
    end: float
    middle: float
    quarter: int
    place: int
    doubted: bool = False

    @property
    def glyphs(self) -> Glyphs:
        return glyphs(self.text)

    @property
    def single(self) -> bool:
        return len(self.glyphs) == 1 and not self.text.isdigit()


@dataclass
class TextLine:
    number: int
    locus: str
    sign: str
    word: str
    paragraph: int
    in_paragraph: int
    written: list[Glyphs]
    bucket: list[Glyphs]
    quarters: tuple[int, ...] = field(default_factory=tuple)

    @property
    def text(self) -> str:
        return " ".join("".join(word) for word in self.written)


def glyphs(text: str) -> Glyphs:
    return tuple(GLYPHS.findall(text))


def wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def row_of(drawn: virtual.Wheel) -> list[virtual.Standing]:
    return sorted(drawn.standing(ROW), key=lambda item: (item.middle - DRAWN_START) % 360)


def bounds(drawn: virtual.Wheel) -> list[float]:
    """
    The five angles that part the quarters: halfway between the last sign of a quarter and the first of the
    next (the first bound is the one before the first sign of the row).
    """
    row = row_of(drawn)
    edges = []
    for quarter in range(QUARTERS):
        first = row[quarter * QUARTER]
        last = row[quarter * QUARTER - 1]
        gap = (first.start - last.end) % 360
        edges.append((last.end + gap / 2) % 360)
    return edges


def quarter_of(angle: float, edges: list[float]) -> int:
    for quarter in range(QUARTERS):
        start, end = edges[quarter], edges[(quarter + 1) % QUARTERS]
        if (angle - start) % 360 < (end - start) % 360:
            return quarter + 1
    raise ValueError(angle)


def items(drawn: virtual.Wheel, rings: tuple[str, ...] = TEXT_RINGS) -> list[Item]:
    """
    Every item of the rings with the quarter and the place of the row (1 to 17) its middle stands under.
    """
    edges = bounds(drawn)
    row = row_of(drawn)
    found = []
    for name in rings:
        for item in drawn.standing(name):
            nearest = min(range(len(row)), key=lambda place: virtual.apart(row[place].middle, item.middle))
            found.append(Item(name, item.text, item.start, item.end, item.middle, quarter_of(item.middle, edges), nearest % QUARTER + 1, item.doubted))
    return found


def lines_of_leaf() -> list[TextLine]:
    ends = leaf.paragraph_ends()
    found, paragraph, within, number = [], 1, 1, 0
    for block in decoding.blocks_of_leaf():
        for line in block.lines:
            if not line.locus:
                found.append(TextLine(0, "", line.sign, block.word, paragraph, 0, [], [], QUARTER_OF_SIGN.get(line.sign, ())))
                continue

            number += 1
            found.append(TextLine(number, line.locus, line.sign, block.word, paragraph, within, list(line.written), list(line.bucket), QUARTER_OF_SIGN.get(line.sign, ())))
            within += 1
            if line.locus in ends:
                paragraph += 1
                within = 1
    return found
