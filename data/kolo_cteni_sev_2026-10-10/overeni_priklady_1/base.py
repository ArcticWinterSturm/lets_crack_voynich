"""
Shared pieces of the check of the proposal 'priklady' (rings 1 and 3 of f57v as a list of odd specimens).

Rings     Read from the pack (isolog/pack.json), not from the reader's strings. A group is a run of marks, an
          entry is a group with the words up to the next group.
Book      corpus.tokens() without f57v, words without rare or unreadable glyphs.
Counting  A word of the book four ways:
          written  a token between two spaces of either kind, as written (the reader's count)
          joined   the same, and also every run of tokens that only an uncertain space (comma) divides
          merged   free variants merged as in the seam table of the premise (t as k, f as p, sh as ch,
                   cth as ckh, cfh as cph, ii as i)
          both     merged and joined

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <script>
"""

from __future__ import annotations

import json
import corpus
import functools
import statistics
import word_parts
from pathlib import Path
from collections import Counter

PACK = Path(__file__).resolve().parent.parent.parent / "isolog" / "pack.json"
WAYS = ("written", "joined", "merged", "both")
PAGE = "f57v"
CENTRE = "otodaram oparairdly otardaly aralarar okeely ocfhor okear arkaldy olkeedal".split()
COLUMN = "rary sals qor dary ykeol saly salf fary qotesy ykaly doly saiin qokal qolsa raral".split()

Item = tuple[str, bool]
Entry = tuple[tuple[str, ...], list[str]]


@functools.lru_cache
def rings() -> dict[str, tuple[Item, ...]]:
    pack = json.loads(PACK.read_text())
    return {name: tuple((item["text"], item["kind"] == "mark") for item in pack[name]) for name in ("ring1", "ring3", "ring4")}


def entries(items: tuple[Item, ...] | list[Item]) -> list[Entry]:
    """
    A ring as entries: the marks of a group (empty for words that stand before the first group) and the words
    up to the next group.
    """
    found: list[Entry] = [((), [])]
    was_mark = False
    for text, is_mark in items:
        if is_mark and not was_mark:
            found.append(((), []))

        if is_mark:
            found[-1] = (found[-1][0] + (text,), found[-1][1])
        else:
            found[-1][1].append(text)
        was_mark = is_mark
    return [entry for entry in found if entry[0] or entry[1]]


def merge(word: str) -> str:
    if any(char.isdigit() for char in word) or "?" in word:
        return word

    return "".join(corpus.glyphs_of(word, True))


def glyphs(word: str, merged: bool = False) -> tuple[str, ...]:
    if any(char.isdigit() for char in word) or "?" in word:
        return (word,)

    return corpus.glyphs_of(word, merged)


def rest_first(word: str) -> str:
    """
    The first glyph of the word without its start, free variants merged (as the reader's shape()).
    """
    start, core, ending = word_parts.split(glyphs(word, True))
    rest = core + ending
    return rest[0] if rest else "-"


@functools.lru_cache
def runs() -> tuple[tuple[corpus.Token, ...], ...]:
    """
    The tokens of the book outside f57v as runs that only uncertain spaces divide.
    """
    found: list[list[corpus.Token]] = []
    here = None
    for token in corpus.tokens():
        if token.page == PAGE:
            continue

        if (token.page, token.locus) == here and token.before == ",":
            found[-1].append(token)
        else:
            found.append([token])
        here = (token.page, token.locus)
    return tuple(tuple(run) for run in found)


@functools.lru_cache
def counts(way: str) -> Counter:
    change = merge if way in ("merged", "both") else str
    found: Counter = Counter()
    for run in runs():
        for token in run:
            if token.noise == "-":
                found[change(token.written)] += 1

        if way in ("joined", "both") and len(run) > 1 and all(token.noise == "-" for token in run):
            found[change("".join(token.written for token in run))] += 1
    return found


def times(word: str, way: str) -> int:
    return counts(way)[merge(word) if way in ("merged", "both") else word]


def pool(kind: str, hands: str | None = None) -> list[str]:
    """
    The words of the book of one kind of locus (P text, L labels, C rings, R rays), longer than one glyph.
    """
    return [token.written for token in corpus.tokens() if token.kind in kind and token.page != PAGE and token.noise == "-" and len(glyphs(token.written)) > 1 and (hands is None or token.hand in hands)]


def summary(values: list[int]) -> str:
    if not values:
        return "(none)"

    return f"n {len(values):2}  median {statistics.median(values):6.1f}  nowhere else {sum(value == 0 for value in values):2} ({sum(value == 0 for value in values) / len(values):4.0%})  at most five {sum(value <= 5 for value in values):2}"
