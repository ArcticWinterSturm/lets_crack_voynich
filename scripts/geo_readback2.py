"""
Geometric search with reading back, wave 2 on f66r (RemoteFox's theory, remotefox/remotefox_teorie.md): the axes
wave 1 (geo_readback, 5e41c79a, locked, imported here and not changed) left out. Does a machine of the wheel f57v,
its key read off the signs before the lines of his reading of f66r, read the page back into Latin above three
nulls, Timm's floor and 50 bits, and where the answer is nothing, could the test have seen it?

What it means (registered before anything is measured, printed on top of the merge):
  (a) a machine above Timm's floor + 50 bits and above the maximum of every null family = a candidate reading: it
      goes to the labels (the second witness), f66r is printed decoded line by line for the eyes;
  (b) nothing above the floor where the power is >= 0.8 = "no" for those combinations (listed per class);
  (c) nothing above the floor where the power is < 0.8 = below resolution for those combinations.

Wave 1's machine (kept): the beak of the pointer stands on a row item (state sigma, 68); a plain letter stands on
the row of seventeen (17 Latin classes, gr.FOLD17) in the order of the alphabet from an origin, clockwise or not;
its place is taken in the 17 places clockwise from the beak; the line (thread = the ray, ruler = both sides, beak =
under the other ring's beak once the pointer stands on the place) cuts a piece (whole item, half before, half
after; the glyph piece is left out: unreadable, wave 1 put it out of G) from the output ring; ring 4's glyph under
the line in front (verbose, and as a reading alternative); unit letter (a piece a letter, his model) or verbose (a
word a letter, the agent's); step none / one / quarter / running key (his), letter / length / wordlast /
cipherlast / cipherclass (the agent's); key = one rule sign -> setting (place / ring4 / order), set per line or
per block, the lone o next or reset (Fable).

Space 2a (new axes against wave 1):
  discs    his: "possibly three discs ... we do not know which turn together" (26 Oct); all eight contiguous layouts
           of box.wheel.LAYOUTS, independent or stacked (a disc turns the discs inside it), and which disc the scribe
           turns (the agent's: disc 0 with ring 1 stands, as box.wheel). What a machine can see of that is which
           of rings 1, 3, 4 turn against the row: seven geometries (GEOMETRIES: T34 = wave 1's 12|34, T2 = wave
           1's 1|2|34, T3, T4, T23, T234, NONE = 1234 with no state); the pointer is ring 4's beak when ring 4
           turns, else ring 3's, else ring 1's; batches that cannot tell two geometries apart are merged
           (equivalents, listed in the output).
  output   ring 3 (wave 1), ring 1, alternation 1-3 or 3-1 (his: "the whole item of ring 1 or 3"; the graph of the
           centre "before I was on 2, now I go to 4"): the letter's order in its word (letter unit), the word's
           order in its line (verbose). Ring 2 is never an output (his: the row is read, never copied).
  origin   the alphabet starts at any of the 17 places under the line setting (wave 1: o, place 1).
Space 2b (wave 1's geometries T34 and T2, output ring 3, origin o; new against wave 1):
  place 16 his (26 Oct evening): "e is maybe the 16th sign, or an arrow, or the start of ch"; three readings:
           e (writes e), bench (writes e e = ch; with the next unit a bench in the canon's eXe / Xee / eeX), arrow
           (writes nothing, turns the beak back one place: "move left, or rotate left"). When (the agent's): the
           plain letter falls on place 16, the line crosses the c of ring 4 (7.7-12.3 degrees; ring 4 has the
           row's signs), or the beak lands on place 16 while it moves (steps one / quarter / running / letter;
           e and bench only).
  i count  his: "the number of i may mean something, jumps"; the controller after wheel_e_inverse (no wave 1
           machine moves sigma_i: the wheel's a family with i is aiin / aiir only): drawn (as on the wheel) or
           state = 1 + sigma mod 3 i in every a-family unit with i (ain / aiin / aiiin), sigma the beak when the
           letter is written.
Measure   wave 1's (gr.with_foreign, the span tables, the forward pass): log2 P(page | machine) / P(page | book
          units) under a bigram model of Latin over the 17 classes, F 0.1 foreign units, 4 % slips; per null
          family the excess of every machine over its draws' mean (bits), G = the largest, the null G of every draw
          against the others; excess = the smallest margin over the families; above floor = excess - Timm's floor
          - 50 (MARGIN). The verdict, the floor and the + 50 are geo_readback_floor's (Fable), here merged in
          `merge`; no glyph machine anywhere.
Nulls     wave 1's (gr.null_draw): signs dealt among blocks, wheel items dealt within rings, lines dealt; f66r 3 x 20,
          plants and Timm the wheel x 10. Timm (self_citation on f66r's lines) with two seeds; the floor is the
          larger margin (Fable 16:37: one text was one point).
Control   box.control, registered before any measurement (two job files: the controls first). Full plants, each
          searched over the whole space with its 10 dealt wheels, in the manuscript's shape (Latin across the
          words, cut at f66r's word lengths, F 0.1, 4 % local slips, their own column of signs): PLANTS, every new
          axis value of a space in at least one of them, and every new value again in the power plants. Checks:
          above the dealt wheels, the best machine the plant's batch but for the unit (the unit is a nested
          model), read back >= 0.15; Timm at the null (margin share <= 0.05).
Power     per class (geometry x output x place 16 x trigger x i count x step x unit; shape, piece and key drawn per
          plant) POWER_REPLICATES power plants: a plant as above written by a machine of the class, only that
          machine read on the real wheel and the full plants' 10 dealt wheels; power = the share whose excess
          clears T + floor + 50, T = the largest null G of f66r's three families and of the space's full plants
          (a lower bound on detection: G is a maximum over machines). The class's word follows (a) / (b) / (c).
Sieve     never a cut, a listing for every writer (batch x direction, key line place next, origin 0): sigma_e and
          sigma_i given the skeleton / the word (wheel_e_inverse, the measure of I219 / I220) over the 68 beak
          settings, a page of SIEVE_WORDS words each, against hands 2 and 3 (band 0.5-2 x); the edge of I214
          (I(last unit; first unit of the next word), >= 0.15 bit); how many writers hit both bands, the edge, all.
          f76r.3 written exactly (`beside`, start free, against dealt wheels).
Eyes      merge prints f66r line by line for the 20 machines furthest above the dealt wheels and the best machine of
          every null family's best draw, in its best language of the 75 (sign | word = classes; ? a slip).
Not built the glyph piece (unreadable); the beak shape where the output ring and the reading beak turn together
          (one piece for every letter); the rule ring4 where ring 4 does not turn (T3, T234); the arrow on the
          beak's pass (it would loop); the pass under the word steps; graph and inscriptions of the centre as
          jump rules (wave 3); a second state for a third disc turned by the key (one turned disc a machine).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback2.py jobs   (geo_readback2_controls_jobs.txt first, merge them, then geo_readback2_manuscript_jobs.txt)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback2.py run --space 2a --text plantA1 --searches real --shard 0 --shards 12 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback2.py merge checkpoints/geo_readback2_*.json > geo_readback2_run.txt
"""

from __future__ import annotations

import re
import sys
import json
import math
import time
import random
import hashlib
import argparse
import dataclasses
import functools
import itertools
import numpy as np
import geo_readback as gr
from pathlib import Path
from collections import Counter
from dataclasses import field
from dataclasses import dataclass

from box import control
from box import report
from box import sources

NPOS = gr.NPOS
NPLACE = gr.NPLACE
PLACE16 = 15
SEED = 2627
SPACES = ("2a", "2b")
OUTPUTS = ("r3", "r1", "alt13", "alt31")
PIECES = ("whole", "before", "after")
E16 = ("none", "e", "bench", "arrow")
TRIGGERS = ("none", "letter", "ring4", "pass")
IVALUES = ("drawn", "state")
PASS_STEPS = ("one", "quarter", "running", "letter")
ORIGINS = tuple(range(NPLACE))
FAMILIES = gr.FAMILIES
MARGIN = 50.0
POWER_LINE = 0.8
TIMM_SEEDS = (101, 202)
POWER_REPLICATES = 5
READ_TOP = 20
SIEVE_WORDS = 400
EDGE_PAIRS = 10_000
EDGE_FLOOR = 0.15
A_FAMILY = re.compile(r"^a(i+)([nr])$")
MANUSCRIPT_DRAWS = (("signs", 20), ("wheel", 20), ("lines", 20))
PLANT_DRAWS = (("wheel", 10),)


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
SPACE_GEOMETRIES = {"2a": tuple(GEOMETRIES), "2b": ("T34", "T2")}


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
        step = f"{self.step} (agent)" if self.step in gr.AGENT_STEPS else self.step
        return f"{self.unit} {self.shape} {self.piece} step {step} {self.geometry} out {self.output}{self.mechanism}"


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
    return (batch.unit, batch.shape, batch.piece, batch.step, batch.output, batch.e16, batch.trigger, batch.ivalue, geo.sense, geo.name == "NONE", seen, pointer, beak)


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
    """The batches of a space with the geometrically identical ones merged (equivalents)."""
    return tuple(equivalents(space))


@functools.cache
def all_batches(space: str) -> tuple[Batch, ...]:
    """Every batch of a space, the step innermost (the reading tables are shared by the steps of a block)."""
    out = []
    outputs = OUTPUTS if space == "2a" else ("r3",)
    for geometry in SPACE_GEOMETRIES[space]:
        steps = ("none",) if geometry == "NONE" else gr.STEPS
        for unit, shape, piece, output in itertools.product(gr.UNITS_IN, gr.SHAPES, PIECES, outputs):
            for e16, trigger, ivalue in dict.fromkeys(m for step in steps for m in mechanisms(space, step)):
                for step in steps:
                    if (e16, trigger, ivalue) not in mechanisms(space, step):
                        continue
                    batch = Batch(unit, shape, piece, step, geometry, output, e16, trigger, ivalue)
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
    origins = ORIGINS if space == "2a" else (0,)
    rules = ("none",) if geometry == "NONE" else tuple(r for r in gr.RULES if not (r == "ring4" and not GEOMETRIES[geometry].moves(4)))
    lones = ("next",) if geometry == "NONE" else gr.LONE
    out = []
    for setting, rule, lone, direction in itertools.product(gr.SETTINGS, rules, lones, gr.DIRECTIONS):
        for origin in origins if setting == "line" else (0,):
            out.append(Member(setting, rule, lone, direction, origin))
    return tuple(out)


@functools.cache
def space_layout(space: str) -> tuple[tuple[int, int], ...]:
    """(first machine index, members) of every batch: the machines of a space are batch-major."""
    out, at = [], 0
    for batch in space_batches(space):
        n = len(space_members(space, batch.geometry))
        out.append((at, n))
        at += n
    return tuple(out)


