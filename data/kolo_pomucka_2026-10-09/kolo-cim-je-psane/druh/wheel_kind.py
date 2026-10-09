"""
Shared reading for the question what kind of text the words of the wheel of f57v are (RemoteFox, 9 Oct 2026:
"if the whole text is enciphered, what is the cipher tool enciphered with?"). Not run by itself.

Wheel     Our reading (f57v_reading.joined over f57v_turntable.ring_items): the items of rings 1, 3 and 4
          that are not marks, the inscriptions of the centre and the word outside the circle. A run is a
          row of words with no mark between them (a mark breaks the writing as a drawing breaks a line);
          an inscription of the centre is a run.
Rules     The cuts of corpus.build, learned on the manuscript without the loci of f57v: the careful and the
          loose cut of unglued.Cutter, the cut into standing words (corpus.PatternCut, standing_alone) and
          the pieces of the layer bucket (corpus.pieces_of). The same rules cut the controls that are no
          text of the manuscript (words with the glyphs shuffled, words of another language, a chain).
Forms     written ("unreadable",): as written without the words with an unreadable glyph; careful, loose,
          standing, bucket: ("noise", "letters", <cut>). The book is read from corpus.tokens().
Book      Every row of the table but those of f57v. A class is the kind of locus and the hand (P1 ... R4).
          A piece of the book is a row of consecutive rows of one class.
Elsewhere The count of a unit in the book in the same form, without the page it stands on and without
          f57v: in all loci, and in paragraphs, labels and circles with rays apart.
Features  Of one unit: the first glyph, the ending (word_parts, and the last glyph where there is none), the
          tall glyph, the bench, the count of e, the length, whether it is one word of the pattern
          (unglued.fits), the count elsewhere, and whether it stands elsewhere as a label, in a circle or
          ray, in a paragraph. SHAPE are the first seven, VOCABULARY the last four.
Readers   Four readers set a piece against sides, a side being the rows of one or more classes (Shelf):
          naive Bayes over all features of the units, over SHAPE only, over VOCABULARY only (the shares of
          the values in a side, every count raised by SMOOTH), and the pairs of glyphs: the chance of a
          glyph after a glyph inside a unit (with the start and the end of the unit) in a side, drawn
          towards the whole book by PRIOR pairs after every glyph; the book itself with FLOOR added to
          every count. A piece of the book is always read with its own pages left out of every side and
          of the book.
Merged    Nothing is merged in the units; the test of the pattern and the cut into standing words read the
          word with the free variants merged (t->k, f->p, cth->ckh, cfh->cph, sh->ch, ii/iii->i), as
          corpus.build does.
"""

from __future__ import annotations

import corpus
import unglued
import functools
import word_parts
import numpy as np
import f57v_drawing
import f57v_turntable as turntable
from lines import GLYPHS
from f57v_reading import RED
from collections import Counter
from f57v_reading import CENTRE
from f57v_reading import joined
from dataclasses import dataclass
from theory_page_figures import single

WHEEL = "f57v"
FORMS = {
    "written": ("unreadable",),
    "careful": ("noise", "letters", "careful"),
    "loose": ("noise", "letters", "loose"),
    "standing": ("noise", "letters", "standing"),
    "bucket": ("noise", "letters", "bucket"),
}
RINGS = {"prstenec1": "ring 1", "prstenec3": "ring 3", "prstenec4": "ring 4"}
PARTS = ("wheel", "ring 1", "ring 3", "ring 4", "centre")
CLASSES = ("P1", "P2", "P3", "P4", "P5", "L1", "L2", "L4", "L5", "C4", "C2", "R4")
TRAINED = ("P1", "P2", "P3", "L1", "L4", "C4", "R4")
HELD_OUT = ("L2", "P4", "C2", "P5", "L5")
SEVEN = {name: (name,) for name in TRAINED}
KINDS = {"P": "paragraph", "L": "label", "C": "circle", "R": "circle"}
GROUPS = ("P", "L", "CR")
TALL = ("k", "t", "p", "f")
COMPOUND = ("ckh", "cth", "cph", "cfh")
BENCH = ("ch", "sh")
FIRST = ("o", "q", "d", "s", "y", "ch", "sh", "k", "t", "p", "f", "c*h", "a", "l", "r", "e", "other")
ENDINGS = ("edy", "eedy", "dy", "ey", "eey", "y", "ain", "aiin", "ol", "ar", "or", "al", "am", "n", "l", "r", "+s", "+d", "+o", "+other")
TALLS = ("none", "k", "t", "p", "f", "c*h", "several")
BENCHES = ("none", "ch", "sh", "several")
COUNTS_OF_E = ("0", "1", "2", "3+")
LENGTHS = ("1", "2", "3", "4", "5", "6", "7", "8+")
ELSEWHERE = ("0", "1-5", "6-50", "51+")
YES_NO = ("no", "yes")
FEATURES = {
    "first": FIRST,
    "ending": ENDINGS,
    "tall": TALLS,
    "bench": BENCHES,
    "e": COUNTS_OF_E,
    "length": LENGTHS,
    "fits": YES_NO,
    "elsewhere": ELSEWHERE,
    "as label": YES_NO,
    "in circle": YES_NO,
    "in paragraph": YES_NO,
}
SHAPE = ("first", "ending", "tall", "bench", "e", "length", "fits")
VOCABULARY = ("elsewhere", "as label", "in circle", "in paragraph")
READERS = {"all": None, "shape": SHAPE, "vocabulary": VOCABULARY, "glyph pairs": ()}
WIDTH = sum(len(values) for values in FEATURES.values())
SIZES = np.array([len(values) for values in FEATURES.values()])
STARTS = np.cumsum(SIZES) - SIZES
SMOOTH = 0.5
FLOOR = 0.1
PRIOR = 20.0

