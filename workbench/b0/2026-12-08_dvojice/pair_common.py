"""
Readers of "a word carries TWO letters of one alphabet of seventeen: the first sits in the choice of the stem, the
second in the choice of the adjustment, and the plain text is the interleaved stream L1(w1) L2(w1) L1(w2) L2(w2) ...".
The hypothesis is an outside reader's of 8 Dec 2026, not RemoteFox's. The texts, the ways to cut a word in two, the
readers, the nulls, the planted texts and the end through the battery. Shared by pair_run.py, pair_show.py and the
tests.

Word      the first reading of box.sources (`ch`, `sh` signs of the wheel, a bench with a tall sign one unit).
          Axis `cut`: the first word of a paragraph that opens with a tall sign (`t k p f`) is read without that sign
          (the sign is taken for a setting, not for text); a word that was that sign alone carries nothing.
          Axis `merge`: a word that ends on `e o d y` is read without that `o` (homofon_common.without_inserted_o):
          `-eody` and `-edy` are one class.
Split     how a word is cut into a first half (the side of the stem) and a second half (the side of the adjustment):
            stem     the stem N4 | the whole edit (prefix, number of `e`, ending) of box.battery.edit_digits
            head_p1  prefix + head | the run of `e` and the ending (edit_digits.split_prefix, split_ending)
            head_p2  head | prefix, the run of `e` and the ending
            mask     the longest of STEMS the word begins with | an end that the mask over `e e o d y` writes (at
                     least one sign kept) or one sign of the family of `a` (the rule of
                     workbench/b0/2026-12-08_qok/qok_mask.py, copied so that a pool job can import it; a test holds
                     it to the original). A word with no such stem or another end is NOT DECOMPOSED: it is unread
                     and breaks the chain, and its share is in every row.
Family A  two free maps, class of the first half -> letter and class of the second half -> letter, both many to one,
          searched together on the interleaved stream of the learning pages (box.battery.many_to_one_groups: the
          channel of homophones per half; its staged search: the frequent classes first, with a hot start).
          Axis `order`: "12" = L1 then L2, "21" = L2 then L1.
Family B  the anchor of the stem on the row of seventeen of ring 2 (box.battery.stem_runs, rules tall / first /
          last, taken on the stem N4 without the `y` that stands for its ending): L1 = alphabet[pos],
          L2 = alphabet[(pos + delta(edit)) mod 17]. A stem with no sign of the row (`ch`, `sh`, the family of `a`,
          a bench) has a searched place OF ITS OWN (it does not fall to the `y` of the ending). The shift of every
          edit, those places and the order of the alphabet are searched (box.battery.additive_key, the places of the
          row given; its first stage, free letters of the classes, by the staged search of family A: wheel_search).
          Split `stem` always.
One letter  the readers the hypothesis calls blind, for the cross check only: S = class of the first half -> letter,
          E = class of the second half -> letter (many_to_one), K = alphabet[(pos + delta(edit)) mod 17] (the anchor
          and shift reader of 7 Dec 2026, anchors from the wheel, a bare stem a searched place of its own).
Split     pages alternately: the key is searched on the 1st, 3rd, ... page, the 2nd, 4th, ... are read with it; a
          half whose class the learning pages did not have is UNREAD.
Battery   the held-out letters as decrypt.Reading (a section per page, a letter a word of one place, an unread one a
          slip), decrypt.solve(shifts=False), decrypt.segment: C = Latin bits per letter, E = the share of letters
          inside dictionary forms of three letters and more. `order` (trigram minus unigram on the held-out
          letters) is the reader's own value, never the verdict.
Nulls     each through the same reader and battery, searched anew:
            line      the words of every line in a new order, the first and the last word in place
            adjust    the second halves dealt among the words with the same first half within the page: both maps
                      and every stem stay, gone is which adjustment stands at which word
            halves    the second halves moved on by one decomposed word within the page: the second half of word i
                      is read with the first half of word i + 1. Both maps and both streams of halves stay in their
                      order, only the pairing goes
            r2_order  family B: the text as it is, read with the seventeen places of the row in a random order
Plant     a text of a language written by the rule of an axis on a manuscript text with the manuscript's OWN words:
          a key of the axis' kind is fitted so that the words of every pair of letters come near the language's
          share of that pair (balanced); the plain text is taken two letters at a time and each pair is written by a
          word of the text whose halves carry it, drawn by count. A pair no word carries is skipped (`skipped`).
          The scribe's knobs (anchor_common.Writer) are set to the manuscript's shares of neighbours of the same
          word class and of the same first half. Writer K: one letter per word (the cross check). errors > 0: that
          share of local slips, half a wrong word, half two neighbours of a line swapped. profile() says how far a
          plant is from the manuscript, with the bits of the second half given the first.
Merged    what the split says and the axes `cut` and `merge`; nothing else.
"""

