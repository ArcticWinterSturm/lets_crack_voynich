"""
Does a stretch of the manuscript read as a language when every word carries ONE letter, the stem of the word says a
place on the row of seventeen and the adjustment of the word says a shift from it: letter = alphabet[(pos(stem) +
delta(adjustment)) mod 17]? The texts, the parameters of a word, the reader, the planted texts, the nulls and the end
through the battery. Shared by anchor_run.py, anchor_show.py and the tests.

Word      the first reading of box.sources (`ch`, `sh` signs of the wheel, a bench with a tall sign one unit), cut
          into the stem N4 and the adjustment (prefix, runs of `e`, ending) of
          workbench/b0/2026-12-04_kmen/stem_common.py. Axis `merge`: a word that ends on `e o d y` is read without
          that `o` first (homofon_common.without_inserted_o, the rule of the probe 2026-12-04_vlozene_o).
Key       box.battery.additive_key: a value per parameter, the place of a word is the sum of the values of its
          parameters mod 17, the order of the alphabet on the row is searched with them. Axis `delta`:
            whole  a word is (stem, adjustment): one shift per whole adjustment
            sum    a word is (stem, prefix, number of `e`, ending): the shift is the sum of three small ones. The
                   three parts are the clean ones of box.battery.edit_digits (the number of `e` after the prefix,
                   3 and more is 3; the ending without its `e`), so that no `e` is counted twice
          Axis `reach`: "free" = every shift is any of the seventeen; "near" = a whole shift is -3 .. 3, each of the
          three parts of a summed shift -1 .. 1 (so their sum is within 3).
Anchor    axis `anchor`: where pos(stem) comes from.
            free   a searched value per stem: the envelope "any anchor"; the wheel is not in it
            tall, first, last   pos is GIVEN: the place on the row of seventeen of ring 2 of f57v
                   (box.sources.wheel.row: `o l d r v x k m f/p 169v t s 170 171 y e 172`, `p` at the place of
                   `f`) of one sign of the stem. tall = the first tall sign of the stem (`t k p`), else its first
                   sign that is on the row; first = its first sign on the row; last = its last sign on the row.
                   `ch`, `sh`, the family of `a` and the benches are not on the row. Only the shifts and the order
                   of the alphabet are searched.
          Axis `bare`, for a stem with no sign of the row (`ain`, `ar`, `al`, `chal` ...): "common" = all such stems
          share one searched place; "unread" = their words are unread (in the learning pages they break the chain).
Split     the pages of a text alternately: pages 1, 3, 5 ... are the learning part, pages 2, 4, ... the held-out
          part. Nothing is dropped: the key is searched on every word of the learning pages, and a held-out word is
          read when every one of its parameters was seen there; else it is UNREAD (its share is in every row).
Reader    own value, never the verdict: `order` = trigram minus unigram, bits per letter, on the held-out letters
          (an unread word breaks the run).
Battery   the held-out letters as decrypt.Reading (a section per held-out page, every read word a word of ONE place,
          an unread word a slip), decrypt.solve(shifts=False) relabels the seventeen letters freely, decrypt.segment
          splits into Latin forms: C = Latin bits per letter, E = the share of letters inside dictionary forms of
          three letters and more.
Nulls     each goes through the same reader and battery, key searched anew on its own learning part:
            line    the words of every line in a new order, the first and last word of the line in place
                    (box.control.line_nulls.inner_order)
            adjust  the adjustments dealt among the words of the same stem within the page
                    (box.control.dealt_values, nothing else held): every stem stays where it is, every page keeps
                    its adjustments per stem; gone is only which adjustment stands at which word
            r2_order  only with an anchor from the wheel: the text as it is, read with the seventeen places of
                    the row in a random order before the sum (pos = order[place]); what is gone is the geometry of
                    the row (which signs are neighbours on it), the anchor signs and the words stay
            all     the words of the whole text in a new order; beside only
Plant     a held-out text of a language written by the SAME rule on the shape of a manuscript text, a letter per
          word. The classes are the (stem, adjustment) pairs of the text with their counts (a word the key
          cannot write, a stem with no sign of the row under `bare` = unread, stays as it is and carries no letter); a key of the axis' own kind (values in reach, an order of the alphabet) is fitted so that the
          words of the classes of every letter come near the language's share of that letter (balanced_key). A
          letter is written by a class of that letter drawn by its count; with `same` a letter that repeats is
          written by the same class; with `stay` the class is drawn among those of the stem before when one of them
          writes the letter (the finger stays on the stem), and with `twice` a word is written twice (Knobs). The
          three are set so that the shares of neighbours of the same class and of the same stem come to the
          manuscript's; profile() says how far the plant is from the manuscript.
          errors > 0: that share of local slips, half a wrong class, half two neighbours in a line swapped.
Merged    nothing but what the axis says.
"""

