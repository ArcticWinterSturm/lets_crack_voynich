"""
Does a stretch of the manuscript read as a language when the meaning of the adjustment of a word is NOT constant but
governed by a SETTING OF THE SECTION the word stands in? The anchor and shift reader of
workbench/b0/2026-12-07_kotva/anchor_common.py (a word carries one letter, letter = alphabet[(pos(stem) +
delta(adjustment)) mod 17], pos given by the row of ring 2 of f57v) with a setting per section added. The texts cut
into sections, the reader, the planted texts, the nulls. Shared by section_run.py, section_show.py and the tests.

Section   axis `grain`: a paragraph of box.sources (the main one), a line, a page. In the unit `special` (f66r, f57r,
          f88v) a section of f66r is a BLOCK: the lines beside one of the fifteen words of the margin
          (box.sources.f66r.blocks), of f57r and f88v a paragraph.
Setting   axis `kind`:
            none         one key for the whole text: the reader of 7 Dec (I422), here for the crossed plants
            shift        letter = alphabet[(pos + delta + s(section)) mod 17], one s per section. s of a learning
                         section is searched with the key; s of a held-out section is found FROM THE SECTION ITSELF
                         with the rest of the key frozen (section_key.settled), as a reader who was not told the
                         setting would
            regime       `modes` tables of delta (2, 3, 4), a section belongs to one, searched; on a held-out section
                         found with the tables frozen
            o_regime     two tables of delta, the table of a section is GIVEN by its inserted `o`: of its words that
                         end on `e d y` or `e o d y` (the sign of workbench/b0/2026-12-04_vlozene_o) the share with
                         the `o` is at least a half (`half`), or at least one has it (`any`)
            sign_shift   s is read from the text: one searched s per SIGN of the section, the sign being the first
                         unit of the first word of the section (`char`) or the place on the row of the anchor of the
                         first word (`anchor`); on f66r the word of the margin stands for the first word. A held-out
                         section with a sign the learning part has not seen is unread
            sign_place   s is GIVEN: the place on the row of the anchor sign of the first word (the word of the
                         margin on f66r), by the same rule as the anchor of a stem; no sign of the row = unread
            sign_regime  four tables of delta, the table GIVEN by the first unit of the first word: `p` or `f`, `t`,
                         `k`, any other
          The o's and signs of the sections are taken from the manuscript once and stay with the sections (a
          plant and a null keep them, the null `signs` deals them).
Key       as anchor_common, folded so that the C search of box.battery.additive_key runs as it is: the shift of a
          section goes into the given place of the anchor, ("anchor", (pos + s) mod 17); a stem with no sign of
          the row has one searched place per shift, ("bare", s); the parts of the adjustment carry the mode.
Search    shift: three starts of the shifts of the learning sections, the best by the score of the learning part:
          all zero (one key); the SEED (a key searched on the largest section alone, every other section laid on
          it by section_key.settled); with a summed delta the PROFILE (profile_shifts, no key). From each the key
          is searched (additive_key.search), then ROUNDS times every section (or sign) takes its best shift under
          the key and the key is polished (section_key.polished). Laying the sections on each other by the
          counts of their anchor places (section_key.aligned) does not find planted shifts: the anchors stand on
          nine places of the row and the turn catches that pattern. regime: the
          key of one table first; for every further mode the sections that read worst (a 1/modes share of the
          words) get a new table, the best of MODE_STARTS random starts polished, then the same rounds.
          Beside it CLUSTER_TRIES more starts, the best of all by the score of the learning part: the sections put
          into clusters by the classes of words they use (mode_clusters, no key), the key searched, the same rounds
          (a clustering that agrees with the planted modes in two thirds of the words is whole after one round,
          one at a half stays where it is).
Split     pages alternately as anchor_common (1st, 3rd ... learning); in the unit `special` SECTIONS alternately
          over the three pages (1st, 3rd ... learning), since a page there is one or two hundred words.
Battery   anchor_common.judged: the held-out letters, a section of the battery per held-out run of sections.
Nulls     each through the same reader, key and settings searched anew:
            line      anchor_common: inner words of every line in a new order
            adjust    anchor_common: adjustments dealt among the words of the same stem within the page
            r2_order  the places of the row in a random order before the sum
            sections  box.control.section_nulls.turned: the words of every page turned along its sections (of the
                      whole text when the sections are pages); the only null that says whether the CUT carries
            signs     the o's and signs dealt among the sections (kinds that read a sign)
Plant     Latin written by the SAME rule with the settings switched section by section, on the shape of the
          manuscript text (lines, sections, pages), classes and knobs as anchor_common.planted. shift: s of every
          section drawn from 0..16; regime: a mode per section, every mode a table of its own fitted to the
          language's shares with the alphabet of the first; the given kinds take the sections' own signs.
          A plant may be written under one setting and read under another (the crossed plants).
Merged    nothing; `e o d y` stays apart from `e d y`.
"""

from __future__ import annotations

import functools
import collections
from dataclasses import dataclass
from collections.abc import Hashable

import numpy as np

