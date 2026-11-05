"""
Two turned discs against a static ring 1 (RemoteFox 4 Nov 2026: "na tom pařezu je kolo 1. a pak se na to připíchnou
dvě kola. odtud bereme že kruhy rotují vůči sobě tři. jakože jeden je staticky na špalku, dva pod ním rotují. zatím
jsme zkoušeli jen rotaci dvou."; the bottom of f66r: two circles and a cylinder).

Layouts  every contiguous layout of box.wheel.LAYOUTS with three discs, so two pairs of neighbouring discs, each with
         its own turn; ring 1 is always on the outer disc, the one on the stump: 1|2|34, 1|23|4, 12|3|4. 1|2|3|4 has
         three turned discs (out); with one of its pairs as drawn it is one of the three. Stacking (a disc carrying the
         discs inside it) changes how the scribe's hand moves, not which relative turns exist: a turn is set by an aim
         between neighbouring discs, so the stacked and the independent wheel have the same positions. 1|234 has one
         turned disc and is not among the settings of steps.py either (counted by `count`, not built).
Aim      as steps.settings(): the beak (box.wheel.geometry_vm.ANCHORS) of the inner disc of a pair aimed at the outer
         disc, the drawn angles (geometry_vm.aim). Target: the places of the row where the outer disc holds ring 2 (as
         today), else the items of the outer disc's ring next to the inner one (ring 1 under disc 2 or 23, ring 3 under
         disc 4). Items only, no runs (as steps.settings). Both pairs aimed, no "as drawn" choice: a pair as drawn is a
         layout with one turn.
Angles   a turn of a pair rounded once (steps.shifts_of), so a thread keeps its angle across rings: a chain of threads,
         below and above sees only the turn of the ring it ends on (one pair, or for a ring on the inner disc against
         one on the outer the two turns added, `sum`). A program sees two angles only where it searches a ring on the
         way (find) and goes on to a ring of another disc (angles_of): wave 4's main families hold only those.
Twins    settings whose table of a program is the same are one (Distinct): the reading reads a table once, the setting
         shown is the first of its twins.
Driven   (RemoteFox 4 Nov 2026, kolo.md "Co musí pomůcka umět": the change of state must be visible in the text) the
         disc that aims at the row can step its beak to the same place of the next quarter (place + 17, +34, +51): the
         turn has a quarter as its phase, and a steps.Walk moves that phase (driven_book: the book [base settings, 17,
         4 x choices] the reading's walk register reads, the quarter axis being the turn's quarter, the input staying
         on its quarter). VISIBLE walks move it on a mark the reader sees (a new word, a new line, a gallows in what
         was written), HIDDEN ones on what he does not (a letter count, the plain letter, a piece's length): less
         likely, priced apart.
"""

from __future__ import annotations

import functools
import itertools
import dataclasses
from dataclasses import field
from dataclasses import dataclass

import numpy as np

from box.wheel import disc
from box.wheel import geometry_vm as geo
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import scoring as sc

LAYOUTS = tuple(layout for layout in disc.LAYOUTS if len(geo.ring_groups(layout)) == 3)
QUARTER_MARK = "q"
QUARTER_SPACES = tuple(f"{layout}{QUARTER_MARK}" for layout in LAYOUTS if geo.ring_groups(layout)[0] == (1,))
SPACES = LAYOUTS + QUARTER_SPACES
MARK = "^"
DRIVE_MARK = "%"
VISIBLE = ("next.word", "prev.word", "opp.word", "next.line", "prev.line", "opp.line", "gallows.driven")
HIDDEN = ("next.letter", "prev.letter", "opp.letter", "place.driven", "len.driven")


def tag_of(space: str) -> str:
    return space.replace("|", ".")


def layout_of(tag: str) -> str:
    """The space of a tag: a layout (1.2.34) or a layout with ring 1 against the row by quarters only (1.2.34q)."""
    space = tag.replace(".", "|")
    if space not in SPACES:
        raise ValueError(f"no space of two turns {tag!r}: one of {', '.join(tag_of(x) for x in SPACES)}")
    return space


def geometry_of(space: str) -> str:
    """The layout of discs of a space."""
    return space.removesuffix(QUARTER_MARK)


@dataclass(frozen=True)
class TwoTurns:
    """A position of a wheel with two turned discs: the choice of each pair (an aim, or a quarter turn by label)."""

    layout: str
    labels: tuple[str, str]
    rotation: geo.Rotation

    def describe(self) -> str:
        quarter = [label for label in self.labels if label]
        return self.rotation.describe() + (f"; ring 1 against the row {quarter[0]}" if quarter else "")


@dataclass(frozen=True)
class TwoTurnProgram:
    """A program of steps.py read under the two turns of a layout; with `drive` the row-aimed turn steps by quarters."""

    program: st.Program
    layout: str
    drive: str | None = None

    @property
    def name(self) -> str:
        drive = f"{DRIVE_MARK}{self.drive}" if self.drive else ""
        return f"{self.program.name}{MARK}{tag_of(self.layout)}{drive}"

    @property
    def input(self) -> str:
        return self.program.input

    @property
    def steps(self) -> tuple[str, ...]:
        return self.program.steps

    @property
    def output(self) -> str:
        return self.program.output

    @property
    def walk(self) -> st.Walk | None:
        return None if self.drive is None else st.walk_named(self.drive)

    @property
    def cost(self) -> int:
        return self.program.cost + 1 + (self.drive is not None)

    @property
    def visible(self) -> bool:
        return self.drive is None or self.drive in VISIBLE