from __future__ import annotations

import functools
import itertools
import collections
from dataclasses import dataclass
from collections.abc import Hashable

import numpy as np

import stem_common as stems
import homofon_common as homofon
from box import sources
from box.battery import decrypt
from box.battery import many_to_one
from box.battery import edit_digits
from box.battery import additive_key
from box.control import line_nulls
from box.control import dealt_values
from box.control import streams
from box.plaintext import folded17

Label = tuple[homofon.Units, stems.Adjustment]
DELTA_AXIS = ("whole", "sum")
REACH_AXIS = ("free", "near")
MERGE_AXIS = (False, True)
ANCHOR_AXIS = ("tall", "first", "last")
BARE_AXIS = ("common", "unread")
NULLS = ("line", "adjust", "r2_order", "all")
E_CAP = edit_digits.E_CAP
WHOLE_REACH = 3
PART_REACH = 1
BUDGET = many_to_one.Budget(restarts=8, heats=100, moves=40, hot=6.0, cold=0.3, kicks=10, kick=3, sweeps=30)
STAGES = additive_key.Stages(classes=None, fits=10000, polish=3)
SEED = 20261207
DRAWS = 20
BALANCE_MOVES = 40000
STAY_STEPS = 7
DRY_WORDS = 3000
PLAIN_STOCK = 3


@dataclass(frozen=True)
class Axis:
    delta: str
    reach: str
    merge: bool
    anchor: str = "free"
    bare: str = "common"

    def __str__(self) -> str:
        fixed = "" if self.anchor == "free" else f" anchor {self.anchor} bare {self.bare}"
        return f"{self.delta} {self.reach}{' merge' if self.merge else ''}{fixed}"


@dataclass(frozen=True)
class Marked:
    """A text as the reader sees it: per page its lines of (stem, adjustment)."""

    name: str
    pages: tuple[tuple[tuple[Label, ...], ...], ...]

    def learning(self) -> tuple:
        return self.pages[0::2]

    def held_out(self) -> tuple:
        return self.pages[1::2]

    def labels(self) -> list[Label]:
        return [label for page in self.pages for line in page for label in line]


@dataclass(frozen=True)
class Numbering:
    """
    The parameters of a set of words: the number of every (slot, value), the reach of every parameter and its given
    value (-1 for a searched one).
    """

    number: dict[Hashable, int]
    spans: np.ndarray
    fixed: np.ndarray

    def rows(self, labels: list[Label], axis: Axis) -> np.ndarray:
        """Per word the numbers of its parameters, -1 for one that is not among them."""
        if not labels:
            return np.zeros((0, len(spans_of(axis))), dtype=np.int64)
        return np.array(
            [[self.number.get(part, -1) for part in parts_of(label, axis)] for label in labels], dtype=np.int64
        )


@dataclass(frozen=True)
class Read:
    numbering: Numbering
    key: additive_key.Key
    learned: float
    learned_letters: int
    letters: tuple[np.ndarray, ...]
    unread: float
    order: float


@dataclass(frozen=True)
class Judged:
    """A text read and put through the battery: C, E and the Latin the solver wrote (`?` an unread word)."""

    c: float
    e: float
    letters: int
    latin: str