def space_size(space: str) -> int:
    start, n = space_layout(space)[-1]
    return start + n


def machine_at(space: str, index: int) -> Machine:
    layout = space_layout(space)
    starts = [start for start, _ in layout]
    k = int(np.searchsorted(starts, index, side="right")) - 1
    batch = space_batches(space)[k]
    return Machine(batch, space_members(space, batch.geometry)[index - layout[k][0]])


def machine_index(space: str, machine: Machine) -> int:
    k = space_batches(space).index(machine.batch)
    return space_layout(space)[k][0] + space_members(space, machine.batch.geometry).index(machine.member)


class Wheel:
    """
    A wheel (gr.WheelTable: the real one or a dealt one) as wave 2 reads it: the angles where a line meets every
    ring for every (beak sigma, offset of the place) under a geometry, the pieces of rings 1 and 3, the cells.
    Row coordinates: ring 2 stands; the moving rings are turned by delta so that the pointer's beak stands on the
    row item sigma (thread, ruler) or on the letter's item k (beak).
    """

    def __init__(self, table: gr.WheelTable) -> None:
        self.table = table
        self.name = table.name
        self.beaks = {4: table.beak4, 3: table.beak3, 1: table.beak1}
        self._cells: dict = {}
        self._pieces: dict = {}
        self._passes: dict = {}
        self._angles: dict = {}
        self._written: dict = {}
        self.spans: dict = {}

    @functools.cached_property
    def grid(self) -> tuple[np.ndarray, np.ndarray]:
        sigma = np.arange(NPOS)[:, None] + 0 * np.arange(NPLACE)[None, :]
        k = (sigma + np.arange(NPLACE)[None, :]) % NPOS
        return sigma, k

    def frames(self, geo: Geometry, shape: str) -> tuple[list[np.ndarray], np.ndarray]:
        """The outer angles theta of the line(s) and delta, the turn of the moving rings, both (68, 17)."""
        sigma, k = self.grid
        rowmid = self.table.rowmid
        pointer = self.beaks[geo.pointer]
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

    def angles(self, geo: Geometry, shape: str, ring: int) -> tuple[list[np.ndarray], list[np.ndarray]]:
        """For every line: where it meets `ring` and ring 4, as drawn on them (68, 17)."""
        key = (geo.name, shape, ring)
        if key not in self._angles:
            self._angles[key] = self.line_angles(geo, shape, ring)
        return self._angles[key]

    def line_angles(self, geo: Geometry, shape: str, ring: int) -> tuple[list[np.ndarray], list[np.ndarray]]:
        thetas, delta = self.frames(geo, shape)
        if shape == "beak":
            q = other_beak(ring)
            thetas = [(self.beaks[q] + (delta if geo.moves(q) else 0 * delta)) % 360]
        on = lambda r, theta: (theta - (delta if geo.moves(r) else 0 * delta)) % 360
        return [on(ring, theta) for theta in thetas], [on(4, theta) for theta in thetas]

    def pieces(self, ring: int, piece: str) -> gr.PieceTable:
        if (ring, piece) not in self._pieces:
            self._pieces[(ring, piece)] = gr.PieceTable.of(self.table.rings[ring], piece)
        return self._pieces[(ring, piece)]

    def cells(self, batch: Batch, ring: int, tol: float) -> Cells:
        key = (batch.geometry, batch.shape, batch.piece, ring, batch.e16, batch.trigger, batch.ivalue, tol)
        if key not in self._cells:
            self._cells[key] = Cells.of(self, batch, ring, tol)
        return self._cells[key]

    def written(self, batch: Batch, ring: int, sigma: int, offset: int) -> tuple[tuple[str, ...], bool]:
        """
        What the scribe writes for one letter at (sigma, offset) on the exact line (the first one of a ruler),
        and whether the arrow turns the beak back one place: the piece, the ring 4 glyph in front in verbose (wave
        1), the reading of place 16 and the i count of the a family as the batch says.
        """
        key = (batch.unit, batch.shape, batch.piece, batch.geometry, batch.e16, batch.trigger, batch.ivalue, ring, sigma, offset)
        if key not in self._written:
            self._written[key] = self.write_cell(batch, ring, sigma, offset)
        return self._written[key]

    def write_cell(self, batch: Batch, ring: int, sigma: int, offset: int) -> tuple[tuple[str, ...], bool]:
        psis, psi4s = self.angles(batch.geo, batch.shape, ring)
        psi, psi4 = float(psis[0][sigma, offset]), float(psi4s[0][sigma, offset])
        core = self.pieces(ring, batch.piece).pick(psi)
        glyph = self.table.ring4_glyph(psi4)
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
    def of(cls, wheel: Wheel, batch: Batch, ring: int, tol: float) -> Cells:
        pieces = wheel.pieces(ring, batch.piece)
        tolerance = tol * gr.CLICK
        found: list[set[tuple[str, ...]]] = [set() for _ in range(NPOS * NPLACE)]
        arrow = np.zeros(NPOS * NPLACE, dtype=bool)
        psis, psi4s = wheel.angles(batch.geo, batch.shape, ring)
        for psi, psi4 in zip(psis, psi4s):
            near = (((psi[..., None] - pieces.lo + tolerance) % 360) < ((pieces.hi - pieces.lo) % 360 + 2 * tolerance)).reshape(NPOS * NPLACE, -1)
            for cell, (angle, angle4) in enumerate(zip(psi.reshape(-1), psi4.reshape(-1))):
                sigma, offset = divmod(cell, NPLACE)
                glyph = wheel.table.ring4_glyph(float(angle4))
                sixteen = batch.e16 != "none" and ((batch.trigger == "letter" and (sigma + offset) % NPLACE == PLACE16) or (batch.trigger == "ring4" and glyph == "e"))
                if batch.trigger == "ring4" and glyph == "e":
                    glyph = None
                arrow[cell] |= sixteen and batch.e16 == "arrow"
                head = SIXTEEN[batch.e16] if sixteen else ()
                for entry in {*np.nonzero(near[cell])[0].tolist(), pieces.pick_index(float(angle))}:
                    for reading in pieces.readings[entry]:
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
        return gr.FOREIGN_SPAN * max(len(core) for core in self.cores) + 2

    def weights(self, span: tuple[str, ...], ratio) -> np.ndarray:
        values = np.zeros(len(self.cores) + 1)
        for k in self.by_last.get(span[-1], ()):
            if len(self.cores[k]) <= len(span) <= gr.FOREIGN_SPAN * len(self.cores[k]) + 2:
                values[k] = ratio(span, self.cores[k])
        return values[self.index].max(1).reshape(NPOS, NPLACE).astype(np.float32)


DISCS_OF_SENSE = {1: "12|34", -1: "1|2|34", 0: "12|34"}


