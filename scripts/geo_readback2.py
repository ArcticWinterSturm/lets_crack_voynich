"""
Geometric search with reading back, wave 2 on f66r (RemoteFox's theory, remotefox/remotefox_teorie.md): the axes
wave 1 (geo_readback, 5e41c79a, locked, imported here and not changed) left out. Does a machine of the wheel f57v,
its key read off the signs before the lines of his reading of f66r, read the page back into Latin above three
nulls, Timm's floor and 50 bits, and where the answer is nothing, could the test have seen it?

What it means (registered before anything is measured, printed on top of the merge):
  (a) a machine above its own Timm floor + 50 bits and above the maximum of every null family = a candidate reading: it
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
           1's 1|2|34, T3, T4, T23, T234; NONE = 1234, no state, is out: a static code book shows in statistics,
           RemoteFox 27 Oct); the pointer is ring 4's beak when ring 4 turns, else ring 3's, else ring 1's: T234,
           where ring 1's three beaks (308, the v of vs at 332, 195: r1beak) are each the pointer and the start
           (RemoteFox 27 Oct: other starting points); batches that cannot tell two geometries apart are merged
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
Input     (2aq4, 28 Oct; RemoteFox, TODO T120: the plain letter on the row of ring 2 or on ring 4, „spíš na 2“) the
          letter's sign in ring 4's alphabet (its 17 one-unit signs on 30 items in the order from the row's zero
          item, homophones every item of a sign), the item under ring 2's pointer or the first after it, the row's
          glyph in front; input 2 (every space before) bit for bit; static batches out; the distinction from input 2
          beside the power (CHANGES).
Measure   wave 1's (gr.with_foreign, the span tables, the forward pass): log2 P(page | machine) / P(page | book
          units) under a bigram model of Latin over the 17 classes, F 0.1 foreign units, 4 % slips; per null
          family the excess of every machine over its draws' mean (bits), G = the largest, the null G of every draw
          against the others; in the wheel family every machine's excess less its own floor F(m) = its largest
          excess on Timm's five seeds (the real wheel's vocabulary alone: the +601 probe, CHANGES); excess = the
          smallest margin over the families; above floor = excess - 50 (MARGIN). Merged in geo_readback2_floor.py
          (its own registration over these checkpoints); no glyph machine anywhere. 2aq (phases B2, C2): q is an
          act (RemoteFox 27 Oct), a word with q anchors the state where the line picks qokar (jump_target), its
          dealt wheels are those on which the batch picks qokar (DealtWheels; CHANGES).
Nulls     wave 1's (gr.null_draw): signs dealt among blocks, wheel items dealt within rings, lines dealt; f66r 3 x 20,
          plants and Timm the wheel x 10. Timm (self_citation on f66r's lines) with five seeds (Fable 16:37: one
          text was one point); the floor of a machine is its largest excess over them.
Control   box.control, registered before any measurement (two job files: the controls first). Full plants, each
          searched over the whole space with its 10 dealt wheels, in the manuscript's shape (Latin across the
          words, cut at f66r's word lengths, F 0.1, 4 % local slips, their own column of signs): PLANTS, every new
          axis value of a space in at least one of them, and every new value again in the power plants. Checks:
          above the dealt wheels, the best machine the plant's batch but for the unit (the unit is a nested
          model), read back >= 0.15, above their machines' floors + 50.
Power     per class (geometry x output x place 16 x trigger x i count x step x unit; shape, piece and key drawn per
          plant) POWER_REPLICATES power plants: a plant as above written by a machine of the class, only that
          machine read on the real wheel and the full plants' 10 dealt wheels; power = the share whose excess less
          the machine's Timm floor clears T + 50, T = the largest null G of f66r's three families, the space's full
          plants and Timm's seeds (a lower bound on detection: G is a maximum over machines). 'no' (power >= 0.8)
          is for a nearly complete cipher (F 0.1, 4 % slips); a partial cipher (F 0.3-0.8) is below resolution.
          2aq (phase A2): the power plants written and read under the anchor against the batch's conditioned dealt
          wheels (DealtWheels), the floor Timm's under the anchor: C2's measure (a lower bound where ruler plants
          are drawn: a ruler writes the thread's line).
Sieve     never a cut, a listing for every writer (batch x direction, key line place next, origin 0): sigma_e and
          sigma_i given the skeleton / the word (wheel_e_inverse, the measure of I219 / I220) over the 68 beak
          settings, a page of SIEVE_WORDS words each, against hands 2 and 3 (band 0.5-2 x); the edge of I214
          (I(last unit; first unit of the next word), >= 0.15 bit); how many writers hit both bands, the edge, all.
          f76r.3 written exactly (`beside`, start free, against dealt wheels).
Structure the winning machine's (e - F) on the full plants it did not write (Fable): above T + 50 on any = it reads
          structure, (a) falls to a candidate needing the labels and a reading for the eyes.
Parts     the batches grouped into blocks (shared tables) and dealt to parts by measured work (batch_cost: rows x
          the seconds a row costs by unit, shape, output and step, one thread, x86; longest first to the lightest
          part), so a part is ~20-30 min of one core; job names geo_readback2b_* (phase A Timm x 5 + power +
          sieve, phase B full plants, phase C f66r + beside).
Eyes      merge prints f66r line by line for the 20 machines furthest above the dealt wheels less their floor, and the best machine of
          every null family's best draw, in its best language of the 75 (sign | word = classes; ? a slip).
Not built the glyph piece (unreadable); the beak shape where the output ring and the reading beak turn together
          (one piece for every letter); the rule ring4 where ring 4 does not turn (T3, T234); the arrow on the
          beak's pass (it would loop); the pass under the word steps; graph and inscriptions of the centre as
          jump rules (wave 3); a second state for a third disc turned by the key (one turned disc a machine).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback2.py jobs   (phase A, merge, phase B, merge, phase C)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback2.py jobs3   (phase A2: the power of 2aq under the anchor)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback2.py run --space 2a --text plantA1 --searches real --shard 0 --shards 12 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback2.py power --space 2aq --shard 0 --shards 54 --limit 10 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback2.py jobs4   (phase A3: the power of 2aq under both values of qonly)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback2.py power --space 2aq --qonly piece --shard 0 --shards 54 --limit 10 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback2_floor.py checkpoints/geo_readback2_*.json > geo_readback2_run.txt   (the verdict: geo_readback2_floor.py)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback2.py jobs5   (2aq4, the letter on ring 4: controls, f66r, power under qonly)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback2.py run --space 2aq4 --text plantA1 --searches real --shard 0 --shards 12 --checkpoint x.json
"""

from __future__ import annotations

import re
import sys
import json
import math
import time
import base64
import random
import argparse
import dataclasses
import functools
import itertools
import numpy as np
import geo_readback as gr
from box.plaintext import latin17
from box.score import search_result
from box.wheel import readback
from pathlib import Path
from dataclasses import field
from dataclasses import dataclass

from box import control
from box import report
from box import sources

NPOS = readback.NPOS
NPLACE = latin17.NPLACE
PLACE16 = 15
SEED = 2627
SPACES = ("2a", "2b")
INPUT_SPACES = {"2a4": "2a"}
SUBSPACES = {"2aq": "2a", "2aq4": "2a4"}
SPACE_INPUT = {"2a4": 4, "2aq4": 4}
ALL_SPACES = (*SPACES, *INPUT_SPACES, *SUBSPACES)
VERDICT_SPACES = ("2aq",)
INPUT_VERDICT_SPACES = ("2aq4",)
OUTPUTS = ("r3", "r1", "alt13", "alt31")
PIECES = ("whole", "before", "after")
E16 = ("none", "e", "bench", "arrow")
TRIGGERS = ("none", "letter", "ring4", "pass")
IVALUES = ("drawn", "state")
PASS_STEPS = ("one", "quarter", "running", "letter")
ORIGINS = tuple(range(NPLACE))
R1BEAKS = (308, 332, 195)
QONLY = ("q", "piece")
QONLY_TAGS = {"q": "qq", "piece": "qp"}
FAMILIES = readback.FAMILIES
MARGIN = 50.0
READ_LINE = 0.15
POWER_LINE = 0.8
TIMM_SEEDS = (101, 202, 303, 404, 505)
POWER_REPLICATES = 10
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
def base_index(space: str) -> np.ndarray:
    """For a subspace (2aq): the machine index in its base space (2a) of every machine; for a space: itself."""
    if space not in SUBSPACES:
        return np.arange(space_size(space))
    base = SUBSPACES[space]
    position = {batch: k for k, batch in enumerate(space_batches(base))}
    layout = space_layout(base)
    return np.concatenate([np.arange(layout[position[b]][0], layout[position[b]][0] + layout[position[b]][1]) for b in space_batches(space)])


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


class Keys:
    """The keys of the rows of one pass over (row, word): reset, turn, origin, direction; the sense is the batch's."""

    def __init__(self, page, table: readback.WheelTable, batch: Batch, members: list[Member]) -> None:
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
    def latin(cls, lm: latin17.LatinModel) -> Model:
        return cls(lm.p_unigram.astype(np.float32), lm.p_bigram, lm.slip_lengths)

    @classmethod
    def languages(cls, models: readback.LanguageModels, slip_lengths: tuple) -> Model:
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
        return mass.reshape(len(mass), -1).take(readback.source_index("letter", sense), axis=1).reshape(mass.shape)
    move = {"one": repeat, "quarter": NPLACE * repeat}.get(step, 0)
    return np.roll(mass, sense * move, axis=1) if move else mass


def arrow_back(mass: np.ndarray, mask: np.ndarray) -> np.ndarray:
    """Place 16 read as an arrow: where `mask` (row, beak, letter) holds, the beak turns back one place."""
    if not mask.any():
        return mass
    return np.where(mask, 0, mass) + np.roll(np.where(mask, mass, 0), -1, axis=1)


def word_move(mass: np.ndarray, step: str, keys: Keys, t: int, written: tuple[str, ...], wheel: Wheel) -> np.ndarray:
    """The mass after the move a word makes (gr.WORD_STEPS); wordlast moves every column by the place of its letter."""
    if step not in readback.WORD_STEPS:
        return mass
    if step != "wordlast":
        return np.roll(mass, keys.sense * readback.word_move(step, written, 0, wheel.table), axis=1)
    source = (np.arange(NPOS)[None, :, None] - keys.sense * keys.places(t)[:, None, :]) % NPOS
    return np.take_along_axis(mass, source, 1)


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


def jump(alpha: np.ndarray, target: np.ndarray) -> np.ndarray:
    """The mass (row, beak, letter) after the jump: every beak's mass moved to its target."""
    out = np.zeros_like(alpha)
    np.add.at(out, (slice(None), target), alpha)
    return out


