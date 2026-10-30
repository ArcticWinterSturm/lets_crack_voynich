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
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback2.py jobs   (phase A, merge, phase B, merge, phase C)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback2.py jobs3   (phase A2: the power of 2aq under the anchor)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback2.py run --space 2a --text plantA1 --searches real --shard 0 --shards 12 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback2.py power --space 2aq --shard 0 --shards 54 --limit 10 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback2.py jobs4   (phase A3: the power of 2aq under both values of qonly)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback2.py power --space 2aq --qonly piece --shard 0 --shards 54 --limit 10 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback2_floor.py checkpoints/geo_readback2_*.json > geo_readback2_run.txt   (the verdict: geo_readback2_floor.py)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback2.py jobs5   (2aq4, the letter on ring 4: controls, f66r, power under qonly)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback2.py run --space 2aq4 --text plantA1 --searches real --shard 0 --shards 12 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback2.py jobs6   (T135: 2aq and 2aq4 again under --readings all, the default of
  run and power since; --readings legacy reads a word by its first canonical reading, as the waves ran)
"""

from __future__ import annotations

import sys
import json
import math
import time
import base64
import random
import argparse
import functools
import dataclasses
import numpy as np
from pathlib import Path
from dataclasses import field
from box.wheel import readback
from box.plaintext import latin17
from dataclasses import dataclass
from box.score import search_result
from bruteforcers.geo_readback import geo_readback as gr

from box import control
from box import report
from box import sources
from box.score.floor import statistic
from box.wheel.machine_spaces import NPOS
from box.wheel.machine_spaces import Batch
from box.wheel.machine_spaces import Cells
from box.wheel.machine_spaces import Wheel
from box.wheel.machine_spaces import q_key
from box.wheel.machine_spaces import write
from box.wheel.machine_spaces import Member
from box.wheel.machine_spaces import NPLACE
from box.wheel.machine_spaces import SPACES
from box.wheel.machine_spaces import events
from box.wheel.machine_spaces import Machine
from box.wheel.machine_spaces import PLACE16
from box.wheel.machine_spaces import SIXTEEN
from box.wheel.machine_spaces import anchored
from box.wheel.machine_spaces import q_states
from box.wheel.machine_spaces import start_of
from box.wheel.machine_spaces import SUBSPACES
from box.wheel.machine_spaces import parity_of
from box.wheel.machine_spaces import without_q
from box.wheel.machine_spaces import SPACE_INPUT
from box.wheel.machine_spaces import jump_target
from box.wheel.machine_spaces import INPUT_SPACES
from box.wheel.machine_spaces import after_letter
from box.wheel.machine_spaces import space_batches
from box.wheel.machine_spaces import space_members

SEED = 2627
ALL_SPACES = (*SPACES, *INPUT_SPACES, *SUBSPACES)
VERDICT_SPACES = ("2aq",)
INPUT_VERDICT_SPACES = ("2aq4",)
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
MANUSCRIPT_DRAWS = (("signs", 20), ("wheel", 20), ("lines", 20))
PLANT_DRAWS = (("wheel", 10),)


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


class Reader:
    """Reads a page back with the machines of a batch (rows = keys) or one machine (rows = languages)."""

    def __init__(self, world: readback.World, tol: float = search_result.TOL, foreign: float = readback.FOREIGN, anchor: bool = False, qonly: str | None = None, readings: str = "legacy") -> None:
        self.world = world
        self.tol = tol
        self.foreign = foreign
        self.anchor = anchor
        self.qonly = qonly
        self.readings = readings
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

    def spans(self, page, wheel: Wheel, batch: Batch, ring: int) -> list[readback.WordSpans]:
        """For every word type of the page: its spans with the weight of every cell (beak, offset), cached per wheel."""
        cells = wheel.cells(batch, ring, self.tol, self.qonly)
        key = (id(cells), batch.unit, self.foreign, self.anchor, self.qonly, self.readings)
        known = wheel.spans.setdefault(key, {})
        if len(wheel.spans) > 8:
            for old in list(wheel.spans)[:-4]:
                del wheel.spans[old]
        for readings in page.types:
            if readings not in known:
                known[readings] = self.word_spans(readings, cells, batch.unit)
        return [known[readings] for readings in page.types]

    def word_spans(self, readings: frozenset, cells: Cells, unit: str) -> readback.WordSpans:
        """readback.word_spans; under the anchor a span holds no q (qonly "q": but as its last unit, a piece that is q alone)."""
        return readback.word_spans(readings, cells, unit, self.readings, self.span_ratio, self.world.units, self.allowed)

    def allowed(self, span: tuple[str, ...]) -> bool:
        return not self.anchor or "q" not in span[: len(span) - (self.qonly == "q")]

    def ends_moved(self, batch: Batch) -> bool:
        """Whether the end of a word moves the beak by what the word reads (then every end class moves on its own)."""
        return batch.step in readback.WORD_STEPS

    def word_end(self, mass: np.ndarray, batch: Batch, keys: Keys, t: int, reading: tuple[str, ...], wheel: Wheel) -> np.ndarray:
        """The mass after the move a word read as `reading` makes (word_move; under the anchor without its jumps)."""
        return word_move(mass, batch.step, keys, t, copied(reading, batch.unit, self.qonly) if self.anchor else reading, wheel)

    def after_word(self, parts: list[np.ndarray], slip: np.ndarray, mass: np.ndarray, scale: np.ndarray, ends: tuple, batch: Batch, keys: Keys, t: int, wheel: Wheel) -> np.ndarray:
        """The rows' mass, normalised, after the word: one move for one end class, else every class (its share of the slip) its own."""
        if len(parts) == 1 or not self.ends_moved(batch):
            return self.word_end((mass / scale[:, None, None]).astype(np.float32), batch, keys, t, ends[0].reading, wheel)
        return sum(self.word_end(((part + end.share * slip) / scale[:, None, None]).astype(np.float32), batch, keys, t, end.reading, wheel) for part, end in zip(parts, ends))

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
            parts = self.word(page, t, alpha, groups, places, keys, batch, tables, arrows, passes, model, wheel, target)
            found = parts[0] if len(parts) == 1 else sum(parts[1:], parts[0])
            word = tables[rings[0]][page.type_of[t]]
            start = jump(alpha, target) if has_q[t] else alpha
            slip = readback.ERR * self.slip(start, batch, model, word.length, wheel) if slips else np.zeros_like(found)
            mass = found + slip
            scale = mass.sum((1, 2), dtype=np.float64)
            dead = scale <= 0
            scale[dead] = 1.0
            total += np.where(dead, -np.inf, np.log2(scale))
            if trace is not None:
                trace.append(np.where(dead, -np.inf, np.log2(scale)))
            explained[:, t] = found.sum((1, 2)) > slip.sum((1, 2))
            alpha = self.after_word(parts, slip, mass, scale, word.ends, batch, keys, t, wheel)
        return total, explained

    def word(self, page, t, alpha, groups, places, keys, batch, tables, arrows, passes, model, wheel, target=None) -> list[np.ndarray]:
        """
        The mass after word t written by the machine (no slip), one per end class of the word: over (lattice node,
        parity) inside the word; under the anchor a q is the jump (no letter, the parity kept), the letters before it
        from the state, after it from qokar; under qonly "q" a q is also the end of a letter's span (a piece that is
        q alone, written q: only cells where the line picks qokar give it weight, and there the jump stands still).
        """
        parity_of_word = (t - max(s for s in page.line_start if s <= t)) % 2 if batch.unit == "verbose" else 0
        first = tables[batch.ring(0)][page.type_of[t]]
        lattice = first.lattice
        layers: dict[tuple[int, int], np.ndarray] = {(0, 0): alpha}
        letter16 = (places == PLACE16)[:, None, :] if batch.trigger == "letter" and batch.e16 == "arrow" else None
        bench = len(SIXTEEN[batch.e16]) if batch.trigger == "pass" else 0
        for a in range(first.size):
            for parity in (0, 1):
                here = layers.get((a, parity))
                if here is None:
                    continue
                if self.anchor and batch.unit == "letter" and "q" in lattice.after[a]:
                    after_q = lattice.after[a]["q"]
                    moved = jump(here, target)
                    layers[(after_q, parity)] = moved if (after_q, parity) not in layers else layers[(after_q, parity)] + moved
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
                    targets = [(b, value)] if passes is None else self.passed(value, passes, b, bench, lattice)
                    for end, part in targets:
                        moved = step_move(part, batch.step, keys.sense, wheel)
                        slot = (end, 1 - parity if batch.alternating and batch.unit == "letter" else 0)
                        layers[slot] = moved if slot not in layers else layers[slot] + moved
        out = []
        for end in first.ends:
            arrived = [layers[(node, p)] for node in end.nodes for p in (0, 1) if (node, p) in layers]
            mass = sum(arrived) if arrived else np.zeros_like(alpha)
            out.append(mass if end.scale == 1.0 else (mass * end.scale).astype(np.float32))
        return out

    @staticmethod
    def passed(value: np.ndarray, passes: np.ndarray, b: int, bench: int, lattice: readback.Lattice | None) -> list[tuple[int, np.ndarray]]:
        """
        The e (bench: e e) the beak writes every time it lands on place 16 while it moves: the next units must be them
        (a verbose word has no lattice: its one letter is the whole word, nothing follows it).
        """
        out = []
        for count in np.unique(passes):
            e = ("e",) * (int(count) * bench)
            end = (b if not e else None) if lattice is None else lattice.follow(b, e)
            if end is None:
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
        first = tables[rings[0]][page.type_of[t]]
        n = first.length
        lattice = first.lattice
        best = {(0, 0): score}
        trail: dict = {}
        jumped: dict = {}
        verbose_parity = parity_of(page, t, 0, b.unit) if b.unit == "verbose" else 0
        for a in range(first.size):
            for parity in (0, 1):
                if (a, parity) not in best or not np.isfinite(best[(a, parity)]).any():
                    continue
                if reader.anchor and b.unit == "letter" and "q" in lattice.after[a]:
                    moved, source = jump_best_source(best[(a, parity)], q_target)
                    slot = (lattice.after[a]["q"], parity)
                    if slot not in best:
                        best[slot] = np.full((NPOS, NPLACE), -np.inf)
                        trail[slot] = np.zeros((4, NPOS, NPLACE), dtype=np.int64)
                        jumped[slot] = np.zeros((NPOS, NPLACE), dtype=bool)
                    better = moved > best[slot]
                    best[slot] = np.where(better, moved, best[slot])
                    trail[slot] = np.where(better[None], np.stack([np.full_like(source, a), np.full_like(source, parity), source, np.broadcast_to(letters_axis, source.shape)]), trail[slot])
                    jumped[slot] |= better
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
                            e = ("e",) * (int(count) * bench)
                            end = (end_unit if not e else None) if lattice is None else lattice.follow(end_unit, e)
                            if end is not None:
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
        ends = []
        for end in first.ends:
            slots = [(node, p) for node in end.nodes for p in (0, 1) if (node, p) in best]
            value = np.max([best[s] for s in slots], 0) if slots else np.full((NPOS, NPLACE), -np.inf)
            ends.append((end, slots, value if end.scale == 1.0 else value + np.log2(end.scale)))
        final = readback.best_of([value for _, _, value in ends])
        gain = ((jump_best(score, q_target) if has_q[t] else score)[:, :, None] + lm.bigram[None]).max(1)
        letters_lost = 1 if b.unit == "verbose" else max(1, round(n * (1 - readback.FOREIGN)))
        if b.step == "letter" and b.unit == "verbose":
            slip = np.take_along_axis(gain, (beaks - b.sense * (letters_axis + 1)) % NPOS, 0)
        else:
            slip = np.roll(gain, b.sense * {"one": letters_lost, "quarter": NPLACE * letters_lost}.get(b.step, 0), 0)
        slip = slip + np.log2(readback.ERR)
        if not np.isfinite(final).any() and not np.isfinite(slip).any():
            out.append(None)
            continue
        if final.max() < slip.max():
            out.append(None)
            score = readback.best_of([single_word_move(reader, slip if end.share == 1.0 else slip + np.log2(end.share), b, keys, t, end.reading, wheel) for end, _, _ in ends])
            continue
        top, slots, _ = max(ends, key=lambda e: e[2].max())
        slot = max(slots, key=lambda s: best[s].max())
        sigma, letter = np.unravel_index(int(best[slot].argmax()), best[slot].shape)
        letters = []
        position, parity = slot
        while position > 0:
            if not jumped[(position, parity)][sigma, letter]:
                letters.append(int(letter))
            a, p, src, prev = trail[(position, parity)][:, sigma, letter]
            position, parity, sigma, letter = int(a), int(p), int(src), int(prev)
        out.append((letters[0] if letters else ()) if b.unit == "verbose" else tuple(reversed(letters)))
        score = readback.best_of([single_word_move(reader, value, b, keys, t, end.reading, wheel) for end, _, value in ends])
    return out