@dataclass(frozen=True)
class Plant:
    text: Marked
    truth: tuple[np.ndarray, ...]
    numbering: Numbering
    key: additive_key.Key
    knobs: Knobs
    balance: float


@dataclass(frozen=True)
class Knobs:
    """
    How the plant's scribe picks a class: `stay` = with that chance among the classes of the stem before when one
    of them writes the letter; `twice` = with that chance the word before is written again; `same` = with that
    chance a letter that repeats is written by the same class.
    """

    stay: float
    twice: float
    same: float


def free_axes() -> list[Axis]:
    return [Axis(delta, reach, merge) for delta in DELTA_AXIS for reach in REACH_AXIS for merge in MERGE_AXIS]


def fixed_axes() -> list[Axis]:
    """The axes with the anchor from the wheel: every rule of the anchor sign, shift and reach; `unread` on one."""
    common = [
        Axis(delta, reach, False, anchor) for anchor in ANCHOR_AXIS for delta in DELTA_AXIS for reach in REACH_AXIS
    ]
    return common + [Axis("sum", "near", False, anchor, "unread") for anchor in ANCHOR_AXIS]


def all_axes() -> list[Axis]:
    return free_axes() + fixed_axes()


@functools.cache
def row_places() -> dict[str, int]:
    """The place (from 0) of every sign of the row of seventeen of ring 2 of f57v; `p` stands at the place of `f`."""
    places = {item.text: place for place, item in enumerate(sources.wheel.row()[: sources.wheel.ROW_PLACES])}
    places["p"] = places["f"]
    return places


def anchor_place(stem: homofon.Units, rule: str) -> int | None:
    """
    The place on the row of the sign of a stem that is its anchor (module, Anchor); None for a stem with no sign of
    the row.

    Raises:
        ValueError: An unknown rule.
    """
    if rule not in ANCHOR_AXIS:
        raise ValueError(f"unknown anchor rule {rule!r}: one of {', '.join(ANCHOR_AXIS)}")
    places = row_places()
    on_row = [unit for unit in stem if unit in places]
    if not on_row:
        return None
    if rule == "last":
        return places[on_row[-1]]
    tall = [unit for unit in on_row if unit in stems.TALL]
    return places[tall[0]] if rule == "tall" and tall else places[on_row[0]]


def manuscript(unit: str, pages: int, merge: bool) -> Marked:
    """The first `pages` pages of a unit of the manuscript (homofon_common.UNITS) as stems and adjustments."""
    return marked(homofon.manuscript(unit, pages), merge)


def marked(text: homofon.Text, merge: bool) -> Marked:
    return Marked(
        text.name,
        tuple(
            tuple(tuple(label_of(token.units, merge) for token in line) for line in page.lines) for page in text.pages
        ),
    )


def label_of(units: homofon.Units, merge: bool) -> Label:
    if merge:
        units = homofon.without_inserted_o(units)
    return stems.stem(units, "N4"), stems.adjustment(units)


def parts_of(label: Label, axis: Axis) -> tuple[Hashable, ...]:
    """The parameters of a word under an axis (module, Key)."""
    stem, adjustment = label
    first: Hashable = ("stem", stem)
    if axis.anchor != "free":
        place = anchor_place(stem, axis.anchor)
        first = ("anchor", "bare" if place is None else place)
        if place is None and axis.bare == "unread":
            first = None
    if axis.delta == "whole":
        return first, ("adjustment", adjustment)
    return (
        first,
        ("prefix", adjustment.prefix),
        ("e", min(E_CAP, sum(adjustment.e_runs))),
        ("ending", adjustment.ending.replace("e", "")),
    )


def spans_of(axis: Axis) -> tuple[int, ...]:
    """The reach of every slot of a word's parameters (module, Key)."""
    if axis.reach == "free":
        shift = additive_key.FREE
    else:
        shift = WHOLE_REACH if axis.delta == "whole" else PART_REACH
    slots = 2 if axis.delta == "whole" else 4
    return additive_key.FREE, *([shift] * (slots - 1))