import stem_common as stems
import anchor_common as anchor
import homofon_common as homofon
from box import sources
from box.battery import many_to_one
from box.battery import section_key
from box.battery import additive_key
from box.control import streams
from box.control import line_nulls
from box.control import section_nulls
from box.plaintext import folded17

LETTERS = additive_key.LETTERS
UNITS = {"hand 2": homofon.HAND2, "hand 3": homofon.HAND3, "special": ("f66r", "f57r", "f88v")}
KINDS = ("none", "shift", "regime", "o_regime", "sign_shift", "sign_place", "sign_regime")
GRAINS = ("paragraph", "line", "page")
SHIFTED = ("shift", "sign_shift", "sign_place")
SEARCHED = ("shift", "sign_shift", "regime")
SIGNED = ("o_regime", "sign_shift", "sign_place", "sign_regime")
SIGN_MODES = {"p": 1, "f": 1, "t": 2, "k": 3}
ROUNDS = 3
MODE_STARTS = 6
PROFILE_STARTS = 12
PROFILE_SWEEPS = 6
CLUSTER_STARTS = 10
CLUSTER_TRIES = 3
CLUSTER_SWEEPS = 40
CLUSTER_SMOOTH = 0.5
SEED = 20261208
DRAWS = anchor.DRAWS
Units = tuple[str, ...]


@dataclass(frozen=True)
class Setting:
    kind: str = "none"
    grain: str = "paragraph"
    modes: int = 1
    sign: str = ""

    def __str__(self) -> str:
        if self.kind == "none":
            return "none"
        name = f"{self.kind}{self.modes if self.kind == 'regime' else ''}{' ' + self.sign if self.sign else ''}"
        return f"{name} by {self.grain}"

    def tables(self) -> int:
        """The number of tables of delta the kind has."""
        return {"regime": self.modes, "o_regime": 2, "sign_regime": 1 + max(SIGN_MODES.values())}.get(self.kind, 1)


@dataclass(frozen=True)
class Section:
    """A section: its page, its words, the units of its sign word and the counts of its `e (o) d y` words."""

    page: int
    size: int
    sign: Units
    with_o: int
    signed: int


@dataclass(frozen=True)
class Cut:
    """A text with its sections in reading order; `split` says what alternates between learning and held out."""

    text: anchor.Marked
    sections: tuple[Section, ...]
    split: str

    def learning(self) -> np.ndarray:
        if self.split == "sections":
            return np.arange(len(self.sections)) % 2 == 0
        return np.array([section.page % 2 == 0 for section in self.sections])

    def of_word(self) -> np.ndarray:
        return np.repeat(np.arange(len(self.sections)), [section.size for section in self.sections])

    def runs(self, learning: bool) -> list[np.ndarray]:
        """The words of one side as runs of neighbouring sections of a page (numbers in reading order)."""
        side = self.learning() == learning
        starts = np.cumsum([0, *(section.size for section in self.sections)])
        out: list[list[int]] = []
        before = None
        for number, section in enumerate(self.sections):
            if not side[number]:
                before = None
                continue
            if before != section.page:
                out.append([])
            out[-1] += range(starts[number], starts[number + 1])
            before = section.page
        return [np.array(run, dtype=np.int64) for run in out if run]


@dataclass
class State:
    """Per section its shift (-1: the section is unread) and its mode."""

    shift: np.ndarray
    mode: np.ndarray

    def copy(self) -> State:
        return State(self.shift.copy(), self.mode.copy())


@dataclass
class Table:
    values: dict[Hashable, int]
    sigma: np.ndarray


@dataclass(frozen=True)
class Read:
    letters: tuple[np.ndarray, ...]
    held_runs: tuple[np.ndarray, ...]
    unread: float
    order: float
    learned: float
    learned_letters: int
    parameters: int
    state: State
    table: Table


@dataclass(frozen=True)
class Plant:
    cut: Cut
    truth: np.ndarray
    state: State
    knobs: anchor.Knobs
    balance: float


def sign_of(units: Units) -> int:
    """1: the word ends on `e o d y`; 0: on `e d y`; -1: neither (the sign of the probe 2026-12-04_vlozene_o)."""
    if units[-2:] != ("d", "y"):
        return -1
    if units[-3:-2] == ("e",):
        return 0
    return 1 if units[-4:-2] == ("e", "o") else -1


def manuscript(unit: str, pages: int | None, grain: str) -> Cut:
    """
    The first `pages` pages of a unit cut into sections (module, Section).

    Raises:
        ValueError: An unknown grain.
    """
    if grain not in GRAINS:
        raise ValueError(f"unknown grain {grain!r}: one of {', '.join(GRAINS)}")
    names = UNITS[unit][:pages]
    marked, sections = [], []
    for number, name in enumerate(names):
        pieces = page_pieces(name, grain, blocks=unit == "special")
        marked.append(
            tuple(tuple(anchor.label_of(word, False) for word in line) for _, lines in pieces for line in lines)
        )
        for sign, lines in pieces:
            words = [word for line in lines for word in line]
            signs = [sign_of(word) for word in words]
            sections.append(Section(number, len(words), sign or words[0], signs.count(1), len(signs) - signs.count(-1)))
    text = anchor.Marked(f"{unit} {len(names)} pages", tuple(marked))
    return Cut(text, tuple(sections), "sections" if unit == "special" else "pages")