def events(page, table: gr.WheelTable, batch: Batch, member: Member) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    (reset, turn, origin) per word as gr.Page.events (the sign rules of wave 1, the sense of the batch's
    geometry); the line setting takes the member's origin; NONE has no state (the beak stays at 0).
    """
    rule = "place" if member.rule == "none" else member.rule
    reset, turn, origin = page.events(table, gr.Member(DISCS_OF_SENSE[batch.sense], member.setting, rule, member.lone, member.direction))
    if member.setting == "line":
        origin = np.full(len(origin), member.origin, dtype=np.int64)
    if batch.geometry == "NONE":
        reset = np.full(len(reset), -1)
        reset[0] = 0
        turn = np.zeros(len(turn), dtype=np.int64)
    return reset, turn, origin


class Keys:
    """The keys of the rows of one pass over (row, word): reset, turn, origin, direction; the sense is the batch's."""

    def __init__(self, page, table: gr.WheelTable, batch: Batch, members: list[Member]) -> None:
        found = {}
        for member in dict.fromkeys(members):
            found[member] = events(page, table, batch, member)
        self.reset = np.array([found[m][0] for m in members])
        self.turn = np.array([found[m][1] for m in members])
        self.origin = np.array([found[m][2] for m in members])
        self.direction = np.array([m.direction for m in members])
        self.sense = batch.sense
        self.rows = np.arange(len(members))
        self._cells: np.ndarray | None = None
        self._origin_at: np.ndarray | None = None

    def apply(self, alpha: np.ndarray, t: int) -> np.ndarray:
        reset = self.reset[:, t] >= 0
        if reset.any():
            alpha = alpha.copy()
            rows = self.rows[reset]
            mass = alpha[rows].sum(1)
            alpha[rows] = 0
            alpha[rows, self.reset[rows, t]] = mass
        turned = self.turn[:, t] != 0
        if turned.any():
            alpha = alpha.copy()
            rows = self.rows[turned]
            source = (np.arange(NPOS)[None, :] - self.turn[rows, t][:, None]) % NPOS
            alpha[rows] = alpha[rows[:, None], source]
        return alpha

    def places(self, t: int) -> np.ndarray:
        """The row place of every letter: (row, letter)."""
        return (self.origin[:, t, None] + self.direction[:, None] * np.arange(NPLACE)[None, :]) % NPLACE

    def cells(self, t: int) -> np.ndarray:
        """The flat cell (beak x 17 + offset) of letter l with the beak at sigma: (row, beak, letter)."""
        groups, inverse = self.groups(t)
        return groups[inverse]

    def groups(self, t: int) -> tuple[np.ndarray, np.ndarray]:
        """
        The cells of the distinct (origin, direction) among the rows, (group, beak, letter), and every row's group:
        the rows of a batch share a few alphabets, so a span's weights are gathered once per group.
        """
        pairs = self.origin[:, t] * 2 + (self.direction > 0)
        if self._origin_at is None or not np.array_equal(pairs, self._origin_at):
            unique, inverse = np.unique(pairs, return_inverse=True)
            places = ((unique // 2)[:, None] + np.where(unique % 2 == 1, 1, -1)[:, None] * np.arange(NPLACE)[None, :]) % NPLACE
            offsets = (places[:, None, :] - np.arange(NPOS)[None, :, None]) % NPLACE
            self._cells = (np.arange(NPOS)[None, :, None] * NPLACE + offsets, inverse)
            self._origin_at = pairs
        return self._cells


@dataclass
class Model:
    """A bigram model over the 17 classes for the rows of a pass: one shared (members) or one per row (languages)."""

    unigram: np.ndarray
    bigram: np.ndarray
    slip_lengths: tuple
    _powers: dict = field(default_factory=dict, repr=False)

    @classmethod
    def latin(cls, lm: gr.LatinModel) -> Model:
        return cls(lm.p_unigram.astype(np.float32), lm.p_bigram, lm.slip_lengths)

    @classmethod
    def languages(cls, models: gr.LanguageModels, slip_lengths: tuple) -> Model:
        return cls(models.unigram, models.bigram, slip_lengths)

    def mixture(self, lengths: tuple) -> np.ndarray:
        """sum of share x bigram^k over the slip lengths: a slipped word when the beak does not move inside a word."""
        key = ("mixture", lengths)
        if key not in self._powers:
            self._powers[key] = sum(share * self.power(k) for k, share in lengths).astype(np.float32)
        return self._powers[key]

    def power(self, k: int) -> np.ndarray:
        if k not in self._powers:
            b = self.bigram.astype(np.float64)
            self._powers[k] = (np.linalg.matrix_power(b, k) if b.ndim == 2 else np.array([np.linalg.matrix_power(x, k) for x in b])).astype(np.float32)
        return self._powers[k]


def matmul(mass: np.ndarray, matrix: np.ndarray) -> np.ndarray:
    """(row, beak, letter) @ a bigram: one 2D product when the matrix is shared, else one per row."""
    if matrix.ndim == 2:
        return (mass.reshape(-1, mass.shape[-1]) @ matrix).reshape(*mass.shape[:-1], matrix.shape[-1])
    return mass @ matrix


def step_move(mass: np.ndarray, step: str, sense: int, wheel: Wheel, repeat: int = 1) -> np.ndarray:
    """The mass (row, beak, letter) after the beak's move by `repeat` letters of the step (WORD_STEPS: none here)."""
    if step == "running":
        return (mass.transpose(0, 2, 1) @ wheel.table.running_matrix(sense, repeat).T).transpose(0, 2, 1)
    if step == "letter":
        return mass.reshape(len(mass), -1).take(gr.source_index("letter", sense), axis=1).reshape(mass.shape)
    move = {"one": repeat, "quarter": NPLACE * repeat}.get(step, 0)
    return np.roll(mass, sense * move, axis=1) if move else mass


def arrow_back(mass: np.ndarray, mask: np.ndarray) -> np.ndarray:
    """Place 16 read as an arrow: where `mask` (row, beak, letter) holds, the beak turns back one place."""
    if not mask.any():
        return mass
    return np.where(mask, 0, mass) + np.roll(np.where(mask, mass, 0), -1, axis=1)


def word_move(mass: np.ndarray, step: str, keys: Keys, t: int, written: tuple[str, ...], wheel: Wheel) -> np.ndarray:
    """The mass after the move a word makes (gr.WORD_STEPS); wordlast moves every column by the place of its letter."""
    if step not in gr.WORD_STEPS:
        return mass
    if step != "wordlast":
        return np.roll(mass, keys.sense * gr.word_move(step, written, 0, wheel.table), axis=1)
    source = (np.arange(NPOS)[None, :, None] - keys.sense * keys.places(t)[:, None, :]) % NPOS
    return np.take_along_axis(mass, source, 1)


@dataclass
class WordSpans:
    length: int
    units: tuple[str, ...]
    starts: dict[int, list[tuple[int, np.ndarray]]]


class Reader:
    """Reads a page back with the machines of a batch (rows = keys) or one machine (rows = languages)."""

    def __init__(self, world: gr.World, tol: float = gr.TOL, foreign: float = gr.FOREIGN) -> None:
        self.world = world
        self.tol = tol
        self.foreign = foreign
        self.ratio: dict[tuple, float] = {}
        self.latin = Model.latin(world.lm)
        self._languages: Model | None = None
        self._names: list[str] = []

    def languages(self) -> tuple[Model, list[str]]:
        if self._languages is None:
            models = gr.LanguageModels.trained()
            self._languages, self._names = Model.languages(models, self.world.lm.slip_lengths), models.names
        return self._languages, self._names

    def span_ratio(self, span: tuple[str, ...], core: tuple[str, ...]) -> float:
        key = (span, core)
        if key not in self.ratio:
            self.ratio[key] = gr.with_foreign(span, core, self.foreign, self.world.units)
        return self.ratio[key]

    def spans(self, page, wheel: Wheel, batch: Batch, ring: int) -> list[WordSpans]:
        """For every word type of the page: its spans with the weight of every cell (beak, offset), cached per wheel."""
        cells = wheel.cells(batch, ring, self.tol)
        key = (id(cells), batch.unit, self.foreign)
        known = wheel.spans.setdefault(key, {})
        if len(wheel.spans) > 4:
            for old in list(wheel.spans)[:-4]:
                del wheel.spans[old]
        for readings in page.types:
            if readings not in known:
                known[readings] = self.word_spans(readings, cells, batch.unit)
        return [known[readings] for readings in page.types]

    def word_spans(self, readings: frozenset, cells: Cells, unit: str) -> WordSpans:
        units = gr.Page.canonical(readings)
        if unit == "verbose":
            vector = np.max([cells.weights(reading, self.span_ratio) for reading in readings], 0)
            return WordSpans(len(units), units, {0: [(len(units), vector)]} if vector.any() else {})
        starts: dict[int, list] = {}
        for a in range(len(units)):
            for b in range(a + 1, min(len(units), a + cells.longest_span) + 1):
                vector = cells.weights(units[a:b], self.span_ratio)
                if vector.any():
                    starts.setdefault(a, []).append((b, vector))
        return WordSpans(len(units), units, starts)

    def run(self, page, wheel: Wheel, batch: Batch, members: list[Member], model: Model | None = None, slips: bool = True, free: bool = False) -> tuple[np.ndarray, np.ndarray]:
        """
        log2 P(page | machine) / P(page | book units) of every row, and the words each row explains better than a
        slip: the forward pass over (row, beak, letter before), word by word, inside a word over (unit, parity).
        Without slips a row that cannot write a word gets -inf; free: the beak starts anywhere.
        """
        model = model or self.latin
        keys = Keys(page, wheel.table, batch, members)
        rings = sorted({batch.ring(0), batch.ring(1)})
        tables = {ring: self.spans(page, wheel, batch, ring) for ring in rings}
        arrows = {ring: wheel.cells(batch, ring, self.tol).arrow for ring in rings}
        passes = wheel.passes(batch.step, batch.sense) if batch.trigger == "pass" else None
        rows = len(members)
        alpha = np.zeros((rows, NPOS, NPLACE), dtype=np.float32)
        if free:
            alpha[:] = np.broadcast_to(model.unigram, (rows, NPLACE))[:, None, :] / NPOS
        else:
            alpha[:, 0, :] = model.unigram
        total = np.zeros(rows)
        explained = np.zeros((rows, page.size), dtype=bool)
        for t in range(page.size):
            alpha = keys.apply(alpha, t)
            groups = keys.groups(t)
            places = keys.places(t)
            found = self.word(page, t, alpha, groups, places, keys, batch, tables, arrows, passes, model, wheel)
            slip = gr.ERR * self.slip(alpha, batch, model, tables[rings[0]][page.type_of[t]].length, wheel) if slips else np.zeros_like(found)
            mass = found + slip
            scale = mass.sum((1, 2), dtype=np.float64)
            dead = scale <= 0
            scale[dead] = 1.0
            total += np.where(dead, -np.inf, np.log2(scale))
            explained[:, t] = found.sum((1, 2)) > slip.sum((1, 2))
            alpha = word_move((mass / scale[:, None, None]).astype(np.float32), batch.step, keys, t, gr.Page.canonical(page.words[t]), wheel)
        return total, explained

    def word(self, page, t, alpha, groups, places, keys, batch, tables, arrows, passes, model, wheel) -> np.ndarray:
        """The mass after word t written by the machine (no slip): over (units read, parity) inside the word."""
        parity_of_word = (t - max(s for s in page.line_start if s <= t)) % 2 if batch.unit == "verbose" else 0
        n = tables[batch.ring(0)][page.type_of[t]].length
        units = tables[batch.ring(0)][page.type_of[t]].units
        layers: dict[tuple[int, int], np.ndarray] = {(0, 0): alpha}
        letter16 = (places == PLACE16)[:, None, :] if batch.trigger == "letter" and batch.e16 == "arrow" else None
        bench = len(SIXTEEN[batch.e16]) if batch.trigger == "pass" else 0
        for a in range(n):
            for parity in (0, 1):
                here = layers.get((a, parity))
                if here is None:
                    continue
                ring = batch.ring(parity_of_word if batch.unit == "verbose" else parity)
                word = tables[ring][page.type_of[t]]
                if a not in word.starts:
                    continue
                before = matmul(here, model.bigram)
                cells, inverse = groups
                arrow = arrows[ring].take(cells)[inverse] if batch.trigger == "ring4" and batch.e16 == "arrow" else letter16
                for b, weights in word.starts[a]:
                    value = before * weights.reshape(-1).take(cells)[inverse]
                    if arrow is not None:
                        value = arrow_back(value, arrow)
                    targets = [(b, value)] if passes is None else self.passed(value, passes, b, bench, units)
                    for end, part in targets:
                        moved = step_move(part, batch.step, keys.sense, wheel)
                        slot = (end, 1 - parity if batch.alternating and batch.unit == "letter" else 0)
                        layers[slot] = moved if slot not in layers else layers[slot] + moved
        out = [layers[(n, p)] for p in (0, 1) if (n, p) in layers]
        return sum(out) if out else np.zeros_like(alpha)

    @staticmethod
    def passed(value: np.ndarray, passes: np.ndarray, b: int, bench: int, units: tuple[str, ...]) -> list[tuple[int, np.ndarray]]:
        """The e (bench: e e) the beak writes every time it lands on place 16 while it moves: the next units must be them."""
        out = []
        for count in np.unique(passes):
            end = b + int(count) * bench
            if end > len(units) or any(u != "e" for u in units[b:end]):
                continue
            out.append((end, np.where((passes == count)[None], value, 0)))
        return out

    def slip(self, alpha: np.ndarray, batch: Batch, model: Model, units: int, wheel: Wheel) -> np.ndarray:
        """A word the scribe slipped on: its letters unknown (1 in verbose, by Latin word lengths else), the beak moved accordingly."""
        lengths = ((1, 1.0),) if batch.unit == "verbose" else model.slip_lengths
        if batch.step == "none" or batch.step in gr.WORD_STEPS:
            return matmul(alpha, model.mixture(lengths))
        out = np.zeros_like(alpha)
        for k, share in lengths:
            letters = matmul(alpha, model.power(k))
            if batch.step == "letter" and k > 1:
                out += share * np.broadcast_to(letters.sum(1, keepdims=True) / NPOS, letters.shape)
                continue
            out += share * step_move(letters, batch.step, batch.sense, wheel, repeat=k)
        return out


def after_letter(sigma: int, letter: int, step: str, sense: int, wheel: Wheel) -> int:
    if step == "running":
        return wheel.table.run_move(sigma, sense)
    return (sigma + sense * {"one": 1, "quarter": NPLACE, "letter": letter + 1}.get(step, 0)) % NPOS


def parity_of(page, t: int, letters_before: int, unit: str) -> int:
    """The alternation's parity: the letter's order in its word (letter unit), the word's order in its line (verbose)."""
    if unit == "letter":
        return letters_before
    return t - max(s for s in page.line_start if s <= t)


def write(page, wheel: Wheel, machine: Machine, plain: list[tuple[int, ...]], scribe=lambda word: word, lengths: list[int] | None = None, grouped: list | None = None, pieces_log: list | None = None) -> list[tuple[str, ...]]:
    """
    The machine writing plain words (tuples of letters), as gr.forward: one cipher word per plain word, a piece per
    letter (verbose: the plain words are single letters); with `lengths` the plain text is one stream and a cipher
    word takes letters while the next piece brings it nearer to lengths[t] units (the manuscript's shape).
    """
    b, m = machine.batch, machine.member
    reset, turn, origin = events(page, wheel.table, b, m)
    stream = [letter for word in plain for letter in word] if lengths is not None else []
    passes = wheel.passes(b.step, b.sense) if b.trigger == "pass" else None
    at, sigma, out = 0, 0, []
    for t in range(len(lengths) if lengths is not None else len(plain)):
        if reset[t] >= 0:
            sigma = int(reset[t])
        sigma = (sigma + int(turn[t])) % NPOS
        word: tuple[int, ...] = ()
        written: tuple[str, ...] = ()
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
            piece, arrow = wheel.written(b, ring, sigma, (place - sigma) % NPLACE)
            if lengths is not None and written and len(written) + len(piece) - lengths[t] > lengths[t] - len(written):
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
        out.append(scribe(written))
        if pieces_log is not None:
            pieces_log.append(cut)
        if grouped is not None:
            grouped.append(word)
        if word:
            sigma = (sigma + b.sense * gr.word_move(b.step, out[-1], (int(origin[t]) + m.direction * word[-1]) % NPLACE, wheel.table)) % NPOS
    return out


def scatter_best(value: np.ndarray, target: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """For every (beak, letter): the best value whose beak moves there (target: (beak, letter) -> beak), and its source beak."""
    moved = np.full_like(value, -np.inf)
    source = np.zeros(value.shape, dtype=np.int64)
    order = np.argsort(value, axis=None)
    sigma, letter = np.unravel_index(order, value.shape)
    moved[target[sigma, letter], letter] = value[sigma, letter]
    source[target[sigma, letter], letter] = sigma
    return moved, source


def decode(page, reader: Reader, wheel: Wheel, machine: Machine, lm: gr.SimpleModel | None = None) -> list:
    """
    The best path of one machine word by word (gr.decode: max instead of sum; the state carried as the best score of
    every (beak, letter), no backtracking across words): for every word its letters (verbose: one letter), None for
    a slip.
    """
    lm = lm or gr.SimpleModel(reader.world.lm.unigram, reader.world.lm.bigram)
    b, m = machine.batch, machine.member
    keys = Keys(page, wheel.table, b, [m])
    rings = sorted({b.ring(0), b.ring(1)})
    tables = {ring: reader.spans(page, wheel, b, ring) for ring in rings}
    arrows = {ring: wheel.cells(b, ring, reader.tol).arrow.reshape(NPOS, NPLACE) for ring in rings}
    passes = wheel.passes(b.step, b.sense) if b.trigger == "pass" else None
    bench = len(SIXTEEN[b.e16]) if b.trigger == "pass" else 0
    beaks = np.arange(NPOS)[:, None]
    letters_axis = np.arange(NPLACE)[None, :]
    plain_target = np.array([[after_letter(s, l, b.step, b.sense, wheel) for l in range(NPLACE)] for s in range(NPOS)])
    score = np.full((NPOS, NPLACE), -np.inf)
    score[0] = lm.unigram
    out = []
    for t in range(page.size):
        if keys.reset[0, t] >= 0:
            score = np.where(beaks == keys.reset[0, t], score.max(0)[None, :], -np.inf)
        if keys.turn[0, t]:
            score = np.roll(score, int(keys.turn[0, t]), 0)
        places = keys.places(t)[0]
        offsets = (places[None, :] - beaks) % NPLACE
        n = tables[rings[0]][page.type_of[t]].length
        units = tables[rings[0]][page.type_of[t]].units
        best = {(0, 0): score}
        trail: dict = {}
        verbose_parity = parity_of(page, t, 0, b.unit) if b.unit == "verbose" else 0
        for a in range(n):
            for parity in (0, 1):
                if (a, parity) not in best or not np.isfinite(best[(a, parity)]).any():
                    continue
                ring = b.ring(verbose_parity if b.unit == "verbose" else parity)
                word = tables[ring][page.type_of[t]]
                if a not in word.starts:
                    continue
                options = best[(a, parity)][:, :, None] + lm.bigram[None]
                came, gain = options.argmax(1), options.max(1)
                if b.trigger == "letter" and b.e16 == "arrow":
                    arrow = np.broadcast_to(places[None, :] == PLACE16, (NPOS, NPLACE))
                elif b.trigger == "ring4" and b.e16 == "arrow":
                    arrow = arrows[ring][beaks, offsets]
                else:
                    arrow = np.zeros((NPOS, NPLACE), dtype=bool)
                after_arrow = (beaks - arrow.astype(np.int64)) % NPOS
                target = plain_target[after_arrow, letters_axis]
                for end_unit, weights in word.starts[a]:
                    with np.errstate(divide="ignore"):
                        value = gain + np.log2(weights[beaks, offsets])
                    splits = [(end_unit, np.ones_like(value, dtype=bool))]
                    if passes is not None:
                        counts = passes[after_arrow, letters_axis]
                        splits = []
                        for count in np.unique(counts):
                            end = end_unit + int(count) * bench
                            if end <= len(units) and all(u == "e" for u in units[end_unit:end]):
                                splits.append((end, counts == count))
                    for end, mask in splits:
                        moved, source = scatter_best(np.where(mask, value, -np.inf), target)
                        slot = (end, 1 - parity if b.alternating and b.unit == "letter" else 0)
                        previous = np.take_along_axis(came, source, 0)
                        if slot not in best:
                            best[slot] = np.full((NPOS, NPLACE), -np.inf)
                            trail[slot] = np.zeros((4, NPOS, NPLACE), dtype=np.int64)
                        better = moved > best[slot]
                        best[slot] = np.where(better, moved, best[slot])
                        trail[slot] = np.where(better[None], np.stack([np.full_like(source, a), np.full_like(source, parity), source, previous]), trail[slot])
        final_slots = [(n, p) for p in (0, 1) if (n, p) in best]
        final = np.max([best[s] for s in final_slots], 0) if final_slots else np.full((NPOS, NPLACE), -np.inf)
        gain = (score[:, :, None] + lm.bigram[None]).max(1)
        letters_lost = 1 if b.unit == "verbose" else max(1, round(n * (1 - gr.FOREIGN)))
        if b.step == "letter" and b.unit == "verbose":
            slip = np.take_along_axis(gain, (beaks - b.sense * (letters_axis + 1)) % NPOS, 0)
        else:
            slip = np.roll(gain, b.sense * {"one": letters_lost, "quarter": NPLACE * letters_lost}.get(b.step, 0), 0)
        slip = slip + np.log2(gr.ERR)
        written = gr.Page.canonical(page.words[t])
        if final.max() < slip.max():
            out.append(None)
            score = single_word_move(slip, b.step, keys, t, written, wheel)
            continue
        slot = max(final_slots, key=lambda s: best[s].max())
        sigma, letter = np.unravel_index(int(best[slot].argmax()), best[slot].shape)
        letters = []
        position, parity = slot
        while position > 0:
            letters.append(int(letter))
            a, p, src, prev = trail[(position, parity)][:, sigma, letter]
            position, parity, sigma, letter = int(a), int(p), int(src), int(prev)
        out.append(letters[0] if b.unit == "verbose" else tuple(reversed(letters)))
        score = single_word_move(final, b.step, keys, t, written, wheel)
    return out


def single_word_move(score: np.ndarray, step: str, keys: Keys, t: int, written: tuple[str, ...], wheel: Wheel) -> np.ndarray:
    return word_move(score[None], step, keys, t, written, wheel)[0]


PLANTS = {
    "2a": {
        "plantA1": Machine(Batch("letter", "thread", "after", "none", "T234", "r1"), Member("line", "place", "next", 1, 7)),
        "plantA2": Machine(Batch("letter", "ruler", "before", "one", "T4", "alt31"), Member("block", "ring4", "reset", -1, 0)),
        "plantA3": Machine(Batch("verbose", "thread", "whole", "letter", "T3", "alt13"), Member("line", "order", "next", 1, 12)),
    },
    "2b": {
        "plantB1": Machine(Batch("letter", "thread", "after", "none", "T34", "r3", "e", "letter", "drawn"), Member("line", "place", "next", 1, 0)),
        "plantB2": Machine(Batch("letter", "thread", "after", "one", "T2", "r3", "bench", "ring4", "state"), Member("line", "ring4", "reset", -1, 0)),
        "plantB3": Machine(Batch("letter", "ruler", "whole", "none", "T34", "r3", "arrow", "ring4", "drawn"), Member("block", "place", "next", 1, 0)),
        "plantB4": Machine(Batch("verbose", "thread", "before", "letter", "T34", "r3", "e", "pass", "state"), Member("line", "order", "reset", 1, 0)),
    },
}
TIMMS = {"timm": TIMM_SEEDS[0], "timm2": TIMM_SEEDS[1]}


def texts_of(space: str) -> tuple[str, ...]:
    return (*PLANTS[space], *TIMMS, "manuscript")


def draws_of(text: str) -> tuple[tuple[str, int], ...]:
    return MANUSCRIPT_DRAWS if text == "manuscript" else PLANT_DRAWS


@dataclass(frozen=True)
class Truth:
    machine: Machine
    plain: list


def plant(page: gr.Page, world: gr.World, machine: Machine, rng: random.Random, skip: int = 2000) -> tuple[gr.Page, Truth]:
    """
    A plant in the manuscript's shape (gr.make_text): Latin held out of the model across the words, every cipher
    word cut where it reaches the length of f66r's word in its place (letter unit; verbose writes a word a
    letter), f66r's lines under the plant's own column of signs, F 0.1 foreign units and 4 % local slips.
    """
    wheel = Wheel(world.real)
    column = page.with_signs([rng.choice(page.row_sign) for _ in page.row_sign])
    spec = control.PlantSpec(phi=0.0, errors=gr.ERR, foreign=gr.FOREIGN)
    grouped: list = []
    scribe = lambda word: control.plant.scribe((), word, world.book, spec, rng)
    if machine.batch.unit == "verbose":
        plain = [(letter,) for letter in world.lm.letters_of(gr.PLANT_TEXT, page.size, skip=skip)]
        written = write(column, wheel, machine, plain, scribe, grouped=grouped)
    else:
        plain = [(letter,) for letter in world.lm.letters_of(gr.PLANT_TEXT, 8 * page.size, skip=skip)]
        lengths = [len(gr.Page.canonical(word)) for word in page.words]
        written = write(column, wheel, machine, plain, scribe, lengths=lengths, grouped=grouped)
    return column.with_lines(gr.laid_out(written, column)), Truth(machine, grouped)


def make_text(name: str, space: str, page: gr.Page, world: gr.World) -> tuple[gr.Page, Truth | None]:
    """
    f66r, Timm's self-citation on its lines (two seeds: the floor is the larger), or a full plant.

    Raises:
        ValueError: An unknown text.
    """
    if name == "manuscript":
        return page, None
    if name in TIMMS:
        return page.with_lines(gr.timm_lines(page, random.Random(SEED + TIMMS[name]))), None
    if name not in PLANTS[space]:
        raise ValueError(f"unknown text {name!r} in space {space}")
    return plant(page, world, PLANTS[space][name], random.Random(SEED + sum(map(ord, name))))


def shard_range(space: str, shard: int, shards: int, limit: int = 0) -> tuple[int, int]:
    """
    The batches [lo, hi) of a shard: contiguous, so the steps of a block share their reading tables; `limit` keeps
    the first batches only (a small run end to end: try, tests).
    """
    n = batch_limit(space, limit)
    return n * shard // shards, n * (shard + 1) // shards


def search(reader: Reader, page, wheel: Wheel, space: str, lo: int, hi: int, progress, label: str, scores: np.ndarray, read: np.ndarray, start: int = 0) -> None:
    """The batches lo..hi of a space read on one page and wheel, into scores / read (indexed from batch lo's first machine)."""
    layout = space_layout(space)
    base = layout[lo][0]
    for k in range(lo + start, hi):
        batch = space_batches(space)[k]
        members = list(space_members(space, batch.geometry))
        total, explained = reader.run(page, wheel, batch, members)
        at = layout[k][0] - base
        scores[at : at + len(members)] = total
        read[at : at + len(members)] = explained.mean(1)
        progress.advance(1, f"{label} {k - lo + 1}/{hi - lo}")


def language_top(reader: Reader, page, wheel: Wheel, space: str, lo: int, scores: np.ndarray, top: int = gr.LANG_TOP) -> list[list]:
    """For the shard's machines with the best Latin score: [machine index, best language, its score, Latin score]."""
    model, names = reader.languages()
    base = space_layout(space)[lo][0]
    out = []
    for at in np.argsort(-scores)[:top]:
        machine = machine_at(space, base + int(at))
        values, _ = reader.run(page, wheel, machine.batch, [machine.member] * len(names), model)
        best = int(values.argmax())
        out.append([base + int(at), names[best], round(float(values[best]), 2), round(float(scores[at]), 2)])
    return out


def null_wheel(family: str, page, real: Wheel, k: int) -> tuple[object, Wheel]:
    null_page, table = gr.null_draw(family, page, real.table, k)
    return null_page, real if table is real.table else Wheel(table)


def control_box() -> control.Control:
    return control.Control("geo_readback2", RULE, measure, seed=SEED, script=__file__)


def encode(values: np.ndarray, dtype=np.float32) -> str:
    return gr.base64.b64encode(np.asarray(values).astype(dtype).tobytes()).decode()


def decode_array(text: str, dtype=np.float32) -> np.ndarray:
    return np.frombuffer(gr.base64.b64decode(text), dtype=dtype).astype(np.float64)


def load(path: Path | None, registration: str) -> dict | None:
    """A checkpoint this job already wrote (a resumed job): only under the same registration."""
    if path is None or not path.exists():
        return None
    record = json.loads(path.read_text())
    return record if record.get("registration") == registration else None


def run(args: argparse.Namespace) -> None:
    """
    A pool piece: some searches of one text of one space over a shard of its batches; every search's scores
    (float32) and read shares (0-255) into the checkpoint, with the shard's best machines under every language.
    """
    page = gr.Page.of_f66r()
    box = control_box()
    print(box.header(sources.banner(*page.provenance)))
    world = gr.World.build()
    text, _ = make_text(args.text, args.space, page, world)
    lo, hi = shard_range(args.space, args.shard, args.shards, args.limit)
    layout = space_layout(args.space)
    size = (layout[hi - 1][0] + layout[hi - 1][1]) - layout[lo][0]
    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, box.sha) or {"space": args.space, "text": args.text, "shard": args.shard, "shards": args.shards, "limit": args.limit, "registration": box.sha, "searches": {}}
    state: dict[str, dict] = {}
    for name, got in record["searches"].items():
        state[name] = {"scores": decode_array(got["scores"]), "read": decode_array(got["read"], np.uint8) / 255, "done": got["done"], "seconds": got["seconds"], "languages": got.get("languages")}

    def checkpoint() -> None:
        record["searches"] = {name: {"scores": encode(s["scores"]), "read": encode(np.round(s["read"] * 255), np.uint8), "done": s["done"], "seconds": s["seconds"], "languages": s["languages"]} for name, s in state.items()}
        if path is not None:
            gr.save(path, record, push=args.job is not None)

    done = sum(s["done"] for s in state.values() if s["done"] <= hi - lo)
    progress = report.Progress(report.job_name(path), total=len(args.searches) * (hi - lo), part=args.space, unit="batch", done=done, checkpoint=checkpoint)
    reader = Reader(world, args.tol)
    real = Wheel(world.real)
    for search_name in args.searches:
        s = state.setdefault(search_name, {"scores": np.full(size, np.nan), "read": np.zeros(size), "done": 0, "seconds": 0.0, "languages": None})
        if s["languages"] is not None:
            continue
        family, _, draw = search_name.partition(":")
        unit, wheel = (text, real) if family == "real" else null_wheel(family, text, real, int(draw))
        started = time.time()
        while s["done"] < hi - lo:
            search(reader, unit, wheel, args.space, lo, lo + s["done"] + 1, progress, f"{args.text} {search_name}", s["scores"], s["read"], start=s["done"])
            s["done"] += 1
            s["seconds"] += time.time() - started
            started = time.time()
        s["languages"] = language_top(reader, unit, wheel, args.space, lo, s["scores"])
        s["seconds"] += time.time() - started
        best = int(np.nanargmax(s["scores"]))
        print(f"{search_name}: best {s['scores'][best]:.1f} ({machine_at(args.space, layout[lo][0] + best).describe()}), {s['seconds']:.0f} s", flush=True)
        progress.put(f"{search_name} done", force=True)
    record["finished"] = True
    progress.finish()
    checkpoint()


POWER_CLASS_KEYS = ("geometry", "output", "e16", "trigger", "ivalue", "step", "unit")


def power_class(batch: Batch) -> tuple:
    """The class the power is told for: everything but the shape and the piece (drawn at random per plant)."""
    return tuple(getattr(batch, key) for key in POWER_CLASS_KEYS)


@functools.cache
def power_classes(space: str) -> tuple[tuple, ...]:
    return tuple(dict.fromkeys(power_class(b) for b in space_batches(space)))


def power(args: argparse.Namespace) -> None:
    """
    The cheap power plants of a slice of classes: per class POWER_REPLICATES plants, each written by a machine of the
    class (shape, piece and key drawn) in the manuscript's shape, its own Latin and column; only that machine read
    on the real wheel and the 10 dealt wheels of the full plants; its excess over their mean, its read back.
    """
    page = gr.Page.of_f66r()
    box = control_box()
    print(box.header(sources.banner(*page.provenance)))
    world = gr.World.build()
    classes = power_classes(args.space)
    lo, hi = len(classes) * args.shard // args.shards, len(classes) * (args.shard + 1) // args.shards
    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, box.sha) or {"space": args.space, "mode": "power", "shard": args.shard, "shards": args.shards, "registration": box.sha, "plants": []}

    def checkpoint() -> None:
        if path is not None:
            gr.save(path, record, push=args.job is not None)

    todo = [(c, r) for c in range(lo, hi) for r in range(POWER_REPLICATES)]
    progress = report.Progress(report.job_name(path), total=len(todo), part="power", unit="plant", done=len(record["plants"]), checkpoint=checkpoint)
    reader = Reader(world, args.tol)
    real = Wheel(world.real)
    nulls = [Wheel(gr.null_draw("wheel", page, world.real, k)[1]) for k in range(1, PLANT_DRAWS[0][1] + 1)]
    for c, r in todo[len(record["plants"]) :]:
        rng = random.Random(f"{SEED} power {args.space} {c} {r}")
        members = [b for b in space_batches(args.space) if power_class(b) == classes[c]]
        batch = rng.choice(members)
        member = rng.choice(space_members(args.space, batch.geometry))
        machine = Machine(batch, member)
        text, truth = plant(page, world, machine, rng, skip=2000 + 9000 * (r + 1) + 37 * c)
        started = time.time()
        own, explained = reader.run(text, real, batch, [member])
        null = [reader.run(text, wheel, batch, [member])[0][0] for wheel in nulls]
        back = gr.letters_back(decode(text, reader, real, machine), truth.plain)
        record["plants"].append({"class": c, "replicate": r, "machine": machine_index(args.space, machine), "excess": float(own[0] - np.mean(null)), "score": float(own[0]), "null sd": float(np.std(null, ddof=1)), "read": float(explained[0].mean()), "read back": back, "seconds": round(time.time() - started, 1)})
        for wheel in nulls:
            wheel.spans.clear()
        progress.advance(1, f"class {c + 1}/{len(classes)}")
    record["finished"] = True
    progress.finish()
    checkpoint()
    print(f"{len(record['plants'])} power plants, classes {lo}..{hi - 1} of {len(classes)}; median excess {np.median([p['excess'] for p in record['plants']]):.1f} bits")


class FixedPage:
    """A page with no sign in it (wheel_e_inverse.Fixed): the beak set to sigma at the first word, lines of ten words."""

    def __init__(self, sigma: int, origin: int, size: int) -> None:
        self.sigma, self.origin, self.size = sigma, origin, size
        self.line_start = list(range(0, size, 10))

    def events(self, table, member) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        reset = np.full(self.size, -1)
        reset[0] = self.sigma
        return reset, np.zeros(self.size, dtype=np.int64), np.full(self.size, self.origin, dtype=np.int64)


@functools.cache
def sieve_writers(space: str) -> tuple[tuple[Batch, int], ...]:
    return tuple((batch, direction) for batch in space_batches(space) for direction in gr.DIRECTIONS)


def sieve(args: argparse.Namespace) -> None:
    """
    The sieve, a listing (never a cut), for a slice of the writers (batch x direction; key line place next, origin
    0): sigma_e and sigma_i given the skeleton / the word (wheel_e_inverse, the measure of I219 / I220) over the 68
    beak settings, a setting a page of SIEVE_WORDS words of its own Latin; and the edge of I214, I(last unit; first
    unit of the next word) over the first EDGE_PAIRS pairs.
    """
    import wheel_e_inverse as wei

    box = control_box()
    print(box.header("sieve: wheel_e_inverse's measure (e_state_mark / i_state_mark / f66r_column_e), beak grid at origin 0"))
    world = gr.World.build()
    writers = sieve_writers(args.space)
    lo, hi = len(writers) * args.shard // args.shards, len(writers) * (args.shard + 1) // args.shards
    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, box.sha) or {"space": args.space, "mode": "sieve", "shard": args.shard, "shards": args.shards, "registration": box.sha, "writers": []}

    def checkpoint() -> None:
        if path is not None:
            gr.save(path, record, push=args.job is not None)

    progress = report.Progress(report.job_name(path), total=hi - lo, part="sieve", unit="writer", done=len(record["writers"]), checkpoint=checkpoint)
    letters = SIEVE_WORDS * 6
    stream = wei.latin_stream(NPOS * letters)
    lengths_all = wei.hand_lengths()
    wheel = Wheel(world.real)
    for w in range(lo + len(record["writers"]), hi):
        batch, direction = writers[w]
        machine = Machine(batch, Member("line", "place", "next", direction, 0))
        pages, units = {}, {}
        for sigma in range(NPOS):
            chunk = [(letter,) for letter in stream[sigma * letters : (sigma + 1) * letters]]
            at = (sigma * SIEVE_WORDS) % (len(lengths_all) - SIEVE_WORDS)
            fixed = FixedPage(sigma, 0, SIEVE_WORDS)
            if batch.unit == "verbose":
                words = write(fixed, wheel, machine, chunk[:SIEVE_WORDS])
            else:
                words = write(fixed, wheel, machine, chunk, lengths=lengths_all[at : at + SIEVE_WORDS])
            units[sigma] = words
            pages[sigma] = ["".join(word) for word in words]
        sigmas = wei.grid_sigmas(pages)
        pairs = [(a[-1], b[0]) for words in units.values() for a, b in zip(words, words[1:]) if a and b][:EDGE_PAIRS]
        record["writers"].append({"writer": w, "e": sigmas["e"], "i": sigmas["i"], "e raw": sigmas["e raw"], "i raw": sigmas["i raw"], "edge": gr.pair_information(pairs)})
        progress.advance(1, batch.describe())
    record["finished"] = True
    progress.finish()
    checkpoint()


