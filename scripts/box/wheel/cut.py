"""
What a line crosses on a ring of the wheel of f57v and what it cuts out of it: the one place that says so. disc,
compose, geometry_vm and thread are built on it.

Fact      cross(ring, angle, atom): the item under the line (or the gap between two items), its atoms, which atom the
          line passes through and how many atom middles it has passed. No choice of the scribe is in it. The angle is
          in the drawn frame of the ring (frame() brings a line of the turned wheel into it).
Atom      the smallest thing a line does not split: GLYPH every glyph as measured on the scan, SIGN a sign of the
          wheel (ch, sh and 169v one sign each), UNIT a unit of the canon (aiin one unit; depends on the alphabet).
Rule      what happens to the atom the line passes through: BEFORE it goes with the piece before the line, AFTER
          with the piece after it, NEARER to the side where more of it lies, BOTH gives the two ways as alternatives,
          SKIP leaves it out of both pieces (RemoteFox 8 Nov 2026: "pokud jo, tak vynechas znak"). A rule has no
          default: who cuts names it.
Pieces    before and after the line are in the order of reading of the item (clockwise along a ring), so they mean
          the same on both sides of a ruler. pieces(crossing, rule): the whole item, the piece before the line, the
          piece after it.
Line      a THREAD runs from the centre out (FRONT only), a RULER across the whole wheel (FRONT at theta, BACK at
          theta + 180).
Inverse   where(ring, rule): for every piece the arcs of the line that cut exactly it out. Computed by walking the
          edges and middles of the atoms through cross() and pieces(), never by a formula of its own, so the two
          directions cannot disagree.
Rays      four inscriptions of the centre are written from the centre out; a line runs along them. It lies on every
          atom whose arc holds it; that run is given as Crossing.on, what stands before and after it are the two
          pieces, and the rule has nothing to decide.
"""

from __future__ import annotations

import functools
import numpy as np
from dataclasses import dataclass

from box.wheel import arcs
from box.wheel.arcs import Arc
from box.sources import wheel as data
from box.sources.alphabet import CANON
from box.sources.alphabet import Alphabet

GLYPH = "glyph"
SIGN = "sign"
UNIT = "unit"
ATOMS = (GLYPH, SIGN, UNIT)
BEFORE = "before"
AFTER = "after"
NEARER = "nearer"
BOTH = "both"
SKIP = "skip"
UNDERS = (BEFORE, AFTER, NEARER, BOTH, SKIP)
WHOLE = "whole"
ON = "on"
THREAD = "thread"
RULER = "ruler"
FRONT = "front"
BACK = "back"
SIDES = {THREAD: (FRONT,), RULER: (FRONT, BACK)}
RAY = "ray"
GAP = -1
ROUND_RINGS = (1, 2, 3, 4)
JOINED_GLYPHS = (("c", "h"), ("s", "h"), ("@169;", "v"))
ANGLE_DECIMALS = 9
OVERLAP_SLACK = 1e-6


@dataclass(frozen=True, slots=True)
class Rule:
    """
    How a line cuts: the atom it does not split and where the atom under the line goes.

    Raises:
        ValueError: An unknown atom or an unknown way to treat the atom under the line.
    """

    atom: str
    under: str

    def __post_init__(self) -> None:
        if self.atom not in ATOMS:
            raise ValueError(f"unknown atom {self.atom!r}: one of {', '.join(ATOMS)}")
        if self.under not in UNDERS:
            raise ValueError(f"unknown rule for the atom under the line {self.under!r}: one of {', '.join(UNDERS)}")


def frame(theta: float, turn: float, side: str = FRONT) -> float:
    """A line at theta on the wheel as it stands, in the drawn frame of a ring whose disc is turned by `turn`."""
    return (theta - turn + (180.0 if side == BACK else 0.0)) % 360