from __future__ import annotations

import functools
import itertools
import collections
from dataclasses import dataclass
from collections.abc import Hashable

import numpy as np

import spoj_text
import spoj_common as spoj
import anchor_common as anchor
import homofon_common as homofon
from box import sources
from box.battery import stem_runs
from box.battery import edit_digits
from box.battery import many_to_one
from box.battery import additive_key
from box.battery import many_to_one_groups
from box.control import streams
from box.control import line_nulls
from box.control import dealt_values
from box.plaintext import folded17

SEED = 20261208
DRAWS = 20
LETTERS = folded17.SIZE
UNITS = {
    "hand 2": spoj_text.UNITS["hand 2"],
    "hand 3": spoj_text.UNITS["hand 3"],
    "f66r+f57r": ("f66r", "f57r"),
    "f66r+f57r+f88v": ("f66r", "f57r", "f88v"),
}
SPLITS = ("stem", "head_p1", "head_p2", "mask")
ORDERS = ("12", "21")
PAIRED = ("A", "B")
SINGLE = ("S", "E", "K")
NULLS = {
    "A": ("line", "adjust", "halves"),
    "B": ("line", "adjust", "halves", "r2_order"),
    "S": ("line",),
    "E": ("line",),
    "K": ("line",),
}
PLACES = stem_runs.PLACES
ZERO_PARAM = PLACES
WEAK_BITS = 2.5
MASKED = ("e", "e", "o", "d", "y")
A_FAMILY = ("aiin", "ain", "al", "ar", "am", "air")
STEMS = tuple(
    tuple(stem.split())
    for stem in (
        "q o k", "q o t", "q o p", "q o f", "q o", "o k", "o t", "o p", "o f", "l k", "l t", "ch", "sh", "d", "s",
        "l", "r", "y", "k", "t", "p", "f", "q", "o",
    )
)  # fmt: skip
BUDGET = many_to_one.Budget(restarts=8, heats=300, moves=40, hot=300.0, cold=0.1, kicks=4, kick=3, sweeps=30)
STAGED = many_to_one_groups.Staged(top=80, warm=10.0, heats=100, runs=2)
STAGES = additive_key.Stages(classes=None, fits=10000, polish=3)


@dataclass(frozen=True)
class Axis:
    """A reader (module): family A, B or one of the one-letter readers S, E, K; `rule` is the anchor rule of B and K."""

    family: str
    split: str = "stem"
    order: str = "12"
    rule: str = ""
    merge: bool = False
    cut: bool = False

    def __str__(self) -> str:
        words = [self.family, f"split {self.split}"]
        if self.family in PAIRED:
            words.append(f"order {self.order}")
        if self.rule:
            words.append(f"rule {self.rule}")
        words += ["merge"] * self.merge + ["cut"] * self.cut
        return " ".join(words)

    @property
    def per_word(self) -> int:
        return 2 if self.family in PAIRED else 1