class FreeStart(gr.Page):
    """A page whose signs set nothing: the beak starts anywhere and only the machine moves it (f76r.3)."""

    def events(self, table, member) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        return np.full(self.size, -1), np.zeros(self.size, dtype=np.int64), np.zeros(self.size, dtype=np.int64)


def beside(args: argparse.Namespace) -> None:
    """
    f76r.3 qokeey qokey qokeed okedy (ZL) written exactly (no foreign units, no slips, the beak starting anywhere,
    any letters): the batches x directions of each space that can, on the real wheel and on BESIDE_DRAWS dealt
    wheels. A listing beside the verdict; its checkpoint carries `finished`.
    """
    box = control_box()
    print(box.header("beside: f76r.3 written exactly"))
    world = gr.World.build()
    base = gr.f76r3_page()
    page = FreeStart(base.lines, base.line_row, base.row_sign, base.blocks)
    exact = Reader(world, foreign=0.0)
    uniform = Model(np.full(NPLACE, 1 / NPLACE, dtype=np.float32), np.full((NPLACE, NPLACE), 1 / NPLACE, dtype=np.float32), ((1, 1.0),))
    wheels = [Wheel(world.real)] + [Wheel(world.real.shuffled(random.Random(SEED + 7000 + k), f"null{k}")) for k in range(1, args.nulls + 1)]
    path = Path(args.checkpoint) if args.checkpoint else None
    record = {"mode": "beside", "registration": box.sha, "spaces": {}}
    total = sum(batch_limit(space, args.limit) for space in SPACES) * len(wheels)
    progress = report.Progress(report.job_name(path), total=total, part="beside", unit="batch")
    for space in SPACES:
        counts, real_hits = [], []
        for k, wheel in enumerate(wheels):
            hits = []
            for batch in space_batches(space)[: batch_limit(space, args.limit)]:
                members = [Member("line", "place", "next", d, 0) for d in gr.DIRECTIONS]
                values, _ = exact.run(page, wheel, batch, members, uniform, slips=False, free=True)
                hits += [f"{batch.describe()} {'cw' if d == 1 else 'ccw'}" for d, v in zip(gr.DIRECTIONS, values) if np.isfinite(v)]
                progress.advance(1, f"{space} wheel {k}")
            wheel.spans.clear()
            counts.append(len(hits))
            if k == 0:
                real_hits = hits
        record["spaces"][space] = {"real": counts[0], "dealt": counts[1:], "machines": real_hits[:200]}
        print(f"{space}: f76r.3 written exactly by {counts[0]} of {2 * batch_limit(space, args.limit)} batches x directions on the real wheel; dealt wheels {sorted(counts[1:])}", flush=True)
        for line in real_hits[:20]:
            print(f"  {line}")
    record["finished"] = True
    progress.finish()
    if path is not None:
        gr.save(path, record, push=args.job is not None)


