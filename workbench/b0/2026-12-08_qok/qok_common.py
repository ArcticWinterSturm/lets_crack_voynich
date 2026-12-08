"""
`qok-` as one fixed place of the wheel of two discs (box.wheel.two_discs): the words on `qok` are written from the
spokes of qokar, the one item of the wheel on `q`, and what changes is the turn of the inner disc, that is what
stands under the spoke on rings 3 and 4. Every way a word is put together of a head of an item of ring 1 and a piece
of an item of ring 3 or 4 on the same spoke, the turns that write it, and the turns of the words of a line as a path.
Shared by qok_measure.py, qok_describe.py, qok_show.py and the tests. A description: no reader, no verdict on a
reading.

The hypothesis is the builder's of the skip step (data/results/2026-12-08_skip_step_two_discs, `> ??`), not measured
before. RemoteFox's words, as a picture and not a claim (25 Nov 2026): "mozna se nejaky kruh toci kazdy pismeno,
mozna kazdy slovo. mozna mas nejaky specificky vystupni slova, takze z qokaru opisujes qo nebo qok obcas vickrat,
protoze po kruhu 1 neskaces nahodne. idk."

Way       a word = stem + piece on one spoke at one turn (two_discs: Turn, Lying, Slack, dial "drawn"):
          stem   a head of the item of ring 1 the spoke meets, cut "head.row" (as many signs as signs of the row lie
                 over the item up to the spoke), "head.with" or "head.without" (the sign under the spoke)
          piece  of the item of ring 3 or 4 the spoke meets: a tail or a head (row, with, without), the whole item,
                 or "inside": signs in a row that hold the sign under the spoke and touch neither end of the item
          skip   the piece with every `o` left out (two_discs.Skip "o"); a way needs the skip only where the piece
                 has an `o`
          slid   the spoke taken half a place of the row aside on either part (two_discs slack 0.5)
Level     how much of that a rule of the copy allows, LEVELS, from the row cut with a bare spoke to everything.
Fixed     the ways whose item of ring 1 is qokar and whose stem is `q`, `qo` or `qok` (CUTS).
Turns     of a word under a level: the turns with a way. A word with readings takes the turns of all of them.
Path      the inner disc may move by at most `step` places of the row between two words that follow each other in a
          line (a paragraph), whether the word is written or not; the path that writes most words. step 0 = one
          standing for the whole line, FREE = any turn for any word (the words with a turn at all).
Sequence  two q-words that follow each other in a line (a paragraph) among the q-words with one to FEW fixed turns:
          the least distance of their turns round the row, in places.
Nulls     wheels by the same code, skip_common.DRAWS draws each: "matched", "slip", "ring" (skip_common, Nulls) and
          the same three with ring 1 left as drawn ("inner matched" ...), which keep qokar and its cuts and move
          only what turns under them. Text: "order" the words of a line in a new order, "page" the words of a page
          dealt among its lines, "q places" the q-words of a page dealt among the places of its q-words.
Merged    nothing; a word and a piece compare as the EVA they spell.
"""

from __future__ import annotations

import functools
import itertools
import collections
from typing import NamedTuple
from dataclasses import dataclass

import numpy as np
from scipy import ndimage

import skip_common
from box.wheel import two_discs

FIXED = "qokar"
CUTS = ("q", "qo", "qok")
ANY = len(CUTS)
SLACK = 0.5
FEW = 3
FREE = -1
STEPS = (0, 1, 2, 4, FREE)
MOVES = "moves"
STANDS = "stands"
BREAKS = "breaks"
UNWRITTEN = (MOVES, STANDS, BREAKS)
STEM_KINDS = ("head.row", "head.with", "head.without")
INSIDE = "inside"
KINDS = ("tail.row", "tail.with", "tail.without", "head.row", "head.with", "head.without", two_discs.WHOLE, INSIDE)
TAILS = frozenset(range(3))
ENDS = frozenset(range(7))
EVERY_KIND = frozenset(range(len(KINDS)))
ROW_STEM = frozenset({0})
EVERY_STEM = frozenset(range(len(STEM_KINDS)))
RINGS = two_discs.INNER_RINGS
CONTEXTS = ("line", "paragraph")
BINS = ("0", "1-2", "3-4", "5+")
INNER_NULLS = tuple(f"inner {kind}" for kind in skip_common.WHEEL_NULLS)
WHEEL_NULLS = (*skip_common.WHEEL_NULLS, *INNER_NULLS)
TEXT_NULLS = ("order", "page", "q places")
MIN_STEM_TOKENS = 40