def single_word_move(reader: Reader, score: np.ndarray, batch: Batch, keys: Keys, t: int, reading: tuple[str, ...], wheel: Wheel) -> np.ndarray:
    return reader.word_end(score[None], batch, keys, t, reading, wheel)[0]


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


def plant(page: readback.Page, world: readback.World, machine: Machine, rng: random.Random, skip: int = 2000, anchor: bool = False, qonly: str | None = None, readings: str = "legacy") -> tuple[readback.Page, Truth]:
    """
    A plant in the manuscript's shape (gr.make_text): Latin held out of the model across the words, every cipher
    word cut where it reaches the length of f66r's word in its place (letter unit; verbose writes a word a
    letter), f66r's lines under the plant's own column of signs, F 0.1 foreign units and 4 % local slips;
    anchor: q by the jump wherever f66r has a word with q (write), a piece that is q alone as qonly says;
    readings all: the words as the manuscript shows them (readback.drawn_lines: benches with every order).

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
    return column.with_lines(lined(written, column, readings)), Truth(machine, grouped)


def lined(written: list[tuple[str, ...]], column: readback.Page, readings: str) -> list[list[frozenset]]:
    """The written words on the page's lines: legacy each as written (one reading), all as the manuscript shows them."""
    return readback.drawn_lines(written, column) if readings == "all" else readback.laid_out(written, column)


