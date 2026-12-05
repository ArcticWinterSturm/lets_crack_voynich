"""
Does a stretch of the manuscript read as a language when every word carries ONE letter, given by the class of the
word, and the K most frequent classes stand many to one for seventeen letters? The texts, the classes, the reader,
the planted texts, the nulls and the end through the battery. Shared by homofon_gate.py, homofon_run.py,
homofon_show.py, sieve_*.py and the tests.

Class     of a word, from the first reading of box.sources (`ch`, `sh` signs of the wheel, a bench with a tall sign
          one unit). Axis `unit`: "pair" = (stem N4, adjustment) of workbench/b0/2026-12-04_kmen/stem_common.py
          (the adjustment is the prefix, the runs of `e` and the ending); "type" = the word as written in units.
          Axis `merge`: a word that ends on `e o d y` is read without that `o` first (the rule of
          workbench/b0/2026-12-04_vlozene_o/inserted_common.sign_of, written again here).
Split     the pages of a text alternately: pages 1, 3, 5 ... of the text are the learning part, pages 2, 4, ... the
          held-out part. The K classes are the K most frequent of the LEARNING part (ties by name). A word of the
          held-out part whose class is not one of them is a word outside K like any other.
Outside   axis `other`: "drop" = a word outside K is skipped, the letters of its neighbours meet; "class" = all
          words outside K are one more class with a letter of its own choice by the search.
Reader    box.battery.many_to_one.search on the chains of the learning pages (a chain per page) under the letter
          model of a language (box.plaintext.folded17); the key reads the held-out pages. Own value, never the
          verdict: `order` = trigram minus unigram, bits per letter, on the held-out letters.
Battery   the held-out letters as decrypt.Reading (a section per held-out page, every word of the manuscript that was
          read is a word of ONE place), decrypt.solve(shifts=False) relabels the seventeen classes freely (the
          order of the alphabet is the solver's), decrypt.segment splits into Latin forms: C = Latin bits per
          letter, E = the share of letters inside dictionary forms of three letters and more.
Nulls     each goes through the same reader and battery, key found anew on its own learning part:
            line   the words of every line in a new order, the first and last word of the line in place
                   (box.control.line_nulls.inner_order); the main null
            deal   the classes dealt among the types of words, class sizes kept (line_nulls.dealt_classes over the
                   K most frequent classes of the whole text and the rest); words that fall to the rest get a label
                   of their own, so they stay outside K
            all    the words of the whole text in a new order, lines and pages keep their lengths; beside only
Plant     a held-out text of a language written on the shape of a manuscript text: the K most frequent classes of
          the text are the homophones, each given a letter so that the letters' shares come near the language's
          (largest class to the letter that lacks most); a word of the text that is in K carries the next letter,
          written by a class of that letter; a word outside K stays as the manuscript has it. Lines, pages, the
          places of words outside K and (as near as the letters allow) the profile of class frequencies are the
          manuscript's. Forms: "free" = the class drawn by its frequency; "near" = with NEAR the class of the
          letter that comes first after the class before it on a ring of the K classes (a fixed random ring), else
          by frequency. A letter that repeats is written by the same class, and a word is written twice (one
          letter doubled, as a scribe's dittography) as often as it takes to bring the share of repeated
          neighbours among the kept words to the manuscript's.
          errors > 0: that share of local slips, half a wrong class, half two neighbours in a line swapped.
Merged    nothing but what the axis says.
"""

from __future__ import annotations

import collections
from dataclasses import dataclass
from collections.abc import Hashable

import numpy as np

import stem_common as stems
from box import sources
from box.battery import decrypt
from box.battery import many_to_one
from box.control import line_nulls
from box.control import streams
from box.plaintext import folded17

Units = tuple[str, ...]
HAND2 = (
    "f75r", "f75v", "f76r", "f76v", "f77r", "f77v", "f78r", "f78v", "f79r", "f79v",
    "f80r", "f80v", "f81r", "f81v", "f82r", "f82v", "f83r", "f83v", "f84r", "f84v",
)  # fmt: skip
HAND3 = (
    "f103r", "f103v", "f104r", "f104v", "f105r", "f105v", "f106r", "f106v", "f107r", "f107v",
    "f108r", "f108v", "f111r", "f111v", "f112r", "f112v", "f113r", "f113v", "f114r", "f114v",
)  # fmt: skip
UNITS = {"hand 2": HAND2, "hand 3": HAND3, "f57r+f66r": ("f66r", "f57r")}
KS = (48, 64)
UNIT_AXIS = ("pair", "type")
OTHER_AXIS = ("drop", "class")
MERGE_AXIS = (False, True)
NULLS = ("line", "deal", "all")
FORMS = ("free", "near")
NEAR = 0.8
BUDGET = many_to_one.Budget(restarts=20, heats=100, moves=40, hot=6.0, cold=0.3, kicks=10, kick=3, sweeps=30)
SEED = 20261205
DRAWS = 20
Z_READ = 5.0