class Way(NamedTuple):
    turn: int
    place: int
    outer: int
    stem: str
    stem_kind: int
    ring: int
    inner: int
    kind: int
    skip: bool
    slid: bool


@dataclass(frozen=True)
class Level:
    """What a rule of the copy allows (module, Level)."""

    name: str
    stems: frozenset[int]
    kinds: frozenset[int]
    slack: bool
    skip: bool

    def allows(self, way: Way) -> bool:
        return (
            way.stem_kind in self.stems
            and way.kind in self.kinds
            and (self.slack or not way.slid)
            and (self.skip or not way.skip)
        )


LEVELS = (
    Level("bare, tail", ROW_STEM, TAILS, False, False),
    Level("bare, tail, skip", ROW_STEM, TAILS, False, True),
    Level("slack, tail", ROW_STEM, TAILS, True, False),
    Level("slack, tail, skip", ROW_STEM, TAILS, True, True),
    Level("slack, skip, + head, whole", ROW_STEM, ENDS, True, True),
    Level("slack, skip, + inside", ROW_STEM, EVERY_KIND, True, True),
    Level("everything, stem by sign too", EVERY_STEM, EVERY_KIND, True, True),
)
WIDEST = len(LEVELS) - 1


class Vocabulary:
    """The spelled words of a text, and per stem what follows it in the words that begin with it."""

    def __init__(self, words: set[str]) -> None:
        self.words = frozenset(words)
        self.followers: dict[str, frozenset[str]] = {}

    def after(self, stem: str) -> frozenset[str]:
        if stem not in self.followers:
            self.followers[stem] = frozenset(
                word[len(stem) :] for word in self.words if len(word) > len(stem) and word.startswith(stem)
            )
        return self.followers[stem]


def stems_at(standing: two_discs.Standing, place: int) -> set[tuple[int, str, int, bool]]:
    """The stems a spoke gives (module, Way): the item of ring 1, the stem, its cut and whether the spoke was slid."""
    return {
        (lying.item, stem, number, lying.slid != 0.0)
        for lying in standing.outer[place]
        for number, kind in enumerate(STEM_KINDS)
        if (stem := lying.piece(kind))
    }


def pieces_of(lying: two_discs.Lying) -> set[tuple[str, int, bool]]:
    """The pieces of an inner item under a spoke (module, Way): the piece, its kind and whether it needs the skip."""
    found = set()
    spans = [(number, lying.span(kind)) for number, kind in enumerate(KINDS) if kind != INSIDE]
    count = len(lying.signs)
    spans += [
        (KINDS.index(INSIDE), range(first, last))
        for first in range(1, lying.under + 1)
        for last in range(lying.under + 1, count)
    ]
    for number, span in spans:
        signs = [lying.signs[index] for index in span]
        plain = "".join(signs)
        skipped = "".join(sign for sign in signs if sign != "o")
        if plain:
            found.add((plain, number, False))
        if skipped and skipped != plain:
            found.add((skipped, number, True))
    return found


