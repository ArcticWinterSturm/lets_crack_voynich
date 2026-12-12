"""
The wheel of f57v and the column of f66r for the opponent's recount of trial 7 (the chapter "The wheel is a
decipherment aid" of remotefox_analyza_spojeni_dokumentu.md).

Everything is built from the positions of the items of the virtual wheel and from the blocks of the leaf;
nothing of scripts/f66r_signs_under_numbers.py is called.

Wheel     The single signs of rings 1, 3 and 4 with their angles, the row of ring 2 by quarters (seventeen
          places from the drawn start at DRAWN_START degrees).
Under     Several meanings of "a sign stands under a sign of the row" (UNDER), from the strict one (the ray
          through the middle of the sign of the row crosses the ink of the sign) to loose ones (the middles
          within so many degrees).
Rule      A word of the column counts when two different signs before its lines stand under the same sign
          of the row in different quarters; `opposite` asks for quarters two apart.
Dealt     The signs of the leaf dealt again among their places, over the whole leaf or inside paragraphs.
"""

from __future__ import annotations

import random
import itertools
import f66r_figure as leaf_figure
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import f66r_line_decoding as decoding
from typing import Callable
from dataclasses import dataclass

ROW = "prstenec2"
SIGN_RINGS = ("prstenec1", "prstenec3", "prstenec4")
DRAWN_START = 304
QUARTER = 17
QUARTERS = 4
OPPOSITE = 2
BENCHES = ("sh", "ch")
NUMBERS_OF_LEAF = ("169", "172", "195")
NUMBERED_OF_ROW = ("169v", "170", "171", "172")

Quarters = dict[str, set[int]]
Under = Callable[["Placed", "Placed"], bool]


def drawn_wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def placed_items(wheel: virtual.Wheel, name: str) -> list[Placed]:
    return [Placed(name, item.text, item.start, item.end) for item in wheel.standing(name)]


def single_signs(wheel: virtual.Wheel, rings: tuple[str, ...] = SIGN_RINGS) -> list[Placed]:
    return [item for name in rings for item in placed_items(wheel, name) if is_single_sign(item.text)]


def is_single_sign(text: str) -> bool:
    return text in BENCHES or (len(text) == 1 and text.isalpha())


