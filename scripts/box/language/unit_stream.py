"""
The manuscript as a stream of units of the wheel's alphabet (unit_stream, alphabet_words), the plain text in chunks
of a language (plain_chunks) and the wheel of the sieve (wheel). Taken verbatim from sieve_grammar.py (the sieve of
machines, floors 1 and 2, archived) in phase 1b of the refactor.
"""

from __future__ import annotations

import re
import random
import unicodedata
from box.sources import ring_table
from box.language import canonical_units
from box.wheel import programs
from pathlib import Path
from collections import Counter

PERIOD = Path("period")
LANGUAGE_CHARS = 400_000
FOLD = {"v": "u", "w": "u", "j": "i", "y": "i", "k": "c", "z": "s", "x": "s"}
FOLD_LETTERS = 19
MERGES = (("h", ""), ("q", "c"), ("g", "c"), ("f", "p"), ("b", "p"), ("d", "t"), ("m", "n"), ("l", "r"), ("o", "u"))
SPAN = re.compile(r"(fw|bw)([123x])(stop|run|fit)?")
SYLLABLE = re.compile(r"[^aeiou]*[aeiou]+(?:[^aeiou]+$)?")
Word = tuple[str, ...]
_UNITS: dict[str, Word] = {}
BENCH = "sign"


def units_of(text: str) -> Word:
    if text not in _UNITS:
        _UNITS[text] = canonical_units.canonical_units(text, BENCH)
    return _UNITS[text]


def span_of(mode: str) -> tuple[str, int | None, str] | None:
    """'fw2run' -> ('fw', 2, 'run'); 'bwx' -> ('bw', None, 'stop'); an output mode that is not a span -> None."""
    m = SPAN.fullmatch(mode)
    if m is None:
        return None
    direction, n, end = m.groups()
    return direction, None if n == "x" else int(n), end or "stop"


class UnitStream:
    """
    The units of one ring in the ring's order (the order of its items, each read left to right), with the item and
    the angle of every unit: the item's arc split evenly among its units (glyph widths are not in the data). Under
    the bench reading in force (units_of).
    """

    def __init__(self, wheel: programs.Wheel, ring: int) -> None:
        self.units: list[str] = []
        self.item: list[int] = []
        self.angle: list[float] = []
        self.lo: list[int] = []
        self.hi: list[int] = []
        self.at: dict[tuple[int, int], int] = {}
        for i, (text, s, e) in enumerate(wheel.rings[ring]):
            units = units_of(text)
            start, arc = len(self.units), (e - s) % 360
            for j, u in enumerate(units):
                self.at[i, j] = len(self.units)
                self.units.append(u)
                self.item.append(i)
                self.angle.append((s + arc * (j + 0.5) / len(units)) % 360)
                self.lo.append(start)
                self.hi.append(start + len(units))
        self.near: dict[float, int] = {}

    def angle_of(self, i: int, j: int) -> float:
        return self.angle[self.at[i, j]]

    def nearest(self, angle: float) -> int:
        key = round(angle, 9)
        if key not in self.near:
            self.near[key] = min(range(len(self.units)), key=lambda k: min((angle - self.angle[k]) % 360, (self.angle[k] - angle) % 360))
        return self.near[key]

    def take(self, k: int, mode: str) -> Word | None:
        """
        From unit k: forward (fw) the unit and the ones after it, backward (bw) the ones before it and the unit, in
        the ring's order; n units, or x = to the end (from the start) of its item. At the item's end: stop writes
        what the item holds, run goes on into the next item of the ring (round the ring), fit writes nothing when
        the item holds fewer than n (the scribe takes another item of the cell).
        """
        direction, n, end = span_of(mode)
        lo, hi = self.lo[k], self.hi[k]
        if n is None:
            return tuple(self.units[k:hi]) if direction == "fw" else tuple(self.units[lo : k + 1])
        if end == "run":
            first = k if direction == "fw" else k - n + 1
            return tuple(self.units[(first + t) % len(self.units)] for t in range(n))
        got = self.units[k : min(hi, k + n)] if direction == "fw" else self.units[max(lo, k - n + 1) : k + 1]
        if len(got) < n and end == "fit":
            return None
        return tuple(got)


def unit_stream(wheel: programs.Wheel, ring: int) -> UnitStream:
    streams = wheel.__dict__.setdefault("_unit_streams", {})
    key = (BENCH, ring)
    if key not in streams:
        streams[key] = UnitStream(wheel, ring)
    return streams[key]


def fold_letters(text: str) -> list[str]:
    text = unicodedata.normalize("NFKD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    words = re.findall(r"[a-z]+", text)
    return ["".join(FOLD.get(c, c) for c in w) for w in words]


_LANG: dict[str, list[str]] = {}


def language_words(group: str) -> list[str]:
    if group not in _LANG:
        chars = 0
        words: list[str] = []
        for path in sorted(PERIOD.glob(f"{group}_*.txt")):
            text = path.read_text(errors="ignore")[: LANGUAGE_CHARS - chars]
            words.extend(fold_letters(text))
            chars += len(text)
            if chars >= LANGUAGE_CHARS:
                break
        _LANG[group] = [w for w in words if w]
    return _LANG[group]


_REDUCED: dict[tuple[str, str], list[str]] = {}


def alphabet_words(group: str, alphabet: str = "fold") -> list[str]:
    """
    language_words in the alphabet `alphabet` ('fold', 'merge<n>', 'drop<n>'); fold is language_words itself (the
    same list object). A word left without letters is left out.
    """
    if alphabet == "fold":
        return language_words(group)
    if (group, alphabet) not in _REDUCED:
        mode, n = re.fullmatch(r"(merge|drop)(\d+)", alphabet).groups()
        words = language_words(group)
        if mode == "merge":
            table = str.maketrans(dict(MERGES[: FOLD_LETTERS - int(n)]))
        else:
            ranked = [c for c, _ in Counter("".join(words[:20000])).most_common()]
            table = str.maketrans({c: "" for c in ranked[int(n) :]})
        _REDUCED[group, alphabet] = [x for x in (w.translate(table) for w in words) if x]
    return _REDUCED[group, alphabet]


def plain_chunks(group: str, unit: str, rng: random.Random, alphabet: str = "fold"):
    words = alphabet_words(group, alphabet)
    i = rng.randrange(len(words))
    while True:
        w = words[i % len(words)]
        i += 1
        if unit == "word":
            yield w
        elif unit == "syllable":
            yield from SYLLABLE.findall(w) or [w]
        elif unit == "letter":
            yield from w
        else:
            j = 0
            while j < len(w):
                g = rng.choices((1, 2, 3), (0.4, 0.4, 0.2))[0]
                yield w[j : j + g]
                j += g


_WHEEL: programs.Wheel | None = None


def wheel() -> programs.Wheel:
    global _WHEEL
    if _WHEEL is None:
        _WHEEL = programs.Wheel(ring_table.load_rings())
    return _WHEEL
