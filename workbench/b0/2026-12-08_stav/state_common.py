"""
Readers of "a word is not read by a fixed table but in a STATE the word before left behind: the end of word i - 1
sets the wheel for word i, and the seam between words is the print of that passage". The hypothesis comes from the
break of the reader of two letters per word (8 Dec 2026) and, independently, from an outside reader; it is not a
thesis of RemoteFox. The texts, the views, the readers, the nulls, the planted texts, the profile with the seam.
Shared by state_run.py, state_show.py and the tests.

Word      the first reading of box.sources (`ch`, `sh` signs of the wheel, a bench with a tall sign one unit); its
          stem N4 and its edit (prefix, number of `e`, ending) by box.battery.edit_digits.
Text      "hand 2" f75r .. f80v and "hand 3" f103r .. f108v (12 or 6 pages), "f57r+f88v>f66r" (pages f57r, f66r,
          f88v). Pages alternately: the 1st, 3rd, ... learning, the 2nd, 4th, ... held out (f66r is held out).
Clean     axis `clean` of the text, beside the raw one (an outside reader's, after facts I374, I396, I385):
            clean        every word cut after a unit ending in `l` unless the pair (`l`, the first sign of the
                         next unit) stands inside an item of the wheel (box.wheel.windows.ring_items, rings 1 to 4;
                         the joints of workbench/b0/2026-11-24_slovo/slovo_wordwise_null.py, cut_after_l, written
                         again here so that a pool job can import it; a test holds it to the original):
                         an uncut `l`-word swallows a seam and moves every state after it by one word. And the
                         first line of every paragraph left out (it is another kind of text, a setting).
            clean+bench  the same with a bench read as `e` + its tall sign + `e` (sources.BENCH_BEFORE_9NOV).
State     what word i is read in. Observable (families S1 to S3): a feature of word i - 1, by the grain
            last    its last unit
            end7    its ending: dy / y / n (`aiin`, `ain`, `n`) / l / r / s / other
            end6    dy / y / n / l / r or s / other
            end3    y or dy / n, l, r, s / other
            end2    y or dy / other
            mask    the end after the longest of the 24 starts of pair_common.STEMS when the mask over `e e o d y`
                    writes it or it is one sign of the family of `a`; else `other`
            anchor  the place of the anchor of its stem on the row of ring 2 (box.battery.stem_runs, the view's
                    rule), a stem with no sign of the row its own state
          Axis `reset`: the state is set anew (to the state START) at every line, or only at every paragraph (it
          then runs over the ends of lines). Axis `opening`: the first word after a reset is `read` in the state
          START, or it is a `setting`: it carries nothing and only hands its state on. Axis `bench`: a word that
          holds a bench with a tall sign (`cth ckh cph cfh`) sets the state anew: `zero` = it is read in the state
          START whatever stood before it; `step` (additive families) = a searched value per bench is added. Both
          act on the word with the bench alone. `held` = the bench changes the setting for the words AFTER it: the
          state of a word is the pair (what the word before hands on, the last bench written since the reset, none
          before the first), until the next bench or the next reset.
Edit      axis `edit` of S1, S2K, S4E, S4WE: `whole` = one searched value per edit (prefix, number of `e`, ending
          together), `parts` = the sum of a value per prefix, per number of `e` and per ending (fewer numbers; with
          `whole` the searches of S1, S2K and S4WE did not return a planted key on 12 pages).
Families  S1    the state shifts the key: L = alphabet[(pos(stem) + delta(edit) + s(state)) mod 17]; pos is the
                place of the stem's anchor on the row (a stem with no sign of the row: a searched place per first
                sign), delta, s and the order of the alphabet are searched (box.battery.additive_key).
          S1A   the stem alone under the state: L = alphabet[(pos(stem) + s(state)) mod 17]; the edit carries no
                letter, it only hands the state on. Added after the profiles of the plants: with a shift per edit
                in the sum the classes of words mix every start and a plant of S1 has no seam.
          S2A   the same with a free table: L = g(anchor of the stem, state), one letter per word.
          S2K   the state picks the table of shifts: L = alphabet[(pos(stem) + delta(edit, state)) mod 17].
          S2P   two letters per word, L1 = f(stem), L2 = g(edit, state): the reader of two letters per word with
                the second half read by the seam (free many-to-one maps, box.battery.many_to_one_groups).
          S2M   its mirror: L1 = f(stem, state), L2 = g(edit).
          S2E   one letter per word, L = g(edit, state); the stem carries nothing.
          S3    the letter is the passage: one letter per SEAM, L = g(state, start of word i); `start`:
                start3 (the stem has a tall sign in its first two units / begins with `ch`, `sh` / other) or
                fine (prefix and the first unit of the stem). The inside of a word carries nothing.
          S3W   the seam gives one letter and the word another: g(state, start), then f(stem), interleaved.
          S4W   a hidden state with memory: pos_i = (pos_(i-1) + step(word i)) mod 17, L_i = alphabet[pos_i],
                pos = 0 before the first word after a reset. The step is the place of the stem's anchor on the row.
          S4E   the step is delta(edit), searched.
          S4WE  the step is the place of the anchor + delta(edit).
          K0, A0  the readers without a state, for the cross check only: K0 = alphabet[(pos + delta(edit)) mod 17]
                (pair_common family K), A0 = two letters per word, stem | edit (pair_common family A).
Search    additive (S1, S1A, S2K): two starts, the better by the score of the learning pages: the additive key
          annealed from a hot start (staged_common.direct_additive, the search of fact I434), and the key fitted
          to free letters of the classes found by the staged search (staged_common.staged_additive, fact I431).
          Free maps: many_to_one_groups.staged_search, a channel of homophones per letter of
          the word. Walk (S4): the searched steps and the order of the alphabet annealed together on the trigram of
          the language over the learning pages (walk_search), then an ascent; no channel of homophones (a step is
          not a class of a letter).
Battery   the held-out letters as decrypt.Reading (a section per page, a letter one place, an unread one a slip),
          decrypt.solve(shifts=False), decrypt.segment (spoj_common.judged): C and E.
Nulls     each through the same reader and battery, searched anew:
            line      the inner words of every line in a new order; the states are derived anew
            seam      the words of a page dealt among the places of the words with the same first unit, the same
                      last unit and the same state handed on: every pair (end of word i - 1, start of word i) and
                      every state stays where it is, gone is which word stands in which state. For S3, S3W, S1A
                      and S2A, where the letter is a function of the seam alone (state and start, or state and
                      anchor), instead SEGMENTS of one to four words inside a line change places within the page
                      when their first words have the same start (anchor) and their last words hand on the same
                      state: the pairs stay as a multiset, their order goes. (With a held bench a moved
                      segment would change the states after it, so there the words are dealt one by one, a bench
                      only for the same bench.)
            adjust    the edits dealt among the words of a page with the same stem AND the same state; the states
                      stay as they were
            halves    the states moved on by one word within the page: word i is read in the state of word i - 1
            r2_order  S4W: the seventeen places of the row in a random order
Plant     Latin written by the rule of a view on the shape of a stretch with its OWN words, no filler, no slips: a
          key of the view's kind is annealed so that the shares of the types of words the scribe is EXPECTED to
          write come near the stretch's own (`balance`: half the sum of the absolute differences, 0 = the same);
          in S1 the shifts of the states are given, all different, and not annealed (annealed, they all come out
          equal and the plant has no state). `depends` says how much of the key the state changes: the chance that
          a word, by its count, writes another unit in two states drawn by their shares. The scribe then goes word
          by word, knows the state from the word he wrote last, and draws BY COUNT a word of the stretch that
          writes the next letter (or two) in that state, among those after which the letter that follows can still
          be written; he has no liking of his own for a word after an ending, so a seam of the plant comes from
          the rule alone. A letter no word can write is skipped (`skipped`); when two thirds of the plain text are
          skipped the stock of text runs out and the plant is UNWRITABLE (Unwritable): the rule cannot write the
          language with the words of the stretch. profile() holds a plant against the manuscript: types,
          neighbours, the seam in bits (I(last unit of the word before; first unit of the word) inside lines minus
          the lines shuffled) and the bench at the start of a word after `-n -r -s` against after `-y -o`.
Merged    what the stem level and the edit of box.battery.edit_digits merge; `p` and `f` one place of the row.
"""