MEANING = """\
(a) a machine above Timm's floor + 50 bits AND above the maximum of every null family (signs, wheel, lines) = a
    candidate reading: it goes to the labels (the second witness) and f66r is printed decoded, line by line, for
    the eyes;
(b) nothing above the floor where the power is >= 0.8 = "no" for those combinations (the classes listed as 'no');
(c) nothing above the floor where the power is < 0.8 = below resolution for those combinations (not 'no')."""

PREDICTION = """\
the full plants (F 0.1, 4 % slips, their own column, the manuscript's shape) far above their 10 dealt wheels, the
  best machine of each its batch but for the unit (the unit is a nested model), read back 0.2-0.5 of the letters;
  plantA2 (both output rings fixed against the row: the state only picks the quarter) the weakest;
Timm (two seeds) at the null: margin share <= 0.05 (its margin is the floor, the larger of the two);
power per class (everything but shape and piece, which are drawn): high for step none / quarter and the word
  steps, lower for the steps per letter, lowest for the fixed frames (T4, and ring 3 under T23 / T234 / T3's ring 1)
  and the alternations under them; verbose under resolution where it was in wave 1;
2b: e / bench from place 16 adds e the plant needs and the manuscript has; the reading of e as an arrow leaves the
  text as wave 1 wrote it but shifts the beak, so its power is wave 1's;
f66r: mine, as in wave 1, inside the nulls in both spaces (excess < 0): "no" for the classes with power >= 0.8,
  below resolution elsewhere; the sieve: some machines in the band of sigma_e (step none / quarter, pieces cut
  in half), sigma_i in the band only with the i count from the state (2b, i:state), the edge >= 0.15 only with
  steps that carry the beak across the word."""