@dataclass(frozen=True)
class Text:
    """Words in reading order: their units, written forms and loci, and the page, paragraph and line of each."""

    name: str
    pages: tuple[str, ...]
    units: tuple[edit_digits.Units, ...]
    written: tuple[str, ...]
    loci: tuple[str, ...]
    page: np.ndarray
    paragraph: np.ndarray
    line: np.ndarray
    settings: int = 0

    def __len__(self) -> int:
        return len(self.units)

    def with_words(self, name: str, source: np.ndarray) -> Text:
        """The text with the word `source[i]` at the place of word i (its page, paragraph and line stay)."""
        return Text(
            name,
            self.pages,
            tuple(self.units[at] for at in source),
            tuple(self.written[at] for at in source),
            tuple(self.loci[at] for at in source),
            self.page,
            self.paragraph,
            self.line,
            self.settings,
        )


@dataclass(frozen=True)
class Halved:
    """A text as a reader sees it: per word its first and second half (both None: not decomposed), page and line."""

    name: str
    pages: int
    first: tuple[Hashable, ...]
    second: tuple[Hashable, ...]
    page: np.ndarray
    line: np.ndarray

    def __len__(self) -> int:
        return len(self.first)

    def decomposed(self) -> np.ndarray:
        return np.array([half is not None for half in self.first], dtype=bool)

    def learning(self) -> np.ndarray:
        return self.page % 2 == 0

    def relaid(self, first_from: np.ndarray, second_from: np.ndarray) -> Halved:
        """Word i takes the first half of word first_from[i] and the second half of word second_from[i]."""
        return Halved(
            self.name,
            self.pages,
            tuple(self.first[at] for at in first_from),
            tuple(self.second[at] for at in second_from),
            self.page,
            self.line,
        )


@dataclass(frozen=True)
class Read:
    """
    Held-out pages read: per page the letters in reading order (-1 unread; `per_word` of the axis per word), the
    share of unread letters, the share of words not decomposed, the reader's own order, the score of the learning
    pages, and per word of the WHOLE text its letters (for showing; the learning pages were seen by the search).
    """

    letters: tuple[np.ndarray, ...]
    unread: float
    undecomposed: float
    order: float
    learned: float
    learned_letters: int
    every: np.ndarray


@dataclass(frozen=True)
class Plant:
    text: Text
    truth: tuple[np.ndarray, ...]
    knobs: anchor.Knobs
    balance: float
    skipped: float


def manuscript(unit: str, pages: int | None, cut: bool, merge: bool) -> Text:
    """The first `pages` pages of a unit (UNITS) from box.sources under the axes `cut` and `merge` (module, Word)."""
    names = UNITS[unit][:pages]
    units, written, loci, page_of, paragraph_of, line_of = [], [], [], [], [], []
    paragraph = line = settings = 0
    for number, name in enumerate(names):
        for lines in sources.page(name)[0].paragraphs:
            opened = False
            for words in lines:
                for word in words:
                    found = tuple(word.readings()[0])
                    if not found:
                        continue

                    if cut and not opened and found[0] in edit_digits.TALL:
                        found = found[1:]
                    opened = True
                    if not found:
                        settings += 1
                        continue

                    units.append(homofon.without_inserted_o(found) if merge else found)
                    written.append(word.written)
                    loci.append(word.locus)
                    page_of.append(number)
                    paragraph_of.append(paragraph)
                    line_of.append(line)
                line += 1
            paragraph += 1
    return Text(
        f"{unit} {len(names)} pages", names, tuple(units), tuple(written), tuple(loci),
        np.array(page_of), np.array(paragraph_of), np.array(line_of), settings,
    )  # fmt: skip


@functools.cache
def mask_ends() -> frozenset[tuple[str, ...]]:
    """The ends the mask over `e e o d y` writes (at least one sign kept) and the signs of the family of `a`."""
    kept = {
        tuple(sign for sign, keep in zip(MASKED, mask) if keep)
        for mask in itertools.product((False, True), repeat=len(MASKED))
    }
    return frozenset(kept - {()}) | {(unit,) for unit in A_FAMILY}


