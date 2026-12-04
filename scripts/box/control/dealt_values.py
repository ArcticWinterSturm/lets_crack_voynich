"""
Nulls that deal a value among the words of one group (a stem, a body) while something about the neighbours is held.
A copy, with tests, of the nulls of workbench/b0/2026-12-04_{uprava,retez,fraze,konec,vlozene_o} for the next probes;
those scripts keep their own code (they carry the registrations of finished runs).

Words     a sequence of words in reading order: per word the key of its group and its page, line and paragraph.
          What the key is (a stem of some level, a body) is the caller's business.
Groups    `groups(words, within, held)`: per word the number of the group it is dealt in = (unit, key, what is
          held). The unit is the page, the paragraph or the line. Held, by name or as the caller's own column:
            ()                    null a   dealt within the unit, nothing held
            ("before",)           null s   the key of the word before in the line (-1 at the start of a line)
            ("after",)            null n   the key of the word after in the line (-1 at the end)
            ("before", "after")   null sn  both neighbours
            null x                two dealings of a value of two parts: the front part with ("before",), the back
                                  part with ("after",); two calls of dealt()
            ("place", seam)       the place in the line (inside / first / last / only) and the seam, where `seam`
                                  is the caller's column (the first unit of the word after, the tail of the word
                                  before): it is read from the words, not from the keys
Draws     dealt(group, rng)       per word the word of its group whose value it takes, a random order in every group
          turned(group, rng)      null c: the words of every group, in the order of the text, turned by a random
                                  number of places; batches of the value stay batches, only where they stand moves
          shifted_breaks(words, rng)   null b: nothing is dealt, the breaks of lines and paragraphs of every page
                                  are shifted along its words by a random number of words
          Every draw carries `moved`, the share of positions it moved: for a dealing the words that take the value
          of another word, for the breaks the words at which a line or a paragraph opens or stops opening.
          movable(group) is the share that could move at all (the word has another word of its group).
Not here  the lines of a page in a new order (chain_common, its null c), the words dealt over the whole text
          (phrase_common.dealt_stems), a word drawn with replacement (chain_common.drawn_source), and the stem of
          level N4 and the body themselves: the caller brings the keys.
Lesson    (I414) a value that goes with the stem AFTER is reported by a null that holds only the stem before; hold
          both neighbours before reading anything as held along the text (tests/box/test_control_dealt_values.py).

    words = dealt_values.Words.of(stems, pages, lines, paragraphs)
    group = dealt_values.groups(words, held=dealt_values.HELD["sn"])
    draw = dealt_values.dealt(group, rng)
    null_value = measure(draw.of(value)); draw.moved
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass
from collections.abc import Hashable
from collections.abc import Sequence

import numpy as np

UNITS = ("page", "paragraph", "line")
INSIDE, FIRST, LAST, ONLY = range(4)
HELD = {
    "a": (),
    "s": ("before",),
    "n": ("after",),
    "sn": ("before", "after"),
    "p": ("place",),
}


def groups(words: Words, within: str = "page", held: Sequence[str | np.ndarray] = ()) -> np.ndarray:
    """
    Per word the number of the group a null deals it in (module, Groups).

    Args:
        words: The text.
        within: The unit the value stays in: one of UNITS.
        held: What else the words of a group share: "before", "after", "place", or a column of the caller's own.

    Raises:
        ValueError: An unknown unit or name of a held column.
    """
    if within not in UNITS:
        raise ValueError(f"dealt within {within!r}: one of {', '.join(UNITS)}")

    columns = [getattr(words, within), words.key]
    for column in held:
        if isinstance(column, str):
            if column not in ("before", "after", "place"):
                raise ValueError(f"held {column!r}: before, after, place, or a column")
            columns.append(getattr(words, column))
            continue

        columns.append(numbered(np.asarray(column).tolist()))
    return numbered_rows(np.stack(columns, axis=1))


def dealt(group: np.ndarray, rng: np.random.Generator) -> Draw:
    """Per word the word of its group whose value it takes, in a random order inside every group."""
    source = np.empty(len(group), dtype=np.int64)
    source[np.argsort(group, kind="stable")] = np.lexsort((rng.random(len(group)), group))
    return Draw.of_source(source)


def turned(group: np.ndarray, rng: np.random.Generator) -> Draw:
    """The words of every group, in the order of the text, turned by a random number of places (module, null c)."""
    order = np.argsort(group, kind="stable")
    sizes = np.bincount(group)
    starts = np.concatenate([[0], np.cumsum(sizes)[:-1]])
    of_group = group[order]
    by = rng.integers(0, sizes)[of_group]
    source = np.empty(len(group), dtype=np.int64)
    source[order] = order[starts[of_group] + (np.arange(len(group)) - starts[of_group] + by) % sizes[of_group]]
    return Draw.of_source(source)


def shifted_breaks(words: Words, rng: np.random.Generator) -> Breaks:
    """
    The lines and paragraphs of the words with the breaks of every page shifted along its words (module, null b).
    A line cut by the end of the page becomes two lines.
    """
    edges = np.flatnonzero(np.concatenate([[True], words.page[1:] != words.page[:-1], [True]]))
    line, paragraph = words.line.copy(), words.paragraph.copy()
    for start, end in itertools.pairwise(edges.tolist()):
        if end - start < 2:
            continue

        by = int(rng.integers(1, end - start))
        line[start:end] = np.roll(words.line[start:end], by)
        paragraph[start:end] = np.roll(words.paragraph[start:end], by)

    new_page = words.page[1:] != words.page[:-1]
    opens = np.concatenate([[True], (line[1:] != line[:-1]) | new_page])
    turns = np.concatenate([[True], (paragraph[1:] != paragraph[:-1]) | new_page])
    was = opens_of(words.line, words.page) | opens_of(words.paragraph, words.page) << 1
    now = opens.astype(np.int64) | turns.astype(np.int64) << 1
    return Breaks(np.cumsum(opens) - 1, np.cumsum(turns) - 1, float((was != now).mean()))


def movable(group: np.ndarray) -> float:
    """The share of the words that have another word of their group to change with."""
    return float((np.bincount(group)[group] > 1).mean()) if len(group) else float("nan")


def p_value(value: float, nulls: Sequence[float]) -> float:
    return float((1 + sum(found >= value for found in nulls)) / (1 + len(nulls)))


def opens_of(segment: np.ndarray, page: np.ndarray) -> np.ndarray:
    """Per word 1 when a segment (a line, a paragraph) or a page opens at it."""
    return np.concatenate([[True], (segment[1:] != segment[:-1]) | (page[1:] != page[:-1])]).astype(np.int64)


def numbered(items: Sequence[Hashable]) -> np.ndarray:
    """Per item its number, by first occurrence."""
    seen: dict[Hashable, int] = {}
    return np.array([seen.setdefault(item, len(seen)) for item in items], dtype=np.int64)


def numbered_rows(columns: np.ndarray) -> np.ndarray:
    """Per row of a table of integers the number of its distinct row."""
    return np.unique(columns, axis=0, return_inverse=True)[1].reshape(-1).astype(np.int64)


@dataclass(frozen=True)
class Words:
    """
    A text in reading order as columns of numbers: the key of the group of every word, its page, its line and its
    paragraph (lines and paragraphs numbered through the whole text, so two pages never share one).
    """

    key: np.ndarray
    page: np.ndarray
    line: np.ndarray
    paragraph: np.ndarray

    @classmethod
    def of(
        cls,
        keys: Sequence[Hashable],
        pages: Sequence[Hashable],
        lines: Sequence[Hashable],
        paragraphs: Sequence[Hashable] | None = None,
    ) -> Words:
        """
        Args:
            keys: Per word what the value is dealt among (a stem, a body).
            pages: Per word its page.
            lines: Per word its line; the same name on two pages is two lines.
            paragraphs: Per word its paragraph; left out, the page is one paragraph.
        """
        paragraphs = [0] * len(keys) if paragraphs is None else paragraphs
        return cls(
            numbered(keys),
            numbered(pages),
            numbered(list(zip(pages, lines))),
            numbered(list(zip(pages, paragraphs))),
        )

    @property
    def first(self) -> np.ndarray:
        return opens_of(self.line, self.page).astype(bool)

    @property
    def last(self) -> np.ndarray:
        return np.concatenate([self.first[1:], [True]])

    @property
    def before(self) -> np.ndarray:
        """The key of the word before in the line, -1 at the start of a line."""
        return np.where(self.first, -1, np.concatenate([[-1], self.key[:-1]]))

    @property
    def after(self) -> np.ndarray:
        """The key of the word after in the line, -1 at the end of a line."""
        return np.where(self.last, -1, np.concatenate([self.key[1:], [-1]]))

    @property
    def place(self) -> np.ndarray:
        """INSIDE, FIRST, LAST or ONLY: where in its line the word stands."""
        return np.where(self.first & self.last, ONLY, np.where(self.first, FIRST, np.where(self.last, LAST, INSIDE)))


@dataclass(frozen=True)
class Draw:
    """One draw of a dealing: per word the word whose value it takes, and the share of words that take another's."""

    source: np.ndarray
    moved: float

    @classmethod
    def of_source(cls, source: np.ndarray) -> Draw:
        return cls(source, float((source != np.arange(len(source))).mean()) if len(source) else float("nan"))

    def of(self, values: np.ndarray) -> np.ndarray:
        """The values as the draw deals them."""
        return np.asarray(values)[self.source]

    def changed(self, values: np.ndarray) -> float:
        """The share of words whose value is another one after the draw."""
        values = np.asarray(values)
        return float((values[self.source] != values).mean()) if len(values) else float("nan")


@dataclass(frozen=True)
class Breaks:
    """
    One draw of null b: per word the number of its line and of its paragraph after the shift, and the share of
    words at which a line or a paragraph opens, or stops opening.
    """

    line: np.ndarray
    paragraph: np.ndarray
    moved: float

    def over(self, words: Words) -> Words:
        """The same words with the shifted breaks."""
        return Words(words.key, words.page, self.line, self.paragraph)