def jump_best(score: np.ndarray, target: np.ndarray) -> np.ndarray:
    """The best score (beak, letter) after the jump: the largest of the beaks that land on every target."""
    out = np.full_like(score, -np.inf)
    np.maximum.at(out, target, score)
    return out


def without_q(units: tuple[str, ...]) -> tuple[str, ...]:
    """A written word without its jumps (the word steps count the units the scribe copied)."""
    return tuple(unit for unit in units if unit != "q")


def q_only(units: tuple[str, ...]) -> bool:
    """A piece that is q alone: under the anchor the scribe would copy nothing of it (qonly says what he writes)."""
    return bool(units) and all(unit == "q" for unit in units)


def copied(units: tuple[str, ...], unit: str, qonly: str | None) -> tuple[str, ...]:
    """
    The units of a word the scribe copied, as the word steps count them: without its jumps. Verbose words come
    from anchored() (the jumps already out, a q left there is the piece's); under qonly "q" a letter-unit word
    loses its first q only (the jump stands first; a q further on is a piece that is q alone, copied).
    """
    if unit == "verbose":
        return units
    if qonly == "q":
        return units[1:] if units[:1] == ("q",) else units
    return without_q(units)


def jump_best_source(score: np.ndarray, target: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """jump_best and, for every (target beak, letter), the beak it came from."""
    out = np.full_like(score, -np.inf)
    source = np.zeros(score.shape, dtype=np.int64)
    order = np.argsort(score, axis=None)
    sigma, letter = np.unravel_index(order, score.shape)
    out[target[sigma], letter] = score[sigma, letter]
    source[target[sigma], letter] = sigma
    return out, source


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


@dataclass
class WordSpans:
    length: int
    units: tuple[str, ...]
    starts: dict[int, list[tuple[int, np.ndarray]]]


class Reader:
    """Reads a page back with the machines of a batch (rows = keys) or one machine (rows = languages)."""

    def __init__(self, world: readback.World, tol: float = search_result.TOL, foreign: float = readback.FOREIGN, anchor: bool = False, qonly: str | None = None) -> None:
        self.world = world
        self.tol = tol
        self.foreign = foreign
        self.anchor = anchor
        self.qonly = qonly
        self.ratio: dict[tuple, float] = {}
        self.latin = Model.latin(world.lm)
        self._languages: Model | None = None
        self._names: list[str] = []

    def languages(self) -> tuple[Model, list[str]]:
        if self._languages is None:
            models = readback.LanguageModels.trained()
            self._languages, self._names = Model.languages(models, self.world.lm.slip_lengths), models.names
        return self._languages, self._names

    def span_ratio(self, span: tuple[str, ...], core: tuple[str, ...]) -> float:
        key = (span, core)
        if key not in self.ratio:
            self.ratio[key] = readback.with_foreign(span, core, self.foreign, self.world.units)
        return self.ratio[key]

    def spans(self, page, wheel: Wheel, batch: Batch, ring: int) -> list[WordSpans]:
        """For every word type of the page: its spans with the weight of every cell (beak, offset), cached per wheel."""
        cells = wheel.cells(batch, ring, self.tol, self.qonly)
        key = (id(cells), batch.unit, self.foreign, self.anchor, self.qonly)
        known = wheel.spans.setdefault(key, {})
        if len(wheel.spans) > 8:
            for old in list(wheel.spans)[:-4]:
                del wheel.spans[old]
        for readings in page.types:
            if readings not in known:
                known[readings] = self.word_spans(readings, cells, batch.unit)
        return [known[readings] for readings in page.types]

    def word_spans(self, readings: frozenset, cells: Cells, unit: str) -> WordSpans:
        units = readback.Page.canonical(readings)
        if not units:
            return WordSpans(0, units, {})
        if unit == "verbose":
            vector = np.max([cells.weights(reading, self.span_ratio) for reading in readings], 0)
            return WordSpans(len(units), units, {0: [(len(units), vector)]} if vector.any() else {})
        starts: dict[int, list] = {}
        for a in range(len(units)):
            for b in range(a + 1, min(len(units), a + cells.longest_span) + 1):
                if self.anchor and "q" in units[a : b - (self.qonly == "q")]:
                    break
                vector = cells.weights(units[a:b], self.span_ratio)
                if vector.any():
                    starts.setdefault(a, []).append((b, vector))
        return WordSpans(len(units), units, starts)

    def run(self, page, wheel: Wheel, batch: Batch, members: list[Member], model: Model | None = None, slips: bool = True, free: bool = False, trace: list | None = None) -> tuple[np.ndarray, np.ndarray]:
        """
        log2 P(page | machine) / P(page | book units) of every row, and the words each row explains better than a
        slip: the forward pass over (row, beak, letter before), word by word, inside a word over (unit, parity).
        Without slips a row that cannot write a word gets -inf; free: the beak starts anywhere; trace gets every
        word's share of the rows' totals.
        """
        model = model or self.latin
        jumps = np.zeros(page.size, dtype=bool)
        has_q = np.zeros(page.size, dtype=bool)
        target = None
        if self.anchor:
            if batch.unit == "verbose":
                page, jumps = anchored(page, self.qonly)
            else:
                has_q = np.array(["q" in readback.Page.canonical(word) for word in page.words], dtype=bool)
            target = jump_target(wheel, batch) if jumps.any() or has_q.any() else None
            if (jumps.any() or has_q.any()) and target is None:
                return np.full(len(members), -np.inf), np.zeros((len(members), page.size), dtype=bool)
        keys = Keys(page, wheel.table, batch, members)
        rings = sorted({batch.ring(0), batch.ring(1)})
        tables = {ring: self.spans(page, wheel, batch, ring) for ring in rings}
        arrows = {ring: wheel.cells(batch, ring, self.tol, self.qonly).arrow for ring in rings}
        passes = wheel.passes(batch.step, batch.sense) if batch.trigger == "pass" else None
        rows = len(members)
        alpha = np.zeros((rows, NPOS, NPLACE), dtype=np.float32)
        if free:
            alpha[:] = np.broadcast_to(model.unigram, (rows, NPLACE))[:, None, :] / NPOS
        else:
            alpha[:, start_of(batch), :] = model.unigram
        total = np.zeros(rows)
        explained = np.zeros((rows, page.size), dtype=bool)
        for t in range(page.size):
            alpha = keys.apply(alpha, t)
            if jumps[t]:
                alpha = jump(alpha, target)
            groups = keys.groups(t)
            places = keys.places(t)
            found = self.word(page, t, alpha, groups, places, keys, batch, tables, arrows, passes, model, wheel, target)
            start = jump(alpha, target) if has_q[t] else alpha
            slip = readback.ERR * self.slip(start, batch, model, tables[rings[0]][page.type_of[t]].length, wheel) if slips else np.zeros_like(found)
            mass = found + slip
            scale = mass.sum((1, 2), dtype=np.float64)
            dead = scale <= 0
            scale[dead] = 1.0
            total += np.where(dead, -np.inf, np.log2(scale))
            if trace is not None:
                trace.append(np.where(dead, -np.inf, np.log2(scale)))
            explained[:, t] = found.sum((1, 2)) > slip.sum((1, 2))
            alpha = word_move((mass / scale[:, None, None]).astype(np.float32), batch.step, keys, t, copied(readback.Page.canonical(page.words[t]), batch.unit, self.qonly) if self.anchor else readback.Page.canonical(page.words[t]), wheel)
        return total, explained

    def word(self, page, t, alpha, groups, places, keys, batch, tables, arrows, passes, model, wheel, target=None) -> np.ndarray:
        """
        The mass after word t written by the machine (no slip): over (units read, parity) inside the word; under the
        anchor a q is the jump (no letter, the parity kept), the letters before it from the state, after it from qokar;
        under qonly "q" a q is also the end of a letter's span (a piece that is q alone, written q: only cells where
        the line picks qokar give it weight, and there the jump stands still).
        """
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
                if self.anchor and batch.unit == "letter" and units[a] == "q":
                    moved = jump(here, target)
                    layers[(a + 1, parity)] = moved if (a + 1, parity) not in layers else layers[(a + 1, parity)] + moved
                    if self.qonly != "q":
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
        if batch.step == "none" or batch.step in readback.WORD_STEPS:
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


def scatter_best(value: np.ndarray, target: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """For every (beak, letter): the best value whose beak moves there (target: (beak, letter) -> beak), and its source beak."""
    moved = np.full_like(value, -np.inf)
    source = np.zeros(value.shape, dtype=np.int64)
    order = np.argsort(value, axis=None)
    sigma, letter = np.unravel_index(order, value.shape)
    moved[target[sigma, letter], letter] = value[sigma, letter]
    source[target[sigma, letter], letter] = sigma
    return moved, source


def decode(page, reader: Reader, wheel: Wheel, machine: Machine, lm: readback.SimpleModel | None = None) -> list:
    """
    The best path of one machine word by word (gr.decode: max instead of sum; the state carried as the best score of
    every (beak, letter), no backtracking across words): for every word its letters (verbose: one letter), None for
    a slip.
    """
    lm = lm or readback.SimpleModel(reader.world.lm.unigram, reader.world.lm.bigram)
    b, m = machine.batch, machine.member
    jumps = np.zeros(page.size, dtype=bool)
    has_q = np.zeros(page.size, dtype=bool)
    q_target = None
    if reader.anchor:
        if b.unit == "verbose":
            page, jumps = anchored(page, reader.qonly)
        else:
            has_q = np.array(["q" in readback.Page.canonical(word) for word in page.words], dtype=bool)
        q_target = jump_target(wheel, b) if jumps.any() or has_q.any() else None
        if (jumps.any() or has_q.any()) and q_target is None:
            return [None] * page.size
    keys = Keys(page, wheel.table, b, [m])
    rings = sorted({b.ring(0), b.ring(1)})
    tables = {ring: reader.spans(page, wheel, b, ring) for ring in rings}
    arrows = {ring: wheel.cells(b, ring, reader.tol, reader.qonly).arrow.reshape(NPOS, NPLACE) for ring in rings}
    passes = wheel.passes(b.step, b.sense) if b.trigger == "pass" else None
    bench = len(SIXTEEN[b.e16]) if b.trigger == "pass" else 0
    beaks = np.arange(NPOS)[:, None]
    letters_axis = np.arange(NPLACE)[None, :]
    plain_target = np.array([[after_letter(s, l, b.step, b.sense, wheel) for l in range(NPLACE)] for s in range(NPOS)])
    score = np.full((NPOS, NPLACE), -np.inf)
    score[start_of(b)] = lm.unigram
    out = []
    for t in range(page.size):
        if keys.reset[0, t] >= 0:
            score = np.where(beaks == keys.reset[0, t], score.max(0)[None, :], -np.inf)
        if keys.turn[0, t]:
            score = np.roll(score, int(keys.turn[0, t]), 0)
        if jumps[t]:
            score = jump_best(score, q_target)
        places = keys.places(t)[0]
        offsets = (places[None, :] - beaks) % NPLACE
        n = tables[rings[0]][page.type_of[t]].length
        units = tables[rings[0]][page.type_of[t]].units
        best = {(0, 0): score}
        trail: dict = {}
        jumped: dict = {}
        verbose_parity = parity_of(page, t, 0, b.unit) if b.unit == "verbose" else 0
        for a in range(n):
            for parity in (0, 1):
                if (a, parity) not in best or not np.isfinite(best[(a, parity)]).any():
                    continue
                if reader.anchor and b.unit == "letter" and units[a] == "q":
                    moved, source = jump_best_source(best[(a, parity)], q_target)
                    slot = (a + 1, parity)
                    if slot not in best:
                        best[slot] = np.full((NPOS, NPLACE), -np.inf)
                        trail[slot] = np.zeros((4, NPOS, NPLACE), dtype=np.int64)
                        jumped[slot] = np.zeros((NPOS, NPLACE), dtype=bool)
                    better = moved > best[slot]
                    best[slot] = np.where(better, moved, best[slot])
                    trail[slot] = np.where(better[None], np.stack([np.full_like(source, a), np.full_like(source, parity), source, np.broadcast_to(letters_axis, source.shape)]), trail[slot])
                    jumped[slot] |= better
                    if reader.qonly != "q":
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
                            jumped[slot] = np.zeros((NPOS, NPLACE), dtype=bool)
                        better = moved > best[slot]
                        best[slot] = np.where(better, moved, best[slot])
                        trail[slot] = np.where(better[None], np.stack([np.full_like(source, a), np.full_like(source, parity), source, previous]), trail[slot])
                        jumped[slot] &= ~better
        final_slots = [(n, p) for p in (0, 1) if (n, p) in best]
        final = np.max([best[s] for s in final_slots], 0) if final_slots else np.full((NPOS, NPLACE), -np.inf)
        gain = ((jump_best(score, q_target) if has_q[t] else score)[:, :, None] + lm.bigram[None]).max(1)
        letters_lost = 1 if b.unit == "verbose" else max(1, round(n * (1 - readback.FOREIGN)))
        if b.step == "letter" and b.unit == "verbose":
            slip = np.take_along_axis(gain, (beaks - b.sense * (letters_axis + 1)) % NPOS, 0)
        else:
            slip = np.roll(gain, b.sense * {"one": letters_lost, "quarter": NPLACE * letters_lost}.get(b.step, 0), 0)
        slip = slip + np.log2(readback.ERR)
        written = copied(readback.Page.canonical(page.words[t]), b.unit, reader.qonly) if reader.anchor else readback.Page.canonical(page.words[t])
        if not np.isfinite(final).any() and not np.isfinite(slip).any():
            out.append(None)
            continue
        if final.max() < slip.max():
            out.append(None)
            score = single_word_move(slip, b.step, keys, t, written, wheel)
            continue
        slot = max(final_slots, key=lambda s: best[s].max())
        sigma, letter = np.unravel_index(int(best[slot].argmax()), best[slot].shape)
        letters = []
        position, parity = slot
        while position > 0:
            if not jumped[(position, parity)][sigma, letter]:
                letters.append(int(letter))
            a, p, src, prev = trail[(position, parity)][:, sigma, letter]
            position, parity, sigma, letter = int(a), int(p), int(src), int(prev)
        out.append((letters[0] if letters else ()) if b.unit == "verbose" else tuple(reversed(letters)))
        score = single_word_move(final, b.step, keys, t, written, wheel)
    return out


def single_word_move(score: np.ndarray, step: str, keys: Keys, t: int, written: tuple[str, ...], wheel: Wheel) -> np.ndarray:
    return word_move(score[None], step, keys, t, written, wheel)[0]


PLANTS = {
    "2a": {
        "plantA1": Machine(Batch("letter", "thread", "after", "none", "T234", "r1", r1beak=195), Member("line", "place", "next", 1, 7)),
        "plantA2": Machine(Batch("letter", "ruler", "before", "one", "T4", "alt31"), Member("block", "ring4", "reset", -1, 0)),
        "plantA3": Machine(Batch("verbose", "thread", "whole", "letter", "T3", "alt13"), Member("line", "order", "next", 1, 12)),
    },
    "2b": {
        "plantB1": Machine(Batch("letter", "thread", "after", "none", "T34", "r3", "e", "letter", "drawn"), Member("line", "place", "next", 1, 0)),
        "plantB2": Machine(Batch("letter", "thread", "after", "one", "T2", "r3", "bench", "ring4", "state"), Member("line", "ring4", "reset", -1, 0)),
        "plantB3": Machine(Batch("letter", "ruler", "whole", "none", "T34", "r3", "arrow", "ring4", "drawn"), Member("block", "place", "next", 1, 0)),
        "plantB4": Machine(Batch("verbose", "thread", "before", "letter", "T34", "r3", "e", "pass", "state"), Member("line", "order", "reset", 1, 0)),
    },
    "2a4": {
        "plantA1": Machine(Batch("letter", "thread", "after", "none", "T234", "r1", r1beak=195, input=4), Member("line", "place", "next", 1, 7)),
        "plantA2": Machine(Batch("letter", "ruler", "before", "one", "T4", "alt31", input=4), Member("block", "ring4", "reset", -1, 0)),
        "plantA3": Machine(Batch("verbose", "thread", "whole", "letter", "T34", "alt13", input=4), Member("line", "order", "next", 1, 12)),
    },
}
TIMMS = {("timm" if k == 0 else f"timm{k + 1}"): seed for k, seed in enumerate(TIMM_SEEDS)}


def texts_of(space: str) -> tuple[str, ...]:
    """2a / 2b: phase A's Timm (the floors) and their plants; 2aq: the plants of 2a, Timm under the anchor (its floor) and f66r (phases B2 and C2)."""
    if space in SUBSPACES:
        return (*PLANTS[SUBSPACES[space]], *TIMMS, "manuscript")
    return (*PLANTS[space], *TIMMS, "manuscript")


SCRIBE_TRIES = 50


def scribe_without_q(word: tuple[str, ...], book: control.Book, spec: control.PlantSpec, rng: random.Random) -> tuple[str, ...]:
    """
    box.control's scribe (4 % local slips, F foreign book units) that never makes a q the machine did not write
    (P-C: every q from qokar; the scribe adds nothing, a slip or a foreign unit with q would break it): drawn
    again while it does, the clean word after SCRIBE_TRIES.
    """
    for _ in range(SCRIBE_TRIES):
        out = control.plant.scribe((), word, book, spec, rng)
        if out.count("q") <= word.count("q"):
            return out
    return word


def draws_of(text: str) -> tuple[tuple[str, int], ...]:
    return MANUSCRIPT_DRAWS if text == "manuscript" else PLANT_DRAWS


@dataclass(frozen=True)
class Truth:
    machine: Machine
    plain: list


def plant(page: readback.Page, world: readback.World, machine: Machine, rng: random.Random, skip: int = 2000, anchor: bool = False, qonly: str | None = None) -> tuple[readback.Page, Truth]:
    """
    A plant in the manuscript's shape (gr.make_text): Latin held out of the model across the words, every cipher
    word cut where it reaches the length of f66r's word in its place (letter unit; verbose writes a word a
    letter), f66r's lines under the plant's own column of signs, F 0.1 foreign units and 4 % local slips;
    anchor: q by the jump wherever f66r has a word with q (write), a piece that is q alone as qonly says.

    Raises:
        ValueError: Under qonly, an empty word (the manuscript has none; the scribe never writes nothing).
    """
    wheel = Wheel(world.real)
    column = page.with_signs([rng.choice(page.row_sign) for _ in page.row_sign])
    spec = control.PlantSpec(phi=0.0, errors=readback.ERR, foreign=readback.FOREIGN)
    grouped: list = []
    scribe = lambda word: scribe_without_q(word, world.book, spec, rng)
    if machine.batch.unit == "verbose":
        plain = [(letter,) for letter in world.lm.letters_of(latin17.PLANT_TEXT, page.size, skip=skip)]
        written = write(column, wheel, machine, plain, scribe, grouped=grouped, anchor=anchor, qonly=qonly)
    else:
        plain = [(letter,) for letter in world.lm.letters_of(latin17.PLANT_TEXT, 8 * page.size, skip=skip)]
        lengths = [len(readback.Page.canonical(word)) for word in page.words]
        written = write(column, wheel, machine, plain, scribe, lengths=lengths, grouped=grouped, anchor=anchor, qonly=qonly)
    if qonly is not None and not all(written):
        raise ValueError(f"{machine.describe()}: {sum(1 for word in written if not word)} empty words under qonly {qonly}")
    return column.with_lines(readback.laid_out(written, column)), Truth(machine, grouped)


def make_text(name: str, space: str, page: readback.Page, world: readback.World) -> tuple[readback.Page, Truth | None]:
    """
    f66r, Timm's self-citation on its lines (five seeds: the floor is the largest), or a full plant.

    Raises:
        ValueError: An unknown text.
    """
    if name == "manuscript":
        return page, None
    if name in TIMMS:
        return page.with_lines(readback.timm_lines(page, random.Random(SEED + TIMMS[name]))), None
    plants = PLANTS[SUBSPACES.get(space, space)]
    if name not in plants:
        raise ValueError(f"unknown text {name!r} in space {space}")
    return plant(page, world, plants[name], random.Random(SEED + sum(map(ord, name))), anchor=space in SUBSPACES)


def block_key(batch: Batch) -> tuple:
    """What a block of batches shares: the reading tables (everything but the step)."""
    return (batch.unit, batch.shape, batch.piece, batch.geometry, batch.output, batch.e16, batch.trigger, batch.ivalue, batch.r1beak) + (() if batch.input == 2 else (batch.input,))


@functools.cache
def blocks(space: str, limit: int = 0) -> tuple[tuple[int, ...], ...]:
    """The batches of a space (the first `limit` only, for a small run end to end) grouped into blocks."""
    out: dict[tuple, list[int]] = {}
    for k, batch in enumerate(space_batches(space)[: batch_limit(space, limit)]):
        out.setdefault(block_key(batch), []).append(k)
    return tuple(tuple(v) for v in out.values())


COST_STEP = {
    "letter": {"none": 1.6, "one": 2.4, "quarter": 2.4, "running": 5.1, "letter": 3.6, "length": 1.2, "wordlast": 2.7, "cipherlast": 1.2, "cipherclass": 1.2},
    "verbose": {"none": 0.8, "one": 0.8, "quarter": 0.9, "running": 1.4, "letter": 1.0, "length": 0.7, "wordlast": 2.3, "cipherlast": 0.8, "cipherclass": 0.8},
}
COST_SHAPE = {"letter": {"thread": 1.0, "ruler": 1.35, "beak": 1.4}, "verbose": {"thread": 1.0, "ruler": 1.1, "beak": 1.1}}
COST_ALTERNATING = {"letter": 1.45, "verbose": 1.1}
COST_MECHANISM = {"letter": 1.4, "verbose": 1.0}
COST_BUILD = {"letter": 1.0, "verbose": 0.3}
COST_ROWS = 216
TEXT_COST = {"manuscript": 1.0, "plant": 1.5, "timm": 1.5}
PART_SECONDS = 1800.0
PART_OVERHEAD = 90.0


def batch_cost(space: str, batch: Batch) -> float:
    """
    Seconds of one batch on f66r at one thread (x86), from blocks timed on 27 Oct (f66r and plantA1, every unit x
    shape x output, the steps, the mechanisms of 2b): the step's seconds at 216 keys, scaled to the batch's keys
    (0.06 + 0.94 x keys / 216: a pass has a fixed part), x shape, alternation and the arrow / pass mechanisms.
    """
    keys = len(space_members(space, batch.geometry))
    seconds = COST_STEP[batch.unit][batch.step] * (0.06 + 0.94 * keys / COST_ROWS) * COST_SHAPE[batch.unit][batch.shape]
    if batch.alternating:
        seconds *= COST_ALTERNATING[batch.unit]
    if batch.e16 == "arrow" or batch.trigger == "pass":
        seconds *= COST_MECHANISM[batch.unit]
    return seconds


def block_cost(space: str, block: tuple[int, ...]) -> float:
    """A block's batches and its reading tables, built once (twice when the output alternates)."""
    batches = space_batches(space)
    first = batches[block[0]]
    return COST_BUILD[first.unit] * (2 if first.alternating else 1) + sum(batch_cost(space, batches[k]) for k in block)


def search_cost(space: str, limit: int = 0) -> float:
    """Seconds of one search (a text on one wheel) over the whole space on f66r at one thread."""
    return sum(block_cost(space, block) for block in blocks(space, limit))


def text_kind(text: str) -> str:
    return "manuscript" if text == "manuscript" else "timm" if text in TIMMS else "plant"


def parts_for(space: str, text: str) -> int:
    """How many parts a search of this text is cut into: ~PART_SECONDS of one core each, its overhead included."""
    seconds = search_cost(space) * TEXT_COST[text_kind(text)]
    return max(1, math.ceil(seconds / (PART_SECONDS - PART_OVERHEAD)))


@functools.cache
def assignment(space: str, shards: int, limit: int = 0) -> tuple[tuple[int, ...], ...]:
    """
    The blocks dealt to `shards` parts by the longest-processing-time rule on their measured cost (the costliest
    block first, always to the lightest part): parts of equal work, not of equal count. Every part: its batches.
    """
    loads = [0.0] * shards
    parts: list[list[int]] = [[] for _ in range(shards)]
    for block in sorted(blocks(space, limit), key=lambda b: (-block_cost(space, b), b)):
        k = min(range(shards), key=lambda i: (loads[i], i))
        loads[k] += block_cost(space, block)
        parts[k] += block
    return tuple(tuple(sorted(part)) for part in parts)


def shard_batches(space: str, shard: int, shards: int, limit: int = 0) -> tuple[int, ...]:
    return assignment(space, shards, limit)[shard]


def shard_machines(space: str, batches: tuple[int, ...]) -> np.ndarray:
    """The global machine index of every place of a part's score vector (its batches' machines in order)."""
    layout = space_layout(space)
    return np.concatenate([np.arange(layout[k][0], layout[k][0] + layout[k][1]) for k in batches]) if batches else np.zeros(0, dtype=np.int64)


def search(reader: Reader, page, wheel_of, space: str, batches: tuple[int, ...], progress, label: str, scores: np.ndarray, read: np.ndarray, start: int = 0, stop: int | None = None) -> None:
    """
    The part's batches[start:stop] read on one page, every batch on its wheel (wheel_of), into scores / read (the
    part's machines in order).

    Raises:
        ValueError: Under the anchor, a batch that cannot pick qokar on its wheel (it would score -inf).
    """
    layout = space_layout(space)
    at = sum(layout[k][1] for k in batches[:start])
    for i in range(start, len(batches) if stop is None else stop):
        batch = space_batches(space)[batches[i]]
        members = list(space_members(space, batch.geometry))
        wheel = wheel_of(batch)
        if reader.anchor and not q_states(wheel, batch).any():
            raise ValueError(f"{label}: {batch.describe()} cannot pick qokar on wheel {wheel.name}")
        total, explained = reader.run(page, wheel, batch, members)
        scores[at : at + len(members)] = total
        read[at : at + len(members)] = explained.mean(1)
        at += len(members)
        progress.advance(1, f"{label} {i + 1}/{len(batches)}")


def language_top(reader: Reader, page, wheel_of, space: str, machines: np.ndarray, scores: np.ndarray, top: int = readback.LANG_TOP) -> list[list]:
    """For the part's machines with the best Latin score: [machine index, best language, its score, Latin score]."""
    model, names = reader.languages()
    out = []
    for at in np.argsort(-scores)[:top]:
        machine = machine_at(space, int(machines[at]))
        values, _ = reader.run(page, wheel_of(machine.batch), machine.batch, [machine.member] * len(names), model)
        best = int(values.argmax())
        out.append([int(machines[at]), names[best], round(float(values[best]), 2), round(float(scores[at]), 2)])
    return out


def null_wheel(family: str, page, real: Wheel, k: int) -> tuple[object, Wheel]:
    null_page, table = readback.null_draw(family, page, real.table, k)
    return null_page, real if table is real.table else Wheel(table)


DEALT_MAX = 5000
DEALT_KEEP = 8


class DealtWheels:
    """
    The wheel null under the anchor: the k-th dealt wheel of a batch is the k-th of gr.null_draw's wheel draws
    (1, 2, ...) on which the batch's line can pick qokar (q_states). 2aq was cut on the real wheel by that rule, so
    the null deals wheels under the same condition: every machine gets its 10 (20) finite draws, the registered
    mean over the draws stays, and the real wheel has no head start from the cut.
    """

    def __init__(self, real: Wheel, keep: int = DEALT_KEEP) -> None:
        self.real = real
        self.keep = keep
        self.wheels: dict[int, Wheel] = {}
        self.feasible: dict[tuple, list[int]] = {}
        self.tested: dict[tuple, int] = {}

    def wheel(self, j: int) -> Wheel:
        if j in self.wheels:
            self.wheels[j] = self.wheels.pop(j)
        else:
            if len(self.wheels) >= self.keep:
                del self.wheels[next(iter(self.wheels))]
            self.wheels[j] = Wheel(readback.null_draw("wheel", None, self.real.table, j)[1])
        return self.wheels[j]

    def draws(self, batch: Batch, k: int) -> list[int]:
        """
        The first k draws on which the batch picks qokar.

        Raises:
            ValueError: Fewer than k among the first DEALT_MAX draws.
        """
        key = q_key(batch)
        found = self.feasible.setdefault(key, [])
        j = self.tested.get(key, 0)
        while len(found) < k:
            j += 1
            if j > DEALT_MAX:
                raise ValueError(f"{batch.describe()}: picks qokar on {len(found)} of the first {DEALT_MAX} dealt wheels, {k} needed")
            if q_states(self.wheel(j), batch).any():
                found.append(j)
        self.tested[key] = max(j, self.tested.get(key, 0))
        return found[:k]

    def draw(self, batch: Batch, k: int) -> Wheel:
        return self.wheel(self.draws(batch, k)[k - 1])


def control_box() -> control.Control:
    return control.Control("geo_readback2", RULE, measure, seed=SEED, script=__file__)


def encode(values: np.ndarray, dtype=np.float32) -> str:
    return base64.b64encode(np.asarray(values).astype(dtype).tobytes()).decode()


def decode_array(text: str, dtype=np.float32) -> np.ndarray:
    return np.frombuffer(base64.b64decode(text), dtype=dtype).astype(np.float64)


def load(path: Path | None, registration: str, job: str | None = None) -> dict | None:
    """A checkpoint this job already wrote (a resumed job, the store's copy when it got further): only under the same registration."""
    if path is not None and job is not None:
        from box.job import pull_checkpoint

        pull_checkpoint(path)
    if path is None or not path.exists():
        return None
    record = json.loads(path.read_text())
    if record.get("registration") != registration:
        print(f"{path}: a checkpoint of registration {str(record.get('registration'))[:12]}, not {registration[:12]}: not resumed, the job starts afresh", file=sys.stderr, flush=True)
        return None
    return record


def run(args: argparse.Namespace) -> None:
    """
    A pool piece: some searches of one text of one space over a shard of its batches; every search's scores
    (float32) and read shares (0-255) into the checkpoint, with the shard's best machines under every language.
    """
    page = readback.Page.of_f66r()
    box = control_box()
    print(box.header(sources.banner(*page.provenance)))
    world = readback.World.build()
    text, _ = make_text(args.text, args.space, page, world)
    batches = shard_batches(args.space, args.shard, args.shards, args.limit)
    machines = shard_machines(args.space, batches)
    size = len(machines)
    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, box.sha, args.job) or {"space": args.space, "text": args.text, "shard": args.shard, "shards": args.shards, "limit": args.limit, "batches": list(batches), "registration": box.sha, "sources": box.registration["sources"], "searches": {}}
    state: dict[str, dict] = {}
    for name, got in record["searches"].items():
        state[name] = {"scores": decode_array(got["scores"]), "read": decode_array(got["read"], np.uint8) / 255, "done": got["done"], "seconds": got["seconds"], "languages": got.get("languages")}

    def checkpoint() -> None:
        record["searches"] = {name: {"scores": encode(s["scores"]), "read": encode(np.round(s["read"] * 255), np.uint8), "done": s["done"], "seconds": s["seconds"], "languages": s["languages"]} for name, s in state.items()}
        if path is not None:
            search_result.save(path, record, push=args.job is not None)

    done = sum(s["done"] for s in state.values())
    progress = report.Progress(report.job_name(path), total=len(args.searches) * len(batches), part=args.space, unit="batch", done=done, checkpoint=checkpoint)
    reader = Reader(world, args.tol, anchor=args.space in SUBSPACES)
    real = Wheel(world.real)
    dealt = DealtWheels(real)
    for search_name in args.searches:
        s = state.setdefault(search_name, {"scores": np.full(size, np.nan), "read": np.zeros(size), "done": 0, "seconds": 0.0, "languages": None})
        if s["languages"] is not None:
            continue
        family, _, draw = search_name.partition(":")
        unit, wheel = (text, real) if family == "real" else null_wheel(family, text, real, int(draw))
        wheel_of = (lambda batch, k=int(draw): dealt.draw(batch, k)) if reader.anchor and family == "wheel" else (lambda batch, w=wheel: w)
        started = time.time()
        while s["done"] < len(batches):
            search(reader, unit, wheel_of, args.space, batches, progress, f"{args.text} {search_name}", s["scores"], s["read"], start=s["done"], stop=s["done"] + 1)
            s["done"] += 1
            s["seconds"] += time.time() - started
            started = time.time()
        s["languages"] = language_top(reader, unit, wheel_of, args.space, machines, s["scores"])
        s["seconds"] += time.time() - started
        best = int(np.nanargmax(s["scores"]))
        print(f"{search_name}: best {s['scores'][best]:.1f} ({machine_at(args.space, int(machines[best])).describe()}), {s['seconds']:.0f} s", flush=True)
        progress.put(f"{search_name} done", force=True)
    record["finished"] = True
    progress.finish()
    checkpoint()


POWER_CLASS_KEYS = ("geometry", "r1beak", "output", "e16", "trigger", "ivalue", "step", "unit")


def power_class(batch: Batch) -> tuple:
    """The class the power is told for: everything but the shape and the piece (drawn at random per plant)."""
    return tuple(getattr(batch, key) for key in POWER_CLASS_KEYS)


@functools.cache
def power_classes(space: str) -> tuple[tuple, ...]:
    return tuple(dict.fromkeys(power_class(b) for b in space_batches(space)))


def power_slice(space: str, shard: int, shards: int) -> range:
    """
    The classes of a power part: phase A's (2a, 2b) a run of them, as it ran; 2aq's (phase A2) every shards-th from
    shard, so that every part mixes the units (a letter plant costs ~5 x a verbose one under the anchor).
    """
    n = len(power_classes(space))
    if space in SUBSPACES:
        return range(shard, n, shards)
    return range(n * shard // shards, n * (shard + 1) // shards)


def power(args: argparse.Namespace) -> None:
    """
    The cheap power plants of a slice of classes: per class POWER_REPLICATES plants, each written by a machine of the
    class (shape, piece and key drawn) in the manuscript's shape, its own Latin and column; only that machine read
    on the real wheel and the 10 dealt wheels of the full plants; its excess over their mean, its read back.
    2aq (phase A2, the anchored power): the plant written with the anchor (a jump to qokar wherever f66r has a word
    with q, as B2's plants) and read under it, against the batch's first 10 dealt wheels on which it picks qokar
    (DealtWheels, as B2's plants and Timm): the measure of C2 on f66r. --qonly (2aq): a piece that is q alone
    written and read as q or as the piece one glyph further on (phase A3; the same machines and texts for both).
    --limit: the first LIMIT plants of the part.

    Raises:
        ValueError: --qonly outside the anchor (without it no q is dropped, nothing to say).
    """
    page = readback.Page.of_f66r()
    box = control_box()
    print(box.header(sources.banner(*page.provenance)))
    world = readback.World.build()
    anchor = args.space in SUBSPACES
    qonly = getattr(args, "qonly", None)
    if qonly is not None and not anchor:
        raise ValueError(f"--qonly {qonly} needs the anchor (space {', '.join(SUBSPACES)}), not {args.space}")
    classes = power_classes(args.space)
    mine = power_slice(args.space, args.shard, args.shards)
    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, box.sha, args.job) or {"space": args.space, "mode": "power", "shard": args.shard, "shards": args.shards, "registration": box.sha, "sources": box.registration["sources"], "plants": []} | ({} if qonly is None else {"qonly": qonly})
    if record.get("qonly") != qonly:
        raise ValueError(f"{path}: a checkpoint of qonly {record.get('qonly')}, not {qonly}")

    def checkpoint() -> None:
        if path is not None:
            search_result.save(path, record, push=args.job is not None)

    todo = [(c, r) for c in mine for r in range(POWER_REPLICATES)][: args.limit or None]
    progress = report.Progress(report.job_name(path), total=len(todo), part="power", unit="plant", done=len(record["plants"]), checkpoint=checkpoint)
    reader = Reader(world, args.tol, anchor=anchor, qonly=qonly)
    real = Wheel(world.real)
    draws = PLANT_DRAWS[0][1]
    dealt = DealtWheels(real, keep=2 * draws)
    fixed = None if anchor else [Wheel(readback.null_draw("wheel", page, world.real, k)[1]) for k in range(1, draws + 1)]
    for c, r in todo[len(record["plants"]) :]:
        rng = random.Random(f"{SEED} power {args.space} {c} {r}")
        members = [b for b in space_batches(args.space) if power_class(b) == classes[c]]
        batch = rng.choice(members)
        member = rng.choice(space_members(args.space, batch.geometry))
        machine = Machine(batch, member)
        text, truth = plant(page, world, machine, rng, skip=2000 + 9000 * (r + 1) + 37 * c, anchor=anchor, qonly=qonly)
        started = time.time()
        nulls = [dealt.draw(batch, k) for k in range(1, draws + 1)] if anchor else fixed
        own, explained = reader.run(text, real, batch, [member])
        null = [reader.run(text, wheel, batch, [member])[0][0] for wheel in nulls]
        back = latin17.letters_back(decode(text, reader, real, machine), truth.plain)
        apart = input2_distinction(reader, text, real, dealt, machine, float(own[0]), null) if batch.input == 4 else None
        record["plants"].append({"class": c, "replicate": r, "machine": machine_index(args.space, machine), "excess": float(own[0] - np.mean(null)), "score": float(own[0]), "null sd": float(np.std(null, ddof=1)), "read": float(explained[0].mean()), "read back": back, "seconds": round(time.time() - started, 1)} | ({} if apart is None else {"distinction": apart}))
        if anchor:
            record["plants"][-1]["draws"] = dealt.draws(batch, draws)
            real.spans.clear()
            reader.ratio.clear()
        for wheel in [*nulls, *dealt.wheels.values()] if apart is not None else nulls:
            wheel.spans.clear()
        progress.advance(1, f"class {c + 1}/{len(classes)}")
    record["finished"] = True
    progress.finish()
    checkpoint()
    gaps = [p["distinction"]["gap"] for p in record["plants"] if "distinction" in p]
    apart = f", told apart from input 2 (gap > {MARGIN:.0f} bits or input 2 cannot write q) {sum(told_apart(p['distinction']) for p in record['plants'] if 'distinction' in p)} of {len(gaps)}" if gaps else ""
    print(f"{len(record['plants'])} power plants{' under the anchor' if anchor else ''}{f' (qonly {qonly})' if qonly else ''}, {len(mine)} classes of {len(classes)}; median excess {np.median([p['excess'] for p in record['plants']]):.1f} bits{apart}, {np.mean([p['seconds'] for p in record['plants']]):.0f} s a plant")


COUNTERPART_DRAWS = 3


def input2_distinction(reader: Reader, text, real: Wheel, dealt: DealtWheels, machine: Machine, own: float, null: list[float]) -> dict:
    """
    Input 4's distinction (beside, never a check): the plant read by its own batch and key with the letter on the
    row (input 2), its excess over its own first COUNTERPART_DRAWS dealt wheels on which it picks qokar, against
    the plant's machine's excess over its first COUNTERPART_DRAWS; gap = own less input 2's (> MARGIN: the axis is
    told apart there). An input 2 batch that cannot pick qokar on the real wheel cannot write the page's q words
    (P-C): told apart without a number.
    """
    entered2 = dataclasses.replace(machine.batch, input=2)
    out = {"own": own - float(np.mean(null[:COUNTERPART_DRAWS])), "input 2 writes q": bool(q_states(real, entered2).any())}
    if not out["input 2 writes q"]:
        return out | {"input 2": None, "gap": None}
    score = float(reader.run(text, real, entered2, [machine.member])[0][0])
    nulls = [float(reader.run(text, dealt.draw(entered2, k), entered2, [machine.member])[0][0]) for k in range(1, COUNTERPART_DRAWS + 1)]
    out["input 2"] = score - float(np.mean(nulls))
    out["gap"] = out["own"] - out["input 2"]
    return out


def told_apart(distinction: dict) -> bool:
    """The plant's machine (input 4) clears its input 2 twin by MARGIN, or the twin cannot write q at all."""
    return not distinction["input 2 writes q"] or (distinction["gap"] is not None and distinction["gap"] > MARGIN)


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
    return tuple((batch, direction) for batch in space_batches(space) for direction in readback.DIRECTIONS)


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
    world = readback.World.build()
    writers = sieve_writers(args.space)
    lo, hi = len(writers) * args.shard // args.shards, len(writers) * (args.shard + 1) // args.shards
    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, box.sha, args.job) or {"space": args.space, "mode": "sieve", "shard": args.shard, "shards": args.shards, "registration": box.sha, "sources": box.registration["sources"], "writers": []}

    def checkpoint() -> None:
        if path is not None:
            search_result.save(path, record, push=args.job is not None)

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


