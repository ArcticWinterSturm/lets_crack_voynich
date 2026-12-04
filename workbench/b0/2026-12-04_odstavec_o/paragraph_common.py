"""
Shared parts of the look at the `o` between a run of `e` and `d`, paragraph by paragraph: the sign of a word, the
paragraphs of the pages with their words that carry it, the kinds of a paragraph, the `o` dealt among the words.

Reading   box.sources, the first (canonical) reading of a word: `ch` and `sh` are signs of the wheel (one unit each,
          never an `e`), a bench with a gallows is its own unit, the `a` family one unit (`am`, `aiin`, `al`), a bare
          `h` is an `e`. His reading where a page has one, ZL elsewhere; the source is printed per page.
Sign      a word carries the sign when its units hold a run of one or more `e` followed at once by `d` (value: no
          `o`) or by exactly one `o` and then `d` (value: with `o`), anywhere in the word, whatever follows the `d`.
          Not the sign: `ch` / `sh` / a bench straight before `d` with no `e` between (`chdy`, `shdy`), an `eo` not
          followed by `d` (`cheol`, `cheooky`, `okeeo`), two `o` between (`eood`). A word with more than one such
          place takes the value and the continuation of its LAST one (the one nearest the end of the word); words
          whose places disagree are counted (Mark.disagree) and listed in the counts.
Rest      what follows the `d` of the sign to the end of the word: `dy`, `dam`, `daiin`, `dal`, a bare `d` (nothing
          follows), anything else is `other`.
Kinds     of a paragraph with at least LEAST words with the sign: `o` when at most EXCEPTIONS of them are without
          the `o`, `plain` when at most EXCEPTIONS of them have it, `mixed` otherwise; `few` under LEAST.
Dealt     the values (with `o` or not) of the words with the sign dealt anew among those words inside a hand or
          inside a page, everything else in place; only the number of paragraphs of kind `o` is read from a draw.
          An orientation beside the listing, no verdict.
Beyond    for the new hypothesis only (after_e_runs): the runs of `e` of a word that are NOT a place of the sign (no
          `d` and no `o` + `d` follows), counted as followed by an `o` or not (`cheo`, `cheotey`, `okeeo` against
          `chey`, `okeey`, `shekey`).
Merged    nothing beyond the canonical reading.
"""

from __future__ import annotations

import random
import collections
from dataclasses import dataclass

from box import sources
from analysis.stranka import bifolio_page_memory

LEAST = 8
EXCEPTIONS = 1
MIXED_O = 4
DRAWS = 200
SEED = 4_12_2026
E = "e"
O = "o"
D = "d"
RESTS = {("y",): "dy", ("am",): "dam", ("aiin",): "daiin", ("al",): "dal", (): "d"}
REST_ORDER = ("dy", "dam", "daiin", "dal", "d", "other")
KIND_O = "o"
KIND_PLAIN = "plain"
KIND_MIXED = "mixed"
KIND_FEW = "few"


def sign_of(units: tuple[str, ...]) -> Mark | None:
    """The sign of a word given as units (module, Sign); None when the word does not carry it."""
    values, rest = [], ()
    at = 0
    while at < len(units):
        if units[at] != E:
            at += 1
            continue

        end = at
        while end < len(units) and units[end] == E:
            end += 1
        if units[end : end + 1] == (D,):
            values.append(False)
            rest = units[end + 1 :]
        elif units[end : end + 2] == (O, D):
            values.append(True)
            rest = units[end + 2 :]
        at = end

    if not values:
        return None
    return Mark(values[-1], RESTS.get(tuple(rest), "other"), len(set(values)) > 1)


def after_e_runs(units: tuple[str, ...]) -> tuple[int, int]:
    """The runs of `e` outside the sign (module, Beyond): how many an `o` follows, how many it does not."""
    with_o = without = 0
    at = 0
    while at < len(units):
        if units[at] != E:
            at += 1
            continue

        end = at
        while end < len(units) and units[end] == E:
            end += 1
        if units[end : end + 1] == (D,) or units[end : end + 2] == (O, D):
            pass
        elif units[end : end + 1] == (O,):
            with_o += 1
        else:
            without += 1
        at = end
    return with_o, without