Word = tuple[str, ...]


def glyphs(word: str) -> Word:
    return tuple(GLYPHS.findall(word))


def merged(word: Word) -> Word:
    return tuple(corpus.VARIANTS.get(glyph, glyph) for glyph in word)


def noisy(word: Word) -> bool:
    return "?" in word or bool(corpus.RARE & set(word))


def wheel_runs() -> dict[str, list[list[Word]]]:
    """
    The words of the wheel by place, each place as its runs of words; "wheel" is all of them.
    """
    items = joined(turntable.ring_items())
    out: dict[str, list[list[Word]]] = {}
    for name, place in RINGS.items():
        runs: list[list[Word]] = [[]]
        for text, _, _ in items[name]:
            if single(text) or (name, text) in RED:
                runs.append([])
            else:
                runs[-1].append(glyphs(text))
        out[place] = [run for run in runs if run]

    out["centre"] = [[glyphs(word) for word in CENTRE.get(text, text).split()] for text, *_ in f57v_drawing.ALONG + f57v_drawing.RAYS]
    out["outside"] = [[glyphs(turntable.OUTSIDE[0])]]
    out["wheel"] = [run for place in ("ring 1", "ring 3", "ring 4", "centre", "outside") for run in out[place]]
    return out


@functools.lru_cache
def rules(with_wheel: bool = False) -> Rules:
    """
    The rules of the cuts as corpus.build learns them, on the manuscript without f57v (with it for the check).
    """
    source = [locus for locus in unglued.read_source() if with_wheel or not (isinstance(locus, unglued.Locus) and locus.tag.startswith(f"<{WHEEL}."))]
    cutter = unglued.Cutter(unglued.standing_lines(source))
    text = [row for row in corpus.tokens() if row.kind == "P" and row.noise == "-" and row.page != WHEEL]
    pattern = corpus.PatternCut(Counter(merged(part) for row in text for part in cutter.loose(glyphs(row.stem))))
    alone = corpus.standing_alone([corpus.glyphs_of(row.stem, True) for row in text])
    pieces = corpus.pieces_of(corpus.glued_ahead(corpus.stems_of(corpus.writing(text))))
    return Rules(cutter, pattern, alone, pieces)


def standing(word: Word, found: Rules) -> list[Word]:
    out, at = [], 0
    for part in found.pattern.into_words(merged(word), found.alone):
        out.append(word[at : at + len(part)])
        at += len(part)
    return out


def glued(written: list[list[Word]], pieces: frozenset[Word]) -> list[Word]:
    """
    corpus.buckets_of on tuples of glyphs: a piece goes to the next unit that is no piece, the pieces left at
    the end of the run to the last unit; a run of nothing but pieces is one unit.
    """
    out: list[Word] = []
    waiting: list[Word] = []
    for units in written:
        for unit in units:
            if merged(unit) in pieces:
                waiting.append(unit)
                continue

            out.append(sum(waiting, ()) + unit)
            waiting = []

    if waiting and out:
        out[-1] = out[-1] + sum(waiting, ())
    elif waiting:
        out.append(sum(waiting, ()))
    return out


