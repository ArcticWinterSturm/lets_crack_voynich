"""
The machines of wave 2 (geo_readback2): the spaces of batches (SPACES, space_batches, space_members; input 2 or 4,
the q subspaces), a batch as geometry x output x piece x trigger (Batch, Member, Machine), the wheel as wave 2 reads it
with its beaks and ring 4's alphabet (Wheel, real_wheel, r1beak_angles, PLACE16), the events a machine writes on
(events) and the scribe that writes a plain text through it (write).

Taken verbatim from geo_readback2.py in phase 1b of the refactor; wave 1's world is box.wheel.readback.
"""

from __future__ import annotations

import re
import functools
import itertools
import dataclasses
import numpy as np
from dataclasses import dataclass

from box.wheel import readback
from box.plaintext import latin17

NPOS = readback.NPOS
NPLACE = latin17.NPLACE
PLACE16 = 15
SPACES = ("2a", "2b")
INPUT_SPACES = {"2a4": "2a"}
SUBSPACES = {"2aq": "2a", "2aq4": "2a4"}
SPACE_INPUT = {"2a4": 4, "2aq4": 4}
OUTPUTS = ("r3", "r1", "alt13", "alt31")
PIECES = ("whole", "before", "after")
E16 = ("none", "e", "bench", "arrow")
TRIGGERS = ("none", "letter", "ring4", "pass")
IVALUES = ("drawn", "state")
PASS_STEPS = ("one", "quarter", "running", "letter")
ORIGINS = tuple(range(NPLACE))
R1BEAKS = (308, 332, 195)
A_FAMILY = re.compile(r"^a(i+)([nr])$")


@dataclass(frozen=True)
class Geometry:
    """
    Which rings turn against the row (ring 2) when the scribe turns one disc: `moving` (a subset of 1, 3, 4), the
    sense in which the pointer then walks over the row (+1 the pointer's disc turns, -1 the row's disc turns), the
    ring whose beak is the pointer (4 when ring 4 moves, else 3, else 1), and the layouts x stacking x turned disc
    that give it (box.wheel.LAYOUTS; disc 0, the outer one with ring 1, stands).
    """

    name: str
    moving: frozenset
    sense: int
    pointer: int
    layouts: str

    def moves(self, ring: int) -> bool:
        return ring in self.moving


GEOMETRIES = {
    "T34": Geometry("T34", frozenset({3, 4}), 1, 4, "12|34; 1|2|34 and 12|3|4 turning rings 3-4 (stacked: 12|3|4, 1|2|3|4 turning ring 3) - wave 1's 12|34"),
    "T2": Geometry("T2", frozenset({1, 3, 4}), -1, 4, "1|2|34, 1|2|3|4 turning ring 2 alone (independent) - wave 1's 1|2|34"),
    "T3": Geometry("T3", frozenset({3}), 1, 3, "12|3|4, 1|2|3|4 turning ring 3 alone (independent)"),
    "T4": Geometry("T4", frozenset({4}), 1, 4, "123|4, 1|23|4, 12|3|4, 1|2|3|4 turning ring 4"),
    "T23": Geometry("T23", frozenset({1, 4}), -1, 4, "1|23|4 turning rings 2-3 (independent)"),
    "T234": Geometry("T234", frozenset({1}), -1, 1, "1|234; stacked: 1|2|34, 1|23|4, 1|2|3|4 turning the disc of ring 2"),
    "NONE": Geometry("NONE", frozenset(), 0, 4, "1234: one disc, nothing turns (no state)"),
}
SPACE_GEOMETRIES = {"2a": tuple(g for g in GEOMETRIES if g != "NONE"), "2b": ("T34", "T2")}


@dataclass(frozen=True)
class Batch:
    """What decides the reading tables: the machines of a batch differ in the key only (Member)."""

    unit: str
    shape: str
    piece: str
    step: str
    geometry: str
    output: str
    e16: str = "none"
    trigger: str = "none"
    ivalue: str = "drawn"
    r1beak: int = 308
    input: int = 2

    @property
    def geo(self) -> Geometry:
        return GEOMETRIES[self.geometry]

    @property
    def sense(self) -> int:
        return self.geo.sense

    def ring(self, parity: int) -> int:
        """The output ring of the letter (letter unit: its order in the word; verbose: the word's order in its line)."""
        if self.output in ("r3", "r1"):
            return int(self.output[1])
        first, second = int(self.output[3]), int(self.output[4])
        return first if parity % 2 == 0 else second

    @property
    def alternating(self) -> bool:
        return self.output.startswith("alt")

    @property
    def mechanism(self) -> str:
        return "" if self.e16 == "none" and self.ivalue == "drawn" else f" {self.e16}@{self.trigger} i:{self.ivalue}"

    def describe(self) -> str:
        step = f"{self.step} (agent)" if self.step in readback.AGENT_STEPS else self.step
        beak = "" if self.r1beak == 308 else f" r1beak {self.r1beak}"
        entry = "" if self.input == 2 else f" in {self.input}"
        return f"{self.unit} {self.shape} {self.piece} step {step} {self.geometry}{beak}{entry} out {self.output}{self.mechanism}"