def program_named(name: str) -> TwoTurnProgram:
    """q1+thread1+thread4+item^1.2.34, q1+below+item^12.3.4%gallows.driven."""
    base, rest = name.split(MARK)
    tag, _, drive = rest.partition(DRIVE_MARK)
    program = st.Program(*parts_of(base))
    return TwoTurnProgram(program, layout_of(tag), drive or None)


def parts_of(name: str) -> tuple[str, tuple[str, ...], str]:
    parts = name.split("+")
    return parts[0], tuple(parts[1:-1]), parts[-1]


def target_ring(layout: str, pair: int) -> int:
    """The ring the beaks of the pair's inner disc aim at: the row where the outer disc holds it, else the ring next."""
    outer = geo.ring_groups(geometry_of(layout))[pair - 1]
    return st.ROW_RING if st.ROW_RING in outer else max(outer)


def row_pair(layout: str) -> int:
    """The pair whose turn aims at the row (the one a driven turn steps by quarters)."""
    return next(pair for pair in (1, 2) if target_ring(layout, pair) == st.ROW_RING)


@functools.cache
def pair_aims(layout: str, pair: int) -> tuple[geo.Aim, ...]:
    """Every beak of the pair's inner disc aimed at every item of its target ring, by anchor then place."""
    inner = geo.ring_groups(layout)[pair]
    ring = target_ring(layout, pair)
    places = range(len(geo.wheel_items()[ring]))
    return tuple(
        geo.aim(layout, anchor, (ring, place)) for anchor in geo.ANCHORS if anchor.ring in inner for place in places
    )


@functools.cache
def pair_choices(space: str, pair: int) -> tuple[tuple[float, geo.Aim | None, str], ...]:
    """
    The turns a pair can take, (turn, aim, label): every aim of pair_aims, or in a quarter space for pair 1 (ring 1
    against the row) only none and a quarter either way: the row moved by 17 places, from its place 1 to 18 or 52 at the
    drawn angles (the quarters are not equal: +97.84 and -88.58 degrees).
    """
    layout = geometry_of(space)
    if space in QUARTER_SPACES and pair == 1:
        row = geo.wheel_items()[st.ROW_RING]
        start = geo.point_of(row[0], 0.5)
        turns = [geo.signed(start - geo.point_of(row[place], 0.5)) for place in (st.QUARTER, 3 * st.QUARTER)]
        return ((0.0, None, "as drawn"), (turns[0], None, "a quarter on"), (turns[1], None, "a quarter back"))
    return tuple((aim.turn, aim, "") for aim in pair_aims(layout, pair))


@functools.cache
def positions(space: str) -> tuple[TwoTurns, ...]:
    """Every pair of choices, the index of the first pair's choice major."""
    layout = geometry_of(space)
    return tuple(
        TwoTurns(space, (a[2], b[2]), geo.Rotation(layout, (a[0], b[0]), (a[1], b[1])))
        for a, b in itertools.product(pair_choices(space, 1), pair_choices(space, 2))
    )


def wheel(layout: str, fixed_cuts: bool = False) -> st.Wheel:
    return st.Wheel(fixed_cuts=fixed_cuts, positions=positions(layout))


def wheel_like(layout: str, like: st.Wheel) -> st.Wheel:
    """
    The wheel of a layout with the same universe of pieces as `like` (its cut tables added in the same order).

    Raises:
        ValueError: The universes differ (a piece would mean another thing in the two wheels).
    """
    out = st.Wheel(like.aim, positions=positions(layout))
    out.add_cuts(tuple(like.cut_tables))
    if out.universe != like.universe:
        raise ValueError(f"the wheel of {layout} has another universe of pieces than the one it should share")
    return out


