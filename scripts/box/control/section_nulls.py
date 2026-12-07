"""
Nulls for a text cut into SECTIONS (paragraphs, lines, pages, the blocks of f66r), for a measure that gives every
section a setting of its own: what does the cut itself carry, apart from the words and their order?

turned      the words of every parent (a page; the whole text when the sections are pages) are turned along the
            parent by one number of words, the last coming round to the first, and laid on the sections as they
            are. The sections keep their sizes and their places, every word keeps its neighbours (but for the one
            seam of the turn), gone is only which words stand in which section. The number is drawn among those that
            leave the sections least like they were: the PURITY of a turn is the share of words that sit, after it,
            in a section with the largest single group of old section-mates; a turn is drawn among those with a
            purity of at most PURE, or among the least pure ones when none is that low (a turn by a few words, or one
            that lays two equal sections on each other, is the text again and no null). A parent of one section has
            nothing to turn against and stays as it is.
dealt       the settings signs of the sections (whatever stands per section: the first word, the word in the
            margin) in a new order among the sections; the words stay.
"""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np

PURE = 0.75


def turned(parents: Sequence[Sequence[int]], rng: np.random.Generator) -> np.ndarray:
    """
    Per word of the text, in reading order, the number of the word that stands at its place after the turn (module,
    turned).

    Args:
        parents: Per parent the sizes of its sections, in reading order.
    """
    out = []
    start = 0
    for sizes in parents:
        words = int(sum(sizes))
        out.append(start + (np.arange(words) + turn_of(sizes, rng)) % max(1, words))
        start += words
    return np.concatenate(out) if out else np.zeros(0, dtype=np.int64)


def turn_of(sizes: Sequence[int], rng: np.random.Generator) -> int:
    """The number of words a parent with these sections is turned by; 0 for one section or under two words."""
    words = int(sum(sizes))
    if len(sizes) < 2 or words < 2:
        return 0
    found = np.array([purity(sizes, turn) for turn in range(1, words)])
    allowed = np.flatnonzero(found <= max(PURE, found.min() + 1e-12))
    return 1 + int(allowed[rng.integers(len(allowed))])


def purity(sizes: Sequence[int], turn: int) -> float:
    """The share of words that sit, after a turn, with the largest group of old section-mates of their section."""
    words = int(sum(sizes))
    of_word = np.repeat(np.arange(len(sizes)), sizes)
    came = of_word[(np.arange(words) + turn) % words]
    kept = 0
    for section in range(len(sizes)):
        mine = came[of_word == section]
        if len(mine):
            kept += int(np.bincount(mine).max())
    return kept / words


def dealt(count: int, rng: np.random.Generator) -> np.ndarray:
    """Per section the number of the section whose sign it takes (module, dealt)."""
    return rng.permutation(count)