@dataclass(frozen=True)
class Member:
    setting: str
    rule: str
    lone: str
    direction: int
    origin: int = 0

    def describe(self) -> str:
        origin = f" origin {self.origin}" if self.setting == "line" else ""
        return f"{self.setting} {self.rule} lone {self.lone} {'cw' if self.direction == 1 else 'ccw'}{origin}"


@dataclass(frozen=True)
class Machine:
    batch: Batch
    member: Member

    def describe(self) -> str:
        return f"{self.batch.describe()} | {self.member.describe()}"


def degenerate(batch: Batch) -> bool:
    """
    The shape `beak` reads the output ring under the beak of the other ring (ring 1 for ring 3, ring 4 for ring 1):
    when both turn together (or both stand), every letter writes the same piece. Not a cipher: not built.
    """
    if batch.shape != "beak":
        return False
    rings = {batch.ring(0), batch.ring(1)}
    return any(batch.geo.moves(ring) == batch.geo.moves(other_beak(ring)) for ring in rings)


def other_beak(ring: int) -> int:
    return 1 if ring == 3 else 4


def static(batch: Batch) -> bool:
    """
    Input 4: a letter's item of ring 4 and its cut on an output ring both stand against the row when ring 4 does not
    turn and the output ring does not either (the shape beak: the line is set by the letter's item alone), so every
    letter writes one piece whatever the state. A batch where every output ring is so is a code book without state
    (out, as NONE: RemoteFox 27 Oct, the statistics would show it at once). Input 2 is never static here.
    """
    if batch.input == 2:
        return False
    return all(not batch.geo.moves(4) and (batch.shape == "beak" or not batch.geo.moves(ring)) for ring in {batch.ring(0), batch.ring(1)})


def mechanisms(space: str, step: str) -> list[tuple[str, str, str]]:
    """(e16, trigger, ivalue) of a space: 2a none; 2b every reading of place 16 x trigger, x the i count."""
    if space == "2a":
        return [("none", "none", "drawn")]
    out = []
    for ivalue in IVALUES:
        out.append(("none", "none", ivalue))
        for e16, trigger in itertools.product(E16[1:], TRIGGERS[1:]):
            if trigger == "pass" and (e16 == "arrow" or step not in PASS_STEPS):
                continue
            out.append((e16, trigger, ivalue))
    return out


def signature(batch: Batch) -> tuple:
    """
    What of the geometry the batch can see: the sense, which of its output rings and ring 4 (the glyph in front,
    the rule ring4, the ring 4 trigger) turn against the row, the pointer's beak when anything it sees turns, and
    for the shape beak whether the reading beak turns. Batches with one signature read alike.
    """
    geo = batch.geo
    rings = sorted({batch.ring(0), batch.ring(1)})
    seen = tuple((ring, geo.moves(ring)) for ring in sorted({*rings, 4}))
    pointer = geo.pointer if any(moves for _, moves in seen) else None
    beak = tuple(geo.moves(other_beak(ring)) for ring in rings) if batch.shape == "beak" else ()
    entry = () if batch.input == 2 else (batch.input,)
    return (batch.unit, batch.shape, batch.piece, batch.step, batch.output, batch.e16, batch.trigger, batch.ivalue, batch.r1beak, geo.sense, geo.name == "NONE", seen, pointer, beak, *entry)


@functools.cache
def equivalents(space: str) -> dict[Batch, tuple[str, ...]]:
    """Every batch of the space and the geometries whose batches read exactly like it (merged into it)."""
    kept: dict[tuple, Batch] = {}
    out: dict[Batch, tuple[str, ...]] = {}
    for batch in all_batches(space):
        key = signature(batch)
        if key in kept:
            out[kept[key]] += (batch.geometry,)
            continue
        kept[key] = batch
        out[batch] = (batch.geometry,)
    return out


@functools.cache
def space_batches(space: str) -> tuple[Batch, ...]:
    """
    The batches of a space with the geometrically identical ones merged (equivalents); 2aq = those of 2a that can
    write q at all (P-C: every q from qokar on ring 1; q_anchor_sieve.wave2_q_cells, step 1), in 2a's order.
    """
    if space in SUBSPACES:
        return tuple(b for b in space_batches(SUBSPACES[space]) if writes_q(b))
    return tuple(equivalents(space))


def root(space: str) -> str:
    """The space (2a, 2b) a subspace or an input space is made of."""
    while space not in SPACES:
        space = SUBSPACES[space] if space in SUBSPACES else INPUT_SPACES[space]
    return space


@functools.cache
def writes_q(batch: Batch) -> bool:
    """Whether the batch's line picks qokar on the real wheel (q_states, the rule of q_anchor_sieve.wave2_q_cells)."""
    return bool(q_states(real_wheel(), batch).any())


@functools.cache
def real_wheel() -> Wheel:
    return Wheel(readback.WheelTable.real())