def make_text(name: str, space: str, page: readback.Page, world: readback.World, readings: str = "legacy") -> tuple[readback.Page, Truth | None]:
    """
    f66r, Timm's self-citation on its lines (five seeds: the floor is the largest), or a full plant.

    Raises:
        ValueError: An unknown text.
    """
    if name == "manuscript":
        return page, None
    if name in TIMMS:
        return page.with_lines(readback.timm_lines(page, random.Random(SEED + TIMMS[name]), readings)), None
    plants = PLANTS[SUBSPACES.get(space, space)]
    if name not in plants:
        raise ValueError(f"unknown text {name!r} in space {space}")
    return plant(page, world, plants[name], random.Random(SEED + sum(map(ord, name))), anchor=space in SUBSPACES, readings=readings)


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
READINGS_COST = {"letter": 2.0, "verbose": 1.05}
READINGS_POWER_COST = 2.8


def batch_cost(space: str, batch: Batch, readings: str = "legacy") -> float:
    """
    Seconds of one batch on f66r at one thread (x86), from blocks timed on 27 Oct (f66r and plantA1, every unit x
    shape x output, the steps, the mechanisms of 2b): the step's seconds at 216 keys, scaled to the batch's keys
    (0.06 + 0.94 x keys / 216: a pass has a fixed part), x shape, alternation and the arrow / pass mechanisms;
    readings all x READINGS_COST of its unit (timed 30 Oct on f66r, x86 one thread: 10 letter batches of 2aq 1.98 x,
    6 of 3aq 1.94 x, 4 verbose 1.04 x; the plants, fewer words with readings, ~1.8 x).
    """
    keys = len(space_members(space, batch.geometry))
    seconds = COST_STEP[batch.unit][batch.step] * (0.06 + 0.94 * keys / COST_ROWS) * COST_SHAPE[batch.unit][batch.shape]
    if batch.alternating:
        seconds *= COST_ALTERNATING[batch.unit]
    if batch.e16 == "arrow" or batch.trigger == "pass":
        seconds *= COST_MECHANISM[batch.unit]
    return seconds * (READINGS_COST[batch.unit] if readings == "all" else 1.0)


