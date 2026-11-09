"""
The alphabet of the wheel of f57v (canon: remotefox/remotefox_abeceda.md). The canon of today is the units
alphabet (unit_readings, below); to_wheel is the fixed conversion of the archived runs before 19 Oct 2026, kept to
reproduce them.

What to_wheel changes, glyph by glyph (a word is a tuple of glyphs as lines.GLYPHS cuts it):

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
                                  sh="s" (or "r", "d", "y") -> the bench with that sign in `order`, as the bench gallows
                                  (sh="s", "ete" -> e s e); sh=None keeps sh as one glyph, the reading of the runs
                                  before 19 Oct
    g -> m, bare c, bare h, I -> e, j -> d, b -> i n, u -> a n   readings of the canon (the careful stack of the
                                  manuscript has none of them left; the wheel's own transcription has none)
    @169; and the like  one glyph each (a numbered sign the book never writes), kept whole as one character of
                                  the private use area so that a measure that joins a word into a string and cuts
                                  it again still sees one glyph

The units alphabet (unit_readings; RemoteFox 20 Oct 2026, the brute force first, the skeleton after it), every
reading an alternative per word, as fingerprints.readings(alphabet="units") hands them to a parser:

    a word is cut into units (UNIT, as wheel_part_gate): the a family (ain, aiin, air, ar, al, am ...) is one
                       unit kept as written; any other run of i -> i
    ch, sh             signs of the wheel, one unit each as written (RemoteFox 1 Nov 2026, T139: "na kole jsou tak je
                       řešit nebudeme a nebudou to ee a tak", "ne jen tady ale i pro bruteforce a tak"; 7 Nov: "ch se
                       nemá číst jako ee"): the default. The reading before 7 Nov as switches: ch_bench reads ch as
                       e e (with bench_e also e: the two readings of the bare bench, 23 Oct 2026); sh_bench reads sh
                       as the bench with one of `sh_letters`: SH_CANON s, r, d, y (RemoteFox 26 Oct 2026) or
                       SH_LETTERS s, r, d (the reading before 26 Oct, this module's default for sh_letters)
    ckh cth cph cfh    one unit each as written (RemoteFox 9 Nov 2026: "nechci cth nadále rozkládat na ete a tak
                       podobně"): a sign of its own, which the wheel has no item for. bench_split reads it as the
                       bench with k, t, p, f in every order of `orders`, the reading before 9 Nov
    bare c             e; before a bare gallows c and the gallows are one unit as written (ct), under bench_split
                       e t | t e e | e t e | e e t (I111: a bare c is a bench begun, its profile nearest cth)
    t k p f            apart, k and t always; f -> p only with merge_pf (RemoteFox: disputable, ring 2 alternates them)
    g -> m, bare h, I -> e, j -> d, b -> i n, u -> an, a numbered sign one character as in to_wheel

Any other glyph passes through unchanged: a sign the wheel has and the book has not (v, x, q ...) is never an
error.
"""

from __future__ import annotations

import re
from collections.abc import Iterable

GLYPHS = re.compile(r"@\d+;|c[ktpf]h|ch|sh|i+|.")
UNIT = re.compile(r"@\d+;|ai*[nr]|a[lm]|c[ktpf]h|ch|sh|i+|.")
A_FAMILY = re.compile(r"ai*[nr]|a[lm]")
NUMBERED = re.compile(r"@(\d+);")
ORDERS = ("tee", "ete", "eet")
SH_LETTERS = ("s", "r", "d")
SH_CANON = ("s", "r", "d", "y")
DEFAULT_ORDER = "tee"
PRIVATE_USE = 0xE000
BENCH_GALLOWS = {"ckh": "k", "cth": "k", "cph": "p", "cfh": "p"}
GALLOWS = ("t", "k", "p", "f")
UNIT_SINGLE = {"ch": ("e", "e"), "c": ("e",), "g": ("m",), "h": ("e",), "I": ("e",), "j": ("d",), "b": ("i", "n"), "u": ("an",)}
SINGLE = {"ch": ("e", "e"), "t": ("k",), "f": ("p",), "g": ("m",), "c": ("e",), "h": ("e",), "I": ("e",), "j": ("d",), "b": ("i", "n"), "u": ("a", "n")}