def numbered(labels: list[Label], axis: Axis, order: np.ndarray | None = None) -> Numbering:
    """
    The parameters of the words; a part None (a stem with no sign of the row, read as unread) is no parameter.

    Args:
        order: For an anchor from the wheel the place every place of the row is taken for (the null `r2_order`);
            left out, the row as it is.
    """
    number: dict[Hashable, int] = {}
    spans, fixed = [], []
    for label in labels:
        for part, span in zip(parts_of(label, axis), spans_of(axis)):
            if part is None or part in number:
                continue
            number[part] = len(number)
            spans.append(span)
            given = part[0] == "anchor" and part[1] != "bare"
            fixed.append((part[1] if order is None else int(order[part[1]])) if given else -1)
    return Numbering(number, np.array(spans, dtype=np.int64), np.array(fixed, dtype=np.int64))


def page_labels(page: tuple) -> list[Label]:
    return [label for line in page for label in line]


def read(
    text: Marked,
    axis: Axis,
    model: folded17.Model,
    rng: np.random.Generator,
    budget: many_to_one.Budget = BUDGET,
    stages: additive_key.Stages = STAGES,
    order: np.ndarray | None = None,
) -> Read:
    """
    The key searched on the learning pages and the held-out pages read with it (module, Split, Reader). A word of
    the learning pages with no parameter for its stem breaks the chain, as an unread word does on the held-out pages.
    """
    numbering = numbered([label for page in text.learning() for label in page_labels(page)], axis, order)
    learning = [run for page in text.learning() for run in row_runs(numbering.rows(page_labels(page), axis))]
    stream = additive_key.Stream(learning, numbering.spans, numbering.fixed)
    found = additive_key.search(stream, model, budget, rng, stages)
    letters = additive_key.apply(found.key, [numbering.rows(page_labels(page), axis) for page in text.held_out()])
    words = sum(len(page) for page in letters)
    unread = sum(int((page < 0).sum()) for page in letters) / max(1, words)
    return Read(numbering, found.key, found.per_letter, found.letters, tuple(letters), unread, order_of(letters, model))


def row_runs(rows: np.ndarray) -> list[np.ndarray]:
    """The rows of a page in runs of words that have all their parameters."""
    whole = (rows >= 0).all(1)
    pieces = [piece[(piece >= 0).all(1)] for piece in np.split(rows, np.flatnonzero(~whole))]
    return [piece for piece in pieces if len(piece)]


def runs_of(letters: np.ndarray) -> list[np.ndarray]:
    """The letters of a page in runs of read words (an unread word, -1, breaks the run)."""
    pieces = [piece[piece >= 0] for piece in np.split(letters, np.flatnonzero(letters < 0))]
    return [piece for piece in pieces if len(piece)]


def order_of(pages: list[np.ndarray], model: folded17.Model) -> float:
    """Trigram minus unigram, bits per letter, over the runs of read words; nan with no letter."""
    runs = [run for page in pages for run in runs_of(page)]
    count = sum(len(run) for run in runs)
    if not count:
        return float("nan")
    return sum(model.bits(run) - model.unigram_bits(run) for run in runs) / count


def reading_of(letters: tuple[np.ndarray, ...]) -> decrypt.Reading:
    """The held-out letters as the battery's reading: a section per page, a read word one place, unread a slip."""
    return decrypt.Reading(
        [[(int(letter),) if letter >= 0 else None for letter in page] for page in letters if (page >= 0).any()]
    )


def judged(found: Read) -> Judged:
    """A read text through the battery's solver and split (module, Battery); nan under three letters."""
    reading = reading_of(found.letters)
    count = reading.letters()
    if count < 3:
        return Judged(float("nan"), float("nan"), count, "")
    solution = decrypt.solve(reading, shifts=False)
    split = decrypt.segment(solution, reading)
    latin = " / ".join("".join(letter or "?" for letter in section) for section in solution.text(reading))
    return Judged(solution.per_letter, split.covered, count, latin)


