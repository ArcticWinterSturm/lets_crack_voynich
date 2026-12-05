"""
A SIEVE: is only a subset of the words read, the rest being steps that guide the scribe? This is an axis AGAINST the
standing assumption of the project that the cipher has no filler; it is built as a knowingly different axis. The
filters, the filtered stream, its nulls and its planted texts. The reader, the split by pages and the battery are
homofon_common's. Shared by sieve_run.py, sieve_show.py and test_sieve_common.py.

Filters   each alone, on the first reading of box.sources:
            qo       the word starts with `q o`
            gallows  the word has a tall sign `k t p f` (a bench with a tall sign is another unit and does not
                     count); the first word of a paragraph that starts with a tall sign is judged without it
            bench    the word has `ch`, `sh`, `cth`, `ckh`, `cph` or `cfh`
            dy       the word ends on `d y`
            after    the word stands in its line right after `daiin`, `dal`, `ol`, `ar` or `aiin`
          A filter is a set of word types and a mode: "is" (the word's type is in the set) or "after" (the type of
          the word before it in the line is).
Stream    the chosen words in order, line by line and page by page; a line with none is gone. The reader of
          homofon_common reads it as a text: classes are the K most frequent among the chosen words of the
          learning pages.
Nulls     each read anew by the same reader and battery:
            order    the same subset, the chosen words of every line in a new order among themselves
            subset   another subset picked by nothing: a random set of types with as many types and the same
                     profile of counts as the filter's set (box.control.line_nulls.subset_like), in the same mode.
                     It holds the number of types, their frequencies and (as near as whole types allow) the number
                     of tokens, so a filter does not win by picking fewer or more frequent types.
Plant     the held-out text written only into the chosen words (homofon_common.planted on the filtered stream, put
          back into the text), every other word as the manuscript has it. Mode "after": a chosen word that is
          itself one of the five stays as the manuscript has it (changing it would move what is chosen after it)
          and is read as noise.
"""

from __future__ import annotations

import collections
from dataclasses import dataclass

import numpy as np

import homofon_common as homofon
from box import sources
from box.control import line_nulls

Units = tuple[str, ...]
TALL = ("k", "t", "p", "f")
BENCHES = ("ch", "sh", "cth", "ckh", "cph", "cfh")
AFTER = (("d", "aiin"), ("d", "al"), ("o", "l"), ("ar",), ("aiin",))
FILTERS = ("qo", "gallows", "bench", "dy", "after")
Mask = tuple[tuple[tuple[bool, ...], ...], ...]


@dataclass(frozen=True)
class Marked:
    """A text and, per word, whether it opens a paragraph."""

    text: homofon.Text
    opens: Mask


@dataclass(frozen=True)
class Filter:
    name: str
    mode: str
    types: frozenset


def marked(unit: str, pages: int | None = None) -> Marked:
    """A unit of the manuscript as homofon_common.manuscript reads it, with the words that open a paragraph."""
    text = homofon.manuscript(unit, pages)
    opens = []
    for page in text.pages:
        first = {paragraph[0][0].locus for paragraph in sources.page(page.name)[0].paragraphs if paragraph and paragraph[0]}
        opens.append(tuple(tuple(at == 0 and line[0].locus in first for at in range(len(line))) for line in page.lines))
    return Marked(text, tuple(opens))


def holds(name: str, units: Units) -> bool:
    """
    Whether a word type passes a filter of mode "is".

    Raises:
        ValueError: An unknown filter, or `after`, which is not a feature of the word itself.
    """
    if name == "qo":
        return units[:2] == ("q", "o")
    if name == "gallows":
        return any(unit in TALL for unit in units)
    if name == "bench":
        return any(unit in BENCHES for unit in units)
    if name == "dy":
        return units[-2:] == ("d", "y")
    raise ValueError(f"unknown filter {name!r}: one of {', '.join(FILTERS)}")


