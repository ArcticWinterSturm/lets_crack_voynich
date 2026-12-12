"""
The stretches of the manuscript the syllable probe reads, over unit_common.manuscript (its axis `clean`).

Stretch   "hand 2" f75r .. f80v and "hand 3" f103r .. f108v (12 pages; the 1st, 3rd, ... page learning, the others
          held out), "f57r+f88v>f66r" (learning f57r and f88v, held out f66r), and "hand 2 all" / "hand 3 all":
          every page of the hand in box.sources with text of paragraphs, in the order of the book (the 1st, 3rd,
          ... learning).
Clean     `ljoint nofirst`: a word cut after `l` (I374), the first line of every paragraph out (I396).
Merged    what unit_common.manuscript says: the first reading of every word.
"""

from __future__ import annotations

import functools

import numpy as np

import pair_common as pair
import unit_common as unit
from box import sources

CLEAN = "ljoint nofirst"
WHOLE_HANDS = {"hand 2 all": "2", "hand 3 all": "3"}
STRETCHES = ("hand 2", "hand 3", "f57r+f88v>f66r", "hand 2 all", "hand 3 all")


def manuscript(stretch: str, clean: str = "") -> pair.Text:
    """
    A stretch (module, Stretch) as unit_common.manuscript reads it.

    Raises:
        KeyError: An unknown stretch.
    """
    if stretch in WHOLE_HANDS:
        unit.UNITS[stretch] = hand_pages(WHOLE_HANDS[stretch])
    return unit.manuscript(stretch, None, clean)


@functools.cache
def hand_pages(hand: str) -> tuple[str, ...]:
    return tuple(page.name for page in sources.pages(hands=hand))


def learning(text: pair.Text) -> np.ndarray:
    """Per word whether its page is a learning page."""
    return unit.learning_words(text, by_lines=False)
