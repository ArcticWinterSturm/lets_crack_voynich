"""
Which words of a stretch of text does the wheel of two discs write (box.wheel.two_discs: the inner disc set on a sign
of the row and left standing for the stretch, a word copied from one spoke), at which turn of the inner disc, and
does the drawn wheel write more of them than a wheel with its items dealt? The stretches, the map of what is written
and the sums over it. Shared by disc_describe.py, disc_show.py, disc_reader.py and the tests.

Stretch   f57r: its two paragraphs. f88v: its three paragraphs. f66r: the fifteen blocks of the column (the lines
          beside each marginal word, box.sources.f66r.blocks). Hands (the reader): the paragraphs of the first
          pages of hand 2 from f75r and of hand 3 from f103r.
Word      every reading of box.sources (his reading where he read the page; `ch`, `sh` signs of the wheel, a bench
          with a tall sign one unit that no ring has), as the EVA it spells. A word is written when one of its
          readings is among the words of the table.
Map       per wheel: [dial][turn][shape][word of the text] whether the table of that standing and shape writes the
          word. Everything else is a sum over it.
Sum       for a shape and a dial, every stretch takes the turn that writes most of its words: the sum of those
          counts over the stretches (`total`). The dial is one for all stretches (it is a mark of the device), the
          turn is the stretch's own.
Nulls     matched  the same sums on wheels with the items of rings 1, 3 and 4 dealt among places of items of as
                   many signs (two_discs.Discs.dealt)
          shift    the borders of the stretches of a page moved by one random offset round the page (the sizes and
                   the order of the words kept): do the words that one turn writes lie together where the stretches
                   are?
          deal     the words of a page dealt among its stretches (sizes kept)
Merged    nothing.
"""

from __future__ import annotations

import functools
from dataclasses import dataclass

import numpy as np

from box import sources
from box.sources import f66r
from box.wheel import two_discs

SEED = 20261207
DRAWS = 20
PAGES = ("f57r", "f88v", "f66r")
NAMED = {
    "a whole+whole": two_discs.Shape("whole", "whole"),
    "b row cut": two_discs.Shape("head.row", "tail.row"),
    "b line cut (I290)": two_discs.Shape("head.without", "tail.with"),
    "c sign+tail": two_discs.Shape("sign", "tail.row"),
    "c sign+whole": two_discs.Shape("sign", "whole"),
    "outer item alone": two_discs.Shape("whole", "none"),
    "inner item alone": two_discs.Shape("none", "whole"),
}


@dataclass(frozen=True)
class Token:
    locus: str
    written: str
    readings: tuple[str, ...]
    signs: int


@dataclass(frozen=True)
class Stretch:
    name: str
    page: str
    tokens: tuple[Token, ...]


@dataclass(frozen=True)
class Text:
    """Stretches of text, their words numbered through: per word its stretch and its page."""

    stretches: tuple[Stretch, ...]

    @functools.cached_property
    def tokens(self) -> tuple[Token, ...]:
        return tuple(token for stretch in self.stretches for token in stretch.tokens)

    @functools.cached_property
    def stretch_of(self) -> np.ndarray:
        return np.array([number for number, stretch in enumerate(self.stretches) for _ in stretch.tokens])

    @functools.cached_property
    def by_reading(self) -> dict[str, np.ndarray]:
        """Per spelled reading the numbers of the words that have it."""
        found: dict[str, list[int]] = {}
        for number, token in enumerate(self.tokens):
            for reading in token.readings:
                found.setdefault(reading, []).append(number)
        return {reading: np.array(numbers) for reading, numbers in found.items()}

    def pages(self) -> list[str]:
        return list(dict.fromkeys(stretch.page for stretch in self.stretches))


def token_of(word: sources.Word) -> Token:
    readings = tuple(dict.fromkeys("".join(reading) for reading in word.readings()))
    return Token(word.locus, word.written, readings, len(word.readings()[0]))


def paragraphs(page: str) -> list[Stretch]:
    out = []
    for paragraph in sources.page(page)[0].paragraphs:
        first, last = paragraph[0][0].locus, paragraph[-1][0].locus
        name = f"{first}-{last.split('.')[1]}"
        out.append(Stretch(name, page, tuple(token_of(word) for line in paragraph for word in line)))
    return out


def column_blocks() -> list[Stretch]:
    """The fifteen blocks of f66r, each named by its marginal word and the lines beside it."""
    lines = {line[0].locus: line for line in f66r.lines()}
    out = []
    for block in f66r.blocks():
        first, last = block.lines[0], block.lines[-1]
        name = f"{first}-{last.split('.')[1]} {block.word.word.written}"
        out.append(Stretch(name, f66r.PAGE, tuple(token_of(word) for locus in block.lines for word in lines[locus])))
    return out


def tutorial() -> Text:
    """The stretches of the description: f57r and f88v by paragraphs, f66r by the blocks of the column."""
    return Text(tuple(paragraphs("f57r") + paragraphs("f88v") + column_blocks()))


def written_map(
    discs: two_discs.Discs,
    text: Text,
    shapes: list[two_discs.Shape],
    reach: int = 0,
    dials: tuple[str, ...] = two_discs.DIALS,
) -> np.ndarray:
    """[dial][turn][shape][word] whether the table writes the word (module, Map)."""
    out = np.zeros((len(dials), two_discs.PLACES, len(shapes), len(text.tokens)), dtype=bool)
    wanted = text.by_reading
    for d, dial in enumerate(dials):
        for turn in range(two_discs.PLACES):
            standing = discs.standing(turn, dial, reach)
            for s, shape in enumerate(shapes):
                for place in range(two_discs.PLACES):
                    for word in standing.words_at(place, shape):
                        if word in wanted:
                            out[d, turn, s, wanted[word]] = True
    return out


def counts(
    written: np.ndarray, stretch_of: np.ndarray, stretches: int, weights: np.ndarray | None = None
) -> np.ndarray:
    """[dial][turn][shape][stretch] the words of every stretch the table writes (with weights: their signs)."""
    onehot = np.zeros((written.shape[-1], stretches))
    onehot[np.arange(written.shape[-1]), stretch_of] = 1.0 if weights is None else weights
    return written.astype(np.float32) @ onehot.astype(np.float32)


def totals(per_stretch: np.ndarray) -> np.ndarray:
    """[dial][shape] the sum over the stretches of the most words one turn writes (module, Sum)."""
    return per_stretch.max(axis=1).sum(axis=-1)


def null_stretches(text: Text, kind: str, rng: np.random.Generator) -> np.ndarray:
    """
    The stretch of every word under a null of the borders (module, Nulls).

    Raises:
        ValueError: An unknown kind.
    """
    if kind not in ("shift", "deal"):
        raise ValueError(f"a null of the borders is shift or deal, not {kind!r}")

    out = text.stretch_of.copy()
    page_of = np.array([stretch.page for stretch in text.stretches])[text.stretch_of]
    for page in text.pages():
        mine = np.flatnonzero(page_of == page)
        if kind == "shift":
            out[mine] = np.roll(text.stretch_of[mine], int(rng.integers(1, len(mine))))
        else:
            out[mine] = text.stretch_of[mine][rng.permutation(len(mine))]
    return out


def above(value: float, nulls: np.ndarray) -> int:
    """How many of the draws the value stands strictly above."""
    return int((value > np.asarray(nulls)).sum())