def ways_of(discs: two_discs.Discs, words: Vocabulary, dial: str = "drawn") -> dict[str, set[Way]]:
    """Every way the wheel writes a word of the vocabulary, over all 68 turns and places (module, Way)."""
    first = discs.standing(0, dial, slack=SLACK)
    stems = [stems_at(first, place) for place in range(two_discs.PLACES)]
    pieces: dict[tuple[int, ...], set[tuple[str, int, bool]]] = {}
    found: dict[str, set[Way]] = collections.defaultdict(set)
    for turn in range(two_discs.PLACES):
        standing = discs.standing(turn, dial, slack=SLACK)
        for place in range(two_discs.PLACES):
            for ring in RINGS:
                for lying in standing.inner[ring][place]:
                    key = (ring, lying.item, lying.under, lying.row_before, lying.row_after)
                    if key not in pieces:
                        pieces[key] = pieces_of(lying)
                    for outer, stem, stem_kind, slid in stems[place]:
                        rests = words.after(stem)
                        for piece, kind, skip in pieces[key]:
                            if piece in rests:
                                found[stem + piece].add(
                                    Way(
                                        turn,
                                        place,
                                        outer,
                                        stem,
                                        stem_kind,
                                        ring,
                                        lying.item,
                                        kind,
                                        skip,
                                        slid or lying.slid != 0.0,
                                    )
                                )
    return found


def inner_dealt(kind: str, draw: int) -> two_discs.Discs:
    """A wheel of a null with ring 1 left as drawn (module, Nulls)."""
    dealt = skip_common.wheel(kind, draw)
    return two_discs.Discs(dealt.atoms | {two_discs.OUTER_RING: two_discs.Discs.drawn().atoms[two_discs.OUTER_RING]})


def wheel(kind: str, draw: int) -> two_discs.Discs:
    if kind in INNER_NULLS:
        return inner_dealt(kind.removeprefix("inner "), draw)
    return skip_common.wheel(kind, draw)


@dataclass(frozen=True, eq=False)
class Frame:
    """The text of skip_common.layout with what the statistics need per word."""

    where: skip_common.Layout

    @functools.cached_property
    def tokens(self):
        return self.where.text.tokens

    @functools.cached_property
    def vocabulary(self) -> Vocabulary:
        return Vocabulary({reading for token in self.tokens for reading in token.readings})

    @functools.cached_property
    def unit_of(self) -> np.ndarray:
        stretch_unit = np.zeros(len(self.where.text.stretches), dtype=int)
        for number, stretches in enumerate(self.where.units.values()):
            stretch_unit[list(stretches)] = number
        return stretch_unit[self.where.text.stretch_of]

    @functools.cached_property
    def page_of(self) -> np.ndarray:
        pages = self.where.text.pages()
        return np.array([pages.index(stretch.page) for stretch in self.where.text.stretches])[
            self.where.text.stretch_of
        ]

    @functools.cached_property
    def line_of(self) -> np.ndarray:
        """The number of the line of every word; a new line where the locus or the stretch changes."""
        keys = [(token.locus, stretch) for token, stretch in zip(self.tokens, self.where.text.stretch_of)]
        return np.cumsum([0] + [keys[k] != keys[k - 1] for k in range(1, len(keys))])

    @functools.cached_property
    def klass(self) -> np.ndarray:
        """Per word the longest of CUTS its first reading begins with, as a number: 0 `q`, 1 `qo`, 2 `qok`; -1 none."""
        return np.array(
            [
                max((n for n, cut in enumerate(CUTS) if token.readings[0].startswith(cut)), default=-1)
                for token in self.tokens
            ]
        )

    def group_of(self, context: str) -> np.ndarray:
        return self.line_of if context == "line" else self.where.text.stretch_of

    def padded(self, context: str) -> np.ndarray:
        """[group][position] the number of the word, len(tokens) where the group is shorter."""
        groups = self.group_of(context)
        sizes = np.bincount(groups)
        out = np.full((len(sizes), sizes.max()), len(self.tokens))
        starts = np.concatenate([[0], np.cumsum(sizes)[:-1]])
        numbers = np.arange(len(groups))
        out[groups, numbers - starts[groups]] = numbers
        return out

    def group_units(self, context: str) -> np.ndarray:
        groups = self.group_of(context)
        return self.unit_of[np.concatenate([[0], np.flatnonzero(np.diff(groups)) + 1])]

    @functools.cached_property
    def unit_names(self) -> tuple[str, ...]:
        return tuple(self.where.units)

    def tokens_of(self, words) -> np.ndarray:
        """[unit] the words of the text that have one of the spelled words as a reading."""
        by_reading = self.where.text.by_reading
        numbers = [by_reading[word] for word in words if word in by_reading]
        if not numbers:
            return np.zeros(len(self.unit_names), dtype=int)
        return np.bincount(self.unit_of[np.unique(np.concatenate(numbers))], minlength=len(self.unit_names))


