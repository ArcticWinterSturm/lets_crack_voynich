"""
The sign of the column of f66r (and the label of f49v) as the CHOICE of the ring by membership: the ring that is set
for a line is a ring that holds the sign as an item of its own. Shared by ring_choice_table.py and ring_choice.py.

Wheel     a value: the items of rings 1 to 4 with their arcs, drawn (box.sources.wheel.glyphs) or dealt matched
          (box.wheel.dealt_items.dealt_rings over rings 1, 3, 4; the row is never dealt, the marks of
          box.wheel.knife.SPECIAL stay, so the beaks stay). Nothing is installed in the process.
Member    one choice on every axis (none decided here):
            unit    order | height (the two assignments of sign to line of column_common) | block (the word on the
                    margin with all its signs; every line of the block is written from the one state)
            pair    block only. each: every sign sets the rings that hold it. which_where: the first sign of the
                    block names the rings by membership, they are set with that sign against the copy of the LAST
                    sign of the block on the row. where_which: the other way round. The row turned against ring 1
                    (his "2 se taky muze tocit vuci 1", 24 Nov 2026): row_r1, the row's copy of the first sign under
                    the item of ring 1 that is the last sign; r1_row, the other way round; word_first | word_last,
                    the row's copy of the first / last sign under the place of ring 1 that holds the word of the
                    block or its longest piece there.
            multi   a sign on several rings: all (every ring that holds it is set, the row too) | spare_row (the
                    row is set only when no other ring holds the sign) | row_stands (the row never turns; a sign
                    only the row holds sets nothing)
            bound   free (four rings, four discs) | 34 (rings 3 and 4 are one disc)
            ref     where the sign of the chosen ring is put: zero (the zero line of the page) | beak3 | beak4 (to
                    the bare v of ring 3 / 4 where it stands now; when the chosen ring carries that v itself, its v
                    goes to the sign's copy on the row) | rowsign (against the same sign of the row; the row itself
                    to the zero line)
            occ     which occurrence of the sign on the ring: first (from the zero line clockwise) | nearest (the
                    smallest turn from where the ring stands)
            carry   False: every unit starts from the drawn wheel | True: the rings keep their turns
            hand    what is to hand for the line: ray (on every output ring the item at the ray where the sign was
                    put, both items around a gap) | 1 (also the rays one place of the row to each side) | ring
                    (every item of the chosen rings, wherever they stand: the sign says only where the line takes)
            row     the row (ring 2) is an output ring too | not
            s195    the sign 195 is 172 (fixed in the family; as no sign of the wheel it is not run)
          A sign no ring holds (air, 140, 192, 164) sets nothing.
"""

from __future__ import annotations

import random
import functools
import itertools
from dataclasses import dataclass

import column_common as common
from box.wheel import thread
from box.wheel import envelope
from box.wheel import dealt_items
from box.sources import wheel as wheel_data

RINGS = (1, 2, 3, 4)
STEP = 360 / 68
UNITS = ("order", "height", "block")
MULTI = ("all", "spare_row", "row_stands")
BOUND = ("free", "34")
REFS = ("zero", "beak3", "beak4", "rowsign")
OCCS = ("first", "nearest")
GEO_HANDS = ("ray", "1")
PAIRS = ("which_where", "where_which")
ROW_PAIRS = ("row_r1", "r1_row", "word_first", "word_last")
ON_WHEEL = {"@169;": "@169;v"}


@dataclass(frozen=True, slots=True)
class Member:
    unit: str
    pair: str
    multi: str
    bound: str
    ref: str
    occ: str
    carry: bool
    hand: str
    row: bool
    s195: bool

    def name(self) -> str:
        geometry = "" if self.hand == "ring" else f" bound={self.bound} ref={self.ref} occ={self.occ}"
        pair = f" pair={self.pair}" if self.unit == "block" else ""
        return f"unit={self.unit}{pair} multi={self.multi}{geometry} carry={'yes' if self.carry else 'no'} hand={self.hand} row={'out' if self.row else 'in-only'} 195={'172' if self.s195 else 'none'}"


@dataclass(frozen=True, slots=True)
class Mark:
    ring: int
    place: int
    start: float
    end: float

    @property
    def middle(self) -> float:
        return (self.start + ((self.end - self.start) % 360) / 2) % 360