def page_pieces(name: str, grain: str, blocks: bool) -> list[tuple[Units | None, list[list[Units]]]]:
    """Per section of a page its sign word when it is not the first word (a word of the margin) and its lines."""
    page = sources.page(name)[0]

    def read(line) -> list[Units]:
        return [tuple(word.readings()[0]) for word in line if word.readings()[0]]

    if blocks and name == sources.f66r.PAGE and grain == "paragraph":
        by_locus = {line[0].locus: read(line) for line in page.lines()}
        found = [
            (tuple(block.word.word.readings()[0]), [by_locus[locus] for locus in block.lines if by_locus.get(locus)])
            for block in sources.f66r.blocks()
        ]
        return [(sign, lines) for sign, lines in found if lines]
    paragraphs = [[read(line) for line in paragraph if read(line)] for paragraph in page.paragraphs]
    paragraphs = [lines for lines in paragraphs if lines]
    if grain == "paragraph":
        return [(None, lines) for lines in paragraphs]
    lines = [line for paragraph in paragraphs for line in paragraph]
    return [(None, lines)] if grain == "page" else [(None, [line]) for line in lines]


def sign_value(section: Section, setting: Setting, axis: anchor.Axis) -> Hashable:
    """The sign of a section under `sign_shift` (module, Setting)."""
    if setting.sign == "char":
        return section.sign[0]
    place = anchor.anchor_place(stems.stem(section.sign, "N4"), axis.anchor)
    return "bare" if place is None else place


def given_state(cut: Cut, setting: Setting, axis: anchor.Axis, order: np.ndarray | None) -> State:
    """
    What the kind gives without a search: the modes of `o_regime` and `sign_regime`, the shifts of `sign_place`;
    all else zero.

    Raises:
        ValueError: An unknown kind or rule of the `o`.
    """
    if setting.kind not in KINDS:
        raise ValueError(f"unknown kind {setting.kind!r}: one of {', '.join(KINDS)}")
    count = len(cut.sections)
    state = State(np.zeros(count, dtype=np.int64), np.zeros(count, dtype=np.int64))
    for number, section in enumerate(cut.sections):
        if setting.kind == "o_regime":
            if setting.sign not in ("half", "any"):
                raise ValueError(f"unknown rule of the o {setting.sign!r}: half or any")
            share = section.with_o / max(1, section.signed)
            state.mode[number] = int(section.with_o > 0 and (setting.sign == "any" or share >= 0.5))
        elif setting.kind == "sign_regime":
            state.mode[number] = SIGN_MODES.get(section.sign[0], 0)
        elif setting.kind == "sign_place":
            place = anchor.anchor_place(stems.stem(section.sign, "N4"), axis.anchor)
            state.shift[number] = -1 if place is None else int(place if order is None else order[place])
    return state


class Words:
    """
    The words of a text ready for any setting: per word the place of its anchor (-1: no sign of the row) and the
    parts of its adjustment.
    """

    def __init__(self, cut: Cut, axis: anchor.Axis, order: np.ndarray | None) -> None:
        self.cut = cut
        self.axis = axis
        self.labels = cut.text.labels()
        self.of_word = cut.of_word()
        places = [anchor.anchor_place(label[0], axis.anchor) for label in self.labels]
        self.bare = np.array([place is None for place in places])
        taken = np.array([0 if place is None else place for place in places], dtype=np.int64)
        self.place = taken if order is None else np.asarray(order, dtype=np.int64)[taken]
        self.edits = [anchor.parts_of(label, anchor.Axis(axis.delta, axis.reach, False))[1:] for label in self.labels]
        self.spans = anchor.spans_of(axis)

    def parts(self, word: int, shift: int, mode: int) -> tuple[Hashable, ...]:
        first = ("bare", shift) if self.bare[word] else ("anchor", int((self.place[word] + shift) % LETTERS))
        return first, *((slot, mode, value) for slot, value in self.edits[word])

    def stream(
        self, state: State, values: dict[Hashable, int], rng: np.random.Generator, only: np.ndarray | None = None
    ):
        """
        The learning words under a state as a stream of additive_key and a key to start from: the values in hand,
        a random value in reach for a parameter that is new.

        Args:
            only: Per section whether its words are in the stream; left out, every learning section.

        Returns:
            The stream, the parameters in the order of their numbers, the key.
        """
        number: dict[Hashable, int] = {}
        spans, fixed, chains = [], [], []
        for run in self.cut.runs(learning=True):
            rows = []
            for word in run:
                section = self.of_word[word]
                if state.shift[section] < 0 or (only is not None and not only[section]):
                    if rows:
                        chains.append(np.array(rows, dtype=np.int64))
                    rows = []
                    continue
                row = []
                for part, span in zip(
                    self.parts(word, int(state.shift[section]), int(state.mode[section])), self.spans
                ):
                    if part not in number:
                        number[part] = len(number)
                        spans.append(span)
                        fixed.append(part[1] if part[0] == "anchor" else -1)
                    row.append(number[part])
                rows.append(row)
            if rows:
                chains.append(np.array(rows, dtype=np.int64))
        found = additive_key.Stream(chains, np.array(spans, dtype=np.int64), np.array(fixed, dtype=np.int64))
        params = list(number)
        drawn = found.random_values(np.arange(len(params)), rng)
        theta = np.array([values.get(part, int(drawn[at])) for at, part in enumerate(params)], dtype=np.int64)
        return found, params, theta

    def letters(self, words: np.ndarray, table: Table, shifts: np.ndarray, modes: np.ndarray) -> np.ndarray:
        """Per word its letter under a shift and a mode each; -1 with a parameter the table lacks or shift < 0."""
        out = np.full(len(words), -1, dtype=np.int64)
        for at, (word, shift, mode) in enumerate(zip(words, shifts, modes)):
            if shift < 0:
                continue
            found = [table.values.get(part) for part in self.parts(int(word), int(shift), int(mode))]
            if None not in found:
                out[at] = table.sigma[sum(found) % LETTERS]
        return out

    def candidates(self, words: np.ndarray, table: Table, state: State, shifted: bool, count: int) -> np.ndarray:
        """(count, words): the letters of the words with their shift (or their mode) set to every candidate."""
        sections = self.of_word[words]
        rows = []
        for setting in range(count):
            same = np.full(len(words), setting)
            shifts = same if shifted else state.shift[sections]
            rows.append(self.letters(words, table, shifts, state.mode[sections] if shifted else same))
        return np.stack(rows)