def row_by_quarters(wheel: virtual.Wheel) -> list[tuple[int, Placed]]:
    """
    The signs of the row from the drawn start clockwise, each with its quarter (1 to 4).
    """
    row = sorted(placed_items(wheel, ROW), key=lambda item: (item.middle - DRAWN_START) % 360)
    return [(place // QUARTER + 1, item) for place, item in enumerate(row)]


def places_of(wheel: virtual.Wheel, kind: str) -> list[tuple[int, Placed]]:
    return [(quarter, item) for quarter, item in row_by_quarters(wheel) if item.text == kind]


def quarters_under(windows: list[tuple[int, Placed]], signs: list[Placed], under: Under) -> Quarters:
    """
    For every sign text the quarters in which it stands under one of the windows (a window is a place of the
    row or a made-up one, with its quarter).
    """
    found: Quarters = {}
    for quarter, window in windows:
        for item in signs:
            if under(item, window):
                found.setdefault(item.text, set()).add(quarter)

    return found


def standing_under(windows: list[tuple[int, Placed]], signs: list[Placed], under: Under) -> list[tuple[int, Placed]]:
    return [(quarter, item) for quarter, window in windows for item in signs if under(item, window)]


def ray_crosses_ink(item: Placed, window: Placed) -> bool:
    return item.covers(window.middle)


def middle_inside(item: Placed, window: Placed) -> bool:
    return window.covers(item.middle)


def either_middle(item: Placed, window: Placed) -> bool:
    return item.covers(window.middle) or window.covers(item.middle)


def both_middles(item: Placed, window: Placed) -> bool:
    return item.covers(window.middle) and window.covers(item.middle)


def inks_overlap(item: Placed, window: Placed) -> bool:
    return gap_between(item, window) <= 0


def middles_within(degrees: float) -> Under:
    def under(item: Placed, window: Placed) -> bool:
        return apart(item.middle, window.middle) <= degrees

    return under


def inks_within(degrees: float) -> Under:
    def under(item: Placed, window: Placed) -> bool:
        return gap_between(item, window) <= degrees

    return under


def gap_between(item: Placed, window: Placed) -> float:
    """
    The degrees between the inks of two items; zero or less when they overlap.
    """
    return apart(item.middle, window.middle) - (item.wide + window.wide) / 2


def apart(one: float, other: float) -> float:
    return abs((one - other + 180) % 360 - 180)


UNDER: dict[str, Under] = {
    "ray through the middle of the row sign crosses the ink": ray_crosses_ink,
    "middle of the sign inside the ink of the row sign": middle_inside,
    "both of the two above": both_middles,
    "either of the two above (as trial 7 has it)": either_middle,
    "middles within 1 degree": middles_within(1),
    "middles within 2 degrees": middles_within(2),
    "middles within 3 degrees": middles_within(3),
    "middles within 5 degrees": middles_within(5),
    "inks overlap at all": inks_overlap,
    "inks within 2 degrees": inks_within(2),
    "inks within 3 degrees": inks_within(3),
    "inks within 5 degrees": inks_within(5),
}


def leaf_blocks() -> list[Block]:
    """
    The words of the column with the signs before their lines; every sign with whether it has a line and
    with its paragraph (a sign with no line goes with the line before it).
    """
    ends = leaf_figure.paragraph_ends()
    blocks, paragraph = [], 0
    for block in decoding.blocks_of_leaf():
        signs = []
        for line in block.lines:
            signs.append(Sign(line.sign, bool(line.locus), paragraph))
            paragraph += line.locus in ends
        blocks.append(Block(block.word, signs))

    return put_lineless_with_line_before(blocks)


def put_lineless_with_line_before(blocks: list[Block]) -> list[Block]:
    before = 0
    fixed = []
    for block in blocks:
        signs = []
        for sign in block.signs:
            signs.append(sign if sign.has_line else Sign(sign.text, False, before))
            before = signs[-1].paragraph
        fixed.append(Block(block.word, signs))

    return fixed


def crosses(letters: list[str], quarters: Quarters, apart_by: int | None = None) -> bool:
    """
    Whether two different signs of a word stand under the windows in different quarters; with apart_by given,
    in quarters that many apart.
    """
    for one, other in itertools.combinations(sorted(set(letters)), 2):
        for quarter, other_quarter in itertools.product(quarters.get(one, ()), quarters.get(other, ())):
            if quarter == other_quarter:
                continue

            if apart_by is None or abs(quarter - other_quarter) == apart_by:
                return True

    return False


def crossing_words(blocks: list[Block], quarters: Quarters, apart_by: int | None = None) -> list[Block]:
    return [block for block in blocks if crosses(block.letters, quarters, apart_by)]


def count_words(blocks: list[Block], quarters: Quarters, apart_by: int | None = None) -> int:
    return len(crossing_words(blocks, quarters, apart_by))


def count_groups(blocks: list[Block], quarters: Quarters, apart_by: int | None = None) -> int:
    """
    The same count with words that have the same set of signs counted once (rary and fary both have y o).
    """
    return len({frozenset(block.letters) for block in crossing_words(blocks, quarters, apart_by)})


def crossing_pairs(blocks: list[Block], quarters: Quarters, apart_by: int | None = None) -> set[tuple[str, str]]:
    """
    The different pairs of signs that make a word count (y with o is one pair, whatever number of words has it).
    """
    pairs = set()
    for block in blocks:
        for one, other in itertools.combinations(sorted(set(block.letters)), 2):
            if crosses([one, other], quarters, apart_by):
                pairs.add((one, other))

    return pairs


def count_pairs(blocks: list[Block], quarters: Quarters, apart_by: int | None = None) -> int:
    return len(crossing_pairs(blocks, quarters, apart_by))


def dealt(blocks: list[Block], rng: random.Random, inside_paragraphs: bool = False) -> list[Block]:
    """
    The words with the texts of the signs dealt again among the places of the signs; the places keep whether
    they have a line and their paragraph.
    """
    places = [sign for block in blocks for sign in block.signs]
    texts = [sign.text for sign in places]
    groups = {sign.paragraph if inside_paragraphs else 0 for sign in places}
    for group in groups:
        where = [place for place, sign in enumerate(places) if not inside_paragraphs or sign.paragraph == group]
        moved = [texts[place] for place in where]
        rng.shuffle(moved)
        for place, text in zip(where, moved):
            texts[place] = text

    again, at = [], 0
    for block in blocks:
        signs = [Sign(text, sign.has_line, sign.paragraph) for text, sign in zip(texts[at:], block.signs)]
        again.append(Block(block.word, signs))
        at += len(block.signs)

    return again


def without_lineless(blocks: list[Block]) -> list[Block]:
    return [Block(block.word, [sign for sign in block.signs if sign.has_line]) for block in blocks]


def as_many_or_more(real: int, others: list[int]) -> str:
    """
    The only kind of number the page wants: the real count, the usual count of the shuffled ones and how
    often they reach the real one.
    """
    ranked = sorted(others)
    usual = ranked[len(ranked) // 2]
    return f"real {real}; shuffled usually {usual} (mean {sum(others) / len(others):.2f}), as many or more {sum(found >= real for found in others)} of {len(others)}"


@dataclass(frozen=True)
class Placed:
    ring: str
    text: str
    start: float
    end: float

    @property
    def wide(self) -> float:
        return (self.end - self.start) % 360

    @property
    def middle(self) -> float:
        return (self.start + self.wide / 2) % 360

    def covers(self, angle: float) -> bool:
        return (angle - self.start) % 360 <= self.wide

    def moved(self, degrees: float) -> Placed:
        return Placed(self.ring, self.text, (self.start + degrees) % 360, (self.end + degrees) % 360)


@dataclass(frozen=True)
class Sign:
    text: str
    has_line: bool
    paragraph: int


@dataclass(frozen=True)
class Block:
    word: str
    signs: list[Sign]

    @property
    def letters(self) -> list[str]:
        return [sign.text for sign in self.signs if sign.text not in NUMBERS_OF_LEAF]

    @property
    def said(self) -> str:
        return " ".join(sign.text for sign in self.signs)