@functools.cache
def all_batches(space: str) -> tuple[Batch, ...]:
    """
    Every batch of a space, the step innermost (the reading tables are shared by the steps of a block); an input
    space (2a4) is its base space's batches with the letter entered on ring 4, the static ones out.
    """
    if space in INPUT_SPACES:
        entered = (dataclasses.replace(b, input=SPACE_INPUT[space]) for b in all_batches(INPUT_SPACES[space]))
        return tuple(b for b in entered if not static(b))
    out = []
    outputs = OUTPUTS if space == "2a" else ("r3",)
    for geometry in SPACE_GEOMETRIES[space]:
        steps = ("none",) if geometry == "NONE" else readback.STEPS
        for unit, shape, piece, output in itertools.product(readback.UNITS_IN, readback.SHAPES, PIECES, outputs):
            for e16, trigger, ivalue in dict.fromkeys(m for step in steps for m in mechanisms(space, step)):
                for step in steps:
                    if (e16, trigger, ivalue) not in mechanisms(space, step):
                        continue
                    for r1beak in R1BEAKS if GEOMETRIES[geometry].pointer == 1 else (308,):
                        batch = Batch(unit, shape, piece, step, geometry, output, e16, trigger, ivalue, r1beak)
                        if not degenerate(batch):
                            out.append(batch)
    return tuple(out)


@functools.cache
def space_members(space: str, geometry: str) -> tuple[Member, ...]:
    """
    The keys of a batch: setting x rule x lone o x direction, and in 2a the origin of the alphabet (17) under the
    line setting (the block setting takes it from the block's second sign). The rule ring4 turns ring 4 against the
    row: not built where ring 4 does not move (T3, T234); NONE has no state, its signs set nothing but the origin.
    """
    origins = ORIGINS if root(space) == "2a" else (0,)
    rules = ("none",) if geometry == "NONE" else tuple(r for r in readback.RULES if not (r == "ring4" and not GEOMETRIES[geometry].moves(4)))
    lones = ("next",) if geometry == "NONE" else readback.LONE
    out = []
    for setting, rule, lone, direction in itertools.product(readback.SETTINGS, rules, lones, readback.DIRECTIONS):
        for origin in origins if setting == "line" else (0,):
            out.append(Member(setting, rule, lone, direction, origin))
    return tuple(out)