@dataclass(frozen=True)
class Token:
    units: Units
    written: str
    locus: str


@dataclass(frozen=True)
class Page:
    name: str
    lines: tuple[tuple[Token, ...], ...]

    def tokens(self) -> list[Token]:
        return [token for line in self.lines for token in line]


@dataclass(frozen=True)
class Text:
    name: str
    pages: tuple[Page, ...]

    def tokens(self) -> list[Token]:
        return [token for page in self.pages for token in page.tokens()]

    def learning(self) -> tuple[Page, ...]:
        return self.pages[0::2]

    def held_out(self) -> tuple[Page, ...]:
        return self.pages[1::2]


@dataclass(frozen=True)
class Axis:
    k: int
    unit: str
    other: str
    merge: bool

    def __str__(self) -> str:
        return f"K{self.k} {self.unit} {self.other}{' merge' if self.merge else ''}"


@dataclass(frozen=True)
class Labelled:
    """A text as the reader sees it: per page its lines of labels; `types` the word types beside them."""

    labels: tuple[tuple[tuple[Hashable, ...], ...], ...]
    types: tuple[tuple[tuple[Hashable, ...], ...], ...]

    def learning(self) -> tuple:
        return self.labels[0::2]

    def held_out(self) -> tuple:
        return self.labels[1::2]


@dataclass(frozen=True)
class Read:
    top: tuple[Hashable, ...]
    key: np.ndarray
    learned: float
    learned_letters: int
    letters: tuple[np.ndarray, ...]
    kept: tuple[tuple[bool, ...], ...]
    order: float

    def letter_of(self, label: Hashable) -> int | None:
        if label in self.top:
            return int(self.key[self.top.index(label)])
        return int(self.key[len(self.top)]) if len(self.key) > len(self.top) else None


@dataclass(frozen=True)
class Judged:
    """A text read and put through the battery: C, E, the own order value and the Latin the solver wrote."""

    c: float
    e: float
    order: float
    letters: int
    latin: str


@dataclass(frozen=True)
class Plant:
    text: Text
    truth: dict[Hashable, int]
    plain: np.ndarray


def all_axes() -> list[Axis]:
    return [Axis(k, unit, other, merge) for k in KS for unit in UNIT_AXIS for other in OTHER_AXIS for merge in MERGE_AXIS]


def manuscript(unit: str, pages: int | None = None) -> Text:
    """The first `pages` pages of a unit of the manuscript (UNITS) from box.sources, its paragraph text."""
    names = UNITS[unit][:pages]
    found = []
    for name in names:
        lines = []
        for line in sources.page(name)[0].lines():
            tokens = tuple(Token(tuple(word.readings()[0]), word.written, word.locus) for word in line if word.readings()[0])
            if tokens:
                lines.append(tokens)
        found.append(Page(name, tuple(lines)))
    return Text(f"{unit} {len(names)} pages", tuple(found))


def without_inserted_o(units: Units) -> Units:
    if units[-4:] == ("e", "o", "d", "y"):
        return (*units[:-3], "d", "y")
    return units


def label_of(units: Units, axis: Axis) -> Hashable:
    """The class of a word under an axis (module, Class)."""
    if axis.merge:
        units = without_inserted_o(units)
    if axis.unit == "type":
        return units
    return (stems.stem(units, "N4"), str(stems.adjustment(units)))


def labelled(text: Text, axis: Axis) -> Labelled:
    labels = tuple(tuple(tuple(label_of(token.units, axis) for token in line) for line in page.lines) for page in text.pages)
    types = tuple(tuple(tuple(token.units for token in line) for line in page.lines) for page in text.pages)
    return Labelled(labels, types)


def most_frequent(labels: list[Hashable], k: int) -> tuple[Hashable, ...]:
    counts = collections.Counter(labels)
    ranked = sorted(counts, key=lambda found: (-counts[found], repr(found)))
    return tuple(ranked[:k])


def symbols_of(pages: tuple, top: tuple[Hashable, ...], other: str) -> list[np.ndarray]:
    """Per page the chain of symbols: the place of the class in `top`, outside it len(top) ("class") or -1 ("drop")."""
    number = {found: k for k, found in enumerate(top)}
    outside = len(top) if other == "class" else -1
    return [np.array([number.get(found, outside) for line in page for found in line], dtype=np.int64) for page in pages]


