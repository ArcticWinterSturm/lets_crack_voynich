"""
Shared pieces of the second count of the report 'zacatek_radku': the wheel of f57v as the project reads it,
the columns of single signs of f66r, f49v and f76r as the transliteration has them, and the text from the
corpus table.

Nothing is merged: glyphs as lines.GLYPHS cuts them (sh and ch are one glyph each, a run of i is one glyph).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <script>
"""

from __future__ import annotations

import corpus
import label_pages
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from lines import GLYPHS

RING_NAMES = ("prstenec1", "prstenec3", "prstenec4")
ROW_ORDER = ("o", "l", "d", "r", "v", "x", "k", "m", "f", "169", "t", "r?", "170", "171", "y", "c", "172")
RED = {("prstenec1", "vs"), ("prstenec1", "ar"), ("prstenec3", "yf"), ("prstenec3", "vo")}
NOT_WRITTEN = {"v", "x", "172", "vo", "169", "170", "171", "169v"}
LINE_SIGNS = ("d", "y", "s", "t", "p")
F66R_COLUMN = ("y", "o", "s", "sh", "y", "d", "o", "f", "169", "x", "air", "d", "sh", "y", "f", "f", "y", "o", "d", "s", "f", "c", "172", "x", "t", "o", "195", "l", "r", "t", "o", "x", "p", "d")
F66R_NO_LINE = (17, 24)


def glyphs(word: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(word))


def wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def ring(name: str) -> list[virtual.Standing]:
    return wheel().standing(name)


def is_word(name: str, text: str, ring4_ar_is_word: bool = False) -> bool:
    """
    A word is an item of two glyphs and more that the project does not read as a mark; a numbered sign is a mark.
    ar of ring 4 has two glyphs and stands among single signs: the wheel page lists it among the words, the
    pack of the crackers among the marks, so it is a switch.
    """
    if text[0].isdigit() or (name, text) in RED:
        return False

    if name == "prstenec4" and text == "ar":
        return ring4_ar_is_word

    return len(glyphs(text)) >= 2


def place_of(sign: str, r_place: int = 4, sign195: bool = True) -> int | None:
    """
    The place of a sign in the row of seventeen, from 1; None when the row does not have it. f and p share the
    ninth place; r is the fourth (the question mark shape) unless said otherwise; 195 is read as 172 when asked.
    """
    table = {"o": 1, "l": 2, "d": 3, "r": r_place, "v": 5, "x": 6, "k": 7, "m": 8, "f": 9, "p": 9, "169": 10, "t": 11, "192": 12, "170": 13, "171": 14, "y": 15, "c": 16, "172": 17}
    if sign == "195":
        return 17 if sign195 else None

    return table.get(sign)


def text_rows(kind: str = "P"):
    return [row for row in corpus.tokens() if row.kind == kind]


def loci(page: str) -> list[label_pages.Line]:
    return label_pages.read()[page].lines