def block_cost(space: str, block: tuple[int, ...], readings: str = "legacy") -> float:
    """A block's batches and its reading tables, built once (twice when the output alternates)."""
    batches = space_batches(space)
    first = batches[block[0]]
    return COST_BUILD[first.unit] * (2 if first.alternating else 1) + sum(batch_cost(space, batches[k], readings) for k in block)


def search_cost(space: str, limit: int = 0, readings: str = "legacy") -> float:
    """Seconds of one search (a text on one wheel) over the whole space on f66r at one thread."""
    return sum(block_cost(space, block, readings) for block in blocks(space, limit))


def text_kind(text: str) -> str:
    return "manuscript" if text == "manuscript" else "timm" if text in TIMMS else "plant"


def parts_for(space: str, text: str, readings: str = "legacy") -> int:
    """How many parts a search of this text is cut into: ~PART_SECONDS of one core each, its overhead included."""
    seconds = search_cost(space, readings=readings) * TEXT_COST[text_kind(text)]
    return max(1, math.ceil(seconds / (PART_SECONDS - PART_OVERHEAD)))


@functools.cache
def assignment(space: str, shards: int, limit: int = 0, readings: str = "legacy") -> tuple[tuple[int, ...], ...]:
    """
    The blocks dealt to `shards` parts by the longest-processing-time rule on their measured cost (the costliest
    block first, always to the lightest part): parts of equal work, not of equal count. Every part: its batches.
    """
    loads = [0.0] * shards
    parts: list[list[int]] = [[] for _ in range(shards)]
    for block in sorted(blocks(space, limit), key=lambda b: (-block_cost(space, b, readings), b)):
        k = min(range(shards), key=lambda i: (loads[i], i))
        loads[k] += block_cost(space, block, readings)
        parts[k] += block
    return tuple(tuple(sorted(part)) for part in parts)