class FreeStart(readback.Page):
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
    world = readback.World.build()
    base = gr.f76r3_page()
    page = FreeStart(base.lines, base.line_row, base.row_sign, base.blocks)
    exact = Reader(world, foreign=0.0, anchor=True)
    uniform = Model(np.full(NPLACE, 1 / NPLACE, dtype=np.float32), np.full((NPLACE, NPLACE), 1 / NPLACE, dtype=np.float32), ((1, 1.0),))
    wheels = [Wheel(world.real)] + [Wheel(world.real.shuffled(random.Random(SEED + 7000 + k), f"null{k}")) for k in range(1, args.nulls + 1)]
    path = Path(args.checkpoint) if args.checkpoint else None
    record = {"mode": "beside", "registration": box.sha, "sources": box.registration["sources"], "spaces": {}}
    total = sum(batch_limit(space, args.limit) for space in VERDICT_SPACES) * len(wheels)
    progress = report.Progress(report.job_name(path), total=total, part="beside", unit="batch")
    for space in VERDICT_SPACES:
        counts, real_hits = [], []
        for k, wheel in enumerate(wheels):
            hits = []
            for batch in space_batches(space)[: batch_limit(space, args.limit)]:
                members = [Member("line", "place", "next", d, 0) for d in readback.DIRECTIONS]
                values, _ = exact.run(page, wheel, batch, members, uniform, slips=False, free=True)
                hits += [f"{batch.describe()} {'cw' if d == 1 else 'ccw'}" for d, v in zip(readback.DIRECTIONS, values) if np.isfinite(v)]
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
        search_result.save(path, record, push=args.job is not None)