def in_form(runs: list[list[Word]], form: str, found: Rules | None = None) -> list[Word]:
    """
    Runs of written words in one form of the corpus, cut by the rules learned on the manuscript.
    """
    if form == "written":
        return [word for run in runs for word in run if "?" not in word]

    found = found or rules()
    out: list[Word] = []
    for run in runs:
        kept = [word for word in run if not noisy(word)]
        if form == "careful":
            out += [part for word in kept for part in found.cutter.careful(word)]
        elif form == "loose":
            out += [part for word in kept for part in found.cutter.loose(word)]
        elif form == "standing":
            out += [part for word in kept for part in standing(word, found)]
        elif form == "bucket":
            out += glued([standing(word, found) for word in kept], found.pieces)
        else:
            raise ValueError(f"unknown form {form}")
    return out


def as_runs(words: list[Word], shape: list[int]) -> list[list[Word]]:
    """
    A row of words laid into runs of the given lengths (the runs of a part of the wheel), the rest as runs
    of one word.
    """
    out, at = [], 0
    for size in shape:
        out.append(words[at : at + size])
        at += size
    return [run for run in out if run] + [[word] for word in words[at:]]


def shuffled(word: Word, rng: np.random.Generator) -> Word:
    """
    The glyphs of a word in a random order that is not the order of the word (a word of one kind of glyph
    stays as it is).
    """
    if len(set(word)) < 2:
        return word

    while True:
        mixed = tuple(word[at] for at in rng.permutation(len(word)))
        if mixed != word:
            return mixed


@functools.lru_cache
def book(form: str) -> Book:
    rows = [row for row in corpus.tokens() if row.page != WHEEL]
    pages = {page: at for at, page in enumerate(dict.fromkeys(row.page for row in rows))}
    units = [corpus.words_of(row, FORMS[form]) for row in rows]
    page_of = np.array([pages[row.page] for row in rows])
    total: Counter = Counter()
    by_group = {group: Counter() for group in GROUPS}
    on_page: list[Counter] = [Counter() for _ in pages]
    on_page_by_group = {group: [Counter() for _ in pages] for group in GROUPS}
    for row, found, page in zip(rows, units, page_of):
        group = "CR" if row.kind in "CR" else row.kind
        for unit in found:
            total[unit] += 1
            on_page[page][unit] += 1
            by_group[group][unit] += 1
            on_page_by_group[group][page][unit] += 1

    out = Book(form, rows, units, page_of, list(pages), total, by_group, on_page, on_page_by_group)
    out.vectors = np.zeros((len(rows), WIDTH), dtype=np.int32)
    for at, (found, page) in enumerate(zip(units, page_of)):
        for unit in found:
            out.vectors[at] += one_hot(features(unit, out, int(page)))
    return out


def class_of(row: corpus.Token) -> str:
    return f"{row.kind}{row.hand}"


def kind_of(name: str) -> str:
    return KINDS[name[0]]


def hand_of(name: str) -> str:
    return "2 or 3" if name[1] in "23" else name[1]


def features(unit: Word, found: Book, page: int | None) -> tuple[int, ...]:
    """
    The features of one unit as indices into the values of FEATURES; page is the page the unit stands on
    (left out of the counts), None for a unit that stands nowhere in the book (the wheel, a control).
    """
    tall = [glyph for glyph in unit if glyph in TALL or glyph in COMPOUND]
    bench = [glyph for glyph in unit if glyph in BENCH]
    count = found.elsewhere(unit, page)
    return (
        FIRST.index(first_of(unit)),
        ENDINGS.index(ending_of(unit)),
        TALLS.index("none" if not tall else "several" if len(tall) > 1 else "c*h" if tall[0] in COMPOUND else tall[0]),
        BENCHES.index("none" if not bench else "several" if len(bench) > 1 else bench[0]),
        min(unit.count("e"), 3),
        min(len(unit), 8) - 1,
        int(unglued.fits(merged(unit))),
        0 if count == 0 else 1 if count <= 5 else 2 if count <= 50 else 3,
        int(found.elsewhere(unit, page, "L") > 0),
        int(found.elsewhere(unit, page, "CR") > 0),
        int(found.elsewhere(unit, page, "P") > 0),
    )


def first_of(unit: Word) -> str:
    glyph = unit[0]
    if glyph in COMPOUND:
        return "c*h"
    return glyph if glyph in FIRST else "other"