RULE = control.Rule(
    holds="above floor > 0",
    checks=(
        control.Check("plants above the dealt wheels", ("plantA1", "plantA2", "plantA3", "plantB1", "plantB2", "plantB3", "plantB4"), "excess > 0", "every"),
        control.Check("best machine is the plant's batch but for the unit", ("plantA1", "plantA2", "plantA3", "plantB1", "plantB2", "plantB3", "plantB4"), "same but unit >= 1", "every"),
        control.Check("plants read back", ("plantA1", "plantA2", "plantA3", "plantB1", "plantB2", "plantB3", "plantB4"), "read back >= 0.15", "every"),
        control.Check("timm at the null", ("timm 2a", "timm2 2a", "timm 2b", "timm2 2b"), "margin share <= 0.05", "every"),
    ),
    power=None,
    show=("G", "excess", "above floor", "rank", "true rank", "true gap", "same but unit", "read back", "read", "margin share"),
    prediction=MEANING + "\n" + PREDICTION + f"\nPer class (registered here): power = the share of its {POWER_REPLICATES} power plants whose own machine's excess\n  over 10 dealt wheels clears T + floor + {MARGIN:.0f} bits, T = the largest null G of the manuscript's three families and\n  of the space's full plants; a class is 'no' when f66r is not (a) and its power >= {POWER_LINE}, else 'below resolution'.",
    changes="none (first registration of wave 2)",
)


def statistic(real: np.ndarray, nulls: np.ndarray) -> dict[str, float]:
    """gr.statistic with sums instead of copies: excess over the draws' mean, G, the leave-one-out null G of every draw."""
    n = len(nulls)
    total = nulls.sum(0, dtype=np.float64)
    excess = real - total / n
    out = {"G": float(excess.max()), "best": int(excess.argmax())}
    if n < 3:
        return out | {"null G max": math.nan, "margin": math.nan, "rank": math.nan, "null G": []}
    null_g = np.array([float((nulls[i] - (total - nulls[i]) / (n - 1)).max()) for i in range(n)])
    return out | {"null G max": float(null_g.max()), "margin": float(out["G"] - null_g.max()), "rank": int((null_g >= out["G"]).sum()) + 1, "null G": null_g.tolist()}


def measure(data, rng: random.Random) -> dict[str, object]:
    """
    Per null family the statistic; excess = the smallest margin; above floor = excess - floor - MARGIN; for a plant
    whether the best machine is its batch but for the unit, its machine's rank and gap, and how much reads back.
    """
    found, truth, floor, space, read_back = data
    real = found["real"]
    out: dict[str, object] = {}
    margins, ranks = [], []
    for family in [f for f in FAMILIES if f in found]:
        stats = statistic(real, found[family])
        out[f"G {family}"] = stats["G"]
        out[f"null G max {family}"] = stats["null G max"]
        margins.append(stats["margin"])
        ranks.append(stats["rank"])
    wheel = real - found["wheel"].mean(0)
    best = int(wheel.argmax())
    excess = float(min(margins))
    out |= {"G": float(wheel.max()), "excess": excess, "above floor": excess - floor - MARGIN, "rank": max(ranks), "best": machine_at(space, best).describe(), "read": float(found["read"][best]), "margin share": excess / float(wheel.max()) if wheel.max() else math.nan}
    if truth is not None:
        k = machine_index(space, truth)
        best_machine = machine_at(space, best)
        out["same but unit"] = int(best_machine.batch == dataclasses.replace(truth.batch, unit=best_machine.batch.unit))
        out["true rank"] = int((wheel > wheel[k]).sum()) + 1
        out["true gap"] = float(wheel.max() - wheel[k])
        out["read back"] = read_back
    return out