def read(text: Labelled, axis: Axis, model: folded17.Model, rng: np.random.Generator, budget: many_to_one.Budget = BUDGET) -> Read:
    """The key found on the learning pages and the held-out pages read with it (module, Split, Reader)."""
    top = most_frequent([found for page in text.learning() for line in page for found in line], axis.k)
    size = len(top) + (axis.other == "class")
    learning = [chain[chain >= 0] for chain in symbols_of(text.learning(), top, axis.other)]
    found = many_to_one.search(many_to_one.Stream(learning, size), model, budget, rng)
    held = symbols_of(text.held_out(), top, axis.other)
    letters = many_to_one.apply(found.key, held)
    kept = tuple(tuple(bool(symbol >= 0) for symbol in chain) for chain in held)
    return Read(top, found.key, found.per_letter, found.letters, tuple(letters), kept, many_to_one.order_gain(letters, model))


def reading_of(letters: tuple[np.ndarray, ...]) -> decrypt.Reading:
    """The held-out letters as the battery's reading: a section per page, every read word one place."""
    return decrypt.Reading([[(int(letter),) for letter in page] for page in letters if len(page)])


def judged(found: Read) -> Judged:
    """A read text through the battery's solver and split (module, Battery); nan with no held-out letter."""
    reading = reading_of(found.letters)
    count = reading.letters()
    if count < 3:
        return Judged(float("nan"), float("nan"), found.order, count, "")
    solution = decrypt.solve(reading, shifts=False)
    split = decrypt.segment(solution, reading)
    latin = " / ".join("".join(letter or "?" for letter in section) for section in solution.text(reading))
    return Judged(solution.per_letter, split.covered, found.order, count, latin)


def null_text(text: Labelled, kind: str, axis: Axis, rng: np.random.Generator) -> Labelled:
    """
    A null of a labelled text (module, Nulls).

    Raises:
        ValueError: An unknown kind.
    """
    if kind == "line":
        both = [
            line_nulls.inner_order([list(zip(a, b)) for a, b in zip(labels, types)], rng)
            for labels, types in zip(text.labels, text.types)
        ]
        return relaid(both)
    if kind == "all":
        flat = [pair for labels, types in zip(text.labels, text.types) for a, b in zip(labels, types) for pair in zip(a, b)]
        flat = [flat[k] for k in rng.permutation(len(flat))]
        dealt = iter(flat)
        return relaid([[[next(dealt) for _ in line] for line in page] for page in text.labels])
    if kind == "deal":
        labels = [found for page in text.labels for line in page for found in line]
        types = [found for page in text.types for line in page for found in line]
        top = set(most_frequent(labels, axis.k))
        cut = [found if found in top else "rest" for found in labels]
        dealt = line_nulls.dealt_classes(types, cut, "rest", rng)
        fresh = iter(range(len(types)))
        new = tuple(
            tuple(tuple(as_label(dealt.of_type[found], fresh) for found in line) for line in page) for page in text.types
        )
        return Labelled(new, text.types)
    raise ValueError(f"unknown null {kind!r}: one of {', '.join(NULLS)}")


def as_label(found: Hashable, fresh) -> Hashable:
    return ("rest", next(fresh)) if found == "rest" else ("class", found)


def relaid(pages: list) -> Labelled:
    labels = tuple(tuple(tuple(pair[0] for pair in line) for line in page) for page in pages)
    types = tuple(tuple(tuple(pair[1] for pair in line) for line in page) for page in pages)
    return Labelled(labels, types)


def letters_given(counts: list[int], shares: np.ndarray) -> list[int]:
    """A letter for every class, largest first, each to the letter that lacks most of its share (module, Plant)."""
    lack = shares * sum(counts)
    out = [0] * len(counts)
    for k in sorted(range(len(counts)), key=lambda found: -counts[found]):
        letter = int(np.argmax(lack))
        out[k] = letter
        lack[letter] -= counts[k]
    return out