def null_text(text: Marked, kind: str, rng: np.random.Generator) -> Marked:
    """
    A null of a text (module, Nulls).

    Raises:
        ValueError: An unknown kind.
    """
    if kind == "line":
        return Marked(text.name, tuple(tuple(map(tuple, line_nulls.inner_order(page, rng))) for page in text.pages))
    if kind == "all":
        labels = text.labels()
        return relaid(text, [labels[k] for k in rng.permutation(len(labels))])
    if kind == "adjust":
        labels = text.labels()
        draw = dealt_values.dealt(adjust_groups(text), rng)
        return relaid(text, [(label[0], labels[source][1]) for label, source in zip(labels, draw.source)])
    raise ValueError(f"unknown null {kind!r}: one of {', '.join(NULLS)}")


def adjust_groups(text: Marked) -> np.ndarray:
    """Per word the group the null `adjust` deals its adjustment in: the words of its stem on its page."""
    keys = [label[0] for label in text.labels()]
    pages = [number for number, page in enumerate(text.pages) for line in page for _ in line]
    lines = [number for page in text.pages for number, line in enumerate(page) for _ in line]
    return dealt_values.groups(dealt_values.Words.of(keys, pages, lines), within="page")


def relaid(shape: Marked, labels: list[Label]) -> Marked:
    """The labels in reading order laid on the pages and lines of a text."""
    dealt = iter(labels)
    return Marked(shape.name, tuple(tuple(tuple(next(dealt) for _ in line) for line in page) for page in shape.pages))


def planted(shape: Marked, axis: Axis, language: str, errors: float, seed: int) -> Plant:
    """A held-out text of a language written by an additive key on a manuscript text (module, Plant)."""
    rng = streams.np_rng(SEED, "plant", shape.name, str(axis), language, seed)
    slips = streams.np_rng(SEED, "slips", shape.name, str(axis), language, errors, seed)
    labels = shape.labels()
    counts = collections.Counter(labels)
    classes = sorted(counts, key=lambda label: (-counts[label], repr(label)))
    numbering = numbered(classes, axis)
    rows = numbering.rows(classes, axis)
    classes = [label for label, row in zip(classes, rows) if (row >= 0).all()]
    rows = rows[(rows >= 0).all(1)]
    number_of = {label: number for number, label in enumerate(classes)}
    weights = np.array([counts[label] for label in classes], dtype=float)
    model = folded17.trained(language, folded17.held_out_text(language))
    key, balance = balanced_key(rows, weights, numbering, np.exp2(model.uni), rng)
    letter_of = key.letters(rows)
    plain = plain_stock(language, max(len(labels), DRY_WORDS), 500 + (seed * 1511) % 6000)
    writer = Writer(classes, weights, letter_of, plain)

    def dry(*parts: object) -> np.random.Generator:
        return streams.np_rng(SEED, "plant dry", shape.name, str(axis), language, seed, *parts)

    wanted_class, wanted_stem = neighbours(shape)
    never, _ = writer.shares(Knobs(0.0, 0.0, 0.0), dry("never"))
    always, _ = writer.shares(Knobs(0.0, 0.0, 1.0), dry("always"))
    if wanted_class >= always:
        same, twice = 1.0, min(1.0, (wanted_class - always) / (1 - always))
    else:
        same, twice = max(0.0, (wanted_class - never) / max(1e-9, always - never)), 0.0
    low, high = 0.0, 1.0
    for step in range(STAY_STEPS):
        stay = (low + high) / 2
        _, own_stem = writer.shares(Knobs(stay, twice, same), dry(step))
        low, high = (stay, high) if own_stem < wanted_stem else (low, stay)
    _, at_none = writer.shares(Knobs(0.0, twice, same), dry("none"))
    knobs = Knobs(0.0 if at_none >= wanted_stem else (low + high) / 2, twice, same)

    written, truth = writer.write(knobs, sum(label in number_of for label in labels), rng)
    wrong = slips.random(len(written)) < errors / 2
    for at in np.flatnonzero(wrong):
        written[at] = int(slips.choice(len(classes), p=weights / weights.sum()))

    carried = iter(zip(written, truth))
    pages, letters = [], []
    for page in shape.pages:
        lines, page_truth = [], []
        for line in page:
            new = [carried_or_kept(label, label in number_of, carried, classes) for label in line]
            for at in range(len(new) - 1):
                if slips.random() < errors / 2:
                    new[at], new[at + 1] = new[at + 1], new[at]
            lines.append(tuple(label for label, _ in new))
            page_truth += [letter for _, letter in new]
        pages.append(tuple(lines))
        letters.append(np.array(page_truth, dtype=np.int64))
    name = f"plant {language} errors {errors} on {shape.name}"
    return Plant(Marked(name, tuple(pages)), tuple(letters), numbering, key, knobs, balance)


