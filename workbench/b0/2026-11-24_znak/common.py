"""
Shared pieces of the probes of 24 Nov (S8, S9, S13): the manuscript through box.sources read in two ways, the row
of seventeen with its written and unwritten places, and the sets of text the probes report on.

Readings (an axis of every probe):
    canon   the units of box.sources as they are (`ch`, `sh` signs of the wheel, a bench `cth` one unit, the family
            `a` one unit).
    ee      `ch` = `e e`, a bench `cXh` = `X e e`, a bare `cX` = `X e` (I215: a high sign in the bench behaves as the
            high sign with `e` after it; I173: the bench stands at the start of the run of `e`); `sh` stays a unit.

Place 16 of the row (an axis): "e" (his reading: `e` is the sign of place 16, written by the text) or "c" (ZL and
his own words of 26 Oct: "co jsem normalizoval jako `e`, je znak `c`"; then place 16 is a sign the text never
writes alone, and `e` is not on the row).
"""

from __future__ import annotations

import functools
from dataclasses import dataclass

from box import sources

ROW = ("o", "l", "d", "r", "v", "x", "k", "m", "fp", "169v", "t", "s", "170", "171", "y", "16", "172")
WRITTEN = frozenset({"o", "l", "d", "r", "k", "m", "fp", "t", "s", "y"})
READINGS = ("canon", "ee")
PLACE16 = ("e", "c")
BENCHES = {"cth": "t", "ckh": "k", "cph": "p", "cfh": "f"}
BARE_C = {"ct": "t", "ck": "k", "cp": "p", "cf": "f"}


def sign_of(unit: str) -> str | None:
    """The sign of the row a unit of the text writes (`f` and `p` one place), None for a unit off the row."""
    if unit in ("f", "p"):
        return "fp"
    if unit == "e":
        return "16"
    if unit in ROW:
        return unit
    return None


def written(place16: str) -> frozenset[str]:
    return WRITTEN | {"16"} if place16 == "e" else WRITTEN


BENCH_FORMS = {"X": ("X",), "Xe": ("X", "e"), "eXe": ("e", "X", "e")}


def bench_as(units: tuple[str, ...], form: str) -> tuple[str, ...]:
    """A bench `cXh` (and a bare `cX`) written as the form of its hand: X, X e, or e X e (bench_choice, Doplnek 2)."""
    out: list[str] = []
    for unit in units:
        gallows = BENCHES.get(unit) or BARE_C.get(unit)
        out += [gallows if x == "X" else x for x in BENCH_FORMS[form]] if gallows else [unit]
    return tuple(out)


def read(units: tuple[str, ...], reading: str) -> tuple[str, ...]:
    if reading == "canon":
        return units

    out: list[str] = []
    for unit in units:
        if unit == "ch":
            out += ["e", "e"]
        elif unit in BENCHES:
            out += [BENCHES[unit], "e", "e"]
        elif unit in BARE_C:
            out += [BARE_C[unit], "e"]
        else:
            out.append(unit)
    return tuple(out)


@dataclass(frozen=True)
class Word:
    units: tuple[str, ...]
    written: str
    page: str
    locus: str


@dataclass(frozen=True)
class TextSet:
    name: str
    lines: tuple[tuple[Word, ...], ...]
    source: str

    def words(self) -> list[Word]:
        return [w for line in self.lines for w in line]


TEXT_SETS = ("his pages", "ZL A", "ZL B", "ZL hand 1", "ZL hand 2", "ZL hand 3", "ZL hand 4", "ZL hand 5")
HALVES = {"ZL A odd pages": 0, "ZL A even pages": 1}
A_HANDS = {"ZL A hand 1": "1", "ZL A other hands": ""}
LANGUAGE_HANDS = {"ZL B hand 3": ("B", "3")}


@functools.cache
def text_set(name: str, reading: str) -> TextSet:
    """One set of text in a reading: his pages in his reading, or ZL by language or hand (paragraph text)."""
    if " | bench " in name:
        base, form = name.split(" | bench ")
        found = text_set(base, reading)
        lines = tuple(tuple(Word(bench_as(w.units, form), w.written, w.page, w.locus) for w in line) for line in found.lines)
        return TextSet(name, lines, found.source)

    if name == "his pages":
        text = sources.pages(only=frozenset(sources.read_pages()))
    elif name in HALVES:
        order = [page.name for page in sources.pages("zl", language="A")]
        text = sources.pages("zl", language="A", only=frozenset(order[HALVES[name] :: 2]))
    elif name in A_HANDS:
        hands = A_HANDS[name] or "".join(sorted({page.hand for page in sources.pages("zl", language="A")} - {"1"}))
        text = sources.pages("zl", language="A", hands=hands)
    elif name in LANGUAGE_HANDS:
        language, hands = LANGUAGE_HANDS[name]
        text = sources.pages("zl", language=language, hands=hands)
    elif name.startswith("ZL hand "):
        text = sources.pages("zl", hands=name.removeprefix("ZL hand "))
    elif name.startswith("ZL "):
        text = sources.pages("zl", language=name.removeprefix("ZL "))
    else:
        raise ValueError(f"unknown text set {name!r}")

    lines = tuple(tuple(Word(read(w.readings()[0], reading), w.written, w.page, w.locus) for w in line) for line in text.lines())
    return TextSet(name, lines, sources.banner(text))
