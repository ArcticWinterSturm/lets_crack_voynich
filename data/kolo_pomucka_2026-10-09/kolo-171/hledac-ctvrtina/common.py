"""
Shared pieces of the seeker of "what is done with a line in its quarter" (crack3, hledac-ctvrtina).

The wheel of f57v as drawn, its row cut into four quarters of seventeen places, every item of rings 1, 3 and
4 with the quarter it stands in; the lines of f66r with the sign before each and the quarter the hypothesis
of trial 7 gives it (171 is the index: s first, y second, sh third, l or o fourth; d and f first, under 169
and 170).

Dealt     Every try says "fits at k of n lines" and beside it the same with the quarters dealt again among
          the same lines DEALS times (seed SEED): what the dealt quarters usually give (the median) and in
          how many deals they give as many or more. Inside the paragraphs too, because the signs y, o, s and
          sh crowd in the first paragraph.

Nothing here is written into the repository.
"""

from __future__ import annotations

import random
import statistics
import f66r_figure as leaf
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import f66r_line_decoding as decoding
from lines import GLYPHS
from typing import Callable
from dataclasses import field
from dataclasses import dataclass

ROW = "prstenec2"
TEXT_RINGS = ("prstenec1", "prstenec3", "prstenec4")
DRAWN_START = 304
QUARTER = 17
QUARTERS = 4
QUARTER_OF_SIGN = {"s": (1,), "y": (2,), "sh": (3,), "l": (4,), "o": (4,), "d": (1,), "f": (1,)}
UNDER_171 = ("s", "y", "sh", "l", "o")
WORD = 3
DEALS = 2000
SEED = 20261009

Glyphs = tuple[str, ...]
Fits = Callable[["TextLine", int], float]


def glyphs(text: str) -> Glyphs:
    return tuple(GLYPHS.findall(text))


def wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def row_of(drawn: virtual.Wheel) -> list[virtual.Standing]:
    return sorted(drawn.standing(ROW), key=lambda item: (item.middle - DRAWN_START) % 360)


def bounds(drawn: virtual.Wheel) -> list[float]:
    """
    The four angles that part the quarters: halfway between the last sign of a quarter and the first of the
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


def words_of_quarter(found: list[Item], quarter: int, rings: tuple[str, ...] = TEXT_RINGS) -> list[Item]:
    return [item for item in found if item.quarter == quarter and item.ring in rings and item.is_word]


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


def determined(lines: list[TextLine]) -> list[TextLine]:
    """
    The lines with text whose sign names one quarter.
    """
    return [line for line in lines if line.number and len(line.quarters) == 1]


def dealt_again(lines: list[TextLine], fits: Fits, inside_paragraphs: bool = False) -> Outcome:
    """
    How many lines fit with their own quarter, and how many with the quarters dealt again among the lines.
    """
    own = [line.quarters[0] for line in lines]
    groups = [line.paragraph if inside_paragraphs else 0 for line in lines]
    real = sum(fits(line, quarter) for line, quarter in zip(lines, own))
    counts = []
    for number in range(DEALS):
        again = shuffled_in_groups(own, groups, random.Random(SEED + number))
        counts.append(sum(fits(line, quarter) for line, quarter in zip(lines, again)))
    return Outcome(real, len(lines), statistics.median(counts), sum(counts) / DEALS, sum(count >= real for count in counts))


def shuffled_in_groups(values: list[int], groups: list[int], rng: random.Random) -> list[int]:
    again = list(values)
    for group in set(groups):
        places = [place for place, other in enumerate(groups) if other == group]
        moved = [values[place] for place in places]
        rng.shuffle(moved)
        for place, value in zip(places, moved):
            again[place] = value
    return again


def best_of_four(table: dict[tuple[int, int], float], alone: bool = False) -> Fits:
    """
    A line fits when its own quarter gives more than nothing and no other quarter gives more (alone: every
    other quarter gives less).
    """

    def fits(line: TextLine, quarter: int) -> bool:
        own = table[line.number, quarter]
        others = [table[line.number, other] for other in range(1, QUARTERS + 1) if other != quarter]
        if alone:
            return own > 0 and all(own > other for other in others)

        return own > 0 and all(own >= other for other in others)

    return fits


def said(lines: list[TextLine], fits: Fits) -> str:
    free = dealt_again(lines, fits)
    kept = dealt_again(lines, fits, inside_paragraphs=True)
    return f"fits at {free.real:g} of {free.lines}; quarters dealt again usually {free.usual:g} (as many or more in {free.as_many} of {DEALS}); dealt inside paragraphs usually {kept.usual:g} ({kept.as_many} of {DEALS})"


@dataclass
class Outcome:
    real: float
    lines: int
    usual: float
    mean: float
    as_many: int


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
        return len(self.glyphs) == 1 and not self.text[0].isdigit()

    @property
    def is_word(self) -> bool:
        return len(self.glyphs) >= WORD and not self.text[0].isdigit()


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

    @property
    def words(self) -> list[str]:
        return ["".join(word) for word in self.written]