def shard_batches(space: str, shard: int, shards: int, limit: int = 0, readings: str = "legacy") -> tuple[int, ...]:
    return assignment(space, shards, limit, readings)[shard]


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


def control_box(readings: str = "legacy") -> control.Control:
    """The registration of a run: geo_readback2's RULE, under --readings all with READINGS_CHANGES (a new registration)."""
    return control.Control("geo_readback2", rule_of(readings), measure, seed=SEED, script=__file__)


def rule_of(readings: str) -> control.Rule:
    """
    Raises:
        ValueError: An unknown reading of the words.
    """
    if readings not in readback.READINGS:
        raise ValueError(f"readings are one of {readback.READINGS}, not {readings!r}")
    return RULE if readings == "legacy" else dataclasses.replace(RULE, changes=RULE.changes + "\n" + READINGS_CHANGES)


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
    box = control_box(args.readings)
    print(box.header(sources.banner(*page.provenance)))
    world = readback.World.build()
    text, _ = make_text(args.text, args.space, page, world, args.readings)
    batches = shard_batches(args.space, args.shard, args.shards, args.limit, args.readings)
    machines = shard_machines(args.space, batches)
    size = len(machines)
    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, box.sha, args.job) or {"space": args.space, "text": args.text, "shard": args.shard, "shards": args.shards, "limit": args.limit, "batches": list(batches), "registration": box.sha, "sources": box.registration["sources"], "readings": args.readings, "searches": {}}
    state: dict[str, dict] = {}
    for name, got in record["searches"].items():
        state[name] = {"scores": decode_array(got["scores"]), "read": decode_array(got["read"], np.uint8) / 255, "done": got["done"], "seconds": got["seconds"], "languages": got.get("languages")}

    def checkpoint() -> None:
        record["searches"] = {name: {"scores": encode(s["scores"]), "read": encode(np.round(s["read"] * 255), np.uint8), "done": s["done"], "seconds": s["seconds"], "languages": s["languages"]} for name, s in state.items()}
        if path is not None:
            search_result.save(path, record, push=args.job is not None)

    done = sum(s["done"] for s in state.values())
    progress = report.Progress(report.job_name(path), total=len(args.searches) * len(batches), part=args.space, unit="batch", done=done, checkpoint=checkpoint)
    reader = Reader(world, args.tol, anchor=args.space in SUBSPACES, readings=args.readings)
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
    box = control_box(args.readings)
    print(box.header(sources.banner(*page.provenance)))
    world = readback.World.build()
    anchor = args.space in SUBSPACES
    qonly = getattr(args, "qonly", None)
    if qonly is not None and not anchor:
        raise ValueError(f"--qonly {qonly} needs the anchor (space {', '.join(SUBSPACES)}), not {args.space}")
    classes = power_classes(args.space)
    mine = power_slice(args.space, args.shard, args.shards)
    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, box.sha, args.job) or {"space": args.space, "mode": "power", "shard": args.shard, "shards": args.shards, "registration": box.sha, "sources": box.registration["sources"], "readings": args.readings, "plants": []} | ({} if qonly is None else {"qonly": qonly})
    if record.get("qonly") != qonly:
        raise ValueError(f"{path}: a checkpoint of qonly {record.get('qonly')}, not {qonly}")

    def checkpoint() -> None:
        if path is not None:
            search_result.save(path, record, push=args.job is not None)

    todo = [(c, r) for c in mine for r in range(POWER_REPLICATES)][: args.limit or None]
    progress = report.Progress(report.job_name(path), total=len(todo), part="power", unit="plant", done=len(record["plants"]), checkpoint=checkpoint)
    reader = Reader(world, args.tol, anchor=anchor, qonly=qonly, readings=args.readings)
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
        text, truth = plant(page, world, machine, rng, skip=2000 + 9000 * (r + 1) + 37 * c, anchor=anchor, qonly=qonly, readings=args.readings)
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
    from box.score import sigma_bands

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
    stream = sigma_bands.latin_stream(NPOS * letters)
    lengths_all = sigma_bands.hand_lengths()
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
        sigmas = sigma_bands.grid_sigmas(pages)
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