@dataclass(frozen=True, eq=False)
class Wheel:
    """The items of rings 1 to 4 as (text, start, end) by place; compared and hashed by identity (drawn() is one object)."""

    rings: tuple[tuple[tuple[str, float, float], ...], ...]
    zero: float

    def items(self, ring: int) -> tuple[tuple[str, float, float], ...]:
        return self.rings[ring - 1]

    @functools.cache
    def marks(self, sign: str) -> tuple[Mark, ...]:
        """Every item that IS the sign, rings 1 to 4, each ring from the zero line clockwise."""
        found = [
            Mark(ring, place, start, end)
            for ring in RINGS
            for place, (text, start, end) in enumerate(self.items(ring))
            if text == sign
        ]
        return tuple(sorted(found, key=lambda mark: (mark.ring, (mark.middle - self.zero) % 360)))

    @functools.cache
    def rings_of(self, sign: str) -> tuple[int, ...]:
        return tuple(dict.fromkeys(mark.ring for mark in self.marks(sign)))

    @functools.cache
    def at(self, ring: int, angle: float) -> tuple[tuple[int, int], ...]:
        """The item of a ring at an angle of its own frame, or both items around the gap the angle falls in."""
        items = self.items(ring)
        for place, (_, start, end) in enumerate(items):
            if (angle - start) % 360 <= (end - start) % 360:
                return ((ring, place),)
        after = min(range(len(items)), key=lambda place: (items[place][1] - angle) % 360)
        return ((ring, (after - 1) % len(items)), (ring, after))

    @functools.cache
    def middles(self, ring: int, texts: tuple[str, ...]) -> tuple[float, ...]:
        """The middles of the items of a ring with one of the texts, from the zero line clockwise."""
        found = [(start + ((end - start) % 360) / 2) % 360 for text, start, end in self.items(ring) if text in texts]
        return tuple(sorted(found, key=lambda middle: (middle - self.zero) % 360))

    @functools.cache
    def beak(self, ring: int) -> float:
        return thread.beak_tip(ring)


@functools.cache
def drawn() -> Wheel:
    return as_wheel({ring: tuple(wheel_data.glyphs(ring)) for ring in RINGS})


def dealt(seed: int, pooled: bool = False, rings: tuple[int, ...] = dealt_items.DEALT_RINGS) -> Wheel:
    """The rings given dealt matched (pooled: across them too), every other ring as drawn; the row is never dealt."""
    source = {ring: tuple(wheel_data.glyphs(ring)) for ring in rings}
    found = dealt_items.dealt_rings(source, random.Random(seed), pooled=pooled, matched=True)
    for ring in RINGS:
        found.setdefault(ring, tuple(wheel_data.glyphs(ring)))
    return as_wheel(found)


def as_wheel(rings: dict) -> Wheel:
    zero = wheel_data.geometry().quarters[0]
    return Wheel(tuple(tuple((item.text, item.start, item.end) for item in rings[ring]) for ring in RINGS), zero)


@functools.cache
def drawn_key() -> dict[str, tuple[int, int]]:
    """
    Item text to one drawn (ring, place) of rings 1, 3, 4 with that text: the pieces of an item depend on its text
    alone, so a set to hand on a dealt wheel is scored through the drawn keys of the same texts.

    Raises:
        ValueError: Two drawn items of one text with different pieces.
    """
    pieces = common.item_pieces()
    out: dict[str, tuple[int, int]] = {}
    for ring in dealt_items.DEALT_RINGS:
        for place, (text, _, _) in enumerate(drawn().items(ring)):
            first = out.setdefault(text, (ring, place))
            if pieces.get(first, frozenset()) != pieces.get((ring, place), frozenset()):
                raise ValueError(f"items {first} and {(ring, place)} are both {text!r} with different pieces")
    return out


def row_key(wheel: Wheel, key: tuple[int, int]) -> tuple[int, int]:
    """The drawn key that stands for an item of a wheel (the row is never dealt and keeps its own keys)."""
    if key[0] == 2:
        return key
    return drawn_key()[wheel.items(key[0])[key[1]][0]]


def on_wheel(sign: str, s195: bool) -> str | None:
    if sign == "@195;":
        return "@172;" if s195 else None
    return ON_WHEEL.get(sign, sign)


def chosen_rings(wheel: Wheel, sign: str | None, multi: str) -> tuple[int, ...]:
    """The rings a sign sets by membership under a rule for the row (module)."""
    if sign is None:
        return ()
    rings = wheel.rings_of(sign)
    if multi == "row_stands" or (multi == "spare_row" and rings != (2,)):
        return tuple(ring for ring in rings if ring != 2)
    return rings