def batch_limit(space: str, limit: int) -> int:
    return min(limit, len(space_batches(space))) if limit else len(space_batches(space))


def used_size(space: str, limit: int) -> int:
    start, n = space_layout(space)[batch_limit(space, limit) - 1]
    return start + n


def index_files(paths: list[str]) -> tuple[dict, dict, dict, dict | None]:
    """The checkpoints by kind: searches {(space, text): {search: {shard: path}}}, power and sieve records, beside."""
    searches: dict = {}
    power_records: dict = {space: [] for space in SPACES}
    sieve_records: dict = {space: [] for space in SPACES}
    beside_record = None
    sha = control_box().sha
    for path in paths:
        record = json.loads(Path(path).read_text())
        if record.get("registration") != sha:
            raise ValueError(f"{path}: registered under another rule ({str(record.get('registration'))[:12]})")
        if not record.get("finished"):
            raise ValueError(f"{path}: not finished")
        mode = record.get("mode", "run")
        if mode == "power":
            power_records[record["space"]] += record["plants"]
        elif mode == "sieve":
            sieve_records[record["space"]] += record["writers"]
        elif mode == "beside":
            beside_record = record
        else:
            for search in record["searches"]:
                searches.setdefault((record["space"], record["text"]), {}).setdefault(search, {})[(record["shard"], record["shards"], record.get("limit", 0))] = path
    return searches, power_records, sieve_records, beside_record


def assemble(space: str, text: str, by_search: dict, limit: int) -> dict | None:
    """One text's searches as whole vectors (real, every family's draws), from its shards; None when one is missing."""
    size = used_size(space, limit)
    layout = space_layout(space)
    found: dict = {}
    draws: dict[str, list] = {}
    languages: dict[str, list] = {}
    files: dict[str, dict] = {}
    for search, shards in by_search.items():
        vector = np.full(size, np.nan, dtype=np.float32)
        read = np.zeros(size, dtype=np.float32) if search == "real" else None
        top: list = []
        for (shard, shards_n, lim), path in shards.items():
            if lim != limit:
                continue
            got = files.setdefault(path, json.loads(Path(path).read_text()))["searches"][search]
            lo, hi = shard_range(space, shard, shards_n, limit)
            start = layout[lo][0]
            values = decode_array(got["scores"])
            vector[start : start + len(values)] = values
            if read is not None:
                read[start : start + len(values)] = decode_array(got["read"], np.uint8) / 255
            top += got.get("languages") or []
        files.clear()
        if np.isnan(vector).any():
            print(f"  {space} {text} {search}: {int(np.isnan(vector).sum())} machines missing (shards absent)")
            return None
        family, _, draw = search.partition(":")
        if family == "real":
            found["real"], found["read"] = vector.astype(np.float64), read
        else:
            draws.setdefault(family, []).append((int(draw), vector))
        languages[search] = sorted(top, key=lambda row: -row[3])[: gr.LANG_TOP]
    if "real" not in found:
        return None
    for family, got in draws.items():
        found[family] = np.array([v for _, v in sorted(got, key=lambda x: x[0])])
    found["languages"] = languages
    return found


def merge(args: argparse.Namespace) -> None:
    """The verdict from the checkpoints: controls (Timm, plants, power, sieve) and, when present, f66r."""
    page = gr.Page.of_f66r()
    box = control_box()
    searches, power_records, sieve_records, beside_record = index_files(args.files)
    print(box.header(sources.banner(*page.provenance) + f"\nwave 2 checkpoints: {len(args.files)} files; machines 2a {space_size('2a')}, 2b {space_size('2b')}; floor margin {MARGIN} bits; limit {args.limit or 'none'}"))
    print(MEANING + "\n")
    world = gr.World.build()
    reader = Reader(world, args.tol)
    real = Wheel(world.real)
    verdict_rows = {}
    for space in SPACES:
        print(f"\n{'=' * 30} SPACE {space}: {len(space_batches(space))} batches, {space_size(space)} machines {'=' * 30}")
        print(describe_space(space))
        floor, null_max = math.nan, []
        for name in TIMMS:
            found = assemble(space, name, searches.get((space, name), {}), args.limit)
            if found is None:
                continue
            row = box.candidate(f"{name} {space}", name, (found, None, 0.0, space, None))
            floor = row.values["excess"] if math.isnan(floor) else max(floor, row.values["excess"])
            print(f"{space} {name}: " + ", ".join(f"{k} {gr.fmt(v)}" for k, v in row.values.items()))
        print(f"{space} floor = the larger Timm margin over the dealt wheels: {floor:+.1f} bits")
        floor_used = 0.0 if math.isnan(floor) else floor
        for name, machine in PLANTS[space].items():
            found = assemble(space, name, searches.get((space, name), {}), args.limit)
            if found is None:
                continue
            text, truth = make_text(name, space, page, world)
            back = gr.letters_back(decode(text, reader, real, machine), truth.plain)
            row = box.candidate(name, name, (found, machine, floor_used, space, back))
            null_max.append(row.values["null G max wheel"])
            print(f"\n{space} {name} (true machine: {machine.describe()}): " + ", ".join(f"{k} {gr.fmt(v)}" for k, v in row.values.items()))
            print(top_table(found, space, machine))
        found = assemble(space, "manuscript", searches.get((space, "manuscript"), {}), args.limit)
        manuscript_holds = None
        if found is not None:
            row = box.manuscript(f"f66r {space}", (found, None, floor_used, space, None))
            verdict_rows[space] = row
            null_max += [row.values[f"null G max {f}"] for f in FAMILIES if f"null G max {f}" in row.values]
            manuscript_holds = row.values["above floor"] > 0
            print(f"\n{space} f66r: " + ", ".join(f"{k} {gr.fmt(v)}" for k, v in row.values.items()))
            print(top_table(found, space, None))
            print(languages_report(found, space))
        threshold = (max(null_max) if null_max else math.nan) + floor_used + MARGIN
        print(power_report(space, power_records[space], threshold, manuscript_holds))
        sieve_table = sieve_report(space, sieve_records[space], found)
        print(sieve_table)
        if found is not None:
            if manuscript_holds:
                print(f"\n!! {space}: (a) a candidate reading: f66r decoded below; next the labels (the second witness)")
            print(reading_report(found, space, page, reader, real, {r["writer"]: r for r in sieve_records[space]}))
    if beside_record is not None:
        for space, got in beside_record["spaces"].items():
            print(f"\nf76r.3 {space}: written exactly by {got['real']} batches x directions on the real wheel; dealt wheels {sorted(got['dealt'])}")
            for line in got["machines"][:10]:
                print(f"  {line}")
    print(box.report())


def describe_space(space: str) -> str:
    merged = [f"{b.geometry} out {b.output} also {'/'.join(v[1:])}" for b, v in equivalents(space).items() if len(v) > 1]
    geometries = "; ".join(f"{g}: {GEOMETRIES[g].layouts}" for g in SPACE_GEOMETRIES[space])
    return f"geometries ({geometries})\nmerged as identical: {', '.join(sorted(set(merged))) or 'none'}"


def top_table(found: dict, space: str, truth: Machine | None, n: int = 10) -> str:
    families = [f for f in FAMILIES if f in found and len(found[f]) >= 2]
    excess = {f: found["real"] - found[f].mean(0) for f in families}
    order = list(np.argsort(-excess["wheel"])[:n])
    if truth is not None and machine_index(space, truth) not in order:
        order.append(machine_index(space, truth))
    lines = ["  excess over the mean of the draws, bits:", "  " + " ".join(f"{f:>8}" for f in families) + f" {'read':>5} {'log2 LR':>9}  machine"]
    for k in order:
        mark = "  <- true" if truth is not None and machine_at(space, k) == truth else ""
        lines.append("  " + " ".join(f"{excess[f][k]:8.1f}" for f in families) + f" {found['read'][k]:5.2f} {found['real'][k]:9.1f}  {machine_at(space, k).describe()}{mark}")
    return "\n".join(lines)


def languages_report(found: dict, space: str) -> str:
    """The largest gain of a language over Latin among the LANG_TOP machines with the best Latin score: real against every draw."""
    def best(rows: list) -> list:
        return max(rows, key=lambda r: r[2] - r[3]) if rows else [0, "-", math.nan, math.nan]

    got = found["languages"]
    real = best(got["real"])
    lines = [f"  languages (gain of the best language over Latin, best of {gr.LANG_TOP} machines): real {real[1]} {real[2] - real[3]:+.1f} bits on {machine_at(space, real[0]).describe()}"]
    for family in [f for f in FAMILIES if f in found]:
        values = [best(rows)[2] - best(rows)[3] for search, rows in got.items() if search.startswith(family + ":")]
        if values:
            lines.append(f"    {family}: real above {sum(v < real[2] - real[3] for v in values)} of {len(values)} draws; their largest gain {max(values):+.1f}")
    return "\n".join(lines)