def planted(shape: Text, axis: Axis, language: str, form: str, errors: float, seed: int) -> Plant:
    """
    A held-out text of a language written on a manuscript text (module, Plant).

    Raises:
        ValueError: An unknown form.
    """
    if form not in FORMS:
        raise ValueError(f"unknown form {form!r}: one of {', '.join(FORMS)}")

    rng = streams.np_rng(SEED, "plant", shape.name, str(axis), language, form, seed)
    slips = streams.np_rng(SEED, "slips", shape.name, str(axis), language, form, errors, seed)
    tokens = shape.tokens()
    labels = [label_of(token.units, axis) for token in tokens]
    top = most_frequent(labels, axis.k)
    counts = collections.Counter(labels)
    model = folded17.trained(language, folded17.held_out_text(language))
    letter_of = letters_given([counts[found] for found in top], np.exp2(model.uni))
    classes_of: dict[int, list[int]] = collections.defaultdict(list)
    for k, letter in enumerate(letter_of):
        classes_of[letter].append(k)
    usable = np.array(sorted(classes_of))
    faces: dict[Hashable, Token] = {}
    for found in top:
        seen = collections.Counter(token for token, had in zip(tokens, labels) if had == found)
        faces[found] = Token(seen.most_common(1)[0][0].units, seen.most_common(1)[0][0].written, "plant")

    inside = sum(found in faces for found in labels)
    plain = folded17.plain(language, inside * 3, skip=500 + (seed * 1511) % 6000)
    plain = plain[np.isin(plain, usable)][:inside]
    ring = rng.permutation(len(top))
    number = {found: k for k, found in enumerate(top)}
    weights = np.array([counts[found] for found in top], dtype=float)

    def write(twice: float, draw: np.random.Generator) -> list[int]:
        out: list[int] = []
        letters = iter(plain)
        before = None
        while len(out) < inside:
            if before is not None and draw.random() < twice:
                out.append(before)
                continue
            letter = next(letters)
            mine = classes_of[int(letter)]
            if before is not None and letter_of[before] == letter:
                choice = before
            elif form == "near" and before is not None and draw.random() < NEAR:
                choice = min(mine, key=lambda k: (ring[k] - ring[before]) % len(top))
            else:
                choice = mine[int(draw.choice(len(mine), p=weights[mine] / weights[mine].sum()))]
            out.append(choice)
            before = choice
        return out

    kept = [number[found] for found in labels if found in number]
    wanted = sum(a == b for a, b in zip(kept, kept[1:])) / max(1, len(kept) - 1)
    plain_only = write(0.0, streams.np_rng(SEED, "plant dry", shape.name, str(axis), language, form, seed))
    own = sum(a == b for a, b in zip(plain_only, plain_only[1:])) / max(1, len(plain_only) - 1)
    written = write(min(1.0, max(0.0, (wanted - own) / (1 - own))), rng)

    wrong = slips.random(len(written)) < errors / 2
    for at in np.flatnonzero(wrong):
        written[at] = int(slips.choice(len(top), p=weights / weights.sum()))

    carried = iter(written)
    pages = []
    for page in shape.pages:
        lines = []
        for line in page.lines:
            new = [faces[top[next(carried)]] if label_of(token.units, axis) in number else token for token in line]
            for at in range(len(new) - 1):
                if slips.random() < errors / 2:
                    new[at], new[at + 1] = new[at + 1], new[at]
            lines.append(tuple(new))
        pages.append(Page(page.name, tuple(lines)))
    truth = {found: letter_of[k] for k, found in enumerate(top)}
    return Plant(Text(f"plant {language} {form} errors {errors} on {shape.name}", tuple(pages)), truth, plain)


def letters_back(found: Read, text: Labelled, truth: dict[Hashable, int]) -> float:
    """Of the held-out words that carry a letter of the plant and were read, the share read as that letter."""
    good = total = 0
    for page in text.held_out():
        for line in page:
            for label in line:
                if label in truth and found.letter_of(label) is not None:
                    total += 1
                    good += found.letter_of(label) == truth[label]
    return good / max(1, total)


def repeats(text: Labelled, top: tuple[Hashable, ...]) -> float:
    """The share of neighbouring kept words (outside K skipped) of the same class, page by page."""
    same = pairs = 0
    for chain in symbols_of(text.labels, top, "drop"):
        chain = chain[chain >= 0]
        same += int((chain[1:] == chain[:-1]).sum())
        pairs += max(0, len(chain) - 1)
    return same / max(1, pairs)


def class_entropy(text: Labelled, top: tuple[Hashable, ...]) -> float:
    """The entropy (bits) of the K classes among the kept words of the whole text."""
    chain = np.concatenate(symbols_of(text.labels, top, "drop"))
    counts = np.bincount(chain[chain >= 0]).astype(float)
    share = counts[counts > 0] / counts.sum()
    return float(-(share * np.log2(share)).sum())


def above(value: float, nulls: list[float]) -> int:
    return int(sum(value > null for null in nulls))


def z_of(value: float, nulls: list[float]) -> float:
    return decrypt.z_against(value, np.array(nulls))
