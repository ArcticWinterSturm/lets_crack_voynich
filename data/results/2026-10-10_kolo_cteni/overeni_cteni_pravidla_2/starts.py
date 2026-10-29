"""
The table and the step of the second reading 'pravidla', as the proposal writes them.

Table: q at the start of a word is dropped, t is read as k, every other sign is one letter (any one, the
same everywhere, so it is left as it is). Step: in nine words in a row count how many begin with the same
two signs.

A sign is a glyph of lines.GLYPHS (ch, sh, a gallows set in a bench and a run of i are one sign each);
unit "eva" takes the letters of the transliteration instead. A word shorter than two signs has no start and
is alike with nothing, as in the reader's same_start.py (len(w) >= 2).
"""

from __future__ import annotations

import numpy
from lines import GLYPHS
from collections import Counter

WINDOW = 9
NEEDED = 7
TABLES = {
    "as written": (False, False),
    "q dropped": (True, False),
    "t as k": (False, True),
    "q dropped, t as k (the proposal)": (True, True),
}
PROPOSAL = "q dropped, t as k (the proposal)"


def start_of(word: str, q_dropped: bool, t_as_k: bool, unit: str = "glyph") -> str | None:
    """
    The first two signs of the word under the table, None when fewer than two signs are left.
    """
    if q_dropped and word.startswith("q"):
        word = word[1:]

    if t_as_k:
        word = word.replace("t", "k")

    signs = GLYPHS.findall(word) if unit == "glyph" else list(word)
    if len(signs) < 2:
        return None

    return signs[0] + "." + signs[1]


def starts_of(words: list[str], table: str, unit: str = "glyph") -> list[str | None]:
    q_dropped, t_as_k = TABLES[table]
    return [start_of(word, q_dropped, t_as_k, unit) for word in words]


def most_alike(starts: list[str | None]) -> tuple[int, str]:
    """
    The largest number of words that share a start, and that start.
    """
    counted = Counter(start for start in starts if start is not None)
    if not counted:
        return 0, "-"

    start, count = max(counted.items(), key=lambda pair: (pair[1], pair[0]))
    return count, start


def ids_of(starts: list[str | None], known: dict[str, int] | None = None) -> numpy.ndarray:
    """
    The starts as numbers; a word without a start gets a number of its own, so it matches nothing.
    """
    known = {} if known is None else known
    out = numpy.empty(len(starts), dtype=numpy.int64)
    for place, start in enumerate(starts):
        out[place] = -1 - place if start is None else known.setdefault(start, len(known))

    return out


def alike_in_windows(ids: numpy.ndarray, window: int = WINDOW) -> numpy.ndarray:
    """
    For every window of `window` words in a row the largest number of words with the same start.
    """
    count = len(ids) - window + 1
    if count <= 0:
        return numpy.zeros(0, dtype=numpy.int8)

    best = numpy.zeros(count, dtype=numpy.int8)
    for anchor in range(window):
        same = numpy.zeros(count, dtype=numpy.int8)
        for other in range(window):
            same += ids[other : other + count] == ids[anchor : anchor + count]
        numpy.maximum(best, same, out=best)

    return best


def places(hits: numpy.ndarray, window: int = WINDOW) -> list[int]:
    """
    The windows that hit, one for every run: a hit counts as a new place when it starts more than a window
    behind the place before it (the reader's rule, i - last > 9).
    """
    out: list[int] = []
    last = -10 * window
    for start in numpy.flatnonzero(hits):
        if start - last > window:
            last = int(start)
            out.append(last)

    return out
