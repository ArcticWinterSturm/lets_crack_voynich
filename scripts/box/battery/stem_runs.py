"""
The stem of a word as a PLACE on the row of seventeen of ring 2 of f57v (its anchor), and the RUNS of neighbouring
words that share the anchor: the reading of "the scribe leaves a finger on the carrying stem and only clicks small
adjustments on the words that follow".

Anchor    the place (from 0) on the row (box.sources.wheel.row: `o l d r v x k m f/p 169v t s 170 171 y e 172`,
          `p` at the place of `f`) of one sign of the stem, by a rule written before any text is read:
            tall   the first tall sign of the stem (`t k p f`), else its first sign that is on the row
            first  its first sign on the row
            last   its last sign on the row
          `ch`, `sh`, the family of `a` and the benches are not on the row: a stem of such signs only has no
          anchor (BARE). The rules are those of the anchor and shift reader of 7 Dec 2026, moved here from its
          workbench so that a pool job can import them.
Runs      runs(anchors, longest): the words of ONE segment (a line) cut into runs of neighbours with the same
          anchor; a word with no anchor is always a run of its own; a run longer than `longest` is cut into runs of
          `longest` from its start (the finger is set anew).
Measure   same_share(segments): the share of neighbouring words inside the segments that share the anchor;
          length_shares(segments, longest): the share of WORDS standing in runs of length 1, 2, ... (uncut runs,
          `longest` and more together).
Merged    what the stem level of box.battery.edit_digits merges; `p` and `f` stand at one place.
"""

from __future__ import annotations

import functools
import itertools
from collections.abc import Sequence

import numpy as np

from box import sources
from box.battery import edit_digits

RULES = ("tall", "first", "last")
BARE = -1
PLACES = sources.wheel.ROW_PLACES


@functools.cache
def row_places() -> dict[str, int]:
    """The place (from 0) of every sign of the row of seventeen; `p` stands at the place of `f`."""
    places = {item.text: place for place, item in enumerate(sources.wheel.row()[:PLACES])}
    places["p"] = places["f"]
    return places


def anchor(stem: Sequence[str], rule: str) -> int:
    """
    The place on the row of the sign of a stem that is its anchor (module, Anchor); BARE for a stem with no sign of
    the row.

    Raises:
        ValueError: An unknown rule.
    """
    if rule not in RULES:
        raise ValueError(f"unknown anchor rule {rule!r}: one of {', '.join(RULES)}")

    places = row_places()
    on_row = [unit for unit in stem if unit in places]
    if not on_row:
        return BARE
    if rule == "last":
        return places[on_row[-1]]

    tall = [unit for unit in on_row if unit in edit_digits.TALL]
    return places[tall[0]] if rule == "tall" and tall else places[on_row[0]]


def runs(anchors: Sequence[int], longest: int | None = None) -> list[tuple[int, int]]:
    """
    The runs of one segment as (first word, one past the last word) (module, Runs).

    Raises:
        ValueError: `longest` under 1.
    """
    if longest is not None and longest < 1:
        raise ValueError(f"runs of at most {longest} words")

    out = []
    start = 0
    for at in range(1, len(anchors) + 1):
        ends = at == len(anchors) or anchors[at] != anchors[start] or anchors[at] == BARE
        if ends or (longest is not None and at - start == longest):
            out.append((start, at))
            start = at
    return out


def same_share(segments: Sequence[Sequence[int]]) -> float:
    """The share of neighbouring words inside the segments with the same anchor (two bare words do not share one)."""
    same = pairs = 0
    for anchors in segments:
        same += sum(a == b != BARE for a, b in itertools.pairwise(anchors))
        pairs += max(0, len(anchors) - 1)
    return same / max(1, pairs)


def length_shares(segments: Sequence[Sequence[int]], longest: int) -> np.ndarray:
    """Per length 1 .. `longest` (that and more together) the share of words standing in a run of that length."""
    words = np.zeros(longest)
    for anchors in segments:
        for start, end in runs(anchors):
            words[min(end - start, longest) - 1] += end - start
    return words / max(1.0, words.sum())
