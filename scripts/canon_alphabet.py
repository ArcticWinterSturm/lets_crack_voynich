"""
The alphabet of the wheel of f57v (canon: remotefox/remotefox_abeceda.md), one conversion for every text that is
held against another one: the manuscript, the cipher a wheel program writes and its null all go through
to_wheel before any measure, so that no measure compares two alphabets.

What changes, glyph by glyph (a word is a tuple of glyphs as lines.GLYPHS cuts it):

    ch                 -> e e         a bench is two e joined by a stroke
    ckh cth cph cfh    -> k e e, p e e by default (order "tee"; "ete" and "eet" on request): a bench gallows is
                          a gallows with the two e of its bench; the order inside is open in the canon, and the
                          sieve check of 16 Oct (data/sito_lavice_check_run.txt) put "tee" a hair ahead
    t -> k, f -> p     free variants, merged as the manuscript is read
    i, ii, iii, iiii   -> i       the strokes of the a family are one setting (free variant); the a family itself
                                  stays as the wheel cuts it (a, i, n / a, r / a, l ...)
    sh                 the canon (RemoteFox 19 Oct 2026) reads it as a bench with s, r or d written into it, e + X + e
                                  in any order, all nine readings as alternatives; bench_with gives them,
                                  fingerprints.readings uses them. to_wheel takes one of them for a whole text:
                                  sh="s" (or "r", "d") -> the bench with that sign in `order`, as the bench gallows
                                  (sh="s", "ete" -> e s e); sh=None keeps sh as one glyph, the reading of the runs
                                  before 19 Oct
    g -> m, bare c, bare h, I -> e, j -> d, b -> i n, u -> a n   readings of the canon (the careful stack of the
                                  manuscript has none of them left; the wheel's own transcription has none)
    @169; and the like  one glyph each (a numbered sign the book never writes), kept whole as one character of
                                  the private use area so that a measure that joins a word into a string and cuts
                                  it again still sees one glyph

Any other glyph passes through unchanged: a sign the wheel has and the book has not (v, x, q ...) is never an
error.
"""

from __future__ import annotations

import re
from collections.abc import Iterable

GLYPHS = re.compile(r"@\d+;|c[ktpf]h|ch|sh|i+|.")
NUMBERED = re.compile(r"@(\d+);")
ORDERS = ("tee", "ete", "eet")
SH_LETTERS = ("s", "r", "d")
DEFAULT_ORDER = "tee"
PRIVATE_USE = 0xE000
BENCH_GALLOWS = {"ckh": "k", "cth": "k", "cph": "p", "cfh": "p"}
SINGLE = {"ch": ("e", "e"), "t": ("k",), "f": ("p",), "g": ("m",), "c": ("e",), "h": ("e",), "I": ("e",), "j": ("d",), "b": ("i", "n"), "u": ("a", "n")}

Word = tuple[str, ...]
Text = list[list[list[Word]]]


def to_wheel(glyphs: Iterable[str], order: str = DEFAULT_ORDER, sh: str | None = None) -> Word:
    """The glyphs of one word in the alphabet of the wheel (see the module), the bench gallows in `order`, sh as the bench with `sh` in `order` (None: one glyph)."""
    if sh is not None and sh not in SH_LETTERS:
        raise ValueError(f"sh reads as a bench with one of {SH_LETTERS}, not {sh!r}")
    out: list[str] = []
    for glyph in glyphs:
        if glyph == "sh" and sh is not None:
            out.extend(bench_with(sh, (order,))[0])
        elif glyph in BENCH_GALLOWS:
            out.extend(BENCH_GALLOWS[glyph] if c == "t" else "e" for c in order)
        elif glyph in SINGLE:
            out.extend(SINGLE[glyph])
        elif glyph.startswith("i") and glyph.strip("i") == "":
            out.append("i")
        elif NUMBERED.fullmatch(glyph):
            out.append(chr(PRIVATE_USE + int(glyph[1:-1])))
        else:
            out.append(glyph)
    return tuple(out)


def bench_with(letter: str, orders: Iterable[str] = ORDERS) -> tuple[Word, ...]:
    """
    A bench with a glyph written into it (RemoteFox 19 Oct 2026): e + letter + e, the order open; one reading per
    order, `t` of the order marking the place of the letter. Bare ch (e e) is the only bench without a letter.
    """
    return tuple(tuple(letter if c == "t" else "e" for c in order) for order in orders)


def wheel_glyphs(written: str, order: str = DEFAULT_ORDER, sh: str | None = None) -> Word:
    """A word as written (EVA, numbered signs as @169;) cut into glyphs and converted."""
    return to_wheel(GLYPHS.findall(written), order, sh)


def text_to_wheel(text: Text, order: str = DEFAULT_ORDER, sh: str | None = None) -> Text:
    """Paragraphs of lines of words, every word converted, the shape kept."""
    return [[[to_wheel(w, order, sh) for w in line] for line in paragraph] for paragraph in text]