def cross(ring: int, angle: float, atom: str, alphabet: Alphabet = CANON, tolerance: float = 0.0) -> tuple[Crossing, ...]:
    """
    What a line at a drawn angle crosses on a ring. Rings 1 to 4 go all the way round: one crossing, an item or the
    gap between two (a gap narrower than `tolerance` degrees is taken as the nearer item, with no atom under the line
    and a negative clearance). The centre (0) and dairal (5) do not: every item the line meets, the outer first,
    nothing where it meets none.
    """
    if ring in ROUND_RINGS:
        return (crossings(ring, np.array([angle], dtype=float), atom, alphabet, tolerance)[0],)

    found = [crossing for item in items(ring, alphabet) if (crossing := cross_loose(item, angle % 360, atom)) is not None]
    return tuple(sorted(found, key=lambda crossing: -max(glyph.outer for glyph in crossing.item.glyphs)))


def split(crossing: Crossing, rule: Rule) -> tuple[Split, ...]:
    """
    The ways the line splits the item under the rule: one, or two under BOTH when the line passes through an atom.
    Nothing in a gap.

    Raises:
        ValueError: A crossing made over other atoms than the rule's.
    """
    if crossing.atom != rule.atom:
        raise ValueError(f"the crossing is over {crossing.atom} atoms, the rule cuts by {rule.atom}")
    if crossing.item is None:
        return ()

    first, last = crossing.on
    if crossing.item.layout == RAY or first == last:
        return (Split(first, last),)
    if rule.under == BEFORE:
        return (Split(last, last),)
    if rule.under == AFTER:
        return (Split(first, first),)
    if rule.under == NEARER:
        return (Split(crossing.nearer, crossing.nearer),)
    if rule.under == SKIP:
        return (Split(first, last),)
    return (Split(first, first), Split(last, last))


def pieces(crossing: Crossing, rule: Rule) -> tuple[Piece, ...]:
    """What the line cuts out of the item: the whole item, the piece before the line, the piece after it."""
    if crossing.item is None:
        return ()

    count = len(crossing.atoms)
    found = {(0, count): None}
    for way in split(crossing, rule):
        if 0 < way.before < count:
            found[(0, way.before)] = None
        if 0 < way.after < count:
            found[(way.after, count)] = None
    return tuple(piece_of(crossing, span) for span in found)


def piece_of(crossing: Crossing, span: tuple[int, int]) -> Piece:
    first, last = span
    return Piece(crossing.ring, crossing.place, kind_of(first, last, len(crossing.atoms)), span, "".join(atom.text for atom in crossing.atoms[first:last]))


def kind_of(first: int, last: int, count: int) -> str:
    """The kind of the piece atoms[first:last] of an item of `count` atoms."""
    if first == 0 and last == count:
        return WHOLE
    if first == 0:
        return BEFORE
    if last == count:
        return AFTER
    return ON


@functools.cache
def where(ring: int, rule: Rule, alphabet: Alphabet = CANON) -> dict[tuple[int, int, int], tuple[Arc, ...]]:
    """
    For every piece of a ring, as (place, first atom, last atom + 1), the arcs of the line in the drawn frame that
    cut exactly it out under the rule. Along a ray the run the line lies on is a piece too.
    """
    found: dict[tuple[int, int, int], list[Arc]] = {}
    for lo, hi, crossing in walked(ring, rule.atom, alphabet):
        spans = [piece.atoms for piece in pieces(crossing, rule)]
        if crossing.item is not None and crossing.item.layout == RAY:
            spans.append(crossing.on)
        for span in dict.fromkeys(spans):
            found.setdefault((crossing.place, *span), []).append((lo, hi))
    return {key: arcs.merged(spans) for key, spans in found.items()}