def family(page_units: tuple[str, ...], hands: tuple[str, ...]) -> tuple[Member, ...]:
    out: dict[Member, None] = {}
    for unit, multi, carry, row, s195 in itertools.product(page_units, MULTI, (False, True), (False, True), (True,)):
        if "ring" in hands:
            out[Member(unit, "each", multi, "free", "zero", "first", carry, "ring", row, s195)] = None
        for hand, bound, occ in itertools.product((h for h in hands if h != "ring"), BOUND, OCCS):
            for ref in REFS:
                out[Member(unit, "each", multi, bound, ref, occ, carry, hand, row, s195)] = None
            if unit == "block":
                for pair in PAIRS:
                    out[Member(unit, pair, multi, bound, "rowsign", occ, carry, hand, row, s195)] = None
                for pair in ROW_PAIRS:
                    out[Member(unit, pair, "all", "free", "rowsign", occ, carry, hand, row, s195)] = None
    return tuple(out)


@dataclass(frozen=True, slots=True)
class State:
    """How the wheel stands for a line: the turn of every ring, the rays the signs were put on, the rings chosen."""

    turns: tuple[float, ...]
    rays: tuple[float, ...]
    chosen: tuple[int, ...]


def disc_of(ring: int, bound: str) -> tuple[int, ...]:
    return (3, 4) if bound == "34" and ring in (3, 4) else (ring,)


@functools.lru_cache(maxsize=1 << 20)
def step(
    wheel: Wheel, multi: str, bound: str, ref: str, occ: str, start: tuple[float, ...], sign: str, target: str | None
) -> tuple[tuple[float, ...], tuple[float, ...], tuple[int, ...]]:
    """
    Every chosen ring turned so that its occurrence of the sign stands at the reference (module); target: the sign
    of the row to stand against instead (the pairs of a block). The disc that carries the beak of the reference is
    set first, so that the other rings aim at the beak where it stands after it. Returns turns, rays, rings.
    """
    turns = list(start)
    rings = chosen_rings(wheel, sign, multi)
    beak = int(ref[-1]) if ref.startswith("beak") and target is None else 0
    rays: list[float] = []
    done: set[tuple[int, ...]] = set()
    for ring in sorted(rings, key=lambda ring: beak not in disc_of(ring, bound)):
        disc = disc_of(ring, bound)
        if disc in done:
            continue
        done.add(disc)
        ray = reference(wheel, ref, turns, ring, disc, sign, target)
        if ray is None:
            continue
        aim, own_beak = ray
        occurrence = wheel.beak(own_beak) if own_beak else pick(wheel, occ, turns, ring, sign, aim)
        for bound_ring in disc:
            turns[bound_ring - 1] = round((aim - occurrence) % 360, 3)
        rays.append(round(aim, 3))
    return tuple(turns), tuple(rays), rings


def reference(
    wheel: Wheel, ref: str, turns: list[float], ring: int, disc: tuple[int, ...], sign: str, target: str | None
) -> tuple[float, int] | None:
    """
    The angle on the page the chosen ring is set to, and the ring whose bare v goes there instead of the sign (0:
    the sign itself goes there).
    """
    if target is not None:
        copy = row_copy(wheel, turns, target, wheel.zero)
        return (wheel.zero if copy is None or ring == 2 else copy, 0)
    if ref == "zero":
        return wheel.zero, 0
    if ref == "rowsign":
        copy = None if ring == 2 else row_copy(wheel, turns, sign, wheel.zero)
        return (wheel.zero if copy is None else copy, 0)
    beak = int(ref[-1])
    if beak in disc:
        copy = row_copy(wheel, turns, sign, (wheel.beak(beak) + turns[beak - 1]) % 360)
        return None if copy is None else (copy, beak)
    return (wheel.beak(beak) + turns[beak - 1]) % 360, 0


def row_copy(wheel: Wheel, turns: list[float], sign: str, near: float) -> float | None:
    """Where the copy of a sign on the row stands on the page: the copy nearest to an angle (None off the row)."""
    copies = [(mark.middle + turns[1]) % 360 for mark in wheel.marks(sign) if mark.ring == 2]
    if not copies:
        return None
    return min(copies, key=lambda angle: (abs(thread.signed(angle - near)), angle))


def pick(wheel: Wheel, occ: str, turns: list[float], ring: int, sign: str, aim: float) -> float:
    """The middle (own frame) of the occurrence that is put on the aim: the first, or the one needing the smallest turn."""
    middles = [mark.middle for mark in wheel.marks(sign) if mark.ring == ring]
    if occ == "first":
        return middles[0]
    return min(middles, key=lambda middle: (abs(thread.signed(aim - middle - turns[ring - 1])), middle))