def read(
    cut: Cut,
    axis: anchor.Axis,
    setting: Setting,
    model: folded17.Model,
    rng: np.random.Generator,
    order: np.ndarray | None = None,
    budget: many_to_one.Budget = anchor.BUDGET,
    stages: additive_key.Stages = anchor.STAGES,
) -> Read:
    """
    The key and the settings searched on the learning sections, the held-out sections read with them (module,
    Search, Setting).

    Args:
        order: The place every place of the row is taken for (the null `r2_order`); left out, the row as it is.
    """
    words = Words(cut, axis, order)
    state = given_state(cut, setting, axis, order)
    learning = cut.learning()
    groups, count = groups_of(cut, setting, axis, learning)

    def searched(now: State, only: np.ndarray | None = None):
        flow, names, _ = words.stream(now, {}, rng, only)
        got = additive_key.search(flow, model, budget, rng, stages)
        return got, Table(dict(zip(names, map(int, got.key.theta))), got.key.sigma)

    def polish(now: State, starts: int = 1):
        best = None
        for _ in range(starts):
            flow, names, start = words.stream(now, table.values, rng)
            got = section_key.polished(flow, additive_key.Key(start, table.sigma), model, budget, rng)
            if best is None or got.score > best[0].score:
                best = got, names
        return best[0], Table(dict(zip(best[1], map(int, best[0].key.theta))), best[0].key.sigma)

    def rounds(options: int) -> None:
        nonlocal state, table, found
        for _ in range(ROUNDS):
            new = resettled(words, cut, table, state, setting, groups, count, True, options, model)
            if (new.shift == state.shift).all() and (new.mode == state.mode).all():
                break
            state = new
            found, table = polish(state)

    if setting.kind in ("shift", "sign_shift"):
        starts = [np.zeros(count, dtype=np.int64)]
        sizes = np.bincount(groups[words.of_word][groups[words.of_word] >= 0], minlength=count)
        seed = state.copy()
        _, table = searched(seed, only=groups == int(np.argmax(sizes)))
        grown = resettled(words, cut, table, seed, setting, groups, count, True, LETTERS, model, fresh=True)
        starts.append(per_group(grown.shift, groups, count))
        if axis.delta == "sum":
            starts.append(profile_shifts(words, cut, groups, count, model, rng))
        best = None
        for start in starts:
            state.shift[learning] = start[groups[learning]]
            found, table = searched(state)
            rounds(LETTERS)
            if best is None or found.per_letter > best[0].per_letter:
                best = found, table, state.copy()
        found, table, state = best
    else:
        found, table = searched(state)

    if setting.kind == "regime":
        sizes = np.array([section.size for section in cut.sections])
        for mode in range(1, setting.modes):
            worst = worst_sections(words, cut, table, state, model)
            taken = worst[np.cumsum(sizes[worst]) <= sizes[learning].sum() / (mode + 1)]
            state.mode[taken if len(taken) else worst[:1]] = mode
            found, table = polish(state, MODE_STARTS)
            rounds(mode + 1)
        best = found, table, state.copy()
        for _ in range(CLUSTER_TRIES):
            state.mode[learning] = mode_clusters(words, cut, groups, count, setting.modes, rng)
            found, table = searched(state)
            rounds(setting.modes)
            if found.per_letter > best[0].per_letter:
                best = found, table, state.copy()
        found, table, state = best

    held = ~learning
    if setting.kind in ("shift", "regime"):
        options = LETTERS if setting.kind == "shift" else setting.modes
        own, own_count = groups_of(cut, setting, axis, held)
        state = resettled(words, cut, table, state, setting, own, own_count, False, options, model, fresh=True)
    elif setting.kind == "sign_shift":
        signs = [sign_value(section, setting, axis) for section in cut.sections]
        learned = {signs[number]: int(state.shift[number]) for number in np.flatnonzero(learning)}
        state.shift[held] = [learned.get(signs[number], -1) for number in np.flatnonzero(held)]

    runs = cut.runs(learning=False)
    letters = [
        words.letters(run, table, state.shift[words.of_word[run]], state.mode[words.of_word[run]]) for run in runs
    ]
    count_held = sum(len(run) for run in runs)
    unread = sum(int((run < 0).sum()) for run in letters) / max(1, count_held)
    return Read(
        tuple(letters), tuple(runs), unread, anchor.order_of(letters, model), found.per_letter, found.letters,
        len(table.values), state, table,
    )  # fmt: skip