def halves(units: edit_digits.Units, split: str) -> tuple[Hashable, Hashable] | None:
    """
    A word as its first and second half (module, Split); None for a word the split does not decompose.

    Raises:
        ValueError: An unknown split.
    """
    if split == "stem":
        return edit_digits.stem(units), edit_digits.edit(units)
    if split == "mask":
        stem = max((stem for stem in STEMS if units[: len(stem)] == stem), key=len, default=())
        end = units[len(stem) :]
        return (stem, end) if stem and end in mask_ends() else None
    if split not in SPLITS:
        raise ValueError(f"unknown split {split!r}: one of {', '.join(SPLITS)}")

    prefix, rest = edit_digits.split_prefix(units)
    head, tail = edit_digits.split_ending(rest)
    return ((*prefix, *head), tail) if split == "head_p1" else (head, (prefix, tail))


def halved(text: Text, split: str) -> Halved:
    table = {units: halves(units, split) or (None, None) for units in set(text.units)}
    first, second = zip(*(table[units] for units in text.units)) if len(text) else ((), ())
    return Halved(text.name, len(text.pages), tuple(first), tuple(second), text.page, text.line)


def numbered_seen(labels: tuple[Hashable, ...], seen: np.ndarray) -> tuple[np.ndarray, int]:
    """Per word the number of its label among the labels of the `seen` words, -1 for another; and how many there are."""
    number: dict[Hashable, int] = {}
    for label, mine in zip(labels, seen):
        if mine and label not in number:
            number[label] = len(number)
    return np.array([number.get(label, -1) for label in labels], dtype=np.int64), len(number)


def runs_of(rows: np.ndarray) -> list[np.ndarray]:
    """The rows of a page (per word its symbols or parameters) in runs of words that have them all."""
    whole = (rows >= 0).all(tuple(range(1, rows.ndim)))
    cuts = np.flatnonzero(~whole)
    pieces = [piece[keep] for piece, keep in zip(np.split(rows, cuts), np.split(whole, cuts))]
    return [piece for piece in pieces if len(piece)]


def anchor_head(stem: edit_digits.Units) -> edit_digits.Units:
    """The stem N4 without the `y` that stands for its ending: the signs an anchor is taken from."""
    return stem[:-1] if len(stem) > 1 and stem[-1] == "y" else stem


def read(
    text: Halved, axis: Axis, model: folded17.Model, rng: np.random.Generator, order: np.ndarray | None = None
) -> Read:
    """
    The key of an axis searched on the learning pages, every page read with it (module).

    Args:
        order: The place every place of the row is taken for (the null r2_order); left out, the row as it is.
    """
    if axis.family in ("B", "K"):
        every, learned = read_wheel(text, axis, model, rng, order)
    else:
        every, learned = read_free(text, axis, model, rng)
    letters = tuple(every[text.page == number].reshape(-1) for number in range(1, text.pages, 2))
    count = sum(len(page) for page in letters)
    unread = sum(int((page < 0).sum()) for page in letters) / max(1, count)
    held = ~text.learning()
    undecomposed = float((~text.decomposed())[held].mean()) if held.any() else 0.0
    return Read(
        letters, unread, undecomposed, anchor.order_of(list(letters), model), learned.per_letter, learned.letters, every
    )


def read_free(
    text: Halved, axis: Axis, model: folded17.Model, rng: np.random.Generator
) -> tuple[np.ndarray, many_to_one.Found]:
    """Families A, S and E: free many-to-one maps of the halves; per word its letters and what the search found."""
    seen = text.learning() & text.decomposed()
    first, firsts = numbered_seen(text.first, seen)
    second, seconds = numbered_seen(text.second, seen)
    if axis.family == "S":
        symbols, size, groups = first[:, None], firsts, np.zeros(firsts, dtype=np.int64)
    elif axis.family == "E":
        symbols, size, groups = second[:, None], seconds, np.zeros(seconds, dtype=np.int64)
    else:
        symbols = np.column_stack([first, np.where(second >= 0, firsts + second, -1)])
        symbols = symbols[:, ::-1] if axis.order == "21" else symbols
        size, groups = firsts + seconds, np.repeat([0, 1], [firsts, seconds])

    chains = [
        run.reshape(-1)
        for number in range(0, text.pages, 2)
        for run in runs_of(np.where(seen[:, None], symbols, -1)[text.page == number])
    ]
    found = many_to_one_groups.staged_search(chains, size, groups, model, BUDGET, rng, STAGED)
    return np.where(symbols >= 0, found.key[np.where(symbols >= 0, symbols, 0)], -1), found