@dataclass(frozen=True)
class Written:
    """
    What a wheel writes of a text, per level: [level][word][turn] by any way, [level][cut][ring][word][turn] by a
    fixed way, [level][word] the different pairs (turn, letter of the place) that write the word, and per stem the
    words written with it from any item of ring 1.
    """

    turns: np.ndarray
    fixed: np.ndarray
    readings: np.ndarray
    by_stem: dict[str, tuple[frozenset[str], ...]]

    def fixed_turns(self, cut: int = ANY, ring: int = two_discs.EITHER) -> np.ndarray:
        """[level][word][turn] by a fixed way of a cut (ANY for any of CUTS) on a ring (0 for either)."""
        found = self.fixed if cut == ANY else self.fixed[:, cut : cut + 1]
        found = found if ring == two_discs.EITHER else found[:, :, RINGS.index(ring) : RINGS.index(ring) + 1]
        return found.any(axis=(1, 2))


def allowed(way: Way) -> tuple[int, ...]:
    return tuple(number for number, level in enumerate(LEVELS) if level.allows(way))


def written(ways: dict[str, set[Way]], discs: two_discs.Discs, frame: Frame) -> Written:
    count = len(frame.tokens)
    turns = np.zeros((len(LEVELS), count, two_discs.PLACES), dtype=bool)
    fixed = np.zeros((len(LEVELS), len(CUTS), len(RINGS), count, two_discs.PLACES), dtype=bool)
    readings: list[list[set[tuple[int, int]]]] = [[set() for _ in range(count)] for _ in LEVELS]
    by_stem: dict[str, list[set[str]]] = collections.defaultdict(lambda: [set() for _ in LEVELS])
    fixed_items = {number for number, item in enumerate(discs.items(two_discs.OUTER_RING)) if "".join(item) == FIXED}
    levels_of: dict[tuple, tuple[int, ...]] = {}
    by_reading = frame.where.text.by_reading
    for word, found in ways.items():
        numbers = by_reading[word]
        any_way: list[set[int]] = [set() for _ in LEVELS]
        fixed_way: dict[tuple[int, int, int], set[int]] = collections.defaultdict(set)
        pairs_of: list[set[tuple[int, int]]] = [set() for _ in LEVELS]
        for way in found:
            need = (way.stem_kind, way.kind, way.skip, way.slid)
            if need not in levels_of:
                levels_of[need] = allowed(way)
            is_fixed = way.outer in fixed_items and way.stem in CUTS
            for level in levels_of[need]:
                any_way[level].add(way.turn)
                pairs_of[level].add((way.turn, way.place % two_discs.LETTERS))
                by_stem[way.stem][level].add(word)
                if is_fixed:
                    fixed_way[level, CUTS.index(way.stem), RINGS.index(way.ring)].add(way.turn)
        for level in range(len(LEVELS)):
            turns[np.ix_([level], numbers, sorted(any_way[level]))] = True
            for number in numbers:
                readings[level][number] |= pairs_of[level]
        for (level, cut, ring), at in fixed_way.items():
            fixed[np.ix_([level], [cut], [ring], numbers, sorted(at))] = True
    pairs = np.array([[len(found) for found in level] for level in readings])
    return Written(turns, fixed, pairs, {stem: tuple(frozenset(s) for s in sets) for stem, sets in by_stem.items()})


def coverage(found: Written, frame: Frame) -> np.ndarray:
    """
    [unit][level][cut, ANY last][ring: either, 3, 4][class of CUTS][tokens, types] the q-words with a fixed turn.
    A type is the written word.
    """
    out = np.zeros((len(frame.unit_names), len(LEVELS), len(CUTS) + 1, 3, len(CUTS), 2), dtype=int)
    spelled = np.array([token.readings[0] for token in frame.tokens])
    for cut in range(len(CUTS) + 1):
        for r, ring in enumerate((two_discs.EITHER, *RINGS)):
            has = found.fixed_turns(cut, ring).any(axis=-1)
            for unit in range(len(frame.unit_names)):
                for klass in range(len(CUTS)):
                    mine = (frame.unit_of == unit) & (frame.klass == klass)
                    for level in range(len(LEVELS)):
                        taken = mine & has[level]
                        out[unit, level, cut, r, klass] = (taken.sum(), len(set(spelled[taken])))
    return out