def groups_of(cut: Cut, setting: Setting, axis: anchor.Axis, side: np.ndarray) -> tuple[np.ndarray, int]:
    """
    Per section the group it takes its searched setting with, among the sections of one side (-1 outside): itself,
    or under `sign_shift` the sections of its sign.
    """
    groups = np.full(len(cut.sections), -1, dtype=np.int64)
    if setting.kind == "sign_shift":
        number: dict[Hashable, int] = {}
        for at in np.flatnonzero(side):
            groups[at] = number.setdefault(sign_value(cut.sections[at], setting, axis), len(number))
        return groups, len(number)
    groups[side] = np.arange(int(side.sum()))
    return groups, int(side.sum())


def resettled(
    words: Words,
    cut: Cut,
    table: Table,
    state: State,
    setting: Setting,
    groups: np.ndarray,
    count: int,
    learning: bool,
    options: int,
    model: folded17.Model,
    fresh: bool = False,
) -> State:
    """
    The state with every group of one side at the setting it reads best under the table (section_key.settled), the
    sweeps started from the state as it is, or with `fresh` from every group alone.
    """
    shifted = setting.kind in SHIFTED
    runs = cut.runs(learning)
    chains = [words.candidates(run, table, state, shifted, options) for run in runs]
    of_run = [groups[words.of_word[run]] for run in runs]
    members = np.flatnonzero(groups >= 0)
    had = (state.shift if shifted else state.mode)[members]
    start = np.zeros(count, dtype=np.int64)
    start[groups[members]] = np.clip(had, 0, options - 1)
    choice = section_key.settled(chains, of_run, count, model, None if fresh else start)
    new = state.copy()
    (new.shift if shifted else new.mode)[members] = choice[groups[members]]
    return new


def per_group(of_section: np.ndarray, groups: np.ndarray, count: int) -> np.ndarray:
    """Per group the value its sections have."""
    out = np.zeros(count, dtype=np.int64)
    members = np.flatnonzero(groups >= 0)
    out[groups[members]] = of_section[members]
    return out


def profile_shifts(
    words: Words, cut: Cut, groups: np.ndarray, count: int, model: folded17.Model, rng: np.random.Generator
) -> np.ndarray:
    """
    A first guess of the shifts of the groups with no key, for a summed delta (its tables are small): the three
    tables of delta are climbed, from PROFILE_STARTS random starts, on how near the SORTED shares of the places of
    the learning words, after the groups are laid on each other (aligned_places), come to the sorted shares of the
    letters of the language (the sum of absolute differences; an alphabet is whatever pairs the two sorted rows).
    The shifts of the best start. It holds where the sections are many; the reader takes it as one start of three.
    """
    at = np.concatenate(cut.runs(learning=True))
    at = at[~words.bare[at]]
    group = groups[words.of_word[at]]
    slots = []
    for slot in range(len(words.edits[0])):
        values = [words.edits[word][slot][1] for word in at]
        number = {value: k for k, value in enumerate(sorted(set(values), key=repr))}
        slots.append(np.array([number[value] for value in values]))
    shares = np.sort(np.exp2(model.uni))
    shares = shares / shares.sum()

    def value(tables: list[np.ndarray]) -> tuple[float, np.ndarray]:
        place = (words.place[at] + sum(table[slot] for table, slot in zip(tables, slots))) % LETTERS
        counts = np.bincount(group * LETTERS + place, minlength=count * LETTERS).reshape(count, LETTERS)
        shifts, total = aligned_places(counts.astype(float))
        return -float(np.abs(np.sort(total / max(1.0, total.sum())) - shares).sum()), shifts

    best = None
    for _ in range(PROFILE_STARTS):
        tables = [rng.integers(-anchor.PART_REACH, anchor.PART_REACH + 1, int(slot.max()) + 1) for slot in slots]
        now, shifts = value(tables)
        for _ in range(PROFILE_SWEEPS):
            moved = False
            for table in tables:
                for entry in rng.permutation(len(table)):
                    had = int(table[entry])
                    for other in range(-anchor.PART_REACH, anchor.PART_REACH + 1):
                        if other == table[entry]:
                            continue
                        kept = int(table[entry])
                        table[entry] = other
                        found, turned = value(tables)
                        if found > now + 1e-12:
                            now, shifts = found, turned
                        else:
                            table[entry] = kept
                    moved |= int(table[entry]) != had
            if not moved:
                break
        if best is None or now > best[0]:
            best = now, shifts.copy()
    return best[1]