def walked(ring: int, atom: str, alphabet: Alphabet) -> list[tuple[float, float, Crossing]]:
    """
    Every stretch of a ring between two neighbouring edges or middles of its atoms with what a line in it crosses:
    inside a stretch the crossing does not change.
    """
    if ring in ROUND_RINGS:
        edges = events(ring_atoms(ring, atom, alphabet))
        stretches = list(zip(edges, edges[1:] + [edges[0] + 360]))
        found = crossings(ring, np.array([(lo + hi) / 2 for lo, hi in stretches]), atom, alphabet, 0.0)
        return [(lo, hi, crossing) for (lo, hi), crossing in zip(stretches, found)]

    out = []
    for item in items(ring, alphabet):
        edges = events((atoms_of(item, atom),))
        for lo, hi in zip(edges, edges[1:] + [edges[0] + 360]):
            crossing = cross_loose(item, ((lo + hi) / 2) % 360, atom)
            if crossing is not None:
                out.append((lo, hi, crossing))
    return out


def events(spans: tuple[tuple[Atom, ...], ...]) -> list[float]:
    return sorted({round(edge % 360, ANGLE_DECIMALS) % 360 for atoms in spans for atom in atoms for edge in (atom.start, atom.end, atom.middle)})


def crossings(ring: int, angles: np.ndarray, atom: str, alphabet: Alphabet = CANON, tolerance: float = 0.0) -> list[Crossing]:
    """cross() of a ring that goes all the way round, for many angles at once."""
    found = ring_atoms(ring, atom, alphabet)
    crossed = cross_many(ring_layout(ring, atom, alphabet), angles, tolerance)
    of_ring = items(ring, alphabet)
    out = []
    for index, angle in enumerate(angles):
        place = int(crossed.item[index])
        on = (int(crossed.before[index]), int(crossed.before[index]) + (1 if crossed.through[index] >= 0 else 0))
        neighbours = (int(crossed.left[index]), int(crossed.right[index]))
        if place == GAP:
            out.append(Crossing(ring, float(angle) % 360, atom, GAP, None, (), (0, 0), 0, float(crossed.clearance[index]), neighbours))
            continue
        out.append(Crossing(ring, float(angle) % 360, atom, place, of_ring[place], found[place], on, int(crossed.nearer[index]), float(crossed.clearance[index]), neighbours))
    return out


def cross_loose(item: data.GlyphItem, angle: float, atom: str) -> Crossing | None:
    """The crossing of one item of a ring that does not go all the way round (the centre, dairal); None beside it."""
    found = atoms_of(item, atom)
    if item.layout == RAY:
        on = [index for index, one in enumerate(found) if (angle - one.start) % 360 < (one.end - one.start) % 360]
        if not on:
            return None
        return Crossing(item.ring, angle, atom, item.place, item, found, (min(on), max(on) + 1), min(on), 0.0, (item.place, item.place))

    crossed = cross_many(layout_of((found,)), np.array([angle]), 0.0)
    if crossed.item[0] == GAP:
        return None

    before = int(crossed.before[0])
    return Crossing(item.ring, angle, atom, item.place, item, found, (before, before + (1 if crossed.through[0] >= 0 else 0)), int(crossed.nearer[0]), float(crossed.clearance[0]), (item.place, item.place))