CHANGES = """\
before any pool run, after the local smoke look (the first 9 batches of each space, 3 dealt wheels; Fable's review):
  Timm seed 101 came out +601 bits over the dealt wheels (letter thread whole step letter, T34, out r3, read 0.35),
  seed 202 -54: the check 'Timm at the null (margin share <= 0.05)' would fail by construction where the real wheel
  reads Timm's vocabulary (f66r's own words) better than dealt wheels, while Timm is the floor; replaced by 'the
  plants above the floor + 50'. Timm with five seeds (the floor the largest); 10 power plants a class ('no' at 8 of
  10: with 5 a class of true power 0.5 says a false 'no' with p 0.19); the word 'no' is for a nearly complete
  cipher only. The probe of the +601 machine (registered here, before the pool): on plants written by OTHER
  machines it explains 0.19-0.67 of the words with +512 to +1542 bits over the dealt wheels while it reads 0.01
  to 0.05 of their letters back (their own machines 0.09-0.52): it reads the wheel's vocabulary, not the text;
  every machine with pieces does so in some measure. So the floor is per machine: F(m) = the largest excess of m
  over its dealt wheels on Timm's five seeds (f66r's own vocabulary without content), taken off m's excess in the
  wheel family (the signs and lines families keep the real wheel on both sides and need none), for f66r, the
  plants and the power plants alike; no global floor; G raw beside. The floor is the largest of the five
  seeds, not the median (decided now). (a) also needs the best machine to explain >= 0.15 of f66r's words
  (read): an excess without reading is no reading.
after phase A was dropped (27 BLAS threads a job, unequal parts), still before any look at f66r in the pool:
  NONE (1234, no state) out of the search and the verdict (RemoteFox: a static code book without state is seen by
  statistics; the program must go through another ring depending on the turn). For a winning machine of (a) the
  floor-corrected excess (e - F) on the space's full plants it did not write: above T + 50 on any of them = a
  reader of structure, (a) falls to 'candidate, the labels' second witness and a reading for the eyes needed'
  (Fable). Parts balanced by measured work and named geo_readback2b_* (the dropped phase A's names stay unused).
  RemoteFox (27 Oct): ring 1 has three beaks (v at 308, the v of vs at 332, v at 195), possibly other starting
  points: an axis r1beak where ring 1's beak is the pointer (T234): the pointer, the start (the row item under that
  beak: 0, 5, 46; the place rule counts from it, a reset goes back to it) and the reading beak of the shape beak;
  plantA1 at 195. Not taken (cost): the start for every geometry (all keys x 3, ~x 2.9) and the shape beak read
  under the other beaks of ring 1 in the other geometries (~x 1.5 of 2a).
before phases B and C (phase A, Timm's floors, the power plants and the sieve, stays as it ran, under its own
  registration), still before any look at f66r: RemoteFox's hard condition P-C (every q only from qokar, ring 1,
  the glyph at 222.30-224.15 deg). (1) B and C read only the machines that can write q at all: 2aq = 2a's batches
  with a q piece in some cell (q_anchor_sieve.wave2_q_cells, its step 1: 529 920 of 837 072 machines never write
  q, all of 2b, in 2a the output r3 and the geometries T2 / T23 for ring 1); 2b has no verdict (P-C excludes it).
  The floor of a 2aq machine is its 2a floor (phase A, read without P-C: a higher floor, so conservative); the
  power of 2aq is told from phase A's power plants whose machine writes q. (2) P-C in the reading: q is never a
  foreign unit and a word with q is never a slip, so at a q word the state can only stand where a line over
  qokar gives a piece with q that fits (q_anchor_sieve step 3: 17-19 of 68 states; elsewhere probability 0).
  (3) The plants' scribe never makes a q the machine did not write (box.control's slips and foreign units would
  put false q on 5-14 % of the q lines): drawn again while it does.
before phase B2, after phase B's control table (the plants only; f66r never ran in the pool, phase C was not queued):
  phase B (geo_readback2b_2aq_*, registration 9d61f7df) gave nan for every plant: P-C as a probability 0 (a word
  with q only from a piece with q, on every wheel) left 68 % of the 2aq machines at -inf on the real wheel and up
  to 92 % on a dealt one; the mean over the draws went +inf / NaN, G and the null G inf, the verdict inf - inf (the
  floor fails loud since 21411578). Its checkpoints stay under their registration and are not read again.
  RemoteFox (27 Oct, to the controller's two offers, q from the column word of f66r or q as an act): "beru q jako
  úkon teď, 66 jako tabulku zatím ne"; and on the space: "podstatný je, že to chce vyřadit ty rodiny, co neumí
  napsat slova na q výběrem qokaru".
  The controller's inference (an axis, not his words): a word with q anchors the state, the pointer at qokar of
  that wheel; q is a jump, not a piece; the rest of the word is read by the machine's rule from there.
  Built (the agent's, axes): (1) the space stays 2aq: a batch that cannot pick qokar (no place of the 17 gives a
  piece of ring 1, an output ring, that holds the q: q_anchor_sieve.wave2_q_cells as before) is out. (2) The
  anchor: at a q the scribe turns the disc on in the batch's sense until its line picks qokar (jump_target: one
  state from every state, the one it has when it already picks qokar); q is no unit. Letter unit: the jump
  stands where the q stands in the word (the letters before it from the state, after it from qokar, by the
  machine's normal rule; several q, several jumps; a bare q, the jump alone); a slipped word with q starts from
  the jumped state. Verbose (a word is one piece): every q of the word jumps before the piece. f66r and the plants
  have q only first (44 of 287 words); Timm's self-citation also inside words (1-33 a seed) and bare. Reader,
  decoder and the plants' scribe alike. A piece of the wheel with q is never written (q is an act): the reader keeps the
  wheel's pieces as they are (a piece with q explains no word, so a text without q reads bit for bit as before),
  the scribe drops the q of such a piece; its slips never touch the jump's q (a lost jump would throw the state for
  the rest of the line, not a local error). The plants jump where f66r has a word with q (44 of 287 words).
  (3) The trigger of the jump: none, a q in the text is a jump; 'after -y' (D4) is not built. (4) The wheel null:
  whether a batch picks qokar depends on the wheel, so the dealt wheels of a batch are the first 10 (f66r: 20) of
  the wheel family's draws on which that batch picks qokar (DealtWheels); 2aq was cut on the real wheel by the
  same rule, the null asks the same question. Every machine keeps 10 finite draws; the registered mean over the
  draws and the leave-one-out null G stay; no nan-aware mean, no sieve inside the statistic. Rejected: the mean
  over the draws where a machine is feasible (on phase B's checkpoints the true machine of plantA2 ranks 198: a
  machine with 1-4 feasible draws has a noisy null), feasibility as a probability 0 (inf - inf). (5) The floor:
  Timm's five seeds read under the anchor in 2aq against the same conditioned draws (phase A read q words as
  pieces: another measure); a new check: every Timm seed held out stays below the floor of the other four + 50.
  The power table stays phase A's (read without the anchor: told as such). (6) A job takes the store's checkpoint
  before it resumes (lamac.pull_checkpoint: a job moved to another machine started afresh). Job names
  geo_readback2b2_* (phase B2: the plants and Timm of 2aq; phase C2: f66r and beside).
before the anchored power (phase A2), after phase C2's verdict (I238: f66r 2aq not (a), the word 'weak': the power
  of 2aq was phase A's, read without the anchor, so the rule could not say 'no'), and before wave 2 is run again
  under the canon of sh of 26 Oct (box.sources, main 32c3bd06: sh a bench with s, r, d or y; f66r and the wheel
  read anew; jobs geo_readback2c_*): RemoteFox (27 Oct): "hoď tam tu sílu pod kotvou". Built: power --space 2aq,
  POWER_REPLICATES power plants for every class of 2aq (its q writers; the class as phase A's, shape, piece and key
  drawn among the class's 2aq machines), each written with the anchor (a jump to qokar wherever f66r has a word
  with q, the scribe as the full plants of 2aq) and read by its own machine under the anchor on the real wheel and
  on the batch's first 10 dealt wheels on which it picks qokar (DealtWheels): the measure of f66r. The floor that
  takes it off is Timm's under the anchor and T stays as registered (f66r's three families, the full plants and
  Timm's seeds of 2aq), all from the run the floor reads, so a class's power is the share of its plants whose
  (e - F) clears T + 50; 'no' where f66r is not (a) and power >= 0.8, 'no for a nearly complete cipher' only
  (F 0.1, 4 % slips). Unchanged: run, the reader, the scribe, the plants and every machine of 2aq (a test reads
  them against d4cbfa0d bit for bit: the code of B2 / C2; 32c3bd06 changes the readings, not the code), phase A's
  power of 2a / 2b (a run of classes a part, as it ran); 2aq's classes are dealt to the parts in turn (every part
  mixes the units). Bound: a ruler writes psis[0], the thread's line (SHAPE_CHANGES of geo_readback2_floor; both
  lines of a ruler are wave 3's TODO), so a ruler-drawn power plant is a thread-written text read by the ruler's
  reader, a superset that reads more on the dealt wheels as well: the power of every class, all of which draw
  ruler plants, is a lower bound (phase A's q writers in I238: ruler after 0.00, ruler before 0.03, ruler whole
  0.45 above T + 50, thread 0.79-0.98). Predicted before the run: near phase A's q-writer table (I238: 105 'no' of
  the 302 classes with q-writer plants), the T234 rows strongest, the verbose letter / wordlast steps lowest;
  under the anchor the jumps fix the state at the words with q, which helps the reader and its dealt wheels alike.
  Job names geo_readback2c_2aq_power_* (data/geo_readback2_power_anchor_jobs.txt).
before phase A3, the power of 2aq under qonly (jobs geo_readback2d_2aq_power_qq_* / _qp_*: none of its plants seen),
  after phase A2 ran: under the anchor the scribe drops the q of every piece (q is an act), so a piece that is q alone
  left nothing: an empty verbose word, a letter that wrote nothing (the manuscript has no empty word; A2's plants
  have them, geo_readback_qonly_probe section 3). The only such piece of the wheel is qokar's before piece at
  223.23-224.38 deg (the line on the q glyph, ring 1; section 1). RemoteFox (28 Oct), asked what the scribe writes when
  the piece is q alone, (a) nothing or (b) another piece: „mno, nevím. buď opíše q, nebo opíše kus“. The controller:
  an axis of two values, nothing out. Built (the agent's, an axis qonly of the scribe and the reader, the same
  machines, keys and Latin for both values): "q", the piece written as q (picking qokar shows as q; after the jump's
  q that makes q q, every act its q); "piece", the piece the line cuts one glyph further on, its q dropped. Further
  on = the way the line runs over ring 1 when the disc turns on: to larger angles where ring 1 turns (T2 / T23 /
  T234, sense -1: 1088 of 1156 cells, the rest the quarter's wrap; section 2), which is also qokar's reading order;
  where ring 1 stands with the row (T34 / T3 / T4, most cells that cut q alone) turning on does not move the line over
  ring 1 and the same direction is taken. qokar's before pieces q -> qo: 'piece' writes o. The reader inverts each
  value: under "q" a q in a letter-unit word is the jump or the end of a letter's span (only a cell whose piece is q
  alone gives it weight, and there the line already picks qokar, the jump stands still), a verbose word ending in q
  keeps that q as its piece; under "piece" a cell whose piece is q alone holds the next piece (o). Every other piece
  with q stays as registered (the scribe drops its q, the reader keeps it, it explains no word). qonly None = as B2,
  C2 and A2 ran (run, make_text and the floor's plants unchanged bit for bit, a test against d4cbfa0d; kept only to
  read those checkpoints, the value 'nothing' is out). A plant under qonly fails loud on an empty word. Not bit for
  bit, registered here: under "q" the letter unit may read f66r's word-initial q also as a piece q alone, Timm's
  bare q (timm4) is a piece q alone or a slip, no longer the jump alone; under "piece" a cell of q alone explains o.
  So the readers of qonly read f66r and Timm otherwise than C2's legacy reader in the batches with the piece before
  (and under "q" Timm in verbose); on a sample (section 4: 8 batches before, 4 whole / after, real + 3 dealt wheels)
  a machine's f66r excess moves by up to 37 bits ("q") / 30 ("piece"), its Timm floor by up to 65 / 51 (whole /
  after: f66r bit for bit, the floor up to 38 under "q" by timm4's bare q, bit for bit under "piece"), against f66r
  2aq's excess of -665 bits (above floor -715, T + 50 = 2122): the verdict 'not (a)' cannot move, so A3's power is
  told against C2's f66r, T and Timm floors (geo_readback2_floor QONLY_CHANGES); a plant within ~65 bits of the
  threshold may fall the other way under its value's own floor. A plant under qonly is the legacy one up to its first
  piece that is q alone; after it the texts may part (the word steps count what was written, the letter unit cuts the
  stream at f66r's word lengths). Predicted: both tables near A2's (a piece q alone is under 1 % of the
  pieces written), the verbose before classes up a little (an empty word read as no letter threw the beak's move),
  "piece" and "q" within a few plants of each other. Job names geo_readback2d_2aq_power_qq_* and _qp_*
  (data/geo_readback2_power_qonly_jobs.txt), 2 x 54 parts as A2.
before wave 2 with the letter entered on ring 4 (space 2aq4, jobs geo_readback2e_2aq_*: no text of input 4 read in the
  pool, no f66r number of input 4 seen; the local pass read the plants and Timm only), after phases A2, A3, B2 and C2 of
  2aq (I238). RemoteFox (TODO T120): 26 Oct, the design of the axes, the row of ring 2
  „4× se opakuje a možná, jak přepisuješ slovo, jdeš do dalších kvadrantů“, ring 4 „taky má abecedu“; 28 Oct
  „nemusí to být latinka na 2, možná je na 4, ale spíš na 2“. The design had the input ring 2 / 4; the code never:
  every batch so far entered the letter on the row. Input 2 stays bit for bit (its batches, keys, tables, writer, reader, plants and job files; a test
  against 43eefa1e). Built (the agent's, an axis `input` of the batch, 2 or 4):
  ring 4's alphabet: its one-unit items, 30 of its 35 (the words dar, teodar, otodal, sheky, oteeody are no signs),
    are 17 signs (aiin and ar one sign each by the canon; ring 4 has neither @169 nor @172 of the row, and has s,
    aiin, ar, which the row has not), in the order they first come clockwise from the row's zero item: l r m aiin d
    @170 e f s y k x @171 ar o t v (from ring 4's beak v the same circle); homophones: every item of a sign carries
    the sign's letter (canon 5: l x5, r s y x3, d x o x2, the other ten once). On a dealt wheel its own ring 4.
  the key is wave 2's kind: the 17 classes in the alphabet's order from an origin (17 under the line setting; under
    the block setting the block's second sign, now in ring 4's alphabet, a sign ring 4 lacks leaving it) clockwise or
    not. The sign rules that set the state (place / ring4 / order) and the steps stay: the state is the turn in row
    items (68), as wave 2 counts it.
  the mirror of input 2: of the letter's sign the item under ring 2's pointer (the row's zero item, which ring 4's
    beak points at in state 0) or the first after it clockwise, ring 4 turned by the state where it moves (input 2:
    of the place's four row items the first clockwise from the pointer's beak). The line runs through that item
    (thread; ruler both sides) and cuts the output ring as before; the shape beak turns the disc until the letter's
    item stands under ring 2's pointer (ring 4 turns) or the pointer's beak (ring 3 / 1) on it (ring 4 stands with
    the row). The glyph in front (verbose, and as a reading alternative) is the row's glyph under the line, the
    counter-sign on ring 2 (input 2: ring 4's).
  out, a code book without state (as NONE): a batch whose every output ring stands with ring 4 against the row, or
    whose line is set by the letter alone (the shape beak, ring 4 standing): 1134 of 2a's 4482 batches. The q sieve
    and the anchor of 2aq the same (P-C: every q from qokar): 2aq4 = 2a's batches entered on ring 4 whose line picks
    qokar on the real wheel, 1674 batches, 291 600 machines; of 2aq's 1782 batches entered on 4, 1026 are in it, 756
    are not (T3, the shape beak of T234: static, or no line over qokar), and 648 batches of T234 (thread, ruler) pick
    qokar on 4 only.
  plants: plantA1 and plantA2 as in 2a, entered on 4; plantA3's batch (T3 alt13) cannot pick qokar on 4: verbose
    thread whole step letter T34 alt13 with its key. The checks as registered for 2aq.
  the distinction from input 2 (beside, never a check; his „spíš na 2“): every power plant of 2aq4 also read by its
    batch and key with the letter on the row, its excess over that batch's own first 3 conditioned dealt wheels
    against the plant's machine's over its first 3; gap > 50 bits, or input 2 cannot pick qokar at all, = the axis
    told apart there, a share per class beside the power.
  the runs (Timm x 5, the plants, f66r) as phases B2 / C2 ran (qonly None), the power under qonly q and piece as phase
    A3 (RemoteFox 28 Oct): the same measure, floor, T and words; the verdict of input 4 by geo_readback2_floor.py
    --space 2aq4 under a registration of its own.
  Predicted: the plants of input 4 far above their dealt wheels (probe over 3 dealt wheels, their machine alone:
    plantA1 +2048 bits, read back 0.72; plantA2 +255, 0.36; plantA3 +1499, 0.79), their input 2 twins below them by
    380-2460 bits; power per class near 2aq's where ring 4 turns, lower where a sign of one item (ten of the 17)
    gives one piece (ring 4 and the output ring turning together); f66r inside the nulls, as 2aq. Job names
    geo_readback2e_2aq_* (data/geo_readback2e_controls_jobs.txt, _manuscript_jobs.txt, _power_jobs.txt)."""