READINGS_CHANGES = """\
T135, 30 Oct (the analysis of the VM, docs/distributed/vm/vm1_rozbor.md), a registration of its own before any run
  under it: --readings all reads every reading of a word (the canon: alternatives by occurrence), not its first
  canonical one (legacy, as the waves ran: the shortest, then the first in order; a bench always eet, sh always
  d e e; 85 of f66r's 287 words have more than one reading). The letter unit walks the word's readings folded into
  one automaton (readback.Lattice), every path weighted by the book units of its readings: log2 P(word | machine) /
  P(word | book units) with both sides summed over the readings (the order inside a bench and the sign of sh are
  not seen); verbose the same weighted mean in place of the best reading; a word step (wave 3: the count) moves
  the beak per end class of the readings; decode takes the best reading and path. The texts the search writes
  (plants, Timm) are drawn as the manuscript shows them (readback.drawn: e + X + e together, X in k t p f s r d y,
  a bench with probability 0.5, read in every order). legacy reads words of one reading bit for bit as all.
  Predicted: the controls pass as under legacy; a plant whose machine writes benches in other orders than the
  canonical one reads better (excess, read back) than under legacy; f66r: no prediction (the question)."""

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


def power_parts(space: str, readings: str = "legacy") -> int:
    """
    Parts of ~PART_SECONDS: a plant under the anchor ~23 s (phase A3, x86), with input 4's distinction ~1.5 x (local
    probe 28 Oct); readings all x READINGS_POWER_COST (timed 30 Oct, one letter plant of 2aq4 and of 3aq4 on one host:
    113 s against ~40 s, 158 s against 59 s; decode and the distinctions walk the lattice in Python; verbose less).
    """
    return max(1, math.ceil(power_seconds(space, readings) / (PART_SECONDS - PART_OVERHEAD)))


def power_seconds(space: str, readings: str = "legacy") -> float:
    seconds = POWER_INPUT4_SECONDS if space in SPACE_INPUT else POWER_ANCHOR_SECONDS if space in SUBSPACES else POWER_PLANT_SECONDS
    return len(power_classes(space)) * POWER_REPLICATES * seconds * (READINGS_POWER_COST if readings == "all" else 1.0)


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


READINGS_PREFIX = "geo_readback2f"
READINGS_JOBS = {"controls": "geo_readback2f_controls_jobs.txt", "manuscript": "geo_readback2f_manuscript_jobs.txt", "power": "geo_readback2f_power_jobs.txt"}