def mode_clusters(
    words: Words, cut: Cut, groups: np.ndarray, count: int, modes: int, rng: np.random.Generator
) -> np.ndarray:
    """
    A first guess of the modes of the learning sections with no key: the sections in `modes` clusters by which
    classes of words they use. Every word counts five times, as its anchor place, as each part of its adjustment and
    as its whole row; a cluster is the smoothed shares of those counts, a section goes to the cluster that gives its
    counts the highest probability, from CLUSTER_STARTS random starts the one with the highest total.
    """
    at = np.concatenate(cut.runs(learning=True))
    number: dict[Hashable, int] = {}
    rows, columns = [], []
    for word in at:
        parts = words.parts(int(word), 0, 0)
        for feature in (*parts, parts):
            rows.append(groups[words.of_word[word]])
            columns.append(number.setdefault(feature, len(number)))
    counts = np.zeros((count, len(number)))
    np.add.at(counts, (np.array(rows), np.array(columns)), 1)

    best = None
    for _ in range(CLUSTER_STARTS):
        mode = rng.integers(0, modes, count)
        for _ in range(CLUSTER_SWEEPS):
            shares = np.stack([counts[mode == at].sum(0) + CLUSTER_SMOOTH for at in range(modes)])
            value = counts @ np.log(shares / shares.sum(1, keepdims=True)).T
            new = value.argmax(1)
            if (new == mode).all():
                break
            mode = new
        total = float(value.max(1).sum())
        if best is None or total > best[0]:
            best = total, mode.copy()
    return best[1]


def aligned_places(counts: np.ndarray, passes: int = 4) -> tuple[np.ndarray, np.ndarray]:
    """
    Per group the turn that lays the counts of its places on those of the others, and the counts laid: every group
    takes the turn of the highest product with the sum of the others (the first pass: with the largest group),
    `passes` times, all groups at once.
    """
    spectrum = np.fft.rfft(counts, axis=1)
    shifts = np.zeros(len(counts), dtype=np.int64)
    total = counts[int(np.argmax(counts.sum(1)))].copy()
    for step in range(passes):
        products = np.fft.irfft(np.fft.rfft(total)[None, :] * np.conj(spectrum), n=LETTERS, axis=1)
        if step:
            products[np.arange(len(counts)), shifts] -= (counts * counts).sum(1)
        shifts = products.argmax(1)
        total = np.zeros(LETTERS)
        for number, turn in enumerate(shifts):
            total += np.roll(counts[number], turn)
    return shifts, total


def worst_sections(words: Words, cut: Cut, table: Table, state: State, model: folded17.Model) -> np.ndarray:
    """The learning sections from the one that reads worst (language bits per word under the table) to the best."""
    learning = np.flatnonzero(cut.learning())
    value = np.zeros(len(cut.sections))
    for run in cut.runs(learning=True):
        sections = words.of_word[run]
        letters = words.letters(run, table, state.shift[sections], state.mode[sections])
        for number in np.unique(sections):
            mine = sections == number
            value[number] = section_key.language_bits(letters[mine], model) / max(1, int(mine.sum()))
    return learning[np.argsort(value[learning], kind="stable")]


def null_cut(cut: Cut, kind: str, grain: str, rng: np.random.Generator) -> Cut:
    """
    A null of a cut text (module, Nulls); `r2_order` is no text, it is the `order` of read().

    Raises:
        ValueError: An unknown kind.
    """
    if kind == "line":
        pages = tuple(tuple(map(tuple, line_nulls.inner_order(page, rng))) for page in cut.text.pages)
        return Cut(anchor.Marked(cut.text.name, pages), cut.sections, cut.split)
    if kind == "adjust":
        return Cut(anchor.null_text(cut.text, "adjust", rng), cut.sections, cut.split)
    if kind == "sections":
        sizes = [section.size for section in cut.sections]
        if grain == "page":
            parents = [sizes]
        else:
            parents = [[s.size for s in cut.sections if s.page == page] for page in range(len(cut.text.pages))]
        labels = cut.text.labels()
        source = section_nulls.turned(parents, rng)
        return Cut(anchor.relaid(cut.text, [labels[at] for at in source]), cut.sections, cut.split)
    if kind == "signs":
        source = section_nulls.dealt(len(cut.sections), rng)
        sections = tuple(
            Section(mine.page, mine.size, cut.sections[at].sign, cut.sections[at].with_o, cut.sections[at].signed)
            for mine, at in zip(cut.sections, source)
        )
        return Cut(cut.text, sections, cut.split)
    raise ValueError(f"unknown null {kind!r}")