MEANING = """\
(a) a machine above its own Timm floor + 50 bits AND above the maximum of every null family (signs, wheel, lines),
    the best of them explaining >= 0.15 of f66r's words (read; Fable: an excess without reading is no reading) = a
    candidate reading: it goes to the labels (the second witness) and f66r is printed decoded, line by line, for
    the eyes;
(b) nothing above the floor where the power is >= 0.8 = "no" for those combinations (the classes listed as 'no'):
    "no for a nearly complete cipher" (F 0.1 foreign units, 4 % slips, as the plants); for a partial cipher (F 0.3
    to 0.8) the power is not measured and every class is below resolution there;
(c) nothing above the floor where the power is < 0.8 = below resolution for those combinations (not 'no')."""

PREDICTION = """\
the full plants (F 0.1, 4 % slips, their own column, the manuscript's shape) far above their 10 dealt wheels, the
  best machine of each its batch but for the unit (the unit is a nested model), read back 0.2-0.5 of the letters;
  plantA2 (both output rings fixed against the row: the state only picks the quarter) the weakest;
Timm (five seeds): the floor per machine, its largest excess over the five (the machines Timm feeds most beside);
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
    holds="candidate >= 1",
    checks=(
        control.Check("plants above the dealt wheels", ("plantA1", "plantA2", "plantA3"), "excess > 0", "every"),
        control.Check("best machine is the plant's batch but for the unit", ("plantA1", "plantA2", "plantA3"), "same but unit >= 1", "every"),
        control.Check("plants read back", ("plantA1", "plantA2", "plantA3"), "read back >= 0.15", "every"),
        control.Check("plants above their floor + 50", ("plantA1", "plantA2", "plantA3"), "above floor > 0", "every"),
        control.Check("Timm held out below the other seeds' floor + 50", tuple(f"{name} held out" for name in TIMMS), "above floor <= 0", "every"),
    ),
    power=None,
    show=("G", "excess", "above floor", "candidate", "rank", "true rank", "true gap", "same but unit", "read back", "read", "margin share"),
    prediction=MEANING + "\n" + PREDICTION + f"\nPer class (registered here): power = the share of its {POWER_REPLICATES} power plants whose own machine's excess over\n  10 dealt wheels less that machine's Timm floor clears T + {MARGIN:.0f} bits, T = the largest null G of the manuscript's\n  three families, the space's full plants and Timm's seeds; a class is 'no' when f66r is not (a) and its power >=\n  {POWER_LINE}, else 'below resolution'.",
    changes=CHANGES,
)


def statistic(real: np.ndarray, nulls: np.ndarray, floor: np.ndarray | float = 0.0) -> dict[str, float]:
    """
    gr.statistic with sums instead of copies: every machine's excess over the draws' mean less its floor, G = the
    largest; the leave-one-out null G of every draw (a dealt draw carries no floor of the real wheel).
    """
    n = len(nulls)
    total = nulls.sum(0, dtype=np.float64)
    excess = real - total / n - floor
    out = {"G": float(excess.max()), "best": int(excess.argmax())}
    if n < 3:
        return out | {"null G max": math.nan, "margin": math.nan, "rank": math.nan, "null G": []}
    null_g = np.array([float((nulls[i] - (total - nulls[i]) / (n - 1)).max()) for i in range(n)])
    return out | {"null G max": float(null_g.max()), "margin": float(out["G"] - null_g.max()), "rank": int((null_g >= out["G"]).sum()) + 1, "null G": null_g.tolist()}


def measure(data, rng: random.Random) -> dict[str, object]:
    """
    Per null family the statistic; in the wheel family every machine's excess less its own floor F (the largest
    excess of that machine on Timm's five seeds over their dealt wheels: what the real wheel's vocabulary alone
    gives it; 0 for Timm itself); the signs and lines families keep the real wheel on both sides and take no floor.
    excess = the smallest margin; above floor = excess - MARGIN; G raw = the wheel family's largest excess before
    the floor, beside. For a plant whether the best machine is its batch but for the unit, its machine's rank and
    gap after the floor, and how much reads back.
    """
    found, truth, floor, space, read_back = data
    real = found["real"]
    out: dict[str, object] = {}
    margins, ranks = [], []
    for family in [f for f in FAMILIES if f in found]:
        stats = statistic(real, found[family], floor if family == "wheel" else 0.0)
        out[f"G {family}"] = stats["G"]
        out[f"null G max {family}"] = stats["null G max"]
        margins.append(stats["margin"])
        ranks.append(stats["rank"])
    raw = real - found["wheel"].mean(0)
    wheel = raw - floor
    best = int(wheel.argmax())
    excess = float(min(margins))
    read = float(found["read"][best])
    out |= {"G": float(wheel.max()), "G raw": float(raw.max()), "excess": excess, "above floor": excess - MARGIN, "candidate": int(excess - MARGIN > 0 and read >= READ_LINE), "rank": max(ranks), "best": machine_at(space, best).describe(), "read": read, "margin share": excess / float(wheel.max()) if wheel.max() else math.nan}
    if truth is not None and machine_index(space, truth) < len(wheel):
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


POWER_PLANT_SECONDS = 15.0
POWER_ANCHOR_SECONDS = 30.0
POWER_ANCHOR_JOBS = "geo_readback2_power_anchor_jobs.txt"
POWER_QONLY_JOBS = "geo_readback2_power_qonly_jobs.txt"
SIEVE_WRITER_SECONDS = 1.2


POWER_INPUT4_SECONDS = 40.0


def power_parts(space: str) -> int:
    """Parts of ~PART_SECONDS: a plant under the anchor ~23 s (phase A3, x86), with input 4's distinction ~1.5 x (local probe 28 Oct)."""
    seconds = POWER_INPUT4_SECONDS if space in SPACE_INPUT else POWER_ANCHOR_SECONDS if space in SUBSPACES else POWER_PLANT_SECONDS
    return max(1, math.ceil(len(power_classes(space)) * POWER_REPLICATES * seconds / (PART_SECONDS - PART_OVERHEAD)))