def filter_of(name: str, text: homofon.Text) -> Filter:
    if name == "after":
        return Filter(name, "after", frozenset(AFTER))
    return Filter(name, "is", frozenset(token.units for token in text.tokens() if holds(name, token.units)))


def judged_units(token: homofon.Token, opens: bool, name: str) -> Units:
    if name == "gallows" and opens and len(token.units) > 1 and token.units[0] in TALL:
        return token.units[1:]
    return token.units


def chosen(marks: Marked, found: Filter) -> Mask:
    """Per word whether the filter reads it (module, Filters)."""
    out = []
    for page, opens in zip(marks.text.pages, marks.opens):
        lines = []
        for line, first in zip(page.lines, opens):
            if found.mode == "after":
                lines.append(tuple(at > 0 and line[at - 1].units in found.types for at in range(len(line))))
            elif found.name == "gallows":
                lines.append(tuple(holds("gallows", judged_units(token, opened, "gallows")) for token, opened in zip(line, first)))
            else:
                lines.append(tuple(token.units in found.types for token in line))
        out.append(tuple(lines))
    return tuple(out)


def stream(text: homofon.Text, mask: Mask) -> homofon.Text:
    """The chosen words as a text (module, Stream)."""
    pages = []
    for page, page_mask in zip(text.pages, mask):
        lines = [tuple(token for token, keep in zip(line, flags) if keep) for line, flags in zip(page.lines, page_mask)]
        pages.append(homofon.Page(page.name, tuple(line for line in lines if line)))
    return homofon.Text(text.name, tuple(pages))


def order_null(text: homofon.Labelled, rng: np.random.Generator) -> tuple[homofon.Labelled, float]:
    """The words of every line of a stream in a new order; with it the share of words that stand elsewhere."""
    pages, moved, total = [], 0, 0
    for labels, types in zip(text.labels, text.types):
        page = []
        for a, b in zip(labels, types):
            order = rng.permutation(len(a))
            moved += int(sum(a[k] != a[at] for at, k in enumerate(order)))
            total += len(a)
            page.append([(a[k], b[k]) for k in order])
        pages.append(page)
    return homofon.relaid(pages), moved / max(1, total)


def subset_null(marks: Marked, found: Filter, rng: np.random.Generator) -> Filter:
    """A filter of the same mode over a random set of types shaped like the filter's (module, Nulls)."""
    types = [token.units for token in marks.text.tokens()]
    picked = line_nulls.subset_like(types, [kind in found.types for kind in types], rng)
    return Filter(f"{found.name} null", found.mode, frozenset(picked))


def planted(marks: Marked, found: Filter, axis: homofon.Axis, language: str, form: str, errors: float, seed: int) -> tuple[Marked, dict]:
    """
    A held-out text written into the chosen words only (module, Plant).

    Returns:
        The text with the same paragraphs, and the letter of every class of the plant.
    """
    mask = chosen(marks, found)
    if found.mode == "after":
        mask = tuple(
            tuple(tuple(keep and token.units not in found.types for token, keep in zip(line, flags)) for line, flags in zip(page.lines, page_mask))
            for page, page_mask in zip(marks.text.pages, mask)
        )
    plant = homofon.planted(stream(marks.text, mask), axis, language, form, errors, seed)
    written = iter(plant.text.tokens())
    pages = []
    for page, page_mask in zip(marks.text.pages, mask):
        lines = [tuple(next(written) if keep else token for token, keep in zip(line, flags)) for line, flags in zip(page.lines, page_mask)]
        pages.append(homofon.Page(page.name, tuple(lines)))
    return Marked(homofon.Text(f"sieve {found.name} {plant.text.name}", tuple(pages)), marks.opens), plant.truth


def sizes(marks: Marked, found: Filter) -> dict[str, int]:
    """Words, chosen words and their types."""
    picked = stream(marks.text, chosen(marks, found)).tokens()
    return {"words": len(marks.text.tokens()), "chosen": len(picked), "types": len(collections.Counter(token.units for token in picked))}