def ending_of(unit: Word) -> str:
    ending = "".join(word_parts.split(unit)[2])
    if ending:
        return "aiin" if ending in ("aiin", "aiiin") else ending

    last = f"+{unit[-1]}"
    return last if last in ENDINGS else "+other"


def one_hot(values: tuple[int, ...]) -> np.ndarray:
    out = np.zeros(WIDTH, dtype=np.int32)
    out[STARTS + np.array(values)] = 1
    return out


def columns(names: tuple[str, ...]) -> np.ndarray:
    """
    The columns of the vectors that belong to the named features.
    """
    out, at = [], 0
    for name, values in FEATURES.items():
        if name in names:
            out += list(range(at, at + len(values)))
        at += len(values)
    return np.array(out)


def column(name: str, value: str) -> int:
    return int(STARTS[list(FEATURES).index(name)]) + FEATURES[name].index(value)


def vector_of(units: list[Word], found: Book, page: int | None = None) -> np.ndarray:
    """
    The summed features of units that stand outside the table (the wheel, a control made of the rows of a
    page, which is then left out of the counts).
    """
    out = np.zeros(WIDTH, dtype=np.int64)
    for unit in units:
        out += one_hot(features(unit, found, page))
    return out


def units_in(vector: np.ndarray) -> int:
    return int(vector[: len(FIRST)].sum())


def log_shares(table: np.ndarray, names: tuple[str, ...] | None = None) -> np.ndarray:
    """
    The logarithm of the share of every value of every feature in a table of counts, smoothed by SMOOTH;
    zero for the features that are not named, so that they add nothing to a score.
    """
    block = table + SMOOTH
    out = np.log2(block / np.repeat(np.add.reduceat(block, STARTS), SIZES))
    return out if names is None else out * mask(names)


@functools.lru_cache
def mask(names: tuple[str, ...]) -> np.ndarray:
    out = np.zeros(WIDTH)
    out[columns(names)] = 1
    return out


def scores(vector: np.ndarray, tables: dict[str, np.ndarray], names: tuple[str, ...] | None = None) -> dict[str, float]:
    """
    Naive Bayes: the log2 likelihood of the units of a piece under every side.
    """
    return {name: float(vector @ log_shares(table, names)) for name, table in tables.items()}


def best(found: dict[str, float]) -> tuple[str, float]:
    """
    The side with the highest score and its lead over the second.
    """
    ranked = sorted(found, key=found.get, reverse=True)
    return ranked[0], found[ranked[0]] - found[ranked[1]]


class Shelf:
    """
    The book in one form ready to be read: the stream of every class and the pairs of glyphs. A reading
    sets a piece against sides, each side the rows of one or more classes, with the pages of the piece
    left out of every side and of the book.
    """

    def __init__(self, form: str) -> None:
        self.form = form
        self.book = book(form)
        self.streams = {name: Stream(self.book, np.array([at for at, row in enumerate(self.book.rows) if class_of(row) == name])) for name in CLASSES}
        self.pairs = GlyphPairs(self.book)

    def add(self, name: str, rows: np.ndarray) -> None:
        """
        A class of its own, given as rows of the book (a class that is not a kind of locus and a hand).
        """
        self.streams[name] = Stream(self.book, rows)
        self.pairs.add(name, rows, self.book.page_of)

    def rows_read(self, name: str, start: int, size: int, sides: dict[str, tuple[str, ...]]) -> Reading:
        """
        A piece of consecutive rows of one class.
        """
        mine = self.streams[name]
        rows = mine.rows[start : start + size]
        return self.read(name, mine.vector(start, size), self.pairs.of_rows(rows), sides, mine.pages(start, size), int(self.book.page_of[rows[0]]))

    def units_read(self, name: str, units: list[Word], sides: dict[str, tuple[str, ...]], page: int | None = None) -> Reading:
        """
        Units that stand outside the table: the wheel (no page), or a control made of the rows of a page,
        which is then left out as the pages of a piece are.
        """
        pages = set() if page is None else {page}
        return self.read(name, vector_of(units, self.book, page), self.pairs.counted(units), sides, pages, -1 if page is None else page)

    def scattered_read(self, name: str, rows: dict[str, np.ndarray], sides: dict[str, tuple[str, ...]]) -> Reading:
        """
        Rows drawn from several classes, read with those rows (not their pages) left out.
        """
        vector = sum(self.book.vectors[mine].sum(axis=0) for mine in rows.values())
        counted = self.pairs.of_rows(np.concatenate(list(rows.values())))
        tables = {side: sum(self.streams[one].total - (self.book.vectors[rows[one]].sum(axis=0) if one in rows else 0) for one in classes) for side, classes in sides.items()}
        counts = {side: sum(self.pairs.by_class[one] - (self.pairs.of_rows(rows[one]) if one in rows else 0) for one in classes) for side, classes in sides.items()}
        return self.scored(name, vector, counted, tables, self.pairs.whole - counted, counts, set(), -1)

    def read(self, name: str, vector: np.ndarray, counted: np.ndarray, sides: dict[str, tuple[str, ...]], pages: set[int], first: int) -> Reading:
        tables = {side: sum(self.streams[one].without(pages) for one in classes) for side, classes in sides.items()}
        counts = {side: sum(self.pairs.of_class(one, pages) for one in classes) for side, classes in sides.items()}
        return self.scored(name, vector, counted, tables, self.pairs.of_book_without(pages), counts, pages, first)

    def scored(self, name: str, vector: np.ndarray, counted: np.ndarray, tables: dict[str, np.ndarray], whole: np.ndarray, counts: dict[str, np.ndarray], pages: set[int], first: int) -> Reading:
        found = {reader: scores(vector, tables, names) for reader, names in READERS.items() if reader != "glyph pairs"}
        found["glyph pairs"] = self.pairs.scores(counted, whole, counts)
        return Reading(name, units_in(vector), found, vector, pages, first, self.pairs.of_book(counted, whole) / max(counted.sum(), 1))