Unit = tuple[tuple[str, ...], tuple[int, ...], tuple[str, ...]]


def unit_stream(member: Member, column: tuple[str, ...], layout: Layout) -> tuple[Unit, ...]:
    """
    The column as units in the order of the page: (signs applied, lines written from the state after them, the
    items of ring 1 that hold the word of the block: () for a unit that is a line).
    """
    return units_of(member.unit, column, layout)


@functools.lru_cache(maxsize=64)
def units_of(unit: str, column: tuple[str, ...], layout: Layout) -> tuple[Unit, ...]:
    if unit == "block":
        return tuple(
            (tuple(column[k] for k in signs), lines, where)
            for (signs, lines), where in zip(layout.blocks, layout.words, strict=True)
        )
    out, signs = [], []
    for kind, value in layout.events[unit]:
        if kind == "sign":
            signs.append(column[value])
            continue
        out.append((tuple(signs), (value,), ()))
        signs = []
    return tuple(out)


def states(wheel: Wheel, member: Member, column: tuple[str, ...], layout: Layout) -> tuple[State, ...]:
    """The state of the wheel for every line (index 0 = first line), see the module."""
    state = State((0.0,) * 4, (wheel.zero,), ())
    out: dict[int, State] = {}
    for signs, lines, where in unit_stream(member, column, layout):
        state = after(wheel, member, state, signs, where) if member.carry else fresh_state(wheel, member, signs, where)
        for line in lines:
            out[line] = state
    return tuple(out[line] for line in range(1, layout.lines + 1))


@functools.lru_cache(maxsize=1 << 18)
def fresh_state(wheel: Wheel, member: Member, signs: tuple[str, ...], where: tuple[str, ...]) -> State:
    """The state after the signs of one unit applied to the drawn wheel (a member that carries nothing)."""
    return after(wheel, member, State((0.0,) * 4, (wheel.zero,), ()), signs, where)


def after(wheel: Wheel, member: Member, before: State, signs: tuple[str, ...], where: tuple[str, ...]) -> State:
    """The state after the signs of a unit; rays and chosen rings stay those of the last unit that set any."""
    if member.pair in ROW_PAIRS:
        return row_against_ring_1(wheel, member, before, signs, where)

    turns = before.turns
    found_rays: list[float] = []
    found_rings: list[int] = []
    for sign, target in sign_targets(member, signs):
        turns, rays, rings = step(wheel, member.multi, member.bound, member.ref, member.occ, turns, sign, target)
        found_rays += rays
        found_rings += rings
    rays = tuple(dict.fromkeys(found_rays)) if found_rays else before.rays
    chosen = tuple(sorted(set(found_rings))) if found_rings else before.chosen
    return State(turns, rays, chosen)


def row_against_ring_1(
    wheel: Wheel, member: Member, before: State, signs: tuple[str, ...], where: tuple[str, ...]
) -> State:
    """
    The row turned so that its copy of one sign of the block stands under a place of ring 1: the item that is the
    other sign (row_r1, r1_row) or the item that holds the word of the block (word_first, word_last). Nothing is
    set when the block has no such sign or place.
    """
    known = [sign for sign in (on_wheel(sign, member.s195) for sign in signs) if sign is not None]
    if not known:
        return before
    if member.pair in ("row_r1", "r1_row"):
        if len(known) < 2:
            return before
        row_sign, other = (known[0], known[-1]) if member.pair == "row_r1" else (known[-1], known[0])
        places = wheel.middles(1, (other,))
    else:
        row_sign = known[0] if member.pair == "word_first" else known[-1]
        places = wheel.middles(1, where)
    copies = tuple(mark.middle for mark in wheel.marks(row_sign) if mark.ring == 2)
    if not copies or not places:
        return before

    aims = [(place + before.turns[0]) % 360 for place in places]
    aim, copy = aims[0], copies[0]
    if member.occ == "nearest":
        aim, copy = min(
            itertools.product(aims, copies),
            key=lambda pair: (abs(thread.signed(pair[0] - pair[1] - before.turns[1])), pair),
        )
    turns = (before.turns[0], round((aim - copy) % 360, 3), *before.turns[2:])
    return State(turns, (round(aim, 3),), (2,))