class Wheel:
    """
    A wheel (gr.WheelTable: the real one or a dealt one) as wave 2 reads it: the angles where a line meets every
    ring for every (beak sigma, offset of the place) under a geometry, the pieces of rings 1 and 3, the cells.
    Row coordinates: ring 2 stands; the moving rings are turned by delta so that the pointer's beak stands on the
    row item sigma (thread, ruler) or on the letter's item k (beak).
    """

    def __init__(self, table: readback.WheelTable) -> None:
        self.table = table
        self.name = table.name
        self.beaks = {4: table.beak4, 3: table.beak3, 1: table.beak1}
        self._cells: dict = {}
        self._pieces: dict = {}
        self._passes: dict = {}
        self._angles: dict = {}
        self._written: dict = {}
        self._q_states: dict = {}
        self.spans: dict = {}

    @functools.cached_property
    def grid(self) -> tuple[np.ndarray, np.ndarray]:
        sigma = np.arange(NPOS)[:, None] + 0 * np.arange(NPLACE)[None, :]
        k = (sigma + np.arange(NPLACE)[None, :]) % NPOS
        return sigma, k

    def beak(self, ring: int, r1beak: int = 308) -> float:
        """A ring's beak; ring 1 has three (R1BEAKS: the v at 308, the v of vs at 332, the v at 195), as drawn."""
        return self.r1beaks[r1beak] if ring == 1 else self.beaks[ring]

    @functools.cached_property
    def r1beaks(self) -> dict[int, float]:
        return r1beak_angles()

    def frames(self, geo: Geometry, shape: str, r1beak: int = 308) -> tuple[list[np.ndarray], np.ndarray]:
        """The outer angles theta of the line(s) and delta, the turn of the moving rings, both (68, 17)."""
        sigma, k = self.grid
        rowmid = self.table.rowmid
        pointer = self.beak(geo.pointer, r1beak)
        if geo.name == "NONE":
            delta = np.zeros(sigma.shape)
        elif shape == "beak":
            delta = rowmid[k] - pointer
        else:
            delta = rowmid[sigma] - pointer
        if shape == "thread":
            return [rowmid[k] % 360], delta
        if shape == "ruler":
            return [rowmid[k] % 360, (rowmid[k] + 180) % 360], delta
        return [], delta

    def angles(self, geo: Geometry, shape: str, ring: int, r1beak: int = 308, entry: int = 2) -> tuple[list[np.ndarray], list[np.ndarray]]:
        """
        For every line: where it meets `ring` and the ring of the glyph in front (input 2: ring 4; input 4: the row,
        ring 2), as drawn on them (68, 17).
        """
        key = (geo.name, shape, ring, r1beak) if entry == 2 else (geo.name, shape, ring, r1beak, entry)
        if key not in self._angles:
            self._angles[key] = self.line_angles(geo, shape, ring, r1beak, entry)
        return self._angles[key]

    def line_angles(self, geo: Geometry, shape: str, ring: int, r1beak: int, entry: int = 2) -> tuple[list[np.ndarray], list[np.ndarray]]:
        thetas, delta = self.frames(geo, shape, r1beak) if entry == 2 else self.frames4(geo, shape, r1beak)
        if shape == "beak":
            q = other_beak(ring)
            thetas = [(self.beak(q, r1beak) + (delta if geo.moves(q) else 0 * delta)) % 360]
        on = lambda r, theta: (theta - (delta if geo.moves(r) else 0 * delta)) % 360
        front = 4 if entry == 2 else ROW_RING
        return [on(ring, theta) for theta in thetas], [on(front, theta) for theta in thetas]

    @functools.cached_property
    def alphabet4(self) -> tuple[tuple[str, np.ndarray, np.ndarray], ...]:
        """ring4_alphabet of this wheel's ring 4: every sign with the middles and ends of its items (homophones)."""
        return tuple((sign, np.array([item.middle for item in items]), np.array([item.end for item in items])) for sign, items in ring4_alphabet(self.table))

    def entered4(self, geo: Geometry, r1beak: int = 308) -> tuple[np.ndarray, np.ndarray]:
        """
        Input 4, for every cell (beak sigma, offset): the middle of the letter's item of ring 4 as drawn (ring 4's own
        angle) and the state's turn of the moving rings, both (68, 17). The letter's sign is place (sigma + offset)
        mod 17 of ring 4's alphabet; of its items the one under ring 2's pointer (the row's zero item) or the first
        after it clockwise, ring 4 turned by the state when it moves (as today's letter takes the first of its row
        items clockwise from the beak).
        """
        sigma, _ = self.grid
        place = (sigma + np.arange(NPLACE)[None, :]) % NPLACE
        turn = self.table.rowmid[sigma] - self.beak(geo.pointer, r1beak)
        turn4 = turn if geo.moves(4) else 0 * turn
        pointer = self.table.rowmid[0]
        middle = np.zeros(sigma.shape)
        for j, (_, middles, ends) in enumerate(self.alphabet4):
            at = place == j
            first = np.argmin((ends[None, :] + turn4[at][:, None] - pointer) % 360, axis=1)
            middle[at] = middles[first]
        return middle, turn

    def frames4(self, geo: Geometry, shape: str, r1beak: int = 308) -> tuple[list[np.ndarray], np.ndarray]:
        """
        Input 4, mirrored: the line through the letter's item of ring 4 (thread; ruler both sides), the moving rings
        turned by the state; shape beak: the disc turned until the letter's item stands under ring 2's pointer (ring
        4 turns), or the pointer's beak (ring 3 or 1) on the letter's item (ring 4 stands with the row).
        """
        middle, turn = self.entered4(geo, r1beak)
        if shape == "beak":
            delta = (self.table.rowmid[0] - middle) if geo.moves(4) else (middle - self.beak(geo.pointer, r1beak))
            return [], delta
        theta = (middle + (turn if geo.moves(4) else 0 * turn)) % 360
        if shape == "thread":
            return [theta], turn
        return [theta, (theta + 180) % 360], turn

    def front_glyph(self, entry: int, angle: float) -> str | None:
        """The writable glyph under the line on the ring in front: ring 4's (input 2, wave 1) or the row's (input 4)."""
        if entry == 2:
            return self.table.ring4_glyph(angle)
        for item in self.table.row:
            if item.key in readback.WRITABLE and readback.within(np.array(angle), item.start, item.end):
                return item.key
        return None

    def pieces(self, ring: int, piece: str) -> readback.PieceTable:
        if (ring, piece) not in self._pieces:
            self._pieces[(ring, piece)] = readback.PieceTable.of(self.table.rings[ring], piece)
        return self._pieces[(ring, piece)]

    def cells(self, batch: Batch, ring: int, tol: float, qonly: str | None = None) -> Cells:
        key = (batch.geometry, batch.shape, batch.piece, ring, batch.e16, batch.trigger, batch.ivalue, batch.r1beak, tol, qonly, batch.input)
        if key not in self._cells:
            self._cells[key] = Cells.of(self, batch, ring, tol, qonly)
        return self._cells[key]

    def written(self, batch: Batch, ring: int, sigma: int, offset: int, qonly: str | None = None) -> tuple[tuple[str, ...], bool]:
        """
        What the scribe writes for one letter at (sigma, offset) on the exact line (the first one of a ruler),
        and whether the arrow turns the beak back one place: the piece, the ring 4 glyph in front in verbose (wave
        1), the reading of place 16 and the i count of the a family as the batch says; qonly "piece": a piece
        that is q alone is replaced by the next one (beyond_q).
        """
        key = (batch.unit, batch.shape, batch.piece, batch.geometry, batch.e16, batch.trigger, batch.ivalue, batch.r1beak, ring, sigma, offset, qonly, batch.input)
        if key not in self._written:
            self._written[key] = self.write_cell(batch, ring, sigma, offset, qonly)
        return self._written[key]

    def cut_piece(self, batch: Batch, ring: int, sigma: int, offset: int) -> tuple[str, ...]:
        """The piece the exact line cuts out of `ring` at (sigma, offset), as the wheel has it (its first reading)."""
        psis, _ = self.angles(batch.geo, batch.shape, ring, batch.r1beak, batch.input)
        return self.pieces(ring, batch.piece).pick(float(psis[0][sigma, offset]))

    def beyond_q(self, ring: int, piece: str, entry: int) -> tuple[tuple[str, ...], ...]:
        """
        For a piece that is q alone (entry of the piece table): the piece the line cuts one glyph further on, in the
        sense the line runs over ring 1 when the disc is turned on (larger angles, the item's reading order: of
        qokar's `before` pieces q -> qo), its q dropped (q is an act, never copied).

        Raises:
            ValueError: No piece of the same item follows (the q would be the item's last glyph).
        """
        pieces = self.pieces(ring, piece)
        after = entry + 1
        if after >= len(pieces.lo) or abs(float(pieces.lo[after]) - float(pieces.hi[entry])) > 1e-9:
            raise ValueError(f"ring {ring} piece {piece}: nothing follows the q alone at {float(pieces.lo[entry]):.2f}-{float(pieces.hi[entry]):.2f} deg")
        return tuple(dict.fromkeys(without_q(reading) for reading in pieces.readings[after]))

    def piece_readings(self, ring: int, piece: str, entry: int, qonly: str | None) -> tuple[tuple[str, ...], ...]:
        """The readings of a piece as the scribe writes it: the wheel's; under qonly "piece" a piece that is q alone gives the next one."""
        readings = self.pieces(ring, piece).readings[entry]
        if qonly == "piece" and all(q_only(reading) for reading in readings):
            return self.beyond_q(ring, piece, entry)
        return readings

    def write_cell(self, batch: Batch, ring: int, sigma: int, offset: int, qonly: str | None = None) -> tuple[tuple[str, ...], bool]:
        psis, psi4s = self.angles(batch.geo, batch.shape, ring, batch.r1beak, batch.input)
        psi, psi4 = float(psis[0][sigma, offset]), float(psi4s[0][sigma, offset])
        pieces = self.pieces(ring, batch.piece)
        core = pieces.pick(psi)
        if qonly == "piece" and q_only(core):
            core = self.beyond_q(ring, batch.piece, pieces.pick_index(psi))[0]
        glyph = self.front_glyph(batch.input, psi4)
        prefix: tuple[str, ...] = ()
        arrow = False
        mark = batch.e16 != "none" and ((batch.trigger == "letter" and (sigma + offset) % NPLACE == PLACE16) or (batch.trigger == "ring4" and glyph == "e"))
        if batch.unit == "verbose" and glyph and not (batch.trigger == "ring4" and glyph == "e"):
            prefix = (glyph,)
        if mark:
            arrow = batch.e16 == "arrow"
            prefix = SIXTEEN[batch.e16] + prefix
        return prefix + i_count(core, batch.ivalue, sigma), arrow

    def passes(self, step: str, sense: int) -> np.ndarray:
        """How many times the beak lands on place 16 while it moves after a letter: (sigma, letter)."""
        key = (step, sense)
        if key not in self._passes:
            out = np.zeros((NPOS, NPLACE), dtype=np.int64)
            for sigma in range(NPOS):
                for letter in range(NPLACE):
                    move = {"one": 1, "quarter": NPLACE, "letter": letter + 1}.get(step, 0) if step != "running" else int(self.table.running[sigma])
                    out[sigma, letter] = sum((sigma + sense * j) % NPLACE == PLACE16 for j in range(1, move + 1))
            self._passes[key] = out
        return self._passes[key]