class Stream:
    """
    The rows of one class in the order of the book, with running sums of their features, so that a piece of
    consecutive rows has its summed features at once, and the sums by page, so that the pages of a piece
    can be left out of the table of its class.
    """

    def __init__(self, found: Book, rows: np.ndarray) -> None:
        self.book = found
        self.rows = rows
        self.sums = np.vstack([np.zeros((1, WIDTH), dtype=np.int64), np.cumsum(found.vectors[rows], axis=0)])
        self.total = self.sums[-1]
        self.by_page: dict[int, np.ndarray] = {}
        for at in rows:
            page = int(found.page_of[at])
            self.by_page[page] = self.by_page.get(page, 0) + found.vectors[at]

    def starts(self, size: int, wanted: int, rng: np.random.Generator) -> np.ndarray:
        last = len(self.rows) - size
        if last < 0:
            return np.array([], dtype=int)
        return np.arange(last + 1) if last + 1 <= wanted else rng.choice(last + 1, wanted, replace=False)

    def vector(self, start: int, size: int) -> np.ndarray:
        return self.sums[start + size] - self.sums[start]

    def pages(self, start: int, size: int) -> set[int]:
        return {int(page) for page in self.book.page_of[self.rows[start : start + size]]}

    def without(self, pages: set[int]) -> np.ndarray:
        return self.total - sum(self.by_page[page] for page in pages if page in self.by_page)


