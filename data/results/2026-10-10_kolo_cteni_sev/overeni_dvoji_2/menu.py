"""
A menu of table entries of the same kind as the entries of the reading 'dvoji', and a table as a subset of it.

Every entry either strikes a part of the word (the place letter, the start, the ending of word_parts, every e)
or reads two forms as one (the free forms of the project, the classes of the reader, RemoteFox's one sign).
A table is a set of entries; key(word, table) applies them in one fixed order.

Entries   place   the paragraph letter is struck (done when the book is read; here a flag on the word)
          start   the start qo o q d y s is struck (word_parts)
          qo=o    the start qo reads as the start o (the start is kept, two of its forms are one)
          ending  the ending of word_parts is struck (the mirror of 'start': the other edge of the word)
          E       a run of e = one e
          e-off   every e is struck (the project's other cut: front piece / number of e / back piece)
          D       edy = ey at the end of the word
          Y       dy = y at the end of the word
          K       t = k, cth = ckh
          P       f = p, cfh = cph
          G       every tall sign one sign (k t p f; ckh cth cph cfh)
          B       sh = ch
          A       aiin ain aiiin air aiir ar = one sign N
          I       a run of i = one i (ain = aiin)
"""

from __future__ import annotations

import strip
import word_parts

ENTRIES = ("place", "start", "qo=o", "ending", "E", "e-off", "D", "Y", "K", "P", "G", "B", "A", "I")
READER_STRICT = frozenset(("place", "start", "E", "D", "K", "P"))
READER_USED = frozenset(("place", "start", "E", "D", "P"))
READER_LOOSE = READER_STRICT | frozenset(("B", "A", "Y"))
TALL = {"k": "K", "t": "K", "p": "K", "f": "K", "ckh": "cKh", "cth": "cKh", "cph": "cKh", "cfh": "cKh"}


def key(word: strip.Word, table: frozenset[str]) -> str:
    """
    The word under a table. `word.written` carries the place letter, `word.text` is the word without it.
    """
    signs = strip.glyphs(word.text if "place" in table else word.written)
    start, core, ending = word_parts.split(signs)
    if "start" in table:
        start = ()
    elif "qo=o" in table and start == ("q", "o"):
        start = ("o",)
    if "ending" in table:
        ending = ()
    signs = core + ending
    if "e-off" in table:
        signs = tuple(sign for sign in signs if sign != "e")
    if "E" in table:
        signs = strip.one_e(signs)
    if "D" in table:
        signs = strip.edy_as_ey(signs, "end")
    if "Y" in table:
        signs = strip.dy_as_y(signs, "end")
    if "K" in table:
        signs = strip.renamed(signs, {"t": "k", "cth": "ckh"})
    if "P" in table:
        signs = strip.renamed(signs, {"f": "p", "cfh": "cph"})
    if "G" in table:
        signs = strip.renamed(signs, TALL)
    if "B" in table:
        signs = strip.renamed(signs, {"sh": "ch"})
    if "A" in table:
        signs = strip.one_sign_n(signs)
    if "I" in table:
        signs = tuple("i" if set(sign) == {"i"} else sign for sign in signs)
    return "".join(start) + "+" + "".join(signs) if start else "".join(signs)


def tables(largest: int | None = None):
    """
    Every subset of the menu, smallest first.
    """
    from itertools import combinations

    for size in range(len(ENTRIES) + 1 if largest is None else largest + 1):
        for chosen in combinations(ENTRIES, size):
            yield frozenset(chosen)
