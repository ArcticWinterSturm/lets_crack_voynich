"""
Shared pieces of the second count of procedures 3 and 4 of the report "postupy" (key postupy_telo).

Words are tuples of glyphs (lines.GLYPHS), read raw (no free variants merged) unless a function says so.
A line of the transliteration is read twice: cut at every space (. and ,) as label_pages does, and with the
uncertain spaces (,) closed, as the pack of the leaf writes the words.

Run from data/ (imported by the other scripts of this folder).
"""

from __future__ import annotations

import re
import label_pages
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from pathlib import Path
from lines import GLYPHS
from q_marker import LOCUS
from q_marker import PAGE_VAR
from q_marker import INLINE_TAG
from q_marker import ALTERNATIVE
from q_marker import RARE_GLYPH
from q_marker import PAGE_HEADER
from q_marker import INLINE_COMMENT

SOURCE = Path("ZL3b-n.txt")
BENCHES = ("ch", "sh")
COMPOUND = ("cth", "ckh", "cph", "cfh")
GALLOWS = ("k", "t", "p", "f")
LOOPS = {"k": 1, "f": 1, "t": 2, "p": 2, "ckh": 1, "cfh": 1, "cth": 2, "cph": 2}
RING_WORDS = ("prstenec1", "prstenec3")

Word = tuple[str, ...]


def wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def glyphs(text: str) -> Word:
    return tuple(GLYPHS.findall(text))


def arcs(word: Word, bench: int = 2, compound: int | None = None) -> int:
    """
    The arcs of a word: every e is one, a bench (ch, sh) counts for `bench`, a gallows written into a bench
    (cth, ckh, cph, cfh) for `compound` (the same as a bench when not given).
    """
    inside = bench if compound is None else compound
    return sum(1 if glyph == "e" else bench if glyph in BENCHES else inside if glyph in COMPOUND else 0 for glyph in word)


def gallows_of(word: Word) -> list[str]:
    return [glyph for glyph in word if glyph in GALLOWS or glyph in COMPOUND]


def loops_of(word: Word) -> list[int]:
    return [LOOPS[glyph] for glyph in gallows_of(word)]


def raw_lines(joined: bool) -> dict[str, tuple[str, str, str, list[Word], bool]]:
    """
    Every locus of the transliteration: page, kind of locus, hand, words, and whether a paragraph opens there.
    joined closes the uncertain spaces.
    """
    out = {}
    hand, page = "?", None
    for raw in SOURCE.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            page = header.group(1)
            hand = dict(PAGE_VAR.findall(header.group(2))).get("H", "?")
            continue

        locus = LOCUS.match(raw)
        if not locus or page is None:
            continue

        text = locus.group(6)
        opens = "<%>" in text
        text = INLINE_COMMENT.sub("", text).replace("<->", ".").replace("<~>", ".")
        text = INLINE_TAG.sub("", text)
        text = ALTERNATIVE.sub(r"\1", text)
        text = RARE_GLYPH.sub("?", text).replace("{", "").replace("}", "").replace("'", "")
        if joined:
            text = text.replace(",", "")
        words = [glyphs(word) for word in re.split(r"[.,]", text) if word and "?" not in word]
        out[f"{locus.group(1)}.{locus.group(2)}"] = (page, locus.group(4) + locus.group(5), hand, words, opens)
    return out


def text_of(word: Word) -> str:
    return "".join(word)


def pages_of_hand(hand: str) -> list[str]:
    return [name for name, page in label_pages.read().items() if page.hand == hand and any(line.kind.startswith("P") for line in page.lines)]