def planted(shape: Cut, axis: anchor.Axis, setting: Setting, language: str, errors: float, seed: int) -> Plant:
    """A held-out text of a language written with the settings switched section by section (module, Plant)."""
    name = (shape.text.name, str(axis), str(setting), language, seed)
    rng = streams.np_rng(SEED, "plant", *name)
    slips = streams.np_rng(SEED, "slips", *name, errors)
    labels = shape.text.labels()
    counts = collections.Counter(labels)
    classes = sorted(counts, key=lambda label: (-counts[label], repr(label)))
    weights = np.array([counts[label] for label in classes], dtype=float)
    model = folded17.trained(language, folded17.held_out_text(language))
    shares = np.exp2(model.uni)

    state = given_state(shape, setting, axis, None)
    sections = len(shape.sections)
    if setting.kind == "shift":
        state.shift = rng.integers(0, LETTERS, sections)
    elif setting.kind == "sign_shift":
        signs = [sign_value(section, setting, axis) for section in shape.sections]
        of_sign = {sign: int(rng.integers(0, LETTERS)) for sign in sorted(set(signs), key=repr)}
        state.shift = np.array([of_sign[sign] for sign in signs], dtype=np.int64)
    elif setting.kind == "regime":
        state.mode = rng.integers(0, setting.modes, sections)
    state.shift = np.where(state.shift < 0, 0, state.shift)

    places, sigma, balance = plant_key(classes, weights, axis, setting.tables(), shares, rng)
    plain = anchor.plain_stock(language, max(len(labels), anchor.DRY_WORDS), 500 + (seed * 1511) % 6000)
    writers = {
        (shift, mode): anchor.Writer(classes, weights, sigma[(places[mode] + shift) % LETTERS], plain)
        for shift, mode in sorted(set(zip(map(int, state.shift), map(int, state.mode))))
    }
    knobs = fitted_knobs(shape.text, anchor.Writer(classes, weights, sigma[places[0]], plain), name)

    of_word = shape.of_word()
    settings = [(int(state.shift[section]), int(state.mode[section])) for section in of_word]
    written, truth = write(writers, settings, plain, knobs, rng)
    wrong = slips.random(len(written)) < errors / 2
    for at in np.flatnonzero(wrong):
        written[at] = int(slips.choice(len(classes), p=weights / weights.sum()))
        truth[at] = int(writers[settings[at]].letter_of[written[at]])

    carried = iter(zip(written, truth))
    pages, letters = [], []
    for page in shape.text.pages:
        lines = []
        for line in page:
            new = [next(carried) for _ in line]
            for at in range(len(new) - 1):
                if slips.random() < errors / 2:
                    new[at], new[at + 1] = new[at + 1], new[at]
            lines.append(tuple(classes[number] for number, _ in new))
            letters += [letter for _, letter in new]
        pages.append(tuple(lines))
    text = anchor.Marked(f"plant {language} errors {errors} on {shape.text.name}", tuple(pages))
    return Plant(Cut(text, shape.sections, shape.split), np.array(letters, dtype=np.int64), state, knobs, balance)