def plain_stock(language: str, letters: int, skip: int) -> np.ndarray:
    """
    The plain text of a plant: PLAIN_STOCK times the letters needed when the held-out text has them (a key that
    cannot write some letter skips it and uses more of the text), else as many times as it has; the start is the
    same either way.

    Raises:
        ValueError: The held-out text is shorter than `skip + letters`.
    """
    for times in range(PLAIN_STOCK, 1, -1):
        try:
            return folded17.plain(language, times * letters, skip)
        except ValueError:
            continue
    return folded17.plain(language, letters, skip)


def carried_or_kept(label: Label, written: bool, carried, classes: list[Label]) -> tuple[Label, int]:
    """The next word of the plant and its letter; a word the key cannot write stays as it is and carries none (-1)."""
    if not written:
        return label, -1
    number, letter = next(carried)
    return classes[number], letter


def balanced_key(
    rows: np.ndarray, weights: np.ndarray, numbering: Numbering, shares: np.ndarray, rng: np.random.Generator
) -> tuple[additive_key.Key, float]:
    """
    A key under which the words of the classes of every letter come near the language's share of the letter: from a
    random key in reach, BALANCE_MOVES single moves (a parameter to a value in its reach, or two places of the
    alphabet swapped) annealed on the sum of |words of the letter - its share of the words|. A given parameter (the
    place of an anchor on the row) keeps its value.

    Returns:
        The key and that sum over the number of words (0 = the letters' shares exactly).
    """
    stream = additive_key.Stream([rows], numbering.spans, numbering.fixed)
    key = stream.random_key(rng)
    theta, sigma = key.theta.copy(), key.sigma.copy()
    target = shares / shares.sum() * weights.sum()

    def off() -> float:
        letters = sigma[theta[rows].sum(1) % additive_key.LETTERS]
        return float(np.abs(np.bincount(letters, weights=weights, minlength=additive_key.LETTERS) - target).sum())

    now = off()
    best = (now, theta.copy(), sigma.copy())
    heats = np.geomspace(weights.sum() / 50, 0.5, BALANCE_MOVES)
    for heat in heats:
        if rng.random() < additive_key.LETTERS / (len(theta) + additive_key.LETTERS):
            i, j = rng.choice(additive_key.LETTERS, 2, replace=False)
            sigma[[i, j]] = sigma[[j, i]]
            found = off()
            if found - now > heat * rng.exponential():
                sigma[[i, j]] = sigma[[j, i]]
                continue
        else:
            param = int(rng.integers(len(theta)))
            had = theta[param]
            theta[param] = stream.random_values(np.array([param]), rng)[0]
            found = off()
            if found - now > heat * rng.exponential():
                theta[param] = had
                continue
        now = found
        if now < best[0]:
            best = (now, theta.copy(), sigma.copy())
    return additive_key.Key(best[1], best[2]), best[0] / float(weights.sum())