SIXTEEN = {"e": ("e",), "bench": ("e", "e"), "arrow": ()}
ROW_RING = 2


def sign_of(item: readback.RingItem) -> str:
    """The sign of a one-unit item: its glyph key, or the unit itself (the a family, aiin / ar: one sign by the canon)."""
    return item.key or "".join(item.units[0].readings[0])


def ring4_alphabet(table: readback.WheelTable) -> list[tuple[str, list[readback.RingItem]]]:
    """
    Ring 4's alphabet (input 4): the signs of its one-unit items (the words dar, teodar, otodal, sheky, oteeody are
    no signs) in the order they first come clockwise from ring 2's pointer (the row's zero item, under ring 4's beak
    at the start), each with all its items (homophones: canon 5, one sign one letter). On the real wheel 30 items,
    17 signs.

    Raises:
        ValueError: Not NPLACE signs (the key gives the 17 classes one sign each).
    """
    pointer = table.rowmid[0]
    out: dict[str, list[readback.RingItem]] = {}
    for item in sorted((it for it in table.rings[4] if len(it.units) == 1), key=lambda it: (it.middle - pointer) % 360):
        out.setdefault(sign_of(item), []).append(item)
    if len(out) != NPLACE:
        raise ValueError(f"ring 4 of wheel {table.name}: {len(out)} signs, not {NPLACE}: {', '.join(out)}")
    return list(out.items())