from __future__ import annotations

import functools
import collections
import dataclasses
from dataclasses import dataclass
from collections.abc import Hashable

import numpy as np

import pair_common as pair
import anchor_common as anchor
import staged_common as staged
from box import sources
from box.wheel import windows
from box.battery import stem_runs
from box.battery import edit_digits
from box.battery import additive_key
from box.battery import many_to_one_groups
from box.control import streams
from box.control import line_nulls
from box.plaintext import folded17

SEED = 20261208
DRAWS = 20
LETTERS = folded17.SIZE
PLACES = stem_runs.PLACES
UNITS = {
    "hand 2": pair.UNITS["hand 2"],
    "hand 3": pair.UNITS["hand 3"],
    "f57r+f88v>f66r": ("f57r", "f66r", "f88v"),
}
START = "^"
STATES = ("last", "end7", "end6", "end3", "end2", "mask", "anchor")
STARTS = ("start3", "fine")
KIND = {
    "S1": "additive",
    "S1A": "additive",
    "S2A": "free",
    "S2K": "additive",
    "S2P": "free",
    "S2M": "free",
    "S2E": "free",
    "S3": "free",
    "S3W": "free",
    "S4W": "walk",
    "S4E": "walk",
    "S4WE": "walk",
    "K0": "pair",
    "A0": "pair",
}
PER_WORD = {"S2P": 2, "S2M": 2, "S3W": 2, "A0": 2}
NULLS = {
    "S1": ("line", "seam", "adjust", "halves"),
    "S1A": ("line", "seam", "halves"),
    "S2A": ("line", "seam", "halves"),
    "S2K": ("line", "seam", "adjust", "halves"),
    "S2P": ("line", "seam", "adjust", "halves"),
    "S2M": ("line", "seam", "adjust", "halves"),
    "S2E": ("line", "seam", "adjust", "halves"),
    "S3": ("line", "seam"),
    "S3W": ("line", "seam"),
    "S4W": ("line", "seam", "r2_order"),
    "S4E": ("line", "seam", "adjust"),
    "S4WE": ("line", "seam", "adjust"),
    "K0": ("line",),
    "A0": ("line",),
}
PAIR_AXIS = {"K0": pair.Axis("K", rule="tall"), "A0": pair.Axis("A", "stem", "12")}
BUDGET = pair.BUDGET
STAGED = pair.STAGED
STAGES = pair.STAGES
BALANCE_MOVES = 20000
SEGMENTED = ("S3", "S3W", "S1A", "S2A")
SEGMENT = 4
SEGMENT_TRIES = 30
BENCHES = ("cth", "ckh", "cph", "cfh")
CLEAN = ("raw", "clean", "clean+bench")
WHOLE_SIGNS = ("ch", "sh", *BENCHES)
BARE_OF_BENCH = {"ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}
AFTER_LIQUID = ("n", "r", "s")
AFTER_VOWEL = ("y", "o")


@dataclass(frozen=True)
class View:
    """A reader (module, Families) with its axes; `state` is the grain of the state, `start` that of S3."""

    family: str
    state: str = ""
    start: str = ""
    reset: str = "line"
    opening: str = "read"
    rule: str = "tall"
    edit: str = "whole"
    bench: str = ""

    def __str__(self) -> str:
        words = [self.family]
        if self.bench:
            words.append(f"bench {self.bench}")
        if self.edit != "whole":
            words.append(f"edit {self.edit}")
        if self.state:
            words.append(f"state {self.state}")
        if self.start:
            words.append(f"start {self.start}")
        if KIND[self.family] != "pair":
            words.append(f"reset {self.reset}")
        if self.opening != "read":
            words.append(f"opening {self.opening}")
        if self.rule != "tall":
            words.append(f"rule {self.rule}")
        return " ".join(words)

    @property
    def per_word(self) -> int:
        return PER_WORD.get(self.family, 1)

    @property
    def kind(self) -> str:
        return KIND[self.family]


@dataclass(frozen=True)
class Columns:
    """
    A text as a reader sees it: per word its stem, edit and start, the state it is read in, whether it is the first
    word after a reset, and its page.
    """

    name: str
    pages: int
    stem: tuple[Hashable, ...]
    edit: tuple[Hashable, ...]
    start: tuple[Hashable, ...]
    state: tuple[Hashable, ...]
    opens: np.ndarray
    page: np.ndarray
    bench: tuple[str, ...] = ()

    def __len__(self) -> int:
        return len(self.stem)

    def learning(self) -> np.ndarray:
        return self.page % 2 == 0


class Unwritable(ValueError):
    """The rule of a view cannot write the language with the words of a stretch (module, Plant)."""


@dataclass(frozen=True)
class Plant:
    text: pair.Text
    truth: tuple[np.ndarray, ...]
    balance: float
    skipped: float
    depends: float = float("nan")


@dataclass
class WalkFound:
    """A search of a walk: the walk and the score found (log2 of the trigram over its words)."""

    walk: Walk
    score: float


@dataclass(frozen=True)
class WalkBudget:
    restarts: int = 6
    moves: int = 30000
    hot: float = 60.0
    cold: float = 0.1
    sweeps: int = 12


WALK = WalkBudget()


def manuscript(unit: str, pages: int | None = None, clean: str = "raw") -> pair.Text:
    """
    The first `pages` pages of a unit (UNITS) from box.sources, the first reading of every word (module, Clean).

    Raises:
        ValueError: Another axis of the text.
    """
    if clean not in CLEAN:
        raise ValueError(f"clean {clean!r}: one of {', '.join(CLEAN)}")

    names = UNITS[unit][:pages]
    alphabet = sources.BENCH_BEFORE_9NOV if clean == "clean+bench" else sources.CANON
    units, written, loci, page_of, paragraph_of, line_of = [], [], [], [], [], []
    paragraph = line = 0
    for number, name in enumerate(names):
        for lines in sources.page(name, alphabet=alphabet)[0].paragraphs:
            for at, words in enumerate(lines):
                if clean != "raw" and at == 0:
                    continue
                for word in words:
                    found = word_units(word)
                    for piece in cut_after_l(found) if clean != "raw" else [found]:
                        if not piece:
                            continue

                        units.append(piece)
                        written.append(word.written)
                        loci.append(word.locus)
                        page_of.append(number)
                        paragraph_of.append(paragraph)
                        line_of.append(line)
                line += 1
            paragraph += 1
    title = f"{unit} {len(names)} pages" + ("" if clean == "raw" else f" {clean}")
    return pair.Text(
        title, names, tuple(units), tuple(written), tuple(loci),
        np.array(page_of), np.array(paragraph_of), np.array(line_of),
    )  # fmt: skip


def word_units(word: sources.Word) -> edit_digits.Units:
    """A word in its units: a unit with one reading as it is, a bench with three orders as `e`, its sign, `e`."""
    out: list[str] = []
    for readings in word.units:
        out += readings[0] if len(readings) == 1 else next(one for one in readings if one[0] == one[-1] == "e")
    return tuple(out)


@functools.cache
def joined_after_l() -> frozenset[str]:
    """The signs that follow `l` inside an item of the wheel (rings 1 to 4): no joint of two words there."""
    items = [item for ring in (1, 2, 3, 4) for item in windows.ring_items(ring)]
    return frozenset(after for item in items for sign, after in zip(item, item[1:]) if sign == "l")


def cut_after_l(units: edit_digits.Units) -> list[edit_digits.Units]:
    """A word cut at its joints after `l` (module, Clean)."""
    pieces, piece = [], []
    for unit, after in zip(units, [*units[1:], None]):
        piece.append(unit)
        if after is None or unit[-1] != "l":
            continue

        first = after if after in WHOLE_SIGNS else after[0]
        if BARE_OF_BENCH.get(first, first) not in joined_after_l():
            pieces.append(tuple(piece))
            piece = []
    return [*pieces, tuple(piece)]


def bench_of(units: edit_digits.Units) -> str:
    """The first bench with a tall sign of a word, `` for a word with none."""
    return next((unit for unit in units if unit in BENCHES), "")


@functools.cache
def model_of(language: str) -> folded17.Model:
    return folded17.trained(language, folded17.held_out_text(language))


@functools.cache
def ending_of(units: edit_digits.Units) -> str:
    """The ending of a word in seven classes (module, State, end7)."""
    last = units[-1]
    if last == "y":
        return "dy" if len(units) > 1 and units[-2] == "d" else "y"
    return last[-1] if last[-1] in ("n", "l", "r", "s") else "other"


@functools.cache
def handed_on(units: edit_digits.Units, grain: str, rule: str) -> Hashable:
    """
    The state a word hands on to the word after it (module, State).

    Raises:
        ValueError: An unknown grain.
    """
    if grain == "":
        return ""
    if grain == "last":
        return units[-1]
    if grain == "anchor":
        return stem_runs.anchor(pair.anchor_head(edit_digits.stem(units)), rule)
    if grain == "mask":
        stem = max((stem for stem in pair.STEMS if units[: len(stem)] == stem), key=len, default=())
        end = units[len(stem) :]
        return "".join(end) if stem and end in pair.mask_ends() else "other"
    if grain not in STATES:
        raise ValueError(f"unknown grain of the state {grain!r}: one of {', '.join(STATES)}")

    ending = ending_of(units)
    if grain == "end7":
        return ending
    if grain == "end6":
        return "rs" if ending in ("r", "s") else ending
    if ending in ("dy", "y"):
        return "y"
    return "liquid" if grain == "end3" and ending in ("n", "l", "r", "s") else "other"


@functools.cache
def start_of(units: edit_digits.Units, grain: str) -> Hashable:
    """
    The start of a word (module, Families, S3).

    Raises:
        ValueError: An unknown grain.
    """
    if grain == "":
        return ""

    prefix, head = edit_digits.split_prefix(units)
    if grain == "fine":
        return "".join(prefix), head[0]
    if grain != "start3":
        raise ValueError(f"unknown grain of the start {grain!r}: one of {', '.join(STARTS)}")
    if any(unit in edit_digits.TALL for unit in head[:2]):
        return "tall"
    return "bench" if head[0] in ("ch", "sh") else "other"


def resets(text: pair.Text, reset: str) -> np.ndarray:
    """
    Per word whether the state is set anew before it: the first word of a line, or of a paragraph.

    Raises:
        ValueError: Another reset.
    """
    if reset not in ("line", "paragraph"):
        raise ValueError(f"reset {reset!r}: line or paragraph")

    of = text.line if reset == "line" else text.paragraph
    return np.concatenate([[True], of[1:] != of[:-1]]) if len(of) else np.zeros(0, dtype=bool)


def states_of(handed: tuple[Hashable, ...], opens: np.ndarray) -> tuple[Hashable, ...]:
    """Per word the state it is read in: START after a reset, else what the word before hands on."""
    return tuple(START if first else handed[at - 1] for at, first in enumerate(opens))


def columns_of(text: pair.Text, view: View) -> Columns:
    opens = resets(text, view.reset)
    handed = tuple(handed_on(units, view.state, view.rule) for units in text.units)
    bench = tuple(bench_of(units) if view.bench else "" for units in text.units)
    states = states_of(handed, opens) if view.state else ("",) * len(text)
    if view.bench == "zero":
        states = tuple(START if held else state for state, held in zip(states, bench))
    if view.bench == "held":
        states, bench = tuple(zip(states, held_benches(bench, opens))), ("",) * len(text)
    return Columns(
        text.name,
        len(text.pages),
        tuple(edit_digits.stem(units) for units in text.units),
        tuple(edit_digits.edit(units) for units in text.units),
        tuple(start_of(units, view.start) for units in text.units),
        states,
        opens,
        text.page,
        bench,
    )


def held_benches(bench: tuple[str, ...], opens: np.ndarray) -> list[str]:
    """Per word the last bench of the words before it since the reset, `` before the first."""
    out, held = [], ""
    for mine, first in zip(bench, opens):
        held = "" if first else held
        out.append(held)
        held = mine or held
    return out


def row_label(stem: edit_digits.Units, rule: str) -> tuple[str, Hashable]:
    """The parameter of the place of a stem: its anchor on the row, or the first sign of a stem with none."""
    head = pair.anchor_head(stem)
    place = stem_runs.anchor(head, rule)
    return ("bare", head[0]) if place == stem_runs.BARE else ("row", place)


def edit_labels(edit: edit_digits.Edit, how: str, *beside: Hashable) -> tuple:
    """
    The parameters of an edit (module, Edit); `beside` goes into every label (the state that picks the table).

    Raises:
        ValueError: Another way.
    """
    if how == "whole":
        return (("edit", edit, *beside),)
    if how != "parts":
        raise ValueError(f"edit {how!r}: whole or parts")
    return (("prefix", edit.prefix, *beside), ("e", edit.e, *beside), ("ending", edit.ending, *beside))


def labels_of(
    view: View, stem: Hashable, edit: edit_digits.Edit, start: Hashable, state: Hashable, bench: str = ""
) -> tuple:
    """
    A word in a state as the reader of a view takes it: per letter of the word the labels of its parameters (an
    additive letter or a step: several, their values are summed; a free letter: one, the class).

    Raises:
        ValueError: A family with no labels, or the bench as a step in a family that sums nothing.
    """
    family = view.family
    if view.bench == "step":
        if view.kind != "additive":
            raise ValueError(f"bench step needs an additive family, not {family}")
        plain = labels_of(dataclasses.replace(view, bench=""), stem, edit, start, state)
        return ((*plain[0], ("bench", bench)),)
    if family == "S1":
        return ((row_label(stem, view.rule), *edit_labels(edit, view.edit), ("state", state)),)
    if family == "S1A":
        return ((row_label(stem, view.rule), ("state", state)),)
    if family == "S2A":
        return ((("anchor", row_label(stem, view.rule), state),),)
    if family == "S2K":
        return ((row_label(stem, view.rule), *edit_labels(edit, view.edit, state)),)
    if family == "S2P":
        return ((("stem", stem),), (("edit", edit, state),))
    if family == "S2M":
        return ((("stem", stem, state),), (("edit", edit),))
    if family == "S2E":
        return ((("edit", edit, state),),)
    if family == "S3":
        return ((("seam", state, start),),)
    if family == "S3W":
        return ((("seam", state, start),), (("stem", stem),))
    if family == "S4W":
        return ((row_label(stem, view.rule),),)
    if family == "S4E":
        return (edit_labels(edit, view.edit),)
    if family == "S4WE":
        return ((row_label(stem, view.rule), *edit_labels(edit, view.edit)),)
    raise ValueError(f"the family {family!r} has no labels")


def word_labels(cols: Columns, view: View) -> list[tuple]:
    bench = cols.bench or ("",) * len(cols)
    table = {key: labels_of(view, *key) for key in set(zip(cols.stem, cols.edit, cols.start, cols.state, bench))}
    return [table[key] for key in zip(cols.stem, cols.edit, cols.start, cols.state, bench)]


def idle(cols: Columns, view: View) -> np.ndarray:
    """Per word whether it carries nothing: the first word after a reset when the opening is a setting."""
    return cols.opens if view.opening == "setting" else np.zeros(len(cols), dtype=bool)


def read(
    cols: Columns, view: View, model: folded17.Model, rng: np.random.Generator, order: np.ndarray | None = None,
    record: list | None = None,
) -> pair.Read:  # fmt: skip
    """
    The key of a view searched on the learning pages, every page read with it (module).

    Args:
        order: The place every place of the row is taken for (the null r2_order); left out, the row as it is.
        record: When given, the search is appended to it (staged_common.Searched, or WalkFound), for
            planted_gap().
    """
    quiet = idle(cols, view)
    seen = cols.learning() & ~quiet
    labels = word_labels(cols, view)
    if view.kind == "free":
        every, learned, letters, searched = read_free(cols, labels, quiet, seen, model, rng)
    elif view.kind == "additive":
        every, learned, letters, searched = read_additive(cols, labels, quiet, seen, model, rng, order)
    else:
        every, learned, letters, searched = read_walk(cols, labels, seen, model, rng, order)
    if record is not None:
        record.append(searched)

    held = tuple(every[cols.page == number].reshape(-1) for number in range(1, cols.pages, 2))
    count = sum(len(page) for page in held)
    unread = sum(int((page < 0).sum()) for page in held) / max(1, count)
    out = ~cols.learning()
    return pair.Read(
        held,
        unread,
        float(quiet[out].mean()) if out.any() else 0.0,
        anchor.order_of(list(held), model),
        learned / max(1, letters),
        letters,
        every,
    )


def read_free(
    cols: Columns, labels: list[tuple], quiet: np.ndarray, seen: np.ndarray, model: folded17.Model,
    rng: np.random.Generator,
) -> tuple[np.ndarray, float, int, staged.Searched]:  # fmt: skip
    """Free many-to-one maps, a group per letter of the word; per word its letters, the score and its letters."""
    columns, sizes = [], []
    for slot in range(len(labels[0])):
        number, size = pair.numbered_seen(tuple(found[slot][0] for found in labels), seen)
        columns.append(np.where((number >= 0) & ~quiet, sum(sizes) + number, -1))
        sizes.append(size)
    symbols = np.column_stack(columns)
    groups = np.repeat(np.arange(len(sizes)), sizes)
    chains = [
        run.reshape(-1)
        for number in range(0, cols.pages, 2)
        for run in pair.runs_of(np.where(seen[:, None], symbols, -1)[cols.page == number])
    ]
    found = many_to_one_groups.staged_search(chains, sum(sizes), groups, model, BUDGET, rng, STAGED)
    every = np.where(symbols >= 0, found.key[np.where(symbols >= 0, symbols, 0)], -1)
    stream = many_to_one_groups.Stream(chains, sum(sizes), groups)
    return every, found.score, found.letters, staged.Searched(stream, found)


def param_rows(labels: list[tuple], seen: np.ndarray) -> tuple[np.ndarray, int]:
    """
    Per word the row of its parameters (the one additive letter or step of the word) and their number: the
    seventeen places of the row first, then every other label of the `seen` words; -1 for a label they did not have.
    """
    width = len(labels[0][0])
    columns = []
    params = PLACES
    for part in range(width):
        mine = [found[0][part] for found in labels]
        on_row = np.array([label[0] == "row" for label in mine], dtype=bool)
        number, size = pair.numbered_seen(tuple(mine), seen & ~on_row)
        place = np.array([label[1] if label[0] == "row" else 0 for label in mine], dtype=np.int64)
        columns.append(np.where(on_row, place, np.where(number >= 0, params + number, -1)))
        params += size
    return np.column_stack(columns), params


def row_fixed(params: int, order: np.ndarray | None) -> np.ndarray:
    given = np.arange(PLACES) if order is None else np.asarray(order, dtype=np.int64)
    return np.concatenate([given, np.full(params - PLACES, -1)]).astype(np.int64)


def read_additive(
    cols: Columns, labels: list[tuple], quiet: np.ndarray, seen: np.ndarray, model: folded17.Model,
    rng: np.random.Generator, order: np.ndarray | None,
) -> tuple[np.ndarray, float, int, staged.Searched]:  # fmt: skip
    """The additive key over the rows of parameters, the better of two starts (module, Search)."""
    rows, params = param_rows(labels, seen)
    rows = np.where(quiet[:, None], -1, rows)
    chains = [
        run
        for number in range(0, cols.pages, 2)
        for run in pair.runs_of(np.where(seen[:, None], rows, -1)[cols.page == number])
    ]
    spans = np.full(params, additive_key.FREE, dtype=np.int64)
    stream = additive_key.Stream(chains, spans, row_fixed(params, order))
    starts = (
        staged.direct_additive(stream, model, BUDGET, rng),
        staged.staged_additive(stream, model, BUDGET, rng, STAGES),
    )
    found = max(starts, key=lambda one: one.score)
    return found.key.letters(rows)[:, None], found.score, found.letters, staged.Searched(stream, found)


class Walk:
    """
    The words of the learning pages as steps on the row: per word the row of its parameters, the first word of its
    stretch (where the place is 0 again) and its page (the context of letters does not leave the page).
    """

    def __init__(self, rows: np.ndarray, opens: np.ndarray, page: np.ndarray, fixed: np.ndarray) -> None:
        self.rows = rows
        self.fixed = fixed
        self.free = np.flatnonzero(fixed < 0)
        at = np.arange(len(rows))
        self.first = np.maximum.accumulate(np.where(opens, at, 0)) if len(rows) else at
        self.one = np.where((at >= 1) & (page[np.maximum(at - 1, 0)] == page), at - 1, len(rows))
        self.two = np.where((at >= 2) & (page[np.maximum(at - 2, 0)] == page), at - 2, len(rows))

    def places(self, theta: np.ndarray) -> np.ndarray:
        steps = theta[self.rows].sum(1)
        total = np.cumsum(steps)
        return (total - (total - steps)[self.first]) % LETTERS

    def score(self, theta: np.ndarray, sigma: np.ndarray, model: folded17.Model) -> float:
        letters = np.append(sigma[self.places(theta)], folded17.START)
        return float(model.tri[letters[self.two], letters[self.one], letters[:-1]].sum())

    def random(self, rng: np.random.Generator) -> np.ndarray:
        return np.where(self.fixed >= 0, self.fixed, rng.integers(0, LETTERS, len(self.fixed)))


def walk_search(
    walk: Walk, model: folded17.Model, rng: np.random.Generator, budget: WalkBudget = WALK
) -> tuple[np.ndarray, np.ndarray, float]:
    """
    The searched steps and the order of the alphabet of a walk (module, Search): from `restarts` random starts
    single moves (a step to a random value, two places of the alphabet swapped) annealed from `hot` bits to `cold`,
    then an ascent (every step to its best value, every swap that gains) until a sweep changes nothing.

    Returns:
        The steps, the alphabet and the score (log2 of the trigram over the learning words) of the best start.
    """
    best: tuple[np.ndarray, np.ndarray, float] | None = None
    share = len(walk.free) / (len(walk.free) + LETTERS)
    for _ in range(budget.restarts):
        theta, sigma = walk.random(rng), rng.permutation(LETTERS)
        now = walk.score(theta, sigma, model)
        for heat in np.geomspace(budget.hot, budget.cold, budget.moves):
            if rng.random() < share:
                at = int(rng.choice(walk.free))
                had = theta[at]
                theta[at] = rng.integers(0, LETTERS)
                found = walk.score(theta, sigma, model)
                if now - found > heat * rng.exponential():
                    theta[at] = had
                    continue
            else:
                pair_of = rng.choice(LETTERS, 2, replace=False)
                sigma[pair_of] = sigma[pair_of[::-1]]
                found = walk.score(theta, sigma, model)
                if now - found > heat * rng.exponential():
                    sigma[pair_of] = sigma[pair_of[::-1]]
                    continue
            now = found
        theta, sigma, now = walk_ascent(walk, theta, sigma, now, model, budget.sweeps)
        if best is None or now > best[2]:
            best = (theta.copy(), sigma.copy(), now)
    return best


def walk_ascent(
    walk: Walk, theta: np.ndarray, sigma: np.ndarray, now: float, model: folded17.Model, sweeps: int
) -> tuple[np.ndarray, np.ndarray, float]:
    for _ in range(sweeps):
        before = now
        for at in walk.free:
            had = theta[at]
            values = []
            for value in range(LETTERS):
                theta[at] = value
                values.append(walk.score(theta, sigma, model))
            theta[at] = int(np.argmax(values)) if max(values) > now else had
            now = max(now, max(values))
        for one in range(LETTERS):
            for two in range(one + 1, LETTERS):
                sigma[[one, two]] = sigma[[two, one]]
                found = walk.score(theta, sigma, model)
                if found > now:
                    now = found
                else:
                    sigma[[one, two]] = sigma[[two, one]]
        if now <= before:
            break
    return theta, sigma, now


def walked(rows: np.ndarray, opens: np.ndarray, theta: np.ndarray, sigma: np.ndarray) -> np.ndarray:
    """Per word the letter of a walk; -1 from a word with an unseen parameter to the end of its stretch."""
    known = (rows >= 0).all(1)
    steps = np.where(known, theta[np.where(rows >= 0, rows, 0)].sum(1), 0)
    at = np.arange(len(rows))
    first = np.maximum.accumulate(np.where(opens, at, 0))
    total = np.cumsum(steps)
    lost = np.cumsum(~known)
    broken = (lost - (lost - ~known)[first]) > 0
    return np.where(broken, -1, sigma[(total - (total - steps)[first]) % LETTERS])


def read_walk(
    cols: Columns, labels: list[tuple], seen: np.ndarray, model: folded17.Model, rng: np.random.Generator,
    order: np.ndarray | None,
) -> tuple[np.ndarray, float, int, WalkFound]:  # fmt: skip
    """A walk on the row (module, Families, S4): the steps and the alphabet searched on the learning pages."""
    rows, params = param_rows(labels, seen)
    walk = Walk(rows[seen], cols.opens[seen], cols.page[seen], row_fixed(params, order))
    theta, sigma, score = walk_search(walk, model, rng)
    return walked(rows, cols.opens, theta, sigma)[:, None], score, int(seen.sum()), WalkFound(walk, score)


def planted_gap(
    searched: staged.Searched | WalkFound, cols: Columns, view: View, truth: tuple[np.ndarray, ...],
    model: folded17.Model,
) -> tuple[float, float]:  # fmt: skip
    """
    The score of the key a search found and of the planted key over the same learning words, bits per letter
    (staged_common.planted_score; a walk: the trigram of the letters). A found score UNDER the planted one: the
    text holds the key and the search did not find it; above it: no search would return the planted key.
    """
    seen = cols.learning() & ~idle(cols, view)
    wrote = np.concatenate(truth).reshape(len(cols), -1)[seen]
    if isinstance(searched, WalkFound):
        walk = searched.walk
        letters = np.append(wrote[:, 0], folded17.START)
        planted = float(model.tri[letters[walk.two], letters[walk.one], letters[:-1]].sum())
        return searched.score / max(1, len(wrote)), planted / max(1, len(wrote))

    scored = staged.planted_score(searched, wrote.reshape(-1), model)
    return scored.found, scored.planted


def dealt_within(group: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Per place the place its content comes from: the places of every group dealt among themselves at random."""
    places = np.argsort(group, kind="stable")
    source = np.empty(len(group), dtype=np.int64)
    source[places] = places[np.lexsort((rng.random(len(group)), group[places]))]
    return source


def line_source(text: pair.Text, rng: np.random.Generator) -> np.ndarray:
    every = np.arange(len(text))
    lines = [piece.tolist() for piece in np.split(every, np.flatnonzero(np.diff(text.line)) + 1)]
    return np.array([at for line in line_nulls.inner_order(lines, rng) for at in line], dtype=np.int64)


def seam_source(text: pair.Text, view: View, rng: np.random.Generator) -> np.ndarray:
    """The null `seam` (module, Nulls): per place the word that stands there."""
    if view.family in SEGMENTED and view.bench != "held":
        return segment_source(text, view, rng)

    keys = [
        (int(page), units[0], units[-1], handed_on(units, view.state, view.rule), bench_of(units) if view.bench else "")
        for page, units in zip(text.page, text.units)
    ]
    number: dict[tuple, int] = {}
    group = np.array([number.setdefault(key, len(number)) for key in keys], dtype=np.int64)
    return dealt_within(group, rng)


def segment_source(text: pair.Text, view: View, rng: np.random.Generator) -> np.ndarray:
    """
    The null `seam` of the families whose text is the seam: segments of one to SEGMENT words inside a line change
    places within the page when their first words have the same start (the start of the view; with none, the
    anchor of the stem) and their last words hand on the same state.
    Four tries per word of the text, each looking at SEGMENT_TRIES random places of the page for a partner.
    """
    source = np.arange(len(text))
    if view.start:
        start = [start_of(units, view.start) for units in text.units]
    else:
        start = [
            (row_label(edit_digits.stem(units), view.rule), bench_of(units) if view.bench else "")
            for units in text.units
        ]
    handed = [handed_on(units, view.state, view.rule) for units in text.units]
    line, page = text.line, text.page
    bounds = {int(number): np.flatnonzero(page == number)[[0, -1]] for number in np.unique(page)}
    for _ in range(4 * len(text)):
        one = int(rng.integers(len(text)))
        length = int(rng.integers(1, SEGMENT + 1))
        if one + length > len(text) or line[one] != line[one + length - 1]:
            continue

        low, high = bounds[int(page[one])]
        for two in rng.integers(low, high + 1, SEGMENT_TRIES):
            two = int(two)
            if two + length - 1 > high or line[two] != line[two + length - 1] or abs(two - one) < length:
                continue
            if start[source[one]] != start[source[two]]:
                continue
            if handed[source[one + length - 1]] != handed[source[two + length - 1]]:
                continue

            kept = source[one : one + length].copy()
            source[one : one + length] = source[two : two + length]
            source[two : two + length] = kept
            break
    return source


def null_columns(text: pair.Text, view: View, kind: str, rng: np.random.Generator) -> Columns:
    """
    A null that changes the text (module, Nulls: line, seam, adjust, halves).

    Raises:
        ValueError: Another kind.
    """
    if kind == "line":
        return columns_of(text.with_words(text.name, line_source(text, rng)), view)
    if kind == "seam":
        return columns_of(text.with_words(text.name, seam_source(text, view, rng)), view)

    cols = columns_of(text, view)
    if kind == "adjust":
        number: dict[tuple, int] = {}
        keys = zip(cols.page.tolist(), cols.stem, cols.state)
        group = np.array([number.setdefault(key, len(number)) for key in keys], dtype=np.int64)
        source = dealt_within(group, rng)
        return dataclasses.replace(cols, edit=tuple(cols.edit[at] for at in source))
    if kind == "halves":
        source = np.arange(len(cols))
        for page in range(cols.pages):
            mine = np.flatnonzero(cols.page == page)
            source[mine] = np.roll(mine, 1)
        return dataclasses.replace(cols, state=tuple(cols.state[at] for at in source))
    raise ValueError(f"the null {kind!r} does not change the text")


def text_read(
    text: pair.Text, view: View, model: folded17.Model, rng: np.random.Generator, record: list | None = None
) -> pair.Read:
    """A text read by a view; K0 and A0 by the readers of pair_common."""
    if view.kind == "pair":
        axis = PAIR_AXIS[view.family]
        return pair.read(pair.halved(text, axis.split), axis, model, rng)
    return read(columns_of(text, view), view, model, rng, record=record)


def null_read(
    text: pair.Text, view: View, kind: str, model: folded17.Model, drawn: np.random.Generator,
    search: np.random.Generator,
) -> pair.Read:  # fmt: skip
    """One draw of a null read (module, Nulls)."""
    if view.kind == "pair":
        axis = PAIR_AXIS[view.family]
        return pair.null_read(pair.halved(text, axis.split), axis, kind, model, drawn, search)
    if kind == "r2_order":
        return read(columns_of(text, view), view, model, search, order=drawn.permutation(PLACES))
    return read(null_columns(text, view, kind, drawn), view, model, search)


class PlantKey:
    """
    The key of a plant over the types of words of a stretch and the states: per letter of the word either a free
    table (a letter per class) or an additive one (a value per parameter, the alphabet on the row).

    Args:
        slots: Per letter of the word the numbers of its labels, shape (states, types, labels of the letter).
        sizes: Per letter the number of its labels.
        fixed: Per letter the given value of every label, -1 for a searched one.
        walks: The states are the places of a walk: the place before is added and the place after is handed on.
    """

    def __init__(
        self, kind: str, slots: list[np.ndarray], sizes: list[int], fixed: list[np.ndarray], rng: np.random.Generator
    ) -> None:
        self.kind = kind
        self.slots = slots
        self.tables = [np.where(given >= 0, given, rng.integers(0, LETTERS, size)) for given, size in zip(fixed, sizes)]
        self.searched = [np.flatnonzero(given < 0) for given in fixed]
        self.sigma = rng.permutation(LETTERS)
        self.weight = np.array([len(found) for found in self.searched] + [LETTERS * (kind != "free")], dtype=float)

    def places(self) -> np.ndarray:
        """Walk and additive: per state and type the place on the row."""
        place = self.tables[0][self.slots[0]].sum(2)
        if self.kind == "walk":
            place = place + np.arange(LETTERS)[:, None]
        return place % LETTERS

    def units(self) -> np.ndarray:
        """Per state and type the unit it writes: a letter, or two as first x LETTERS + second."""
        if self.kind != "free":
            return self.sigma[self.places()]

        letters = [table[slot[:, :, 0]] for table, slot in zip(self.tables, self.slots)]
        return letters[0] if len(letters) == 1 else letters[0] * LETTERS + letters[1]

    def move(self, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        which = int(rng.choice(len(self.weight), p=self.weight / self.weight.sum()))
        if which == len(self.tables):
            at = rng.choice(LETTERS, 2, replace=False)
            had = self.sigma[at].copy()
            self.sigma[at] = had[::-1]
            return self.sigma, at, had

        at = np.array([int(rng.choice(self.searched[which]))])
        had = self.tables[which][at].copy()
        self.tables[which][at] = rng.integers(0, LETTERS)
        return self.tables[which], at, had

    def state(self) -> list[np.ndarray]:
        return [table.copy() for table in (*self.tables, self.sigma)]

    def restore(self, state: list[np.ndarray]) -> None:
        self.tables = [table.copy() for table in state[:-1]]
        self.sigma = state[-1].copy()


def numbered_labels(grid: list[list[tuple]], slot: int, rng: np.random.Generator) -> tuple[np.ndarray, int, np.ndarray]:
    """
    The labels of one letter over a grid of (state, type) as numbers, how many, and the given value of each (-1: a
    searched one): a place of the row is itself, the shifts of the states of S1 are different values drawn at
    random.
    """
    number: dict[Hashable, int] = {}
    out = np.array(
        [[[number.setdefault(label, len(number)) for label in found[slot]] for found in row] for row in grid],
        dtype=np.int64,
    )
    fixed = np.array([label[1] if label[0] == "row" else -1 for label in number], dtype=np.int64)
    states = np.array([label[0] == "state" for label in number], dtype=bool)
    fixed[states] = np.resize(rng.permutation(LETTERS), int(states.sum()))
    return out, len(number), fixed


def balanced(
    key: PlantKey, share: np.ndarray, counts: np.ndarray, target: np.ndarray, rng: np.random.Generator
) -> float:
    """
    The key annealed by single moves so that the shares of the types the scribe is expected to write come near the
    stretch's own; the best key met is left in `key`.

    The scribe in state s writes the unit u with the language's share p(u) and draws by count among the types that
    write u in s, so a type T is expected with the share  w(T) * sum over s of P(s) p(u(s, T)) / W(s, u(s, T)),
    W(s, u) the summed shares of the types that write u in s.

    Args:
        share: P(s), the share of every state among the words of the stretch.
        counts: Per type its count in the stretch.
        target: The language's share of every unit.

    Returns:
        Half the sum over the types of |expected share - own share| (0: the same; a unit no type writes is lost).
    """
    own = counts / counts.sum()
    wanted = target / target.sum()
    offsets = (np.arange(len(share)) * len(wanted))[:, None]
    tiled = np.tile(own, len(share))

    def off() -> float:
        units = key.units()
        codes = units + offsets
        written = np.bincount(codes.reshape(-1), weights=tiled, minlength=len(share) * len(wanted))
        expected = own * (share[:, None] * wanted[units] / written[codes]).sum(0)
        return 0.5 * float(np.abs(expected - own).sum())

    now = off()
    best, kept = now, key.state()
    for heat in np.geomspace(0.01, 0.0001, BALANCE_MOVES):
        done = key.move(rng)
        found = off()
        if found - now > heat * rng.exponential():
            pair.undo(done)
            continue

        now = found
        if now < best:
            best, kept = now, key.state()
    key.restore(kept)
    return best


def dependence(units: np.ndarray, share: np.ndarray, counts: np.ndarray) -> float:
    """The chance that a word, drawn by count, writes another unit in two states drawn by their shares."""
    same = np.zeros(units.shape[1])
    for unit in np.unique(units):
        same += ((units == unit) * share[:, None]).sum(0) ** 2
    return float(((1 - same) * counts).sum() / counts.sum())


def planted(shape: pair.Text, view: View, language: str, seed: int) -> Plant:
    """
    Latin written by the rule of a view on a stretch with its own words (module, Plant); K0 and A0 by the writers
    of pair_common.
    """
    if view.kind == "pair":
        found = pair.planted(shape, PAIR_AXIS[view.family], language, 0.0, seed)
        return Plant(found.text, found.truth, found.balance, found.skipped, 0.0)

    rng = streams.np_rng(SEED, "plant", shape.name, str(view), language, seed)
    model = model_of(language)
    cols = columns_of(shape, view)
    types = sorted(set(shape.units))
    of_type = {units: number for number, units in enumerate(types)}
    token_type = np.array([of_type[units] for units in shape.units], dtype=np.int64)
    counts = np.bincount(token_type, minlength=len(types)).astype(float)
    walks = view.kind == "walk"
    handed = [handed_on(units, view.state, view.rule) for units in types]
    states = list(range(LETTERS)) if walks else [START, *sorted(set(handed), key=str)]
    holds = view.bench == "held"
    if holds:
        benches = ["", *sorted({bench_of(units) for units in types} - {""})]
        states = [(START, ""), *((state, bench) for state in states[1:] for bench in benches)]
    state_number = {state: number for number, state in enumerate(states)}

    held = [bench_of(units) if view.bench in ("zero", "step") else "" for units in types]
    grid = [
        [
            labels_of(
                view,
                edit_digits.stem(units),
                edit_digits.edit(units),
                start_of(units, view.start),
                START if view.bench == "zero" and bench else state,
                bench,
            )
            for units, bench in zip(types, held)
        ]
        for state in ([""] if walks else states)
    ]
    slots, sizes, fixed = zip(*(numbered_labels(grid, slot, rng) for slot in range(len(grid[0][0]))))
    key = PlantKey(view.kind, list(slots), list(sizes), list(fixed), rng)

    per_word = view.per_word
    target = pair.pair_shares(model) if per_word == 2 else np.exp2(model.uni)
    if walks:
        share = np.full(LETTERS, 1 / LETTERS)
    else:
        share = np.bincount([state_number[state] for state in cols.state], minlength=len(states)) / len(cols)
    balance = balanced(key, share, counts, target, rng)

    unit_of = key.units()
    if walks:
        after = key.places()
    elif holds:
        own = [bench_of(units) for units in types]
        after = np.array(
            [[state_number[found, bench or state[1]] for found, bench in zip(handed, own)] for state in states],
            dtype=np.int64,
        )
    else:
        after = np.tile(np.array([state_number[state] for state in handed], dtype=np.int64), (len(states), 1))
    letters = anchor.plain_stock(language, per_word * max(len(shape), anchor.DRY_WORDS), 500 + (seed * 1511) % 6000)
    wrote, truth, skipped = written(view, cols, unit_of, after, counts, letters, rng)

    members = collections.defaultdict(list)
    for at, number in enumerate(token_type):
        members[int(number)].append(at)
    source = np.array([members[number][int(rng.integers(len(members[number])))] for number in wrote], dtype=np.int64)
    name = f"plant {language} by {view} on {shape.name}"
    return Plant(
        shape.with_words(name, source),
        tuple(truth[shape.page == number].reshape(-1) for number in range(len(shape.pages))),
        balance,
        skipped,
        dependence(unit_of, share, counts),
    )


def written(
    view: View, cols: Columns, unit_of: np.ndarray, after: np.ndarray, counts: np.ndarray, plain: np.ndarray,
    rng: np.random.Generator,
) -> tuple[list[int], np.ndarray, float]:  # fmt: skip
    """
    The scribe of a plant (module, Plant): per word of the shape the type written and the letters it carries (-1:
    none), and the share of the plain text that was skipped.

    Raises:
        Unwritable: The plain text ran out.
    """
    per_word = view.per_word
    units = LETTERS**per_word
    writes = [collections.defaultdict(list) for _ in unit_of]
    for state, row in enumerate(unit_of):
        for kind, unit in enumerate(row):
            writes[state][int(unit)].append(kind)
    writes = [{unit: np.array(kinds) for unit, kinds in found.items()} for found in writes]
    can = np.zeros((len(unit_of), units), dtype=bool)
    for state, found in enumerate(writes):
        can[state, list(found)] = True

    def unit_at(at: int) -> int:
        if at + per_word > len(plain):
            raise Unwritable(f"{view} on {cols.name}: the plain text ran out, over two thirds of it were skipped")
        return int(plain[at]) if per_word == 1 else int(plain[at]) * LETTERS + int(plain[at + 1])

    quiet = idle(cols, view)
    every = np.arange(len(counts))
    wrote: list[int] = []
    truth = np.full((len(cols), per_word), -1, dtype=np.int64)
    state = at = skipped = 0
    for word in range(len(cols)):
        state = 0 if cols.opens[word] else state
        if quiet[word]:
            kind = int(rng.choice(every, p=counts / counts.sum()))
        else:
            while unit_at(at) not in writes[state]:
                at += 1
                skipped += 1
            among = writes[state][unit_at(at)]
            onward = can[after[state, among], unit_at(at + per_word)]
            among = among[onward] if onward.any() else among
            kind = int(among[rng.choice(len(among), p=counts[among] / counts[among].sum())])
            truth[word] = plain[at : at + per_word]
            at += per_word
        wrote.append(kind)
        state = int(after[state, kind])
    return wrote, truth, skipped / max(1, at)


def letters_back(found: pair.Read, truth: tuple[np.ndarray, ...]) -> float:
    """Of the held-out letters that were read, the share read as the plant wrote; nan when the counts differ."""
    return pair.letters_back(found, truth)


def edge_bits(last: list[Hashable], first: list[Hashable]) -> float:
    """The plug-in mutual information, in bits, of two lists of labels."""
    if not last:
        return 0.0

    one = np.unique(np.array([str(label) for label in last]), return_inverse=True)[1]
    two = np.unique(np.array([str(label) for label in first]), return_inverse=True)[1]
    joint = np.zeros((one.max() + 1, two.max() + 1))
    np.add.at(joint, (one, two), 1)
    joint /= joint.sum()
    outer = joint.sum(1, keepdims=True) * joint.sum(0, keepdims=True)
    return float((joint[joint > 0] * np.log2(joint[joint > 0] / outer[joint > 0])).sum())


def seam_bits(text: pair.Text, rng: np.random.Generator, draws: int = DRAWS) -> tuple[float, float]:
    """
    The seam of a text: I(last unit of the word before; first unit of the word) over the neighbours inside lines,
    and the mean of the same with the words of every line in a random order (all of them, the edges too).
    """
    inside = np.flatnonzero(text.line[1:] == text.line[:-1])
    last = [text.units[at][-1] for at in inside]
    first = [text.units[at + 1][0] for at in inside]
    lines = np.split(np.arange(len(text)), np.flatnonzero(np.diff(text.line)) + 1)
    null = []
    for _ in range(draws):
        order = np.concatenate([rng.permutation(line) for line in lines])
        null.append(
            edge_bits([text.units[order[at]][-1] for at in inside], [text.units[order[at + 1]][0] for at in inside])
        )
    return edge_bits(last, first), float(np.mean(null))


def bench_shares(text: pair.Text) -> dict[str, float]:
    """
    The bench at the start of a word by the end of the word before (fact I330): of the words inside a line that
    begin with a tall sign or with a bench that holds one, the share with the bench, after `-n -r -s` and after
    `-y -o`; and how many such words there are.
    """
    counts = {"liquid": [0, 0], "vowel": [0, 0]}
    for at in np.flatnonzero(text.line[1:] == text.line[:-1]):
        first = text.units[at + 1][0]
        if first not in edit_digits.TALL and first not in BENCHES:
            continue

        end = text.units[at][-1][-1]
        side = "liquid" if end in AFTER_LIQUID else "vowel" if end in AFTER_VOWEL else None
        if side is not None:
            counts[side][0] += first in BENCHES
            counts[side][1] += 1
    return {
        "bench_after_nrs": round(counts["liquid"][0] / max(1, counts["liquid"][1]), 4),
        "bench_after_yo": round(counts["vowel"][0] / max(1, counts["vowel"][1]), 4),
        "bench_words": counts["liquid"][1] + counts["vowel"][1],
    }


def profile(text: pair.Text, against: pair.Text | None = None) -> dict[str, float]:
    """
    What a plant is held against the manuscript by: the number of types of words, the shares of neighbours inside a
    line that are the same word and that have the same stem, the seam in bits (text, lines shuffled, the
    difference), the bench by the end of the word before, and, with `against`, half the sum of the absolute
    differences of the shares of the types and of the stems between the two texts (0: the same, 1: disjoint).
    """
    inside = text.line[1:] == text.line[:-1]
    pairs = max(1, int(inside.sum()))
    stems = [edit_digits.stem(units) for units in text.units]
    same_word = sum(text.units[at] == text.units[at + 1] for at in np.flatnonzero(inside))
    same_stem = sum(stems[at] == stems[at + 1] for at in np.flatnonzero(inside))
    seam, shuffled = seam_bits(text, streams.np_rng(SEED, "profile", text.name))
    out = {
        "words": len(text),
        "types": len(set(text.units)),
        "same_word": round(same_word / pairs, 4),
        "same_stem": round(same_stem / pairs, 4),
        "seam_bits": round(seam, 4),
        "seam_shuffled": round(shuffled, 4),
        "seam_over": round(seam - shuffled, 4),
    } | bench_shares(text)
    if against is not None:
        out["types_off"] = round(shares_off(text.units, against.units), 4)
        out["stems_off"] = round(shares_off(stems, [edit_digits.stem(units) for units in against.units]), 4)
    return out


def shares_off(one: tuple | list, two: tuple | list) -> float:
    first, second = collections.Counter(one), collections.Counter(two)
    return 0.5 * sum(abs(first[key] / len(one) - second[key] / len(two)) for key in set(first) | set(second))