class Writer:
    """Writes the letters of a plain text by classes of words under a key (module, Plant)."""

    def __init__(self, classes: list[Label], weights: np.ndarray, letter_of: np.ndarray, plain: np.ndarray) -> None:
        self.weights = weights
        self.letter_of = letter_of
        self.stem_of = dealt_values.numbered([label[0] for label in classes])
        self.of_letter = {int(letter): np.flatnonzero(letter_of == letter) for letter in np.unique(letter_of)}
        self.of_both: dict[tuple[int, int], np.ndarray] = {}
        for letter, mine in self.of_letter.items():
            for stem in np.unique(self.stem_of[mine]):
                self.of_both[letter, int(stem)] = mine[self.stem_of[mine] == stem]
        self.plain = plain[np.isin(plain, list(self.of_letter))]

    def drawn(self, among: np.ndarray, draw: np.random.Generator) -> int:
        weights = self.weights[among]
        return int(among[draw.choice(len(among), p=weights / weights.sum())])

    def write(self, knobs: Knobs, count: int, draw: np.random.Generator) -> tuple[list[int], list[int]]:
        """Per word the class that writes it and the letter it carries."""
        out: list[int] = []
        letters = iter(self.plain)
        before = None
        while len(out) < count:
            if before is not None and draw.random() < knobs.twice:
                out.append(before)
                continue
            letter = int(next(letters))
            near = None if before is None else self.of_both.get((letter, int(self.stem_of[before])))
            if before is not None and self.letter_of[before] == letter and draw.random() < knobs.same:
                choice = before
            elif near is not None and draw.random() < knobs.stay:
                choice = self.drawn(near, draw)
            else:
                choice = self.drawn(self.of_letter[letter], draw)
            out.append(choice)
            before = choice
        return out, [int(self.letter_of[number]) for number in out]

    def shares(self, knobs: Knobs, draw: np.random.Generator) -> tuple[float, float]:
        """The shares of neighbours of the same class and of the same stem in a dry run of DRY_WORDS words."""
        written = np.array(self.write(knobs, DRY_WORDS, draw)[0])
        stem = self.stem_of[written]
        return float((written[1:] == written[:-1]).mean()), float((stem[1:] == stem[:-1]).mean())


def neighbours(text: Marked) -> tuple[float, float]:
    """The shares of neighbouring words (page by page) of the same class and of the same stem."""
    same_class = same_stem = pairs = 0
    for page in text.pages:
        labels = page_labels(page)
        same_class += sum(a == b for a, b in itertools.pairwise(labels))
        same_stem += sum(a[0] == b[0] for a, b in itertools.pairwise(labels))
        pairs += max(0, len(labels) - 1)
    return same_class / max(1, pairs), same_stem / max(1, pairs)


def entropy(items: list[Hashable]) -> float:
    counts = np.array(list(collections.Counter(items).values()), dtype=float)
    share = counts / counts.sum()
    return float(-(share * np.log2(share)).sum())


def profile(text: Marked, axis: Axis) -> dict[str, float]:
    """What a plant is held against the manuscript by: entropies (bits), neighbours, unread share, sizes."""
    labels = text.labels()
    numbering = numbered([label for page in text.learning() for label in page_labels(page)], axis)
    held = numbering.rows([label for page in text.held_out() for label in page_labels(page)], axis)
    same_class, same_stem = neighbours(text)
    return {
        "words": len(labels),
        "classes": len(set(labels)),
        "parameters": len(numbering.number),
        "class_bits": round(entropy(labels), 3),
        "stem_bits": round(entropy([label[0] for label in labels]), 3),
        "adjustment_bits": round(entropy([label[1] for label in labels]), 3),
        "same_class": round(same_class, 4),
        "same_stem": round(same_stem, 4),
        "unread": round(float((held < 0).any(1).mean()), 4),
    }


def letters_back(found: Read, truth: tuple[np.ndarray, ...]) -> float:
    """Of the held-out words that were read, the share read as the letter the plant wrote there."""
    good = total = 0
    for letters, wrote in zip(found.letters, truth[1::2]):
        total += int((letters >= 0).sum())
        good += int(((letters == wrote) & (letters >= 0)).sum())
    return good / max(1, total)