def cross_many(layout: Layout, angles: np.ndarray, tolerance: float = 0.0) -> Crossed:
    """
    Crossings of a layout at many drawn angles at once (the table builders of the VM use this directly). A layout is
    a row of spans in clockwise order, each with its atoms: the items of a ring, or its runs of marks.
    """
    count = len(layout.starts)
    offset = np.round((np.asarray(angles, dtype=float) - layout.origin) % 360, ANGLE_DECIMALS) % 360
    index = np.searchsorted(layout.starts, offset, side="right") - 1
    ends = layout.starts + layout.lengths
    inside = offset - layout.starts[index] < layout.lengths[index]
    after_left = offset - ends[index]
    right = (index + 1) % count
    before_right = (layout.starts[right] - offset) % 360

    item = np.where(inside, index, GAP)
    clearance = np.where(inside, np.minimum(offset - layout.starts[index], ends[index] - offset), -np.minimum(after_left, before_right))
    before = np.zeros(len(offset), dtype=np.int64)
    nearer = np.zeros(len(offset), dtype=np.int64)
    through = np.full(len(offset), -1, dtype=np.int64)
    margin = np.full(len(offset), np.nan)

    for place in np.unique(index[inside]):
        mask = inside & (index == place)
        spans = layout.atoms[place]
        at = offset[mask] - layout.starts[place]
        middles = (spans[:, 0] + spans[:, 1]) / 2
        holder = np.searchsorted(spans[:, 0], at, side="right") - 1
        held = (holder >= 0) & (at < spans[np.maximum(holder, 0), 1])
        through[mask] = np.where(held, holder, -1)
        before[mask] = np.searchsorted(spans[:, 1], at, side="right")
        nearer[mask] = np.searchsorted(middles, at, side="left")
        margin[mask] = np.min(np.abs(at[:, None] - middles[None, :]), axis=1)

    near = ~inside & (-clearance <= tolerance)
    take_left = near & (after_left <= before_right)
    take_right = near & ~take_left
    item = np.where(take_left, index, np.where(take_right, right, item))
    before = np.where(take_left, layout.counts[index], before)
    nearer = np.where(take_left, layout.counts[index], nearer)
    return Crossed(item, index, np.where(inside, index, right), clearance, through, before, nearer, margin)


@functools.cache
def ring_layout(ring: int, atom: str, alphabet: Alphabet = CANON) -> Layout:
    """
    The items of a ring that goes all the way round as a layout.

    Raises:
        ValueError: A ring that does not go all the way round.
    """
    if ring not in ROUND_RINGS:
        raise ValueError(f"ring {ring} does not go all the way round: cross() takes its items one by one")
    return layout_of(ring_atoms(ring, atom, alphabet))


def layout_of(spans: tuple[tuple[Atom, ...], ...]) -> Layout:
    """
    A layout over spans given by their atoms, in degrees of the drawn frame.

    Raises:
        ValueError: Spans or atoms that do not follow one another clockwise without overlap.
    """
    origin = spans[0][0].start
    starts = np.round([(atoms[0].start - origin) % 360 for atoms in spans], ANGLE_DECIMALS)
    lengths = np.round([(atoms[-1].end - atoms[0].start) % 360 for atoms in spans], ANGLE_DECIMALS)
    ends = starts + lengths
    if np.any(np.diff(starts) <= 0) or np.any(ends[:-1] > starts[1:] + OVERLAP_SLACK) or ends[-1] > 360 + OVERLAP_SLACK:
        raise ValueError(f"the spans from {spans[0][0].text!r} at {origin:.2f} do not follow one another clockwise without overlap")

    inner = []
    for atoms in spans:
        lows = np.round([(atom.start - atoms[0].start) % 360 for atom in atoms], ANGLE_DECIMALS)
        highs = np.round(lows + [(atom.end - atom.start) % 360 for atom in atoms], ANGLE_DECIMALS)
        if np.any(np.diff(lows) <= 0) or np.any(highs[:-1] > lows[1:] + OVERLAP_SLACK):
            raise ValueError(f"the atoms of {''.join(atom.text for atom in atoms)!r} at {atoms[0].start:.2f} do not follow one another clockwise without overlap")
        inner.append(np.stack([lows, highs], axis=1))
    return Layout(origin, starts, lengths, tuple(inner), np.array([len(atoms) for atoms in spans]))


@functools.cache
def ring_atoms(ring: int, atom: str, alphabet: Alphabet = CANON) -> tuple[tuple[Atom, ...], ...]:
    """The atoms of every item of a ring, by place."""
    return tuple(atoms_of(item, atom) for item in items(ring, alphabet))


@functools.cache
def items(ring: int, alphabet: Alphabet = CANON) -> tuple[data.GlyphItem, ...]:
    """The items of a ring with their measured glyphs (box.sources.wheel.glyphs builds every ring on each call)."""
    return tuple(data.glyphs(ring, alphabet))