def i_count(core: tuple[str, ...], ivalue: str, sigma: int) -> tuple[str, ...]:
    """i state: every a-family unit with i (aiin, aiir) gets 1 + sigma mod 3 i (ain / aiin / aiiin); drawn: as on the wheel."""
    if ivalue != "state":
        return core
    count = 1 + sigma % 3
    return tuple(f"a{'i' * count}{m.group(2)}" if (m := A_FAMILY.match(unit)) else unit for unit in core)


@dataclass
class Cells:
    """
    For every cell (beak, offset of the place): the cores the machine may write there (index into `cores`), as
    gr.Cells; `arrow` marks the cells whose letter turns the beak back one place (place 16 read as an arrow).
    """

    cores: list[tuple[str, ...]]
    index: np.ndarray
    by_last: dict[str, list[int]]
    arrow: np.ndarray

    @classmethod
    def of(cls, wheel: Wheel, batch: Batch, ring: int, tol: float, qonly: str | None = None) -> Cells:
        pieces = wheel.pieces(ring, batch.piece)
        tolerance = tol * readback.CLICK
        found: list[set[tuple[str, ...]]] = [set() for _ in range(NPOS * NPLACE)]
        arrow = np.zeros(NPOS * NPLACE, dtype=bool)
        psis, psi4s = wheel.angles(batch.geo, batch.shape, ring, batch.r1beak, batch.input)
        for psi, psi4 in zip(psis, psi4s):
            near = (((psi[..., None] - pieces.lo + tolerance) % 360) < ((pieces.hi - pieces.lo) % 360 + 2 * tolerance)).reshape(NPOS * NPLACE, -1)
            for cell, (angle, angle4) in enumerate(zip(psi.reshape(-1), psi4.reshape(-1))):
                sigma, offset = divmod(cell, NPLACE)
                glyph = wheel.front_glyph(batch.input, float(angle4))
                sixteen = batch.e16 != "none" and ((batch.trigger == "letter" and (sigma + offset) % NPLACE == PLACE16) or (batch.trigger == "ring4" and glyph == "e"))
                if batch.trigger == "ring4" and glyph == "e":
                    glyph = None
                arrow[cell] |= sixteen and batch.e16 == "arrow"
                head = SIXTEEN[batch.e16] if sixteen else ()
                for entry in {*np.nonzero(near[cell])[0].tolist(), pieces.pick_index(float(angle))}:
                    for reading in wheel.piece_readings(ring, batch.piece, entry, qonly):
                        reading = i_count(reading, batch.ivalue, sigma)
                        found[cell].add(head + reading)
                        if glyph:
                            found[cell].add(head + (glyph, *reading))
        cores = sorted(set().union(*found))
        position = {core: k for k, core in enumerate(cores)}
        width = max(len(cell) for cell in found)
        index = np.full((NPOS * NPLACE, width), len(cores))
        for cell, cell_cores in enumerate(found):
            index[cell, : len(cell_cores)] = [position[core] for core in cell_cores]
        by_last: dict[str, list[int]] = {}
        for k, core in enumerate(cores):
            by_last.setdefault(core[-1], []).append(k)
        return cls(cores, index, by_last, arrow)

    @property
    def longest_span(self) -> int:
        return readback.FOREIGN_SPAN * max(len(core) for core in self.cores) + 2

    def weights(self, span: tuple[str, ...], ratio) -> np.ndarray:
        values = np.zeros(len(self.cores) + 1)
        for k in self.by_last.get(span[-1], ()):
            if len(self.cores[k]) <= len(span) <= readback.FOREIGN_SPAN * len(self.cores[k]) + 2:
                values[k] = ratio(span, self.cores[k])
        return values[self.index].max(1).reshape(NPOS, NPLACE).astype(np.float32)


DISCS_OF_SENSE = {1: "12|34", -1: "1|2|34", 0: "12|34"}