def sign_targets(member: Member, signs: tuple[str, ...]) -> list[tuple[str, str | None]]:
    """The signs of a unit as they are applied: (sign that names the rings, sign of the row to stand against or None)."""
    read = [on_wheel(sign, member.s195) for sign in signs]
    known = [sign for sign in read if sign is not None]
    if member.pair == "each" or len(known) < 2:
        return [(sign, None) for sign in known]
    which, where = (known[0], known[-1]) if member.pair == "which_where" else (known[-1], known[0])
    return [(which, where)]


def hand(wheel: Wheel, member: Member, state: State) -> frozenset[tuple[int, int]]:
    """The items to hand in a state, as drawn keys (row_key)."""
    output = RINGS if member.row else common.OUTPUT_RINGS
    return hand_of(wheel, member.hand, output, state)


@functools.lru_cache(maxsize=400000)
def hand_of(wheel: Wheel, kind: str, output: tuple[int, ...], state: State) -> frozenset[tuple[int, int]]:
    found: set[tuple[int, int]] = set()
    if kind == "ring":
        for ring in state.chosen:
            if ring in output:
                found.update((ring, place) for place in range(len(wheel.items(ring))))
    else:
        offsets = (0.0,) if kind == "ray" else (-STEP, 0.0, STEP)
        for ray, offset, ring in itertools.product(state.rays, offsets, output):
            found.update(wheel.at(ring, round((ray + offset - state.turns[ring - 1]) % 360, 3)))
    if wheel is drawn():
        return frozenset(found)
    return frozenset(row_key(wheel, key) for key in found)


@dataclass(frozen=True, eq=False)
class Layout:
    """
    A page: the number of lines, the stream of signs and lines per assignment, the blocks as (sign positions,
    lines), and for every block the items of ring 1 that hold its word or the longest piece of it found on ring 1.
    Compared and hashed by identity.
    """

    name: str
    lines: int
    events: dict
    blocks: tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]
    words: tuple[tuple[str, ...], ...]


@functools.cache
def f66r_layout() -> Layout:
    """
    f66r: both assignments of column_common and the blocks of the paper reading (a word on the margin opens a block;
    the signs and lines down to the next word belong to it).
    """
    from box.sources import f66r

    blocks: list[tuple[list[int], list[int]]] = []
    position, line = 0, 0
    for row in f66r.paper_rows():
        if row.word:
            blocks.append(([], []))
        if row.sign:
            blocks[-1][0].append(position)
            position += 1
        if row.text:
            line += 1
            blocks[-1][1].append(line)
    if position != len(common.column_signs()) or line != common.LINES:
        raise ValueError(f"paper gives {position} signs and {line} lines")
    events = {assignment: common.events(assignment) for assignment in ("order", "height")}
    words = tuple(
        tuple(dict.fromkeys(item for _, ring, _, item in word_places(block.word.word, (1,))))
        for block in f66r.blocks("paper")
    )
    if len(words) != len(blocks):
        raise ValueError(f"{len(words)} words on the margin, {len(blocks)} blocks")
    return Layout("f66r", common.LINES, events, tuple((tuple(signs), tuple(lines)) for signs, lines in blocks), words)


def word_places(word, rings: tuple[int, ...] = (1, 3, 4)) -> list[tuple[str, int, int, str]]:
    """
    (piece, ring, place, item) of the whole word where an item of the rings gives it, else of its longest pieces of
    two letters or more found on those rings (the envelope index, every variant of the word).
    """
    index = envelope.index()
    best: list[tuple[str, int, int, str]] = []
    longest = 0
    for variant in envelope.decompose(word).variants:
        letters = variant.letters
        for start, end in itertools.combinations(range(len(letters) + 1), 2):
            size = end - start
            if size < max(longest, 2):
                continue
            found = [
                (envelope.render(letters[start:end]), loc.ring, loc.place, drawn().items(loc.ring)[loc.place][0])
                for loc in index.locations(letters[start:end])
                if loc.ring in rings
            ]
            if not found:
                continue
            if size > longest:
                best, longest = [], size
            best += found
    return sorted(set(best))


@functools.cache
def f49v_layout(lines: int) -> Layout:
    """f49v: a label beside every line, no words on the margin; one assignment (called order)."""
    events = tuple(event for k in range(lines) for event in (("sign", k), ("line", k + 1)))
    return Layout("f49v", lines, {"order": events}, (), ())


def show(wheel: Wheel, keys) -> str:
    return " ".join(f"r{ring}:{wheel.items(ring)[place][0]}" for ring, place in sorted(keys))