def atoms_of(item: data.GlyphItem, atom: str) -> tuple[Atom, ...]:
    """
    An item as atoms of one kind, in the order of reading.

    Raises:
        ValueError: An unknown kind of atom.
    """
    if atom == GLYPH:
        return tuple(Atom(glyph.text, (index, index + 1), glyph.start, glyph.end) for index, glyph in enumerate(item.glyphs))
    if atom == UNIT:
        return tuple(Atom(unit.eva, unit.glyphs, unit.start, unit.end) for unit in item.units)
    if atom != SIGN:
        raise ValueError(f"unknown atom {atom!r}: one of {', '.join(ATOMS)}")

    out = []
    index = 0
    while index < len(item.glyphs):
        glyph = item.glyphs[index]
        joined = index + 1 < len(item.glyphs) and (glyph.text, item.glyphs[index + 1].text) in JOINED_GLYPHS
        last = item.glyphs[index + 1] if joined else glyph
        out.append(Atom(glyph.text + last.text if joined else glyph.text, (index, index + (2 if joined else 1)), glyph.start, last.end))
        index += 2 if joined else 1
    return tuple(out)


@dataclass(frozen=True, slots=True)
class Atom:
    """What a line does not split: its text, the glyphs of the item it covers (first, last + 1) and its arc."""

    text: str
    glyphs: tuple[int, int]
    start: float
    end: float

    @property
    def middle(self) -> float:
        return (self.start + (self.end - self.start) % 360 / 2) % 360


@dataclass(frozen=True, slots=True)
class Crossing:
    """
    Where a line crosses a ring, in the drawn frame of the ring.

    place       the place of the item on the ring, GAP between two items (then item is None and atoms empty);
    on          the atoms the line passes through, (first, last + 1): empty between two atoms (first is then the
                number of atoms before the line), one atom along a ring, a run of them along a ray;
    nearer      how many atom middles the line has passed (where NEARER cuts);
    clearance   degrees to the nearer end of the item, negative in a gap (to the nearer item);
    neighbours  the places of the items before and after the line (the item itself inside it).
    """

    ring: int
    angle: float
    atom: str
    place: int
    item: data.GlyphItem | None
    atoms: tuple[Atom, ...]
    on: tuple[int, int]
    nearer: int
    clearance: float
    neighbours: tuple[int, int]

    @property
    def through(self) -> tuple[Atom, ...]:
        """The atoms the line passes through."""
        return self.atoms[self.on[0] : self.on[1]]


@dataclass(frozen=True, slots=True)
class Split:
    """One way a line splits an item: atoms[:before] stand before the line, atoms[after:] after it, the rest on it."""

    before: int
    after: int


@dataclass(frozen=True, slots=True)
class Piece:
    """A piece a line cuts out of an item: the ring, the place of the item, its kind, its atoms (first, last + 1), its text."""

    ring: int
    place: int
    kind: str
    atoms: tuple[int, int]
    text: str


@dataclass(frozen=True, eq=False)
class Layout:
    """Spans in clockwise order from `origin`: starts and lengths in degrees from it, the atoms of every span from its start."""

    origin: float
    starts: np.ndarray
    lengths: np.ndarray
    atoms: tuple[np.ndarray, ...]
    counts: np.ndarray


@dataclass(frozen=True, eq=False)
class Crossed:
    """
    cross_many(): one value per angle. item the span (GAP in a gap), left and right the spans before and after the
    line, clearance, through the atom the line passes through (-1 between two), before the atoms wholly before the
    line, nearer the atom middles the line has passed, margin the degrees to the nearest atom middle.
    """

    item: np.ndarray
    left: np.ndarray
    right: np.ndarray
    clearance: np.ndarray
    through: np.ndarray
    before: np.ndarray
    nearer: np.ndarray
    margin: np.ndarray