def events(page, table: readback.WheelTable, batch: Batch, member: Member) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    (reset, turn, origin) per word as gr.Page.events (the sign rules of wave 1, the sense of the batch's
    geometry); the line setting takes the member's origin; NONE has no state (the beak stays at 0). Input 4: the
    block setting's origin is the block's second sign in ring 4's alphabet (block_origin4), the sign rules stay.
    """
    rule = "place" if member.rule == "none" else member.rule
    reset, turn, origin = page.events(table, readback.Member(DISCS_OF_SENSE[batch.sense], member.setting, rule, member.lone, member.direction))
    if member.setting == "line":
        origin = np.full(len(origin), member.origin, dtype=np.int64)
    elif batch.input == 4:
        origin = block_origin4(page, table)
    if batch.geometry == "NONE":
        reset = np.full(len(reset), -1)
        reset[0] = 0
        turn = np.zeros(len(turn), dtype=np.int64)
    start = start_of(batch)
    if start:
        reset = np.where(reset >= 0, (reset + start) % NPOS, reset)
    return reset, turn, origin


def block_origin4(page, table: readback.WheelTable) -> np.ndarray:
    """
    The block setting's origin per word under input 4, as gr.Page.events sets it from the block's second sign but
    in ring 4's alphabet (the alphabet starts at that sign); a sign ring 4 does not have (@169, @172) leaves it, as
    a sign off the row does on the row.
    """
    key = ("block origin 4", table.name)
    if key not in page.cache:
        signs = [sign for sign, _ in ring4_alphabet(table)]
        origin = np.zeros(page.size, dtype=np.int64)
        for rows in page.blocks:
            texted = [r for r in rows if r in page.line_row]
            sign = page.row_sign[rows[1]]
            if sign in signs:
                origin[page.line_start[page.line_row.index(texted[0])] :] = signs.index(sign)
        page.cache[key] = origin
    return page.cache[key]


@functools.cache
def r1beak_angles() -> dict[int, float]:
    """The three beaks of ring 1 (its v units, from box.sources.wheel), keyed by where they start (R1BEAKS)."""
    table = readback.WheelTable.real()
    found = {}
    for item in table.rings[1]:
        for unit in item.units:
            if ("v",) in unit.readings:
                found[unit.start] = (unit.start + (unit.end - unit.start) % 360 / 2) % 360
    out = {label: found[min(found, key=lambda a: float(readback.circular(np.array(a - label))))] for label in R1BEAKS}
    if len(set(out.values())) != len(R1BEAKS):
        raise ValueError(f"ring 1's beaks {sorted(found)} do not give {R1BEAKS}")
    return out


@functools.cache
def start_of(batch: Batch) -> int:
    """
    The row item a page starts from and the place rule counts from: 0 (the drawn zero line, the beak at 308) or
    the row item under ring 1's other beak (332: 5, 195: 46) when ring 1's beak is the pointer (T234).
    """
    if batch.r1beak == 308:
        return 0
    table = readback.WheelTable.real()
    return int(np.argmin(readback.circular(table.rowmid - r1beak_angles()[batch.r1beak])))


def q_key(batch: Batch) -> tuple:
    """What decides where a batch's line can pick qokar: everything of the piece's geometry, not the unit or the step."""
    return (batch.geometry, batch.shape, batch.piece, batch.output, batch.e16, batch.trigger, batch.ivalue, batch.r1beak) + (() if batch.input == 2 else (batch.input,))


def q_states(wheel: Wheel, batch: Batch) -> np.ndarray:
    """
    The beak states (68) from which the batch's line picks qokar: some place of the 17 gives a piece of ring 1 (an
    output ring of the batch) that holds the q (q_anchor_sieve.wave2_q_cells, the rule 2aq was cut by, on any wheel).
    """
    key = q_key(batch)
    if key not in wheel._q_states:
        states = np.zeros(NPOS, dtype=bool)
        if 1 in {batch.ring(0), batch.ring(1)}:
            for s in range(NPOS):
                states[s] = any("q" in wheel.written(batch, 1, s, o)[0] for o in range(NPLACE))
        wheel._q_states[key] = states
    return wheel._q_states[key]


def jump_target(wheel: Wheel, batch: Batch) -> np.ndarray | None:
    """
    The anchor (RemoteFox 27 Oct: q is an act, not a copy): at a word with q the scribe turns the disc on in the
    batch's sense until the line picks qokar; the beak state after the jump from every state (68), None when the
    batch cannot pick qokar on this wheel.
    """
    states = q_states(wheel, batch)
    if not states.any():
        return None
    if batch.sense == 0:
        raise ValueError(f"{batch.describe()}: no sense to turn in, no jump")
    target = np.zeros(NPOS, dtype=np.int64)
    for s in range(NPOS):
        target[s] = next((s + batch.sense * k) % NPOS for k in range(NPOS) if states[(s + batch.sense * k) % NPOS])
    return target


def without_q(units: tuple[str, ...]) -> tuple[str, ...]:
    """A written word without its jumps (the word steps count the units the scribe copied)."""
    return tuple(unit for unit in units if unit != "q")


def q_only(units: tuple[str, ...]) -> bool:
    """A piece that is q alone: under the anchor the scribe would copy nothing of it (qonly says what he writes)."""
    return bool(units) and all(unit == "q" for unit in units)


def anchored(page, qonly: str | None = None) -> tuple[object, np.ndarray]:
    """
    The page as the anchor reads it in verbose (a word is one piece, so its q can only be a jump before the piece):
    every word with q loses its q and is marked (a word that is nothing but q: the jump alone, no piece). The letter
    unit reads q inside the word instead (Reader.word). qonly "q": a word that ends in q keeps that last q, the
    piece that is q alone written as q (the jump's q stands first, the scribe never puts anything after a piece);
    the jump before it lands where it stands, the line already picks qokar there.
    """
    key = ("anchored",) if qonly is None else ("anchored", qonly)
    if key not in page.cache:
        lines, jumps = [], []
        for line in page.lines:
            out = []
            for word in line:
                if not any("q" in reading for reading in word):
                    out.append(word)
                    jumps.append(False)
                    continue
                out.append(frozenset(anchored_reading(reading, qonly) for reading in word))
                jumps.append(True)
            lines.append(out)
        page.cache[key] = (dataclasses.replace(page, lines=lines, cache={}), np.array(jumps, dtype=bool))
    return page.cache[key]


def anchored_reading(reading: tuple[str, ...], qonly: str | None) -> tuple[str, ...]:
    if qonly == "q" and reading[-1:] == ("q",):
        return without_q(reading[:-1]) + ("q",)
    return without_q(reading)


def after_letter(sigma: int, letter: int, step: str, sense: int, wheel: Wheel) -> int:
    if step == "running":
        return wheel.table.run_move(sigma, sense)
    return (sigma + sense * {"one": 1, "quarter": NPLACE, "letter": letter + 1}.get(step, 0)) % NPOS


def parity_of(page, t: int, letters_before: int, unit: str) -> int:
    """The alternation's parity: the letter's order in its word (letter unit), the word's order in its line (verbose)."""
    if unit == "letter":
        return letters_before
    return t - max(s for s in page.line_start if s <= t)


def write(page, wheel: Wheel, machine: Machine, plain: list[tuple[int, ...]], scribe=lambda word: word, lengths: list[int] | None = None, grouped: list | None = None, pieces_log: list | None = None, anchor: bool = False, qonly: str | None = None) -> list[tuple[str, ...]]:
    """
    The machine writing plain words (tuples of letters), as gr.forward: one cipher word per plain word, a piece per
    letter (verbose: the plain words are single letters); with `lengths` the plain text is one stream and a cipher
    word takes letters while the next piece brings it nearer to lengths[t] units (the manuscript's shape).
    anchor: where `page` has a word with q the scribe jumps (jump_target: turns on until the line picks qokar),
    writes q and the word's letters from there; q is an act, never copied, so a piece loses its q; the scribe's
    slips never touch the q (a lost jump would throw the state for the rest of the line). A piece that is q alone
    (the line on qokar's q glyph) is written as qonly says (RemoteFox 28 Oct, never nothing): "q" as q, "piece"
    as the piece one glyph further on (Wheel.beyond_q); None as phases B2 / C2 ran it (nothing: a verbose word
    came out empty, a letter wrote nothing).

    Raises:
        ValueError: anchor, and the machine cannot pick qokar on this wheel.
    """
    b, m = machine.batch, machine.member
    reset, turn, origin = events(page, wheel.table, b, m)
    stream = [letter for word in plain for letter in word] if lengths is not None else []
    passes = wheel.passes(b.step, b.sense) if b.trigger == "pass" else None
    jumps = anchored(page)[1] if anchor else np.zeros(page.size, dtype=bool)
    target = jump_target(wheel, b) if jumps.any() else None
    if jumps.any() and target is None:
        raise ValueError(f"{machine.describe()} cannot pick qokar on wheel {wheel.name}")
    at, sigma, out = 0, start_of(b), []
    for t in range(len(lengths) if lengths is not None else len(plain)):
        if reset[t] >= 0:
            sigma = int(reset[t])
        sigma = (sigma + int(turn[t])) % NPOS
        head: tuple[str, ...] = ()
        if jumps[t]:
            sigma = int(target[sigma])
            head = ("q",)
        word: tuple[int, ...] = ()
        written: tuple[str, ...] = head
        cut: list[tuple[str, ...]] = []
        letters = iter(plain[t]) if lengths is None else None
        while True:
            if lengths is None:
                letter = next(letters, None)
            else:
                letter = stream[at] if at < len(stream) else None
            if letter is None:
                break
            place = (int(origin[t]) + m.direction * letter) % NPLACE
            ring = b.ring(parity_of(page, t, len(word), b.unit))
            offset = (place - sigma) % NPLACE
            piece, arrow = wheel.written(b, ring, sigma, offset, qonly if anchor else None)
            if anchor and not (qonly == "q" and q_only(wheel.cut_piece(b, ring, sigma, offset))):
                piece = without_q(piece)
            if lengths is not None and len(written) > len(head) and len(written) + len(piece) - lengths[t] > lengths[t] - len(written):
                break
            if lengths is not None:
                at += 1
            if arrow:
                sigma = (sigma - 1) % NPOS
            if passes is not None:
                piece = piece + SIXTEEN[b.e16] * int(passes[sigma, letter])
            word += (letter,)
            written += piece
            cut.append(piece)
            sigma = after_letter(sigma, letter, b.step, b.sense, wheel)
            if lengths is not None and len(written) >= lengths[t]:
                break
        letters_written = scribe(written[len(head):])
        out.append(head + letters_written)
        if pieces_log is not None:
            pieces_log.append(cut)
        if grouped is not None:
            grouped.append(word)
        if word:
            sigma = (sigma + b.sense * readback.word_move(b.step, letters_written, (int(origin[t]) + m.direction * word[-1]) % NPLACE, wheel.table)) % NPOS
    return out