def sieve_parts(space: str) -> int:
    return max(1, math.ceil(len(sieve_writers(space)) * SIEVE_WRITER_SECONDS / (PART_SECONDS - PART_OVERHEAD)))


def jobs(args: argparse.Namespace) -> None:
    """
    The job files (not queued): the controls of both spaces (Timm x 5, the full plants, each against 10 dealt wheels;
    the power plants; the sieve), split into phase A (Timm, power, sieve: the power table before anything else) and
    phase B (the full plants); then f66r with its three null families x 20 and `beside` (phase C).
    """
    phase_a, phase_b, manuscript = [], [], []

    def searches_of(space: str, text: str, target: list[str]) -> None:
        searches = ["real"] + [f"{family}:{k}" for family, draws in draws_of(text) for k in range(1, draws + 1)]
        parts = parts_for(space, text)
        for search in searches:
            for shard in range(parts):
                tag = search.replace(":", "")
                target.append(f"geo_readback2: run --space {space} --text {text} --searches {search} --shard {shard} --shards {parts} --job geo_readback2b_{space}_{text}_{tag}_{shard:02d}")

    for space in SPACES:
        for text in TIMMS:
            searches_of(space, text, phase_a)
        for shard in range(power_parts(space)):
            phase_a.append(f"geo_readback2: power --space {space} --shard {shard} --shards {power_parts(space)} --job geo_readback2b_{space}_power_{shard:02d}")
        for shard in range(sieve_parts(space)):
            phase_a.append(f"geo_readback2: sieve --space {space} --shard {shard} --shards {sieve_parts(space)} --job geo_readback2b_{space}_sieve_{shard:02d}")
    for space in VERDICT_SPACES:
        for text in texts_of(space):
            searches_of(space, text, manuscript if text == "manuscript" else phase_b)
    manuscript.append("geo_readback2: beside --job geo_readback2b_beside_q")
    controls = phase_a + phase_b
    for path, lines in ((args.out, controls), (args.out_manuscript, manuscript), ("geo_readback2_phaseA_jobs.txt", phase_a), ("geo_readback2_phaseB_jobs.txt", phase_b), ("geo_readback2_phaseC_jobs.txt", manuscript)):
        Path(path).write_text("\n".join(lines) + "\n")
        print(f"{len(lines)} jobs -> {path}")