def paragraphs_of(book) -> list[Paragraph]:
    """Every paragraph of every page of a text of box.sources, in the order of the book."""
    out = []
    for page in book:
        lines_before = 0
        for number, lines in enumerate(page.paragraphs):
            lines = [line for line in lines if line]
            if not lines:
                continue

            words = tuple((word, sign_of(word.readings()[0])) for line in lines for word in line)
            out.append(
                Paragraph(
                    page.name,
                    page.hand,
                    page.source.reading,
                    number,
                    len(page.paragraphs),
                    lines_before,
                    tuple(map(tuple, lines)),
                    words,
                )
            )
            lines_before += len(lines)
    return out


def kind_of(with_o: int, without: int) -> str:
    if with_o + without < LEAST:
        return KIND_FEW
    if without <= EXCEPTIONS:
        return KIND_O
    if with_o <= EXCEPTIONS:
        return KIND_PLAIN
    return KIND_MIXED


def dealt_o_paragraphs(paragraphs: list[Paragraph], inside: str, draws: int = DRAWS, seed: int = SEED) -> list[int]:
    """
    The number of paragraphs of kind `o` in every draw of the values dealt among the words with the sign inside a
    unit: `hand` or `page`.
    """
    sizes = [(getattr(paragraph, inside), len(paragraph.marks)) for paragraph in paragraphs]
    pools: dict[str, list[bool]] = collections.defaultdict(list)
    for paragraph in paragraphs:
        pools[getattr(paragraph, inside)].extend(mark.with_o for mark in paragraph.marks)

    rng = random.Random(seed)
    out = []
    for _ in range(draws):
        dealt = {unit: rng.sample(values, len(values)) for unit, values in pools.items()}
        taken: collections.Counter = collections.Counter()
        found = 0
        for unit, size in sizes:
            values = dealt[unit][taken[unit] : taken[unit] + size]
            taken[unit] += size
            with_o = sum(values)
            found += kind_of(with_o, size - with_o) == KIND_O
        out.append(found)
    return out


def binding_of(page: str) -> str:
    """Quire and bifolium of a page as ZL's page variables give them, `?` where the binding has none."""
    place = binding().get(page)
    return (
        "quire ?, bifolium ?"
        if place is None
        else f"quire {place.quire}, bifolium {place.bifolium[0]}{place.bifolium[1]}"
    )


def binding() -> dict:
    global _BINDING
    if _BINDING is None:
        _BINDING = bifolio_page_memory.bind()
    return _BINDING


_BINDING: dict | None = None


def shown(word: sources.manuscript.Word, mark: Mark | None) -> str:
    """A word as the listings show it: word[o] with the `o`, word[-] with the sign and no `o`, bare otherwise."""
    if mark is None:
        return word.written
    return f"{word.written}[{'o' if mark.with_o else '-'}]"


@dataclass(frozen=True)
class Mark:
    """The sign of one word: its value, what follows its `d`, whether the word's places disagree."""

    with_o: bool
    rest: str
    disagree: bool = False


@dataclass(frozen=True)
class Paragraph:
    page: str
    hand: str
    reading: str
    number: int
    of: int
    lines_before: int
    lines: tuple
    words: tuple

    @property
    def marks(self) -> list[Mark]:
        return [mark for _, mark in self.words if mark is not None]

    @property
    def with_o(self) -> int:
        return sum(mark.with_o for mark in self.marks)

    @property
    def without(self) -> int:
        return len(self.marks) - self.with_o

    @property
    def kind(self) -> str:
        return kind_of(self.with_o, self.without)

    def where(self) -> str:
        first, last = self.lines[0][0].locus, self.lines[-1][0].locus
        return (
            f"{first} to {last}, paragraph {self.number + 1} of {self.of}, lines {self.lines_before + 1} to"
            f" {self.lines_before + len(self.lines)} of the page"
        )

    def listed(self) -> list[str]:
        by_word = {id(word): mark for word, mark in self.words}
        return [
            f"    {line[0].locus:10} " + " ".join(shown(word, by_word[id(word)]) for word in line)
            for line in self.lines
        ]