@dataclass
class Context(sc.Context):
    """
    scoring.Context with a composer per layout of two turns: a TwoTurnProgram's book is its Distinct book (twins
    merged; a driven one per base setting), kept for the last `kept` programs; any other program as in scoring.Context.
    """

    turned: dict = field(default_factory=dict)
    books: dict = field(default_factory=dict)
    kept: int = 64

    @classmethod
    def of_turned(
        cls, sections: list, lines: list | None = None, layouts: tuple[str, ...] = LAYOUTS, all_cuts: bool = False
    ) -> Context:
        base = sc.Context.of(sections, wheel=st.Wheel(fixed_cuts=True), lines=lines, all_cuts=all_cuts)
        turned = {layout: st.Composer(wheel_like(layout, base.wheel)) for layout in layouts}
        return cls(**{f.name: getattr(base, f.name) for f in dataclasses.fields(sc.Context)}, turned=turned)

    def with_page(self, sections: list, cuts: str | None = None) -> Context:
        plain = sc.Context.with_page(self, sections, cuts)
        return Context(
            **{f.name: getattr(plain, f.name) for f in dataclasses.fields(sc.Context)},
            turned=self.turned,
            books=self.books,
            kept=self.kept,
        )

    def book(self, program) -> np.ndarray:
        if not isinstance(program, TwoTurnProgram):
            return super().book(program)
        return self.distinct(program).book

    def distinct(self, program: TwoTurnProgram) -> Distinct:
        if program.name not in self.books:
            if len(self.books) >= self.kept:
                self.books.pop(next(iter(self.books)))
            full = self.full_book(program)
            self.books[program.name] = Distinct.of(full if program.drive is None else driven_book(full, program.layout))
        return self.books[program.name]

    def full_book(self, program: TwoTurnProgram) -> np.ndarray:
        """[every position of the layout, 17, choices], as steps.Composer writes it (the plant's forward side)."""
        composer = self.turned[program.layout]
        if self.cuts:
            full = composer.cut_book(program.program, self.cuts)
        else:
            full = composer.codebook(program.program)
        composer.cache.clear()
        return full


@functools.cache
def pair_cells(layout: str) -> np.ndarray:
    """[positions, 2] the turn of each pair in cells (as steps.shifts_of rounds it)."""
    scale = st.angle_rings.CELLS / 360
    return np.array([[round(turn * scale) for turn in p.rotation.turns] for p in positions(layout)], dtype=np.int64)


def angles_of(book: np.ndarray, layout: str) -> str:
    """
    What a program's tables follow: `none`, one angle (`pair 1`, `pair 2`, or `sum`: the turn of a ring on the inner
    disc against one on the outer, both turns added: a program of one angle with more angles to choose from), or `two`
    angles (the only programs where two turns are two).
    """
    _, table = np.unique(book.reshape(len(book), -1), axis=0, return_inverse=True)
    cells = pair_cells(layout)
    for name, key in (
        ("none", np.zeros(len(book), dtype=np.int64)),
        ("pair 1", cells[:, 0]),
        ("pair 2", cells[:, 1]),
        ("sum", cells[:, 0] + cells[:, 1]),
    ):
        if len(np.unique(np.stack([key, table.reshape(-1)]), axis=1)[0]) == len(np.unique(key)):
            return name
    return "two"


@dataclass
class Distinct:
    """A book with its twin settings merged: `book` [distinct tables, ...], `first` the first setting of each."""

    book: np.ndarray
    first: np.ndarray

    @classmethod
    def of(cls, book: np.ndarray) -> Distinct:
        """
        A book where no setting writes anything (a fixed cut that empties every item hit under these turns; the cut
        list was filtered under one turn) keeps one setting that writes nothing: the reading needs at least one
        setting, and the program goes out at the cheap stage, read nothing.
        """
        flat = book.reshape(book.shape[0], -1)
        _, first = np.unique(flat, axis=0, return_index=True)
        first = np.sort(first)
        live = first[(book[first] >= 0).any((1, 2))]
        if not len(live):
            live = first[:1]
        return cls(np.ascontiguousarray(book[live]), live)


def driven_book(book: np.ndarray, layout: str) -> np.ndarray:
    """
    The book of a driven turn: [base settings, 17, 4 x choices], a base setting being the other pair's aim, the
    row-aimed beak and its place in the first quarter (0..16), the column block q the same beak on that place + 17 q.
    """
    one, two = len(pair_choices(layout, 1)), len(pair_choices(layout, 2))
    width = book.shape[2]
    shaped = book.reshape(one, two, st.NP, width)
    if row_pair(layout) == 1:
        shaped = shaped.transpose(1, 0, 2, 3)
    other = shaped.shape[0]
    anchors = shaped.shape[1] // st.PLACES
    turned = shaped.reshape(other, anchors, st.QUARTERS, st.QUARTER, st.NP, width)
    turned = turned.transpose(0, 1, 3, 4, 2, 5)
    return np.ascontiguousarray(turned.reshape(other * anchors * st.QUARTER, st.NP, st.QUARTERS * width))


def describe_driven(layout: str, base: int) -> str:
    """A base setting of driven_book for people: the other aim, the row-aimed beak on its place of quarter 1."""
    one, two = pair_choices(layout, 1), pair_choices(layout, 2)
    fixed, stepping = (two, one) if row_pair(layout) == 1 else (one, two)
    anchors = len(stepping) // st.PLACES
    other, rest = divmod(base, anchors * st.QUARTER)
    anchor, place = divmod(rest, st.QUARTER)
    aim = stepping[anchor * st.PLACES + place][1]
    _, held, label = fixed[other]
    held_text = (
        f"ring 1 against the row {label}"
        if held is None
        else f"{held.anchor.text} r{held.anchor.ring}:{held.anchor.place} at r{held.target[0]}:{held.target[1]} {held.text()}"
    )
    return (
        f"discs {geometry_of(layout)}: {held_text}; "
        f"{aim.anchor.text} r{aim.anchor.ring}:{aim.anchor.place} at the row's place {place} and its quarters"
    )