def jobs6(args: argparse.Namespace) -> None:
    """
    The job files of wave 2 again under --readings all (T135; not queued, the rerun is RemoteFox's decision; names
    geo_readback2f_<space>_*, the registration of READINGS_CHANGES), input 2 (2aq) and input 4 (2aq4) alike: the
    controls (Timm's five seeds and the full plants against their 10 conditioned dealt wheels), f66r against its three
    null families x 20, the power for both values of qonly; the parts cut and dealt by READINGS_COST.
    """
    files: dict[str, list[str]] = {kind: [] for kind in READINGS_JOBS}
    for space in (*VERDICT_SPACES, *INPUT_VERDICT_SPACES):
        for text in texts_of(space):
            searches = ["real"] + [f"{family}:{k}" for family, draws in draws_of(text) for k in range(1, draws + 1)]
            parts = parts_for(space, text, "all")
            for search in searches:
                for shard in range(parts):
                    line = f"geo_readback2: run --readings all --space {space} --text {text} --searches {search} --shard {shard} --shards {parts} --job {READINGS_PREFIX}_{space}_{text}_{search.replace(':', '')}_{shard:02d}"
                    files["manuscript" if text == "manuscript" else "controls"].append(line)
        parts = power_parts(space, "all")
        for qonly in QONLY:
            files["power"] += [f"geo_readback2: power --readings all --space {space} --qonly {qonly} --shard {shard} --shards {parts} --job {READINGS_PREFIX}_{space}_power_{QONLY_TAGS[qonly]}_{shard:02d}" for shard in range(parts)]
    for kind, lines in files.items():
        Path(READINGS_JOBS[kind]).write_text("\n".join(lines) + "\n")
        print(f"{len(lines)} jobs -> {READINGS_JOBS[kind]}")
    for space in (*VERDICT_SPACES, *INPUT_VERDICT_SPACES):
        print(rerun_cost(space))


def rerun_cost(space: str) -> str:
    """The model's core-hours of a space's rerun (controls, f66r, the power for both qonly), legacy beside all (x86 one thread)."""
    out = []
    for readings in readback.READINGS:
        searches = {kind: 0.0 for kind in ("controls", "manuscript")}
        for text in texts_of(space):
            count = 1 + sum(n for _, n in draws_of(text))
            seconds = search_cost(space, readings=readings) * TEXT_COST[text_kind(text)] + parts_for(space, text, readings) * PART_OVERHEAD
            searches["manuscript" if text == "manuscript" else "controls"] += count * seconds
        power = len(QONLY) * (power_seconds(space, readings) + power_parts(space, readings) * PART_OVERHEAD)
        total = sum(searches.values()) + power
        out.append(f"{readings} {total / 3600:.0f} (controls {searches['controls'] / 3600:.0f}, f66r {searches['manuscript'] / 3600:.0f}, power {power / 3600:.0f})")
    return f"{space}: core-hours " + "; ".join(out)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mode", choices=("run", "power", "sieve", "beside", "jobs", "jobs2", "jobs3", "jobs4", "jobs5", "jobs6"))
    p.add_argument("--space", choices=ALL_SPACES, default="2a")
    p.add_argument("--text", default="manuscript")
    p.add_argument("--searches", nargs="+", default=["real"], help="run: real, signs:K, wheel:K, lines:K")
    p.add_argument("--shard", type=int, default=0)
    p.add_argument("--shards", type=int, default=1)
    p.add_argument("--limit", type=int, default=0, help="run, beside: the first LIMIT batches of a space only; power: the first LIMIT plants of the part (0: all; a small run end to end)")
    p.add_argument("--nulls", type=int, default=10, help="beside: dealt wheels")
    p.add_argument("--tol", type=float, default=search_result.TOL)
    p.add_argument("--qonly", choices=QONLY, default=None, help="power under the anchor: a piece that is q alone written as q or as the next piece (none: as phase A2 ran, nothing)")
    p.add_argument("--readings", choices=readback.READINGS, default="all", help="run, power: every reading of a word (all, T135) or its first canonical one (legacy: waves 1-3 as they ran)")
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
    {"run": run, "power": power, "sieve": sieve, "beside": beside, "jobs": jobs, "jobs2": jobs2, "jobs3": jobs3, "jobs4": jobs4, "jobs5": jobs5, "jobs6": jobs6}[args.mode](args)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