class GlyphPairs:
    """
    The pairs of neighbouring glyphs of the units of the book in one form, with the start and the end of the
    unit as glyphs of their own: for every row the pairs it holds, and the counts by class and page.
    """

    START, END, OTHER = "^", "$", "?"

    def __init__(self, found: Book) -> None:
        seen = Counter(glyph for units in found.units for unit in units for glyph in unit)
        self.glyphs = [self.START, self.END, self.OTHER] + [glyph for glyph, _ in seen.most_common()]
        self.index = {glyph: at for at, glyph in enumerate(self.glyphs)}
        self.size = len(self.glyphs)
        self.of_row = [self.pairs(units) for units in found.units]
        self.whole = np.zeros(self.size * self.size)
        self.by_page: dict[int, np.ndarray] = {}
        self.by_class: dict[str, np.ndarray] = {}
        self.by_class_page: dict[tuple[str, int], np.ndarray] = {}
        for at, row in enumerate(found.rows):
            counted = np.bincount(self.of_row[at], minlength=self.size * self.size)
            page, name = int(found.page_of[at]), class_of(row)
            self.whole += counted
            self.by_page[page] = self.by_page.get(page, 0) + counted
            self.by_class[name] = self.by_class.get(name, 0) + counted
            self.by_class_page[name, page] = self.by_class_page.get((name, page), 0) + counted

    def add(self, name: str, rows: np.ndarray, page_of: np.ndarray) -> None:
        self.by_class[name] = np.zeros(self.size * self.size)
        for at in rows:
            counted = np.bincount(self.of_row[at], minlength=self.size * self.size)
            self.by_class[name] += counted
            self.by_class_page[name, int(page_of[at])] = self.by_class_page.get((name, int(page_of[at])), 0) + counted

    def pairs(self, units: list[Word]) -> np.ndarray:
        out = []
        for unit in units:
            spelled = [self.index[self.START]] + [self.index.get(glyph, self.index[self.OTHER]) for glyph in unit] + [self.index[self.END]]
            out += [a * self.size + b for a, b in zip(spelled, spelled[1:])]
        return np.array(out, dtype=np.int64)

    def counted(self, units: list[Word]) -> np.ndarray:
        return np.bincount(self.pairs(units), minlength=self.size * self.size).astype(float)

    def of_rows(self, rows: np.ndarray) -> np.ndarray:
        return np.bincount(np.concatenate([self.of_row[at] for at in rows] + [np.array([], dtype=np.int64)]), minlength=self.size * self.size).astype(float)

    def of_class(self, name: str, pages: set[int]) -> np.ndarray:
        return self.by_class[name] - sum(self.by_class_page[name, page] for page in pages if (name, page) in self.by_class_page)

    def of_book_without(self, pages: set[int]) -> np.ndarray:
        return self.whole - sum(self.by_page[page] for page in pages if page in self.by_page)

    def scores(self, counted: np.ndarray, whole: np.ndarray, sides: dict[str, np.ndarray]) -> dict[str, float]:
        """
        The log2 likelihood of the pairs of a piece under every side, each side drawn towards the book.
        """
        towards = self.shares(whole, None)
        return {name: float(counted @ np.log2(self.shares(counts, towards))) for name, counts in sides.items()}

    def of_book(self, counted: np.ndarray, whole: np.ndarray) -> float:
        """
        The log2 likelihood of the pairs of a piece under the whole book.
        """
        return float(counted @ np.log2(self.shares(whole, None)))

    def shares(self, counts: np.ndarray, towards: np.ndarray | None) -> np.ndarray:
        table = counts.reshape(self.size, self.size)
        if towards is None:
            table = table + FLOOR
            return (table / table.sum(axis=1, keepdims=True)).reshape(-1)

        prior = towards.reshape(self.size, self.size)
        return ((table + PRIOR * prior) / (table.sum(axis=1, keepdims=True) + PRIOR)).reshape(-1)


@dataclass
class Reading:
    """
    One piece read by all readers: its true class, the number of its units, the score of every side with
    every reader (log2 likelihood), its summed features, the pages left out, its first page, the mean log2
    chance of a glyph after the glyph before it under the whole book (the end of a unit counted as a
    glyph), and its weight (one over the pieces of its class, so that the classes weigh the same).
    """

    true: str
    units: int
    scores: dict[str, dict[str, float]]
    vector: np.ndarray
    pages: set[int]
    first: int
    pair_bits: float
    weight: float = 1.0

    def told(self, reader: str) -> str:
        return best(self.scores[reader])[0]

    def lead(self, reader: str) -> float:
        return best(self.scores[reader])[1] / max(self.units, 1)

    def under(self, reader: str, side: str) -> float:
        return self.scores[reader][side] / max(self.units, 1)

    def ahead(self, reader: str, side: str, other: str) -> float:
        return (self.scores[reader][side] - self.scores[reader][other]) / max(self.units, 1)

    def share(self, name: str, value: str) -> float:
        return float(self.vector[column(name, value)]) / max(self.units, 1)


@dataclass
class Rules:
    cutter: unglued.Cutter
    pattern: corpus.PatternCut
    alone: frozenset[Word]
    pieces: frozenset[Word]


@dataclass
class Book:
    """
    The rows of the table without f57v in one form: the units of every row, its page, and the counts of the
    units over the book and over every page (all loci, and by group of kinds).
    """

    form: str
    rows: list[corpus.Token]
    units: list[list[Word]]
    page_of: np.ndarray
    pages: list[str]
    total: Counter
    by_group: dict[str, Counter]
    on_page: list[Counter]
    on_page_by_group: dict[str, list[Counter]]
    vectors: np.ndarray | None = None

    def elsewhere(self, unit: Word, page: int | None, group: str | None = None) -> int:
        whole = self.by_group[group] if group else self.total
        if page is None:
            return whole[unit]

        mine = self.on_page_by_group[group][page] if group else self.on_page[page]
        return whole[unit] - mine[unit]