def wheel_rows(text: Halved, axis: Axis, seen: np.ndarray) -> tuple[np.ndarray, int]:
    """
    Families B and K: per word the rows of parameters of its letters, shape (words, letters per word, 2), and the
    number of parameters. The parameters: the seventeen places of the row, the zero, then a place of its own for
    every bare stem and a shift for every edit of the `seen` words; -1 for one the `seen` words did not have.
    """
    places = {stem: stem_runs.anchor(anchor_head(stem), axis.rule) for stem in set(text.first) if stem is not None}
    bare, bares = numbered_seen(
        tuple(
            anchor_head(stem) if stem is not None and places[stem] == stem_runs.BARE else None for stem in text.first
        ),
        seen & np.array([stem is not None and places[stem] == stem_runs.BARE for stem in text.first], dtype=bool),
    )
    edit, edits = numbered_seen(text.second, seen)
    on_row = np.array([stem_runs.BARE if stem is None else places[stem] for stem in text.first], dtype=np.int64)
    first_bare = PLACES + 1
    pos = np.where(on_row != stem_runs.BARE, on_row, np.where(bare >= 0, first_bare + bare, -1))
    pos = np.where(text.decomposed(), pos, -1)
    shift = np.where(edit >= 0, first_bare + bares + edit, -1)
    shifted = np.column_stack([pos, shift])
    if axis.family == "K":
        return shifted[:, None, :], first_bare + bares + edits

    plain = np.column_stack([pos, np.full(len(pos), ZERO_PARAM)])
    rows = np.stack([shifted, plain] if axis.order == "21" else [plain, shifted], axis=1)
    return rows, first_bare + bares + edits


def wheel_fixed(params: int, order: np.ndarray | None = None) -> np.ndarray:
    given = np.arange(PLACES) if order is None else np.asarray(order, dtype=np.int64)
    return np.concatenate([given, [0], np.full(params - PLACES - 1, -1)]).astype(np.int64)


def read_wheel(
    text: Halved, axis: Axis, model: folded17.Model, rng: np.random.Generator, order: np.ndarray | None
) -> tuple[np.ndarray, additive_key.Found]:
    """Families B and K: the additive key over the anchors of the wheel; per word its letters and what was found."""
    seen = text.learning() & text.decomposed()
    rows, params = wheel_rows(text, axis, seen)
    unseen = np.where(seen[:, None, None], rows, -1)
    chains = [run.reshape(-1, 2) for number in range(0, text.pages, 2) for run in runs_of(unseen[text.page == number])]
    stream = additive_key.Stream(chains, np.full(params, additive_key.FREE, dtype=np.int64), wheel_fixed(params, order))
    found = wheel_search(stream, model, rng)
    return found.key.letters(rows.reshape(-1, 2)).reshape(rows.shape[:2]), found