def jobs2(args: argparse.Namespace) -> None:
    """
    The job files of phases B2 and C2 under the anchor (not queued): B2 = the plants and Timm's five seeds of 2aq,
    each against its 10 conditioned dealt wheels; C2 = f66r with its three null families x 20 and `beside`. Names
    geo_readback2c_* and files geo_readback2_rerun_*_jobs.txt since the canon of 26 Oct (sh with y, a new
    registration); the first run of B2 / C2 was geo_readback2b2_* (geo_readback2_phaseB2 / C2_jobs.txt).
    """
    phase_b2, phase_c2 = [], []
    for space in VERDICT_SPACES:
        for text in texts_of(space):
            searches = ["real"] + [f"{family}:{k}" for family, draws in draws_of(text) for k in range(1, draws + 1)]
            parts = parts_for(space, text)
            for search in searches:
                for shard in range(parts):
                    line = f"geo_readback2: run --space {space} --text {text} --searches {search} --shard {shard} --shards {parts} --job geo_readback2c_{space}_{text}_{search.replace(':', '')}_{shard:02d}"
                    (phase_c2 if text == "manuscript" else phase_b2).append(line)
    phase_c2.append("geo_readback2: beside --job geo_readback2c_beside_q")
    for path, lines in (("geo_readback2_rerun_controls_jobs.txt", phase_b2), ("geo_readback2_rerun_manuscript_jobs.txt", phase_c2)):
        Path(path).write_text("\n".join(lines) + "\n")
        print(f"{len(lines)} jobs -> {path}")


