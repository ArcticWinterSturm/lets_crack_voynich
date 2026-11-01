"""
A paragraph of a page as the reading back sees it, and its null.

The text is box.sources' (his reading of f58r, read by him from the scan: READ_BY_REMOTEFOX), every
word with every reading (word.readings(): the alternatives he wrote, `{e[s|r|d]e}`, `{r|s}`, `{a|o}` ..., and the
canon's: `sh` a bench of s, r, d or y in three orders, `ch` = `e e`), on its lines.

An atom is one place of a word with its alternatives (word.units: `ch` -> (e e), `sh` -> 12 readings, `{r|s}` -> 2);
a word written in variants that cut it differently (word.alternatives > 1) is one atom of all its readings. The null
deals the paragraph's atoms among its words, every word keeping its number of atoms, so it keeps the paragraph's units
and their freedom of reading, the number and lengths of the words and the lines, and loses what the order says.
"""

from __future__ import annotations

import random
import itertools

from box import sources
from box.wheel import readback

Atom = tuple[tuple[str, ...], ...]


def words(page: str, paragraph: int) -> list[list[sources.Word]]:
    """The lines of the paragraph (from 0) as box.sources words; the first page of that name."""
    return sources.page(page)[0].paragraphs[paragraph]


def text_page(lines: list[list[sources.Word]]) -> readback.Page:
    return page_of([[frozenset(word.readings()) for word in line] for line in lines])


def page_of(lines: list[list[frozenset]]) -> readback.Page:
    """A page of lines of words (each the set of its readings), without a column of signs."""
    return readback.Page(lines, list(range(len(lines))), [""] * len(lines), [])


def atoms_of(word: sources.Word) -> list[Atom]:
    if len(word.alternatives) > 1:
        return [tuple(sorted(word.readings()))]
    return [tuple(atom) for atom in word.units]


def null_page(lines: list[list[sources.Word]], rng: random.Random) -> readback.Page:
    """The paragraph's atoms dealt among its words (module docstring)."""
    shape = [[len(atoms_of(word)) for word in line] for line in lines]
    pool = [atom for line in lines for word in line for atom in atoms_of(word)]
    rng.shuffle(pool)
    out, at = [], 0
    for line in shape:
        row = []
        for n in line:
            row.append(readings_of(pool[at : at + n]))
            at += n
        out.append(row)
    return page_of(out)


def readings_of(atoms: list[Atom]) -> frozenset:
    return frozenset(tuple(itertools.chain.from_iterable(choice)) for choice in itertools.product(*atoms))


def describe(lines: list[list[sources.Word]]) -> str:
    n_words = sum(len(line) for line in lines)
    many = sum(len(word.readings()) > 1 for line in lines for word in line)
    return f"{len(lines)} lines, {n_words} words, {many} of them with more than one reading"