def wheel_search(stream: additive_key.Stream, model: folded17.Model, rng: np.random.Generator) -> additive_key.Found:
    """
    The additive key of families B and K: the three stages of additive_key.search with another first stage. There
    the classes get free letters by many_to_one.search (one channel of homophones for all classes, the budget's
    start); here by many_to_one_groups.staged_search, the classes of L1 (a place alone) and of L2 (a place and a
    shift) as two groups. Stages 2 and 3 are additive_key's own functions (fitted, climb), with the kicks of its
    search. additive_key.py is left as it is: finished runs carry its print.
    """
    if not stream.letters:
        return additive_key.Found(stream.random_key(rng), 0.0, 0)

    pad = stream.n_classes
    breaks = np.flatnonzero(stream.stream == pad)[::2]
    chains = [chain[chain != pad] for chain in np.split(stream.stream, breaks)]
    groups = (stream.classes[:, -1] != ZERO_PARAM).astype(np.int64)
    wanted = many_to_one_groups.staged_search(chains, pad, groups, model, BUDGET, rng, STAGED).key
    none = np.zeros(0)
    best, most = None, -np.inf
    for start in additive_key.fitted(stream, wanted, rng, STAGES.fits, STAGES.polish):
        key = stream.climb(start, model, rng, none, BUDGET.moves, BUDGET.sweeps)
        value = stream.score(key, model)
        for _ in range(BUDGET.kicks):
            theta = key.theta.copy()
            where = rng.choice(stream.n_params, size=min(BUDGET.kick, stream.n_params), replace=False)
            theta[where] = stream.random_values(where, rng)
            kicked = stream.climb(additive_key.Key(theta, key.sigma), model, rng, none, 0, BUDGET.sweeps)
            found = stream.score(kicked, model)
            if found > value:
                key, value = kicked, found
        if value > most:
            best, most = key, value
    return additive_key.Found(best, float(most), stream.letters)


def null_text(text: Halved, kind: str, rng: np.random.Generator) -> Halved:
    """
    A null that changes the text (module, Nulls: line, adjust, halves).

    Raises:
        ValueError: Another kind.
    """
    every = np.arange(len(text))
    if kind == "line":
        lines = [piece.tolist() for piece in np.split(every, np.flatnonzero(np.diff(text.line)) + 1)]
        source = np.array([at for line in line_nulls.inner_order(lines, rng) for at in line], dtype=np.int64)
        return text.relaid(source, source)

    whole = np.flatnonzero(text.decomposed())
    second = every.copy()
    if kind == "adjust":
        words = dealt_values.Words.of(
            [text.first[at] for at in whole], text.page[whole].tolist(), text.line[whole].tolist()
        )
        second[whole] = whole[dealt_values.dealt(dealt_values.groups(words, within="page"), rng).source]
    elif kind == "halves":
        for number in range(text.pages):
            mine = whole[text.page[whole] == number]
            second[mine] = np.roll(mine, 1)
    else:
        raise ValueError(f"the null {kind!r} does not change the text")
    return text.relaid(every, second)


def null_read(
    text: Halved, axis: Axis, kind: str, model: folded17.Model, drawn: np.random.Generator, search: np.random.Generator
) -> Read:
    """One draw of a null read (module, Nulls)."""
    if kind == "r2_order":
        return read(text, axis, model, search, order=drawn.permutation(PLACES))
    return read(null_text(text, kind, drawn), axis, model, search)