def plant_key(
    classes: list[anchor.Label],
    weights: np.ndarray,
    axis: anchor.Axis,
    tables: int,
    shares: np.ndarray,
    rng: np.random.Generator,
) -> tuple[np.ndarray, np.ndarray, float]:
    """
    The key of a plant: per table the place of every class (at shift 0) and the alphabet. The first table and the
    alphabet as anchor_common.balanced_key; every further table is fitted the same way with the alphabet, the
    anchors and the place of the bare stems held, and with every word of a class that stands at the place an earlier
    table gives it counted as a word off (so that the tables differ; the balance of a further table has those in).

    Returns:
        (tables, classes) places, the alphabet, the largest balance of the tables (anchor_common.balanced_key).
    """
    numbering = anchor.numbered(classes, axis)
    rows = numbering.rows(classes, axis)
    key, balance = anchor.balanced_key(rows, weights, numbering, shares, rng)
    places = [key.places(rows)]
    target = shares / shares.sum() * weights.sum()
    stream = additive_key.Stream([rows], numbering.spans, numbering.fixed)
    edits = np.unique(rows[:, 1:])
    for _ in range(1, tables):
        theta = key.theta.copy()
        theta[edits] = stream.random_values(edits, rng)

        earlier = np.array(places)

        def off() -> float:
            place = theta[rows].sum(1) % LETTERS
            letters = np.bincount(key.sigma[place], weights=weights, minlength=LETTERS)
            return float(np.abs(letters - target).sum() + weights[(place == earlier).any(0)].sum())

        now = off()
        best = (now, theta.copy())
        for heat in np.geomspace(weights.sum() / 50, 0.5, anchor.BALANCE_MOVES // 4):
            param = int(rng.choice(edits))
            had = theta[param]
            theta[param] = stream.random_values(np.array([param]), rng)[0]
            found = off()
            if found - now > heat * rng.exponential():
                theta[param] = had
                continue
            now = found
            if now < best[0]:
                best = (now, theta.copy())
        places.append(additive_key.Key(best[1], key.sigma).places(rows))
        balance = max(balance, best[0] / float(weights.sum()))
    return np.array(places), key.sigma, balance


def fitted_knobs(text: anchor.Marked, writer: anchor.Writer, name: tuple) -> anchor.Knobs:
    """The three knobs of the plant's scribe set to the manuscript's neighbours, as anchor_common.planted sets them."""

    def dry(*parts: object) -> np.random.Generator:
        return streams.np_rng(SEED, "plant dry", *name, *parts)

    wanted_class, wanted_stem = anchor.neighbours(text)
    never, _ = writer.shares(anchor.Knobs(0.0, 0.0, 0.0), dry("never"))
    always, _ = writer.shares(anchor.Knobs(0.0, 0.0, 1.0), dry("always"))
    if wanted_class >= always:
        same, twice = 1.0, min(1.0, (wanted_class - always) / (1 - always))
    else:
        same, twice = max(0.0, (wanted_class - never) / max(1e-9, always - never)), 0.0
    low, high = 0.0, 1.0
    for step in range(anchor.STAY_STEPS):
        stay = (low + high) / 2
        _, own_stem = writer.shares(anchor.Knobs(stay, twice, same), dry(step))
        low, high = (stay, high) if own_stem < wanted_stem else (low, stay)
    _, at_none = writer.shares(anchor.Knobs(0.0, twice, same), dry("none"))
    return anchor.Knobs(0.0 if at_none >= wanted_stem else (low + high) / 2, twice, same)


def write(
    writers: dict[tuple[int, int], anchor.Writer],
    settings: list[tuple[int, int]],
    plain: np.ndarray,
    knobs: anchor.Knobs,
    draw: np.random.Generator,
) -> tuple[list[int], list[int]]:
    """
    Per word the class that writes it and the letter it carries, the writer of every word that of its section's
    setting (anchor_common.Writer.write with the setting changing under the scribe's hand). A letter the setting of
    the word cannot write is skipped.

    Raises:
        ValueError: The plain text ran out.
    """
    out: list[int] = []
    truth: list[int] = []
    letters = iter(plain)
    before = None
    for setting in settings:
        writer = writers[setting]
        if before is not None and draw.random() < knobs.twice:
            out.append(before)
            truth.append(int(writer.letter_of[before]))
            continue
        letter = next((int(found) for found in letters if int(found) in writer.of_letter), None)
        if letter is None:
            raise ValueError("the plain text of the plant ran out")
        near = None if before is None else writer.of_both.get((letter, int(writer.stem_of[before])))
        if before is not None and writer.letter_of[before] == letter and draw.random() < knobs.same:
            choice = before
        elif near is not None and draw.random() < knobs.stay:
            choice = writer.drawn(near, draw)
        else:
            choice = writer.drawn(writer.of_letter[letter], draw)
        out.append(choice)
        truth.append(letter)
        before = choice
    return out, truth


def letters_back(found: Read, truth: np.ndarray) -> float:
    """Of the held-out words that were read, the share read as the letter the plant wrote there."""
    good = total = 0
    for letters, run in zip(found.letters, found.held_runs):
        total += int((letters >= 0).sum())
        good += int(((letters == truth[run]) & (letters >= 0)).sum())
    return good / max(1, total)


def settings_hit(found: State, truth: State, cut: Cut, setting: Setting) -> tuple[float, float]:
    """
    The share of the words of the learning and of the held-out sections whose section got the plant's setting. A
    shift is right up to one turn of the whole row (the alphabet takes it up) and a mode up to the names of the
    modes: both are fixed on the learning sections (the commonest difference; every found mode named by the true
    mode most of its words have) and then held on the held-out ones.
    """
    learning = cut.learning()
    sizes = np.array([section.size for section in cut.sections], dtype=float)
    if setting.kind in SHIFTED:
        off = (found.shift - truth.shift) % LETTERS
        turn = int(np.argmax(np.bincount(off[learning], weights=sizes[learning], minlength=LETTERS)))
        right = (off == turn) & (found.shift >= 0)
    else:
        named = {}
        for mode in np.unique(found.mode[learning]):
            mine = learning & (found.mode == mode)
            named[int(mode)] = int(np.argmax(np.bincount(truth.mode[mine], weights=sizes[mine])))
        right = np.array([named.get(int(mode), -1) for mode in found.mode]) == truth.mode
    held = ~learning
    return (
        float(sizes[learning & right].sum() / max(1.0, sizes[learning].sum())),
        float(sizes[held & right].sum() / max(1.0, sizes[held].sum())),
    )


def setting_of(state: State, setting: Setting) -> np.ndarray:
    """Per section the one number the kind sets: its shift, or its mode."""
    return state.shift if setting.kind in SHIFTED else state.mode


def held_together(state: State, cut: Cut, setting: Setting) -> dict[str, float]:
    """
    How many settings the sections got and whether neighbours share them: the number of distinct settings, the share
    of pairs of neighbouring sections of a page with the same setting, and the share two sections drawn by the
    frequencies of the settings would have.
    """
    found = setting_of(state, setting)
    pages = np.array([section.page for section in cut.sections])
    pairs = pages[1:] == pages[:-1]
    share = np.bincount(found[found >= 0]) / max(1, int((found >= 0).sum()))
    return {
        "distinct": int((share > 0).sum()),
        "largest": round(float(share.max()) if len(share) else 0.0, 3),
        "pairs": int(pairs.sum()),
        "same_next": round(float((found[1:] == found[:-1])[pairs].mean()) if pairs.any() else float("nan"), 3),
        "by_chance": round(float((share**2).sum()), 3),
    }


@functools.cache
def latin_model(language: str) -> folded17.Model:
    return folded17.trained(language, folded17.held_out_text(language))