def jobs3(args: argparse.Namespace) -> None:
    """
    The job file of phase A2, the power of 2aq under the anchor (not queued; names geo_readback2c_2aq_power_*, new,
    with wave 2's run under the canon of sh of 26 Oct): every class's power plants read as f66r is read.
    """
    lines = []
    for space in VERDICT_SPACES:
        parts = power_parts(space)
        lines += [f"geo_readback2: power --space {space} --shard {shard} --shards {parts} --job geo_readback2c_{space}_power_{shard:02d}" for shard in range(parts)]
    Path(POWER_ANCHOR_JOBS).write_text("\n".join(lines) + "\n")
    print(f"{len(lines)} jobs -> {POWER_ANCHOR_JOBS}")


def jobs4(args: argparse.Namespace) -> None:
    """
    The job file of phase A3, the power of 2aq under the anchor for both values of qonly (not queued; names
    geo_readback2d_2aq_power_qq_* and _qp_*, registered with RemoteFox's words of 28 Oct): the same parts, machines
    and texts as phase A2, a piece that is q alone written and read as q or as the next piece.
    """
    lines = []
    for space in VERDICT_SPACES:
        parts = power_parts(space)
        for qonly in QONLY:
            lines += [f"geo_readback2: power --space {space} --qonly {qonly} --shard {shard} --shards {parts} --job geo_readback2d_{space}_power_{QONLY_TAGS[qonly]}_{shard:02d}" for shard in range(parts)]
    Path(POWER_QONLY_JOBS).write_text("\n".join(lines) + "\n")
    print(f"{len(lines)} jobs -> {POWER_QONLY_JOBS}")


INPUT4_PREFIX = "geo_readback2e_2aq"
INPUT4_JOBS = {"controls": "geo_readback2e_controls_jobs.txt", "manuscript": "geo_readback2e_manuscript_jobs.txt", "power": "geo_readback2e_power_jobs.txt"}


def jobs5(args: argparse.Namespace) -> None:
    """
    The job files of wave 2 with the letter entered on ring 4 (2aq4, not queued; names geo_readback2e_2aq_*, the
    registration of INPUT_CHANGES): the controls (Timm's five seeds and plantA1-A3 of input 4, each against its 10
    conditioned dealt wheels), f66r against its three null families x 20, and the power for both values of qonly
    (as phase A3) with the distinction against input 2.
    """
    files: dict[str, list[str]] = {kind: [] for kind in INPUT4_JOBS}
    for space in INPUT_VERDICT_SPACES:
        for text in texts_of(space):
            searches = ["real"] + [f"{family}:{k}" for family, draws in draws_of(text) for k in range(1, draws + 1)]
            parts = parts_for(space, text)
            for search in searches:
                for shard in range(parts):
                    line = f"geo_readback2: run --space {space} --text {text} --searches {search} --shard {shard} --shards {parts} --job {INPUT4_PREFIX}_{text}_{search.replace(':', '')}_{shard:02d}"
                    files["manuscript" if text == "manuscript" else "controls"].append(line)
        parts = power_parts(space)
        for qonly in QONLY:
            files["power"] += [f"geo_readback2: power --space {space} --qonly {qonly} --shard {shard} --shards {parts} --job {INPUT4_PREFIX}_power_{QONLY_TAGS[qonly]}_{shard:02d}" for shard in range(parts)]
    for kind, lines in files.items():
        Path(INPUT4_JOBS[kind]).write_text("\n".join(lines) + "\n")
        print(f"{len(lines)} jobs -> {INPUT4_JOBS[kind]}")
    for space in INPUT_VERDICT_SPACES:
        print(f"{space}: {len(space_batches(space))} batches, {space_size(space)} machines, {len(power_classes(space))} power classes; search cost {search_cost(space) / 3600:.2f} core-hours a text (f66r; plants and Timm x {TEXT_COST['plant']})")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mode", choices=("run", "power", "sieve", "beside", "jobs", "jobs2", "jobs3", "jobs4", "jobs5"))
    p.add_argument("--space", choices=ALL_SPACES, default="2a")
    p.add_argument("--text", default="manuscript")
    p.add_argument("--searches", nargs="+", default=["real"], help="run: real, signs:K, wheel:K, lines:K")
    p.add_argument("--shard", type=int, default=0)
    p.add_argument("--shards", type=int, default=1)
    p.add_argument("--limit", type=int, default=0, help="run, beside: the first LIMIT batches of a space only; power: the first LIMIT plants of the part (0: all; a small run end to end)")
    p.add_argument("--nulls", type=int, default=10, help="beside: dealt wheels")
    p.add_argument("--tol", type=float, default=search_result.TOL)
    p.add_argument("--qonly", choices=QONLY, default=None, help="power under the anchor: a piece that is q alone written as q or as the next piece (none: as phase A2 ran, nothing)")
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
    {"run": run, "power": power, "sieve": sieve, "beside": beside, "jobs": jobs, "jobs2": jobs2, "jobs3": jobs3, "jobs4": jobs4, "jobs5": jobs5}[args.mode](args)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