class FreeMaps:
    """The key of a plant of family A: a letter per class of the first half and per class of the second half."""

    def __init__(self, first: np.ndarray, second: np.ndarray, order: str, rng: np.random.Generator) -> None:
        self.first, self.second, self.order = first, second, order
        self.maps = [rng.integers(0, LETTERS, int(first.max()) + 1), rng.integers(0, LETTERS, int(second.max()) + 1)]

    def units(self) -> np.ndarray:
        """Per word class the pair of letters it writes, in the order of the plain text, as one number."""
        one, two = self.maps[0][self.first], self.maps[1][self.second]
        return two * LETTERS + one if self.order == "21" else one * LETTERS + two

    def move(self, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """A random single move, done; returns what to hand to undo()."""
        table = self.maps[int(rng.integers(2))]
        at = np.array([int(rng.integers(len(table)))])
        had = table[at].copy()
        table[at] = rng.integers(0, LETTERS)
        return table, at, had

    def state(self) -> list[np.ndarray]:
        return [table.copy() for table in self.maps]

    def restore(self, state: list[np.ndarray]) -> None:
        self.maps = [table.copy() for table in state]


class WheelKey:
    """The key of a plant of family B or K: a place per bare stem, a shift per edit, the order of the alphabet."""

    def __init__(self, rows: np.ndarray, params: int, rng: np.random.Generator) -> None:
        self.rows = rows
        self.fixed = wheel_fixed(params)
        self.theta = np.where(self.fixed >= 0, self.fixed, rng.integers(0, LETTERS, params))
        self.sigma = rng.permutation(LETTERS)
        self.searched = np.flatnonzero(self.fixed < 0)

    def units(self) -> np.ndarray:
        letters = self.sigma[self.theta[self.rows].sum(2) % LETTERS]
        return letters[:, 0] if letters.shape[1] == 1 else letters[:, 0] * LETTERS + letters[:, 1]

    def move(self, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        if not len(self.searched) or rng.random() < LETTERS / (len(self.searched) + LETTERS):
            at = rng.choice(LETTERS, 2, replace=False)
            had = self.sigma[at].copy()
            self.sigma[at] = had[::-1]
            return self.sigma, at, had

        at = np.array([int(rng.choice(self.searched))])
        had = self.theta[at].copy()
        self.theta[at] = rng.integers(0, LETTERS)
        return self.theta, at, had

    def state(self) -> list[np.ndarray]:
        return [self.theta.copy(), self.sigma.copy()]

    def restore(self, state: list[np.ndarray]) -> None:
        self.theta, self.sigma = state[0].copy(), state[1].copy()


def undo(done: tuple[np.ndarray, np.ndarray, np.ndarray]) -> None:
    table, at, had = done
    table[at] = had


def balanced(key: FreeMaps | WheelKey, weights: np.ndarray, target: np.ndarray, rng: np.random.Generator) -> float:
    """
    The key annealed by single moves so that the words of every unit (a pair of letters, or a letter) come near the
    unit's share `target`; the best key met is left in `key`.

    Returns:
        The sum of |words of the unit - its share of the words| over the number of words (0: the shares exactly).
    """
    wanted = target / target.sum() * weights.sum()

    def off() -> float:
        return float(np.abs(np.bincount(key.units(), weights=weights, minlength=len(wanted)) - wanted).sum())

    now = off()
    best, kept = now, key.state()
    for heat in np.geomspace(weights.sum() / 50, 0.5, anchor.BALANCE_MOVES):
        done = key.move(rng)
        found = off()
        if found - now > heat * rng.exponential():
            undo(done)
            continue

        now = found
        if now < best:
            best, kept = now, key.state()
    key.restore(kept)
    return best / float(weights.sum())


def pair_shares(model: folded17.Model) -> np.ndarray:
    """The language's share of every pair of neighbouring letters (first x LETTERS + second)."""
    return np.exp2(model.uni[:, None] + model.bi[:LETTERS, :LETTERS]).reshape(-1)


def planted(shape: Text, writer: Axis, language: str, errors: float, seed: int) -> Plant:
    """A text of a language written by the rule of `writer` on a manuscript text with its own words (module, Plant)."""
    rng = streams.np_rng(SEED, "plant", shape.name, str(writer), language, seed)
    slips = streams.np_rng(SEED, "slips", shape.name, str(writer), language, errors, seed)
    model = folded17.trained(language, folded17.held_out_text(language))
    text = halved(shape, writer.split)
    whole = np.flatnonzero(text.decomposed())
    labels = [(text.first[at], text.second[at]) for at in whole]
    of_word = dealt_values.numbered(labels)
    _, shown, counts = np.unique(of_word, return_index=True, return_counts=True)
    classes = [labels[at] for at in shown]
    weights = counts.astype(float)

    per_word = writer.per_word
    if writer.family == "A":
        key: FreeMaps | WheelKey = FreeMaps(
            dealt_values.numbered([label[0] for label in classes]),
            dealt_values.numbered([label[1] for label in classes]),
            writer.order,
            rng,
        )
    else:
        rows, params = wheel_rows(text, writer, text.decomposed())
        key = WheelKey(rows[whole[shown]], params, rng)
    target = pair_shares(model) if per_word == 2 else np.exp2(model.uni)
    balance = balanced(key, weights, target, rng)
    unit_of = key.units()

    letters = anchor.plain_stock(language, per_word * max(len(whole), anchor.DRY_WORDS), 500 + (seed * 1511) % 6000)
    plain = letters if per_word == 1 else letters[: len(letters) // 2 * 2].reshape(-1, 2) @ np.array([LETTERS, 1])
    pen = anchor.Writer(classes, weights, unit_of, plain)
    skipped = 1.0 - len(pen.plain) / max(1, len(plain))

    def dry(*parts: object) -> np.random.Generator:
        return streams.np_rng(SEED, "plant dry", shape.name, str(writer), language, seed, *parts)

    knobs = spoj.fitted_knobs(pen, *spoj.neighbours(of_word, pen.stem_of[of_word], text.page[whole]), dry)
    written, truth = pen.write(knobs, len(whole), rng)
    for at in np.flatnonzero(slips.random(len(written)) < errors / 2):
        written[at] = int(slips.choice(len(weights), p=weights / weights.sum()))

    members = collections.defaultdict(list)
    for at, number in zip(whole, of_word):
        members[int(number)].append(int(at))
    source = np.arange(len(shape))
    for at, number in zip(whole, written):
        source[at] = members[number][int(rng.integers(len(members[number])))]
    for line in np.split(np.arange(len(shape)), np.flatnonzero(np.diff(shape.line)) + 1):
        for at in range(len(line) - 1):
            if slips.random() < errors / 2:
                source[[line[at], line[at + 1]]] = source[[line[at + 1], line[at]]]

    wrote = np.full((len(shape), per_word), -1, dtype=np.int64)
    units = np.array(truth, dtype=np.int64)
    wrote[whole] = units[:, None] if per_word == 1 else np.column_stack([units // LETTERS, units % LETTERS])
    name = f"plant {language} errors {errors} on {shape.name}"
    return Plant(
        shape.with_words(name, source),
        tuple(wrote[shape.page == number].reshape(-1) for number in range(len(shape.pages))),
        knobs,
        balance,
        skipped,
    )


def letters_back(found: Read, truth: tuple[np.ndarray, ...]) -> float:
    """Of the held-out letters that were read, the share read as the letter the plant wrote there; nan when the reader and the writer do not give as many letters per word."""
    good = total = 0
    for letters, wrote in zip(found.letters, truth[1::2]):
        if len(letters) != len(wrote):
            return float("nan")
        total += int((letters >= 0).sum())
        good += int(((letters == wrote) & (letters >= 0)).sum())
    return good / max(1, total)


def entropy(numbers: np.ndarray) -> float:
    return spoj.entropy(numbers) if len(numbers) else 0.0


def profile(text: Halved) -> dict[str, float]:
    """
    What a plant is held against the manuscript by, over the decomposed words: the number of word classes (first,
    second), the entropy in bits of the first half, of the second half, of the second given the first, and the
    shares of neighbouring words of a line with the same class and with the same first half; and the share of words
    not decomposed.
    """
    whole = np.flatnonzero(text.decomposed())
    first = dealt_values.numbered([text.first[at] for at in whole])
    second = dealt_values.numbered([text.second[at] for at in whole])
    both = dealt_values.numbered([(text.first[at], text.second[at]) for at in whole])
    inside = (text.line[whole][1:] == text.line[whole][:-1]) & (np.diff(whole) == 1)
    pairs = max(1, int(inside.sum()))
    return {
        "words": len(text),
        "undecomposed": round(1 - len(whole) / max(1, len(text)), 4),
        "classes": len(np.unique(both)),
        "first_classes": len(np.unique(first)),
        "second_classes": len(np.unique(second)),
        "first_bits": round(entropy(first), 3),
        "second_bits": round(entropy(second), 3),
        "second_given_first_bits": round(entropy(both) - entropy(first), 3),
        "same_class": round(float(((both[1:] == both[:-1]) & inside).sum()) / pairs, 4),
        "same_first": round(float(((first[1:] == first[:-1]) & inside).sum()) / pairs, 4),
    }