def power_report(space: str, plants: list[dict], threshold: float, holds: bool | None) -> str:
    """
    Power per class = the share of its power plants above the threshold; the class's word: 'no' (f66r not (a), power
    >= POWER_LINE), 'below resolution', or 'candidate' (f66r is (a)). Rows: geometry x output x mechanism; columns:
    unit x step.
    """
    classes = power_classes(space)
    if not plants:
        return f"\npower {space}: no power checkpoints"
    by_class: dict[int, list[float]] = {}
    for p in plants:
        by_class.setdefault(p["class"], []).append(p["excess"])
    power_of = {c: float(np.mean(np.array(v) > threshold)) for c, v in by_class.items()}
    rows = list(dict.fromkeys(c[:5] for c in classes))
    columns = [(unit, step) for unit in gr.UNITS_IN for step in gr.STEPS]
    lines = [f"\nPOWER {space}: {len(plants)} power plants over {len(by_class)} of {len(classes)} classes; threshold = T + floor + {MARGIN:.0f} = {threshold:.1f} bits (power = share of a class's plants whose machine clears it)"]
    lines.append("  " + f"{'geometry out mechanism':34}" + " ".join(f"{(u[0] + ':' + s)[:7]:>7}" for u, s in columns))
    word_counts = Counter()
    no_list = []
    for key in rows:
        cells = []
        for unit, step in columns:
            c = classes.index(key + (step, unit)) if key + (step, unit) in classes else None
            if c is None or c not in power_of:
                cells.append(f"{'-':>7}")
                continue
            value = power_of[c]
            word = "candidate" if holds else "no" if holds is not None and value >= POWER_LINE else "below" if holds is not None else "?"
            word_counts[word] += 1
            if word == "no":
                no_list.append(key + (step, unit))
            cells.append(f"{value:6.1f}{'*' if word == 'no' else ' '}")
        geometry, output, e16, trigger, ivalue = key
        label = f"{geometry} {output}" + ("" if e16 == "none" and ivalue == "drawn" else f" {e16}@{trigger} i:{ivalue}")
        lines.append("  " + f"{label:34}" + " ".join(cells))
    lines.append(f"  * = 'no' (f66r not (a), power >= {POWER_LINE}); classes: " + ", ".join(f"{w} {n}" for w, n in word_counts.items()))
    shapes = Counter()
    hits = Counter()
    for p in plants:
        batch = machine_at(space, p["machine"]).batch
        shapes[(batch.shape, batch.piece)] += 1
        hits[(batch.shape, batch.piece)] += p["excess"] > threshold
    lines.append("  by shape x piece (drawn per plant): " + ", ".join(f"{s} {pc} {hits[(s, pc)] / n:.2f} of {n}" for (s, pc), n in sorted(shapes.items())))
    lines.append(f"  read back of the power plants: median {np.median([p['read back'] for p in plants]):.2f}; seconds a plant median {np.median([p['seconds'] for p in plants]):.0f}")
    if holds is not None:
        lines.append(f"  'no' holds for {len(no_list)} of {len(classes)} classes (geometry output mechanism step unit, shape and piece any); every other class is below resolution")
    return "\n".join(lines)


def sieve_report(space: str, writers: list[dict], found: dict | None) -> str:
    """sigma_e, sigma_i (given skeleton / word) and the edge of every writer against hands 2 and 3 (bands 0.5-2 x)."""
    if not writers:
        return f"\nsieve {space}: no sieve checkpoints"
    import wheel_e_inverse as wei

    hands = {h: wei.manuscript_sigmas(wei.manuscript_tokens(h)) for h in wei.HANDS}
    table = sieve_writers(space)

    def band(value: float, key: str) -> bool:
        return all(wei.in_band(value, hands[h][key]) == "in" for h in wei.HANDS)

    e = [band(w["e"], "e") for w in writers]
    i = [band(w["i"], "i") for w in writers]
    edge = [w["edge"] >= EDGE_FLOOR for w in writers]
    lines = [f"\nSIEVE {space} (a listing, never a cut): {len(writers)} of {len(table)} writers (batch x direction, key line place next, origin 0)",
             f"  hands 2 / 3: sigma_e {hands['2']['e']:.3f} / {hands['3']['e']:.3f}, sigma_i {hands['2']['i']:.3f} / {hands['3']['i']:.3f}; band 0.5-2 x both hands; edge >= {EDGE_FLOOR} bit (I214)",
             f"  in the band for e: {sum(e)}; for i: {sum(i)}; for e AND i: {sum(a and b for a, b in zip(e, i))}; edge >= {EDGE_FLOOR}: {sum(edge)}; all three: {sum(a and b and c for a, b, c in zip(e, i, edge))}"]
    groups: dict[tuple, list] = {}
    for w, ok_e, ok_i, ok_edge in zip(writers, e, i, edge):
        batch = table[w["writer"]][0]
        groups.setdefault((batch.geometry, batch.output, batch.e16, batch.trigger, batch.ivalue), []).append((ok_e, ok_i, ok_edge, w))
    lines.append(f"  {'geometry out mechanism':34} {'n':>5} {'e':>5} {'i':>5} {'e+i':>5} {'edge':>5} {'all':>5} {'sigma_e med':>11} {'sigma_i med':>11} {'edge med':>8}")
    for (geometry, output, e16, trigger, ivalue), got in sorted(groups.items()):
        label = f"{geometry} {output}" + ("" if e16 == "none" and ivalue == "drawn" else f" {e16}@{trigger} i:{ivalue}")
        lines.append(f"  {label:34} {len(got):5d} {sum(g[0] for g in got):5d} {sum(g[1] for g in got):5d} {sum(g[0] and g[1] for g in got):5d} {sum(g[2] for g in got):5d} {sum(g[0] and g[1] and g[2] for g in got):5d} {np.nanmedian([g[3]['e'] for g in got]):11.3f} {np.nanmedian([g[3]['i'] for g in got]):11.3f} {np.nanmedian([g[3]['edge'] for g in got]):8.3f}")
    return "\n".join(lines)


def reading_report(found: dict, space: str, page: gr.Page, reader: Reader, real: Wheel, sieve_by_writer: dict) -> str:
    """
    For the eyes: the READ_TOP machines furthest above the dealt wheels, and the best machine of every null family's
    best draw, f66r decoded line by line in their best language of the 75: sign | word = classes; the sieve beside.
    """
    wheel = found["real"] - found["wheel"].mean(0)
    writer_of = {(b, d): k for k, (b, d) in enumerate(sieve_writers(space))}
    blocks = []
    for rank, k in enumerate(np.argsort(-wheel)[:READ_TOP], 1):
        machine = machine_at(space, int(k))
        sieve = sieve_by_writer.get(writer_of.get((machine.batch, machine.member.direction)))
        note = "" if sieve is None else f"; sigma_e {sieve['e']:.3f} sigma_i {sieve['i']:.3f} edge {sieve['edge']:.3f}"
        blocks.append(read_out(page, real, machine, reader, f"#{rank} excess {wheel[k]:.1f} bits{note}"))
    for family in [f for f in FAMILIES if f in found and len(found[f]) >= 3]:
        draws = found[family]
        total = draws.sum(0, dtype=np.float64)
        n = len(draws)
        g_values = [float((draws[i] - (total - draws[i]) / (n - 1)).max()) for i in range(n)]
        i = int(np.argmax(g_values))
        k = int(np.argmax(draws[i] - (total - draws[i]) / (n - 1)))
        null_page, null_wheel_ = null_wheel(family, page, real, i + 1)
        blocks.append(read_out(null_page, null_wheel_, machine_at(space, k), reader, f"null {family} draw {i + 1} (its G {g_values[i]:.1f})"))
    return f"\nreading of f66r {space} for the eyes (sign | word = classes read; ? a slip):\n" + "\n".join(blocks)


def read_out(page, wheel: Wheel, machine: Machine, reader: Reader, label: str) -> str:
    model, names = reader.languages()
    values, _ = reader.run(page, wheel, machine.batch, [machine.member] * len(names), model)
    best = int(values.argmax())
    lm = gr.SimpleModel(np.log2(model.unigram[best]), np.log2(model.bigram[best]))
    decoded = decode(page, reader, wheel, machine, lm)
    out = [f"  {label}: {machine.describe()}; best language {names[best]} ({values.max():.1f}, Latin {values[names.index('latin')]:.1f})"]
    at = 0
    for line, row in zip(page.lines, page.line_row):
        words = []
        for word in line:
            read = decoded[at]
            shown = "?" if read is None else "".join(gr.LETTERS17[x] for x in ((read,) if isinstance(read, int) else read))
            words.append(f"{''.join(gr.Page.canonical(word))}={shown}")
            at += 1
        out.append(f"    {page.row_sign[row]:>5} | " + " ".join(words))
    return "\n".join(out)


SHARDS = {"2a": 6, "2b": 2}
POWER_SHARDS = {"2a": 20, "2b": 24}
SIEVE_SHARDS = {"2a": 10, "2b": 14}


def jobs(args: argparse.Namespace) -> None:
    """
    Two job files (not queued): first the controls of both spaces (Timm x 2, the full plants, each against 10 dealt
    wheels; the power plants; the sieve), then f66r with its three null families x 20 and `beside`.
    """
    controls, manuscript = [], []
    for space in SPACES:
        for text in texts_of(space):
            target = manuscript if text == "manuscript" else controls
            searches = ["real"] + [f"{family}:{k}" for family, draws in draws_of(text) for k in range(1, draws + 1)]
            for search in searches:
                for shard in range(SHARDS[space]):
                    tag = search.replace(":", "")
                    target.append(f"geo_readback2: run --space {space} --text {text} --searches {search} --shard {shard} --shards {SHARDS[space]} --job geo_readback2_{space}_{text}_{tag}_{shard:02d}")
        for shard in range(POWER_SHARDS[space]):
            controls.append(f"geo_readback2: power --space {space} --shard {shard} --shards {POWER_SHARDS[space]} --job geo_readback2_{space}_power_{shard:02d}")
        for shard in range(SIEVE_SHARDS[space]):
            controls.append(f"geo_readback2: sieve --space {space} --shard {shard} --shards {SIEVE_SHARDS[space]} --job geo_readback2_{space}_sieve_{shard:02d}")
    manuscript.append("geo_readback2: beside --job geo_readback2_beside")
    for path, lines in ((args.out, controls), (args.out_manuscript, manuscript)):
        Path(path).write_text("\n".join(lines) + "\n")
        print(f"{len(lines)} jobs -> {path}")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mode", choices=("run", "power", "sieve", "beside", "merge", "jobs"))
    p.add_argument("files", nargs="*", help="merge: the checkpoints")
    p.add_argument("--space", choices=SPACES, default="2a")
    p.add_argument("--text", default="manuscript")
    p.add_argument("--searches", nargs="+", default=["real"], help="run: real, signs:K, wheel:K, lines:K")
    p.add_argument("--shard", type=int, default=0)
    p.add_argument("--shards", type=int, default=1)
    p.add_argument("--limit", type=int, default=0, help="run / merge: the first LIMIT batches of a space only (0: all)")
    p.add_argument("--nulls", type=int, default=10, help="beside: dealt wheels")
    p.add_argument("--tol", type=float, default=gr.TOL)
    p.add_argument("--checkpoint", default=None)
    p.add_argument("--job", default=None)
    p.add_argument("--out", default="geo_readback2_controls_jobs.txt")
    p.add_argument("--out-manuscript", default="geo_readback2_manuscript_jobs.txt")
    args = p.parse_args()
    if args.mode == "run" and args.text not in texts_of(args.space):
        p.error(f"--text {args.text} is not a text of space {args.space}: {', '.join(texts_of(args.space))}")
    return args


def main() -> None:
    args = parse_args()
    {"run": run, "power": power, "sieve": sieve, "beside": beside, "merge": merge, "jobs": jobs}[args.mode](args)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