Word = tuple[str, ...]
Text = list[list[list[Word]]]


def to_wheel(glyphs: Iterable[str], order: str = DEFAULT_ORDER, sh: str | None = None) -> Word:
    """The glyphs of one word in the alphabet of the wheel (see the module), the bench gallows in `order`, sh as the bench with `sh` in `order` (None: one glyph)."""
    if sh is not None and sh not in SH_CANON:
        raise ValueError(f"sh reads as a bench with one of {SH_CANON}, not {sh!r}")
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


def unit_readings(written: str, orders: Iterable[str] = ORDERS, sh_bench: bool = False, merge_pf: bool = False, rs_hook: bool = False, bench_e: bool = False, sh_letters: tuple[str, ...] = SH_LETTERS, ch_bench: bool = False, bench_split: bool = False) -> list[tuple[Word, ...]]:
    """
    A word as written (EVA) in the units alphabet (see the module): for every unit in order, or a bare c with the
    gallows after it, its readings, the canonical first.

    bench_split: a bench gallows (ckh ...) and a bare c before a gallows (ct ...) read as e + the gallows + e in
    `orders` (the bench with the letter in front first; ct also e t), the reading before 9 Nov 2026; off, each is one
    unit as written (merge_pf does not touch it).

    sh_bench, ch_bench: sh as a bench with a sign of sh_letters, ch as e e (the reading before 7 Nov 2026); off, each
    is one sign of the wheel.

    rs_hook: a bare r or s is read as either, the written one first (RemoteFox 21 Oct 2026: the transcription mixes
    up r and s often; on f66r 9 of the 14 words his reading from paper differs in are this hook, and the wheel's
    hooks are one shape to blind readers, I79). The a family (ar, air ...) keeps its r: as is not one of its signs.

    bench_e: a bare ch is read as e e or as one e, e e first (RemoteFox 23 Oct 2026; bench_reading_axis.py: the wheel
    does not tell ch as e e from ch as e, so both are alternatives of the same word; the bench as its own unit is
    weakly against and not offered). Default off: the canon for the rest of the code is unchanged.

    sh_letters: the signs a bench read for sh holds, in this order (SH_CANON adds y after s, r, d, so the readings
    of SH_LETTERS stay first and in their order).

    Raises:
        ValueError: When sh_letters holds a sign that is not one of SH_CANON, or bench_e without ch_bench.
    """
    if not sh_letters or not set(sh_letters) <= set(SH_CANON):
        raise ValueError(f"sh reads as a bench with some of {SH_CANON}, not {sh_letters!r}")
    if bench_e and not ch_bench:
        raise ValueError("bench_e reads a bare ch as e e or e, so it needs ch_bench (ch is otherwise a sign of the wheel)")
    orders = tuple(orders)
    letter = (lambda g: "p" if g == "f" else g) if merge_pf else (lambda g: g)
    units = UNIT.findall(written)
    out: list[tuple[Word, ...]] = []
    i = 0
    while i < len(units):
        unit = units[i]
        if unit == "c" and i + 1 < len(units) and units[i + 1] in GALLOWS:
            x = letter(units[i + 1])
            out.append((("e", x), *bench_with(x, orders)) if bench_split else ((unit + units[i + 1],),))
            i += 2
            continue
        if numbered := NUMBERED.fullmatch(unit):
            out.append(((chr(PRIVATE_USE + int(numbered.group(1))),),))
        elif unit in BENCH_GALLOWS:
            out.append(bench_with(letter(unit[1]), orders) if bench_split else ((unit,),))
        elif unit == "sh":
            out.append(tuple(r for x in sh_letters for r in bench_with(x, orders)) if sh_bench else (("sh",),))
        elif A_FAMILY.fullmatch(unit):
            out.append(((unit,),))
        elif unit.startswith("i") and unit.strip("i") == "":
            out.append((("i",),))
        elif unit == "ch" and not ch_bench:
            out.append((("ch",),))
        elif bench_e and unit == "ch":
            out.append((("e", "e"), ("e",)))
        elif rs_hook and unit in ("r", "s"):
            out.append(((unit,), ("s" if unit == "r" else "r",)))
        else:
            out.append((UNIT_SINGLE.get(unit, (letter(unit),)),))
        i += 1
    return out