def stem_counts(found: Written, frame: Frame, stems: tuple[str, ...]) -> np.ndarray:
    """[stem][level][unit] the words of the text written with a stem."""
    return np.array(
        [
            [
                frame.tokens_of(found.by_stem[stem][level]) if stem in found.by_stem else frame.tokens_of(())
                for level in range(len(LEVELS))
            ]
            for stem in stems
        ]
    )


def round_distance(first: np.ndarray, second: np.ndarray) -> int:
    """The least distance round the row between a turn of one set and a turn of another, in places."""
    gaps = np.abs(np.flatnonzero(first)[:, None] - np.flatnonzero(second)[None, :])
    return int(np.minimum(gaps, two_discs.PLACES - gaps).min())


def sequences(fixed: np.ndarray, frame: Frame, order: np.ndarray | None = None) -> np.ndarray:
    """
    [unit][level][context][all pairs, pairs of two different words][bin of BINS] (module, Sequence). `fixed` is
    [level][word][turn]; with `order` the words stand in that order (the readings go with them).
    """
    spelled = np.array([token.readings[0] for token in frame.tokens])
    if order is not None:
        fixed = fixed[:, order]
        spelled = spelled[order]
    sizes = fixed.sum(axis=-1)
    out = np.zeros((len(frame.unit_names), len(LEVELS), len(CONTEXTS), 2, len(BINS)), dtype=int)
    for level in range(len(LEVELS)):
        taken = np.flatnonzero((sizes[level] >= 1) & (sizes[level] <= FEW))
        for c, context in enumerate(CONTEXTS):
            groups = frame.group_of(context)
            for before, after in itertools.pairwise(taken):
                if groups[before] != groups[after]:
                    continue
                gap = round_distance(fixed[level, before], fixed[level, after])
                bin_ = 0 if gap == 0 else 1 if gap <= 2 else 2 if gap <= 4 else 3
                out[frame.unit_of[before], level, c, 0, bin_] += 1
                if spelled[before] != spelled[after]:
                    out[frame.unit_of[before], level, c, 1, bin_] += 1
    return out


def paths(turns: np.ndarray, frame: Frame, order: np.ndarray | None = None, unwritten: str = MOVES) -> np.ndarray:
    """
    [unit][level][context][step of STEPS] the words on the best path (module, Path). `turns` is [level][word][turn].
    `unwritten` says what the disc does at a word no turn writes: it "moves" like at any word, it "stands" (a step
    is taken only at a word with a turn) or the path "breaks" there and goes on from any turn.

    Raises:
        ValueError: An unknown `unwritten`.
    """
    if unwritten not in UNWRITTEN:
        raise ValueError(f"at an unwritten word the disc does one of {UNWRITTEN}, not {unwritten!r}")

    if order is not None:
        turns = turns[:, order]
    padded_turns = np.concatenate([turns, np.zeros_like(turns[:, :1])], axis=1)
    out = np.zeros((len(frame.unit_names), len(LEVELS), len(CONTEXTS), len(STEPS)), dtype=int)
    for c, context in enumerate(CONTEXTS):
        numbers = frame.padded(context)
        state = np.zeros((len(STEPS), len(LEVELS), numbers.shape[0], two_discs.PLACES), dtype=np.int16)
        for position in range(numbers.shape[1]):
            here = padded_turns[:, numbers[:, position]]
            blank = ~here.any(axis=-1, keepdims=True)
            for s, step in enumerate(STEPS):
                if step == FREE:
                    reached = state[s].max(axis=-1, keepdims=True)
                elif step == 0:
                    reached = state[s]
                else:
                    reached = ndimage.maximum_filter1d(state[s], size=2 * step + 1, axis=-1, mode="wrap")
                if unwritten == STANDS:
                    reached = np.where(blank, state[s], reached)
                elif unwritten == BREAKS:
                    reached = np.where(blank, state[s].max(axis=-1, keepdims=True), reached)
                state[s] = reached + here
        best = state.max(axis=-1)
        units = frame.group_units(context)
        for unit in range(len(frame.unit_names)):
            out[unit, :, c, :] = best[:, :, units == unit].sum(axis=-1).T
    return out


