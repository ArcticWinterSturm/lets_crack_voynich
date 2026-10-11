"""
Shared by the scripts of the second count of the report 'pocty': the wheel of f57v as the project reads it
and the count of curves of a word.

A word is a tuple of glyphs (lines.GLYPHS). Curves: e is one, a bench (ch, sh) is BENCH curves (2 in the
report); a tall sign written into a bench (cth, ckh, cph, cfh) is counted as a bench only when asked.
Nothing is merged.
"""

from __future__ import annotations

import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from lines import GLYPHS
from dataclasses import dataclass

BENCHES = ("ch", "sh")
INSET = ("cth", "ckh", "cph", "cfh")
TALL = ("k", "t", "p", "f")
RINGS = ("prstenec1", "prstenec3", "prstenec4")
MARKS_OF_TWO = ("vs", "ar", "yf", "vo")
WORD_RINGS = {"prstenec4": ("aiin", "ar", "dar", "teodar", "otodal", "sheky", "oteeody")}

Word = tuple[str, ...]


def glyphs(text: str) -> Word:
    return tuple(GLYPHS.findall(text))


def curves(word: Word, bench: int = 2, inset: int = 0) -> int:
    return sum(1 if g == "e" else bench if g in BENCHES else inset if g in INSET else 0 for g in word)


def run_of_e(word: Word) -> int:
    """
    The longest run of e in the word.
    """
    best = now = 0
    for glyph in word:
        now = now + 1 if glyph == "e" else 0
        best = max(best, now)
    return best


def tall_of(word: Word) -> str:
    """
    The first tall sign of the word, inset ones by their tall sign; '' when there is none.
    """
    for glyph in word:
        if glyph in TALL:
            return glyph

        if glyph in INSET:
            return glyph[1]

    return ""


def wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def items_of(name: str, turned: float = 0.0) -> list[Item]:
    """
    The items of a ring in the order drawn, each told whether it is a word or a mark.
    """
    out = []
    for place, standing in enumerate(wheel().standing(name)):
        text = standing.text
        if name == "prstenec4":
            word = text in WORD_RINGS[name]
        else:
            word = len(glyphs(text)) > 1 and text not in MARKS_OF_TWO and not text[0].isdigit()
        out.append(Item(name, place, text, (standing.start + turned) % 360, (standing.end + turned) % 360, word, standing.doubted))
    return out


def apart(one: float, other: float) -> float:
    return abs((one - other + 180) % 360 - 180)


@dataclass(frozen=True)
class Item:
    ring: str
    place: int
    text: str
    start: float
    end: float
    word: bool
    doubted: bool = False

    @property
    def middle(self) -> float:
        return (self.start + (self.end - self.start) % 360 / 2) % 360

    @property
    def glyphs(self) -> Word:
        return glyphs(self.text)

    def covers(self, angle: float, reach: float = 0.0) -> bool:
        return (angle - self.start + reach) % 360 <= (self.end - self.start) % 360 + 2 * reach