def best_path(sets: list[frozenset[int]], step: int) -> list[int]:
    """
    The turn of the inner disc at every word of one line: the path that writes most words and, among those, moves
    least in all (module, Path). A word is written where the turn of the path is in its set.
    """
    places = two_discs.PLACES
    reach = range(places) if step == FREE else range(-step, step + 1)
    score = [(int(turn in sets[0]), 0) for turn in range(places)]
    back: list[list[int]] = []
    for found in sets[1:]:
        new, came = [], []
        for turn in range(places):
            options = []
            for move in reach:
                before = (turn + move) % places
                gap = min((turn - before) % places, (before - turn) % places)
                options.append((score[before][0], score[before][1] - gap, before))
            words, moved, before = max(options)
            new.append((words + int(turn in found), moved))
            came.append(before)
        score = new
        back.append(came)
    turn = max(range(places), key=lambda at: score[at])
    path = [turn]
    for came in reversed(back):
        turn = came[turn]
        path.append(turn)
    return path[::-1]


def unique(found: Written, frame: Frame) -> np.ndarray:
    """
    [unit][level][fixed: q-words with a turn, with one turn; any way: words with a turn, with one turn, with one
    pair of turn and letter].
    """
    fixed = found.fixed_turns().sum(axis=-1)
    turns = found.turns.sum(axis=-1)
    out = np.zeros((len(frame.unit_names), len(LEVELS), 5), dtype=int)
    for unit in range(len(frame.unit_names)):
        mine = frame.unit_of == unit
        for level in range(len(LEVELS)):
            out[unit, level] = (
                (mine & (fixed[level] >= 1)).sum(),
                (mine & (fixed[level] == 1)).sum(),
                (mine & (turns[level] >= 1)).sum(),
                (mine & (turns[level] == 1)).sum(),
                (mine & (found.readings[level] == 1)).sum(),
            )
    return out


def new_order(frame: Frame, kind: str, rng: np.random.Generator) -> np.ndarray:
    """
    The order of the words under a null of the text (module, Nulls).

    Raises:
        ValueError: An unknown kind.
    """
    if kind not in TEXT_NULLS:
        raise ValueError(f"a null of the text is one of {TEXT_NULLS}, not {kind!r}")

    order = np.arange(len(frame.tokens))
    if kind == "q places":
        groups, moved = frame.page_of, frame.klass >= 0
    else:
        groups, moved = (frame.line_of if kind == "order" else frame.page_of), np.ones(len(order), dtype=bool)
    for group in np.unique(groups):
        mine = np.flatnonzero((groups == group) & moved)
        order[mine] = rng.permutation(mine)
    return order


def statistics(found: Written, frame: Frame, stems: tuple[str, ...]) -> dict[str, np.ndarray]:
    return {
        "coverage": coverage(found, frame),
        "stems": stem_counts(found, frame, stems),
        "sequences": sequences(found.fixed_turns(), frame),
        "paths": paths(found.turns, frame),
        "unique": unique(found, frame),
    }


def stems_of_interest(found: Written, frame: Frame) -> tuple[str, ...]:
    """The stems of the wider levels that begin at least MIN_STEM_TOKENS words of the text, the longer first."""
    stems = [
        stem
        for stem in found.by_stem
        if frame.tokens_of([stem + rest for rest in frame.vocabulary.after(stem)]).sum() >= MIN_STEM_TOKENS
    ]
    return tuple(sorted(stems, key=lambda stem: (stem[0], stem)))


def begun(frame: Frame, stem: str) -> np.ndarray:
    """[unit] the words of the text that begin with a stem and go on."""
    return frame.tokens_of([stem + rest for rest in frame.vocabulary.after(stem)])
