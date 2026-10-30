"""
Geometric search with reading back, wave 3 on f66r: the step of the wheel by the count of i (and of e). Does a
machine of wave 2's q space (2aq: the q writers of 2a, q a jump to qokar), whose scribe turns the wheel by the
number of i of the a family (or of e) he has just written, read f66r back into Latin above the three nulls, its
Timm floor and 50 bits; and where it does not, could the test have seen it, and could it tell the count step from
the same machine without it?

His words (RemoteFox): 26 Oct (TODO P0, I225) "the number of steps of the wheel, when you turn right / left, or
which wheel you read from"; "what follows i? ... it has to be measured per page". 27 Oct, to the agent's proposal of
a step by the number of i of the last piece (I240): "I agree with the agent and the turn by the number of i, this
is just what confuses me [ain against aiin], so it should be checked. I do not know whether to apply the same to the
number of e". The controller's reading (NOT his words): ain and aiin are one sign of the wheel, the number of i is
the trace of a turn. The wheel has the a family with i only as aiin (7 x: opaiin, saiin ring 1; daiin x 2,
chedaiin, aiin ring 3; aiin ring 4) and aiir (daiir ring 1); the book writes ain in 14-35 % of the family.

The machine (wave 2's 2aq, imported, not changed: its registration holds its script's sha256) with a new value of
the step axis. After every word the beak turns by the count the scribe wrote in it:
  icount     the i of the word's last a-family unit with i (ain 1, aiin 2, aiiin 3, also with r), in the
             batch's sense;
  icount_nr  the same, the sense by the ending: nr +1 = n with the sense, r against it; nr -1 the other way round
             (his "right / left"; which ending turns which way is an axis, both values);
  ecount     every e of the word (ch = e e = 2; a bench e X e counts its two e, as the canon writes it): the one
             count of e every reading agrees on. The last run of e is not one: under the canon's open order of a
             bench (tee / ete / eet, sh's nine) its length changes with the reading, and a count the reader cannot
             read back cannot steer the wheel (sieve_readback: reading back must be unambiguous).
  iecount    not built: with one source of the count (below) the i and the e of a word are one number, against I222
             (e and i two independent knobs); two sources are another axis, not cheap (+25 % of the space).
How the scribe makes the count (the scribe adds nothing: the count is what the procedure gives, never filler).
The line cuts a piece of the wheel as in wave 2; the scribe writes its a-family unit with k i (aiin -> a + k i + n,
aiir -> a + k i + r) and every run of free e (the wheel's e and ch units) as k e; a bench (sh, s.e.e on the wheel)
is one drawn sign and is written as drawn. k in 1, 2, 3 is set by
  source state   k = 1 + beak mod 3 (the beak's row item when the piece is written; wave 2's i:state,
                 icount_instruction's plant step): the count carries no letter, the turn is a function of the state;
  source place   k = 1 + (row place of the plain letter) mod 3: the count carries a third of the letter.
Then the beak turns by k (the last a unit's; for e every e of the word) times the click:
  click 1        one row item (one place of the row, 1/68 of a turn, 5.3 degrees): the smallest turn wave 2 can
                 see, its lines run through the row items' middles and the state is the item under the pointer; a
                 turn of less (1/17 of a place) reads the same pieces as no turn and is not a value;
  click 17       a quarter of the row (the row of seventeen stands four times round): the pointer keeps its row
                 letter, the other rings move a quarter (wave 1's step quarter, per count).
So the wheel's daiin (ring 3, 242-253 deg) is written dain, daiin or daiiin and the beak turns 1, 2 or 3 clicks;
the reader inverts it: dain in the text says k = 1 (under state: the beak stands at 0 mod 3) and turns the beak on 1.
Count step, source, click and the n / r sense are the agent's (axes, not his); the step itself he agreed to.

Space 3aq = 2aq's 198 blocks (everything but the step) x the 16 new step values (icount, icount_nr +1 / -1,
ecount x source state / place x click 1 / 17) x 2aq's keys, less two (kept): an i step where the block's line
never cuts an a unit with i on the real wheel (12 blocks: it would turn only by the scribe's foreign units, filler),
and icount_nr where every ending the block writes turns with the sense (68 blocks write n only: there n+ r- is
icount on everything the machine writes); 2752 batches, 478 656 machines. The turn is read off the text (the word as written,
its first canonical reading: a-family units and the number of e are the same in every reading), so the reader
folds it into the next word's turn (Moved: a reset overrides it) and wave 2's Reader and decode run unchanged.
Measure, nulls, floor, threshold, power: wave 2's (geo_readback2's docstring), under the anchor (q a jump, dealt
wheels on which the batch picks qokar), Timm's five seeds as in 2aq (the same texts).
Control  box.control, registered here before anything is measured: four full plants (PLANTS, every new axis value
         in one of them; F 0.1, 4 % local slips, the shape of f66r, q a jump), each searched over the whole space
         against 10 dealt wheels: above them, its batch the best but for the unit (a thread for a ruler), read
         back >= 0.15, above its machine's floor + 50; Timm's seeds held out below the other four's floor + 50.
Power    per class (geometry x output x unit x step x count x source x nr; shape, piece, click and key drawn) 10
         power plants as the full ones, under the anchor; and beside, never a check, the distinction: the plant's
         machine against the same key without the count step (step none and wave 1's word steps length / wordlast
         / cipherlast / cipherclass, the drawn count; and the count made but no turn) on the real wheel and 3 dealt
         wheels: excess gap > 50 bits = the step can be told apart; a class where it cannot is reported as such
         (the axis indistinguishable there: a statement of power, not an error).
Verdict  geo_readback3_floor.py (its own registration over these checkpoints, as wave 2).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback3.py jobs
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback3.py jobs2   (the power for both values of qonly)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback3.py show > geo_readback3_show_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback3.py run --text plantC1 --searches real --shard 0 --shards 4 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback3_floor.py checkpoints/geo_readback3b_*.json > geo_readback3b_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback3.py jobs3   (3aq4: 2aq4's blocks, the letter on ring 4; --space 3aq4 on run / power)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback3.py jobs4   (T135: 3aq and 3aq4 again under --readings all, the default of
  run and power since; --readings legacy reads a word by its first canonical reading, as wave 3 ran)
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
import functools
import dataclasses
import numpy as np
from pathlib import Path
from box.wheel import readback
from collections import Counter
from box.plaintext import latin17
from dataclasses import dataclass
from box.score import search_result
from box.wheel import machine_spaces
from bruteforcers.geo_readback import geo_readback2 as g2

from box import control
from box import report
from box import sources

NPOS = machine_spaces.NPOS
NPLACE = machine_spaces.NPLACE
SEED = 2710
SPACE = "3aq"
BASE = "2aq"
SPACES3 = {"3aq": "2aq", "3aq4": "2aq4"}
SOURCES = ("state", "place")
CLICKS = (1, NPLACE)
COUNTS = (1, 2, 3)
OLD_STEPS = ("none", *readback.WORD_STEPS)
A_FAMILY = machine_spaces.A_FAMILY
MARGIN = g2.MARGIN
READ_LINE = g2.READ_LINE
POWER_LINE = g2.POWER_LINE
POWER_REPLICATES = g2.POWER_REPLICATES
COUNTERPART_DRAWS = 3
TIMMS = g2.TIMMS
FAMILIES = g2.FAMILIES
STEP_VALUES = tuple(
    value
    for source in SOURCES
    for click in CLICKS
    for value in (("icount", "i", source, click, 0), ("icount_nr", "i", source, click, 1), ("icount_nr", "i", source, click, -1), ("ecount", "e", source, click, 0))
)


@dataclass(frozen=True)
class Batch3(machine_spaces.Batch):
    """
    A batch of wave 2 with a count step: what the count counts (i of the a family, e), what sets it (source), the
    click of the turn (row items a count) and, for icount_nr, which ending turns with the sense (nr). Step none: the
    count made, no turn (the distinction's counterpart).
    """

    count: str = "i"
    source: str = "state"
    click: int = 1
    nr: int = 0

    def describe(self) -> str:
        beak = "" if self.r1beak == 308 else f" r1beak {self.r1beak}"
        nr = {1: " n+ r-", -1: " n- r+", 0: ""}[self.nr]
        turn = f" x{self.click}" if self.step != "none" else ", no turn"
        entry = "" if self.input == 2 else f" in {self.input}"
        return f"{self.unit} {self.shape} {self.piece} step {self.step} [{self.count} from {self.source}{nr}{turn}] {self.geometry}{beak}{entry} out {self.output}"


def drawn(batch: machine_spaces.Batch) -> machine_spaces.Batch:
    """The wave 2 batch with the same lines and pieces (step none, the count as drawn)."""
    return machine_spaces.Batch(batch.unit, batch.shape, batch.piece, "none", batch.geometry, batch.output, batch.e16, batch.trigger, batch.ivalue, batch.r1beak, batch.input)


def count_at(source: str, sigma: int, offset: int) -> int:
    """k of the count where the beak stands at sigma and the plain letter's place at sigma + offset."""
    if source == "state":
        return 1 + sigma % 3
    return 1 + (sigma + offset) % NPLACE % 3


def with_i(unit: str, k: int) -> str:
    found = A_FAMILY.match(unit)
    return f"a{'i' * k}{found.group(2)}" if found else unit


def free_e(unit: readback.Unit3) -> bool:
    """A unit of the wheel that is e only in every reading (e, ch); a bench (s.e.e) is not."""
    return all(reading and set(reading) == {"e"} for reading in unit.readings)


def produce(units: tuple[readback.Unit3, ...], count: str, k: int) -> tuple[readback.Unit3, ...]:
    """
    The units of a piece as the scribe writes them under the count k: every a-family unit with i gets k i; every
    run of free e units (e, ch) becomes k e on the run's arc; benches as drawn.
    """
    if count == "i":
        return tuple(dataclasses.replace(u, readings=tuple(tuple(with_i(x, k) for x in r) for r in u.readings)) for u in units)
    out: list[readback.Unit3] = []
    run: list[readback.Unit3] = []
    for unit in (*units, None):
        if unit is not None and free_e(unit):
            run.append(unit)
            continue
        if run:
            out.append(readback.Unit3((("e",) * k,), run[0].start, run[-1].end))
            run = []
        if unit is not None:
            out.append(unit)
    return tuple(out)


def produced_pieces(items, piece: str, count: str, k: int) -> readback.PieceTable:
    """gr.PieceTable.of (wave 1, locked) with the count made in every piece after it is cut."""
    entries = []
    for item in items:
        units = item.units
        if piece == "whole" or len(units) == 1:
            entries.append((item.start, item.end, readback.readings_of(produce(units, count, k))))
            continue
        if piece == "glyph":
            raise ValueError("the glyph piece is not in wave 2")
        middles = [(unit.start + (unit.end - unit.start) % 360 / 2) % 360 for unit in units]
        bounds = [item.start, *middles, item.end]
        for b in range(len(units) + 1):
            part = units[:b] if piece == "before" else units[b:]
            entries.append((bounds[b], bounds[b + 1], readback.readings_of(produce(part or units, count, k))))
    return readback.PieceTable(np.array([e[0] for e in entries]), np.array([e[1] for e in entries]), [e[2] for e in entries])


class Produced(machine_spaces.Wheel):
    """A wheel whose pieces carry the count k (wave 2's geometry, the angles shared with the wheel it is made of)."""

    def __init__(self, base: machine_spaces.Wheel, count: str, k: int) -> None:
        super().__init__(base.table)
        self._angles = base._angles
        self.count, self.k = count, k

    def pieces(self, ring: int, piece: str) -> readback.PieceTable:
        if (ring, piece) not in self._pieces:
            self._pieces[(ring, piece)] = produced_pieces(self.table.rings[ring], piece, self.count, self.k)
        return self._pieces[(ring, piece)]


class Wheel3(machine_spaces.Wheel):
    """
    Wave 2's wheel (a wave 2 batch reads and writes on it bit for bit as on g2.Wheel) that also knows the count
    batches: a cell (beak, offset) writes the piece of the wheel with the count k its source gives there.
    """

    def __init__(self, table: readback.WheelTable) -> None:
        super().__init__(table)
        self._produced: dict = {}
        self._counted: dict = {}

    def produced(self, count: str, k: int) -> Produced:
        if (count, k) not in self._produced:
            self._produced[(count, k)] = Produced(self, count, k)
        return self._produced[(count, k)]

    def cells(self, batch: machine_spaces.Batch, ring: int, tol: float, qonly: str | None = None) -> machine_spaces.Cells:
        if not isinstance(batch, Batch3):
            return super().cells(batch, ring, tol, qonly)
        key = (batch.count, batch.source, *g2.block_key(batch), ring, tol, qonly)
        if key not in self._counted:
            self._counted[key] = self.counted_cells(batch, ring, tol, qonly)
        return self._counted[key]

    def counted_cells(self, batch: Batch3, ring: int, tol: float, qonly: str | None = None) -> machine_spaces.Cells:
        proxy = drawn(batch)
        per_k = {k: self.produced(batch.count, k).cells(proxy, ring, tol, qonly) for k in COUNTS}
        found: list[set] = []
        arrow = np.zeros(NPOS * NPLACE, dtype=bool)
        for cell in range(NPOS * NPLACE):
            got = per_k[count_at(batch.source, *divmod(cell, NPLACE))]
            found.append({got.cores[j] for j in got.index[cell] if j < len(got.cores)})
            arrow[cell] = got.arrow[cell]
        cores = sorted(set().union(*found))
        position = {core: k for k, core in enumerate(cores)}
        index = np.full((NPOS * NPLACE, max(len(cell) for cell in found)), len(cores))
        for cell, cell_cores in enumerate(found):
            index[cell, : len(cell_cores)] = [position[core] for core in cell_cores]
        by_last: dict[str, list[int]] = {}
        for k, core in enumerate(cores):
            by_last.setdefault(core[-1], []).append(k)
        return machine_spaces.Cells(cores, index, by_last, arrow)

    def written(self, batch: machine_spaces.Batch, ring: int, sigma: int, offset: int, qonly: str | None = None) -> tuple[tuple[str, ...], bool]:
        if not isinstance(batch, Batch3):
            return super().written(batch, ring, sigma, offset, qonly)
        return self.produced(batch.count, count_at(batch.source, sigma, offset)).written(drawn(batch), ring, sigma, offset, qonly)


def turn_of(batch: machine_spaces.Batch, units: tuple[str, ...]) -> int:
    """The count a word written as `units` turns the beak by, signed by the ending for icount_nr (0: no turn)."""
    if not isinstance(batch, Batch3) or batch.step == "none":
        return 0
    if batch.count == "e":
        return units.count("e")
    last = next((found for unit in reversed(units) if (found := A_FAMILY.match(unit))), None)
    if last is None:
        return 0
    k = len(last.group(1))
    if batch.step == "icount_nr":
        return k * (batch.nr if last.group(2) == "n" else -batch.nr)
    return k


def move_of(batch: machine_spaces.Batch, units: tuple[str, ...]) -> int:
    """The beak's move after the word: the count x the click, in the batch's sense."""
    return batch.sense * (batch.click if isinstance(batch, Batch3) else 0) * turn_of(batch, units)


@dataclass
class Moved(readback.Page):
    """A page whose words turn the beak after them (moves[t] after word t): added to the next word's turn unless it resets."""

    moves: tuple = ()

    def events(self, table, member) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        reset, turn, origin = super().events(table, member)
        turn = turn.copy()
        turn[1:] += np.where(reset[1:] < 0, np.array(self.moves[:-1], dtype=turn.dtype), 0)
        return reset, turn, origin


def moved(page: readback.Page, batch: machine_spaces.Batch) -> readback.Page:
    """The page as a count batch reads it (the turn of every word from its first canonical reading); else the page."""
    if not isinstance(batch, Batch3) or batch.step == "none":
        return page
    moves = tuple(move_of(batch, readback.Page.canonical(word)) for word in page.words)
    return Moved(page.lines, page.line_row, page.row_sign, page.blocks, page.provenance, moves=moves)


class Reader3(g2.Reader):
    """
    Wave 2's reader; a count batch slips with no move inside the word. legacy: the page read with the turns of the
    words' first canonical readings folded in (as wave 3 ran); all: the turn after every end class of a word, as
    that class reads (T135; the same turn where a reset does not follow, and a reset forgets the beak either way).
    """

    def run(self, page, wheel, batch, members, *args, **kwargs):
        return super().run(moved(page, batch) if self.readings == "legacy" else page, wheel, batch, members, *args, **kwargs)

    def ends_moved(self, batch) -> bool:
        return super().ends_moved(batch) or (self.readings != "legacy" and counts(batch))

    def word_end(self, mass, batch, keys, t, reading, wheel):
        mass = super().word_end(mass, batch, keys, t, reading, wheel)
        if self.readings == "legacy" or not counts(batch):
            return mass
        return np.roll(mass, move_of(batch, reading), axis=1)

    def slip(self, alpha, batch, model, units, wheel):
        if not isinstance(batch, Batch3):
            return super().slip(alpha, batch, model, units, wheel)
        return g2.matmul(alpha, model.mixture(((1, 1.0),) if batch.unit == "verbose" else model.slip_lengths))


def decode(page, reader: g2.Reader, wheel: machine_spaces.Wheel, machine: machine_spaces.Machine, lm=None) -> list:
    return g2.decode(moved(page, machine.batch) if reader.readings == "legacy" else page, reader, wheel, machine, lm)


def counts(batch: machine_spaces.Batch) -> bool:
    """A batch whose scribe turns the wheel by a count he wrote."""
    return isinstance(batch, Batch3) and batch.step != "none"


def write(page, wheel: machine_spaces.Wheel, machine: machine_spaces.Machine, plain, scribe=lambda word: word, lengths=None, grouped=None, pieces_log=None, beaks=None, anchor: bool = False, qonly: str | None = None) -> list[tuple[str, ...]]:
    """
    geo_readback2.write (no hook for a turn read off the word just written) with the count step: after the word the
    beak turns by what the scribe wrote (move_of, his slips and foreign units included, as the reader sees the
    text). A wave 2 batch writes bit for bit as there, a piece that is q alone as qonly says (geo_readback2.write).
    beaks: the beak at the start of every word.

    Raises:
        ValueError: anchor, and the machine cannot pick qokar on this wheel.
    """
    b, m = machine.batch, machine.member
    reset, turn, origin = machine_spaces.events(page, wheel.table, b, m)
    stream = [letter for word in plain for letter in word] if lengths is not None else []
    passes = wheel.passes(b.step, b.sense) if b.trigger == "pass" else None
    jumps = machine_spaces.anchored(page)[1] if anchor else np.zeros(page.size, dtype=bool)
    target = machine_spaces.jump_target(wheel, b) if jumps.any() else None
    if jumps.any() and target is None:
        raise ValueError(f"{machine.describe()} cannot pick qokar on wheel {wheel.name}")
    at, sigma, out = 0, machine_spaces.start_of(b), []
    for t in range(len(lengths) if lengths is not None else len(plain)):
        if reset[t] >= 0:
            sigma = int(reset[t])
        sigma = (sigma + int(turn[t])) % NPOS
        head: tuple[str, ...] = ()
        if jumps[t]:
            sigma = int(target[sigma])
            head = ("q",)
        if beaks is not None:
            beaks.append(sigma)
        word: tuple[int, ...] = ()
        written: tuple[str, ...] = head
        cut: list[tuple[str, ...]] = []
        letters = iter(plain[t]) if lengths is None else None
        while True:
            letter = next(letters, None) if lengths is None else (stream[at] if at < len(stream) else None)
            if letter is None:
                break
            place = (int(origin[t]) + m.direction * letter) % NPLACE
            ring = b.ring(machine_spaces.parity_of(page, t, len(word), b.unit))
            offset = (place - sigma) % NPLACE
            piece, arrow = wheel.written(b, ring, sigma, offset, qonly if anchor else None)
            if anchor and not (qonly == "q" and machine_spaces.q_only(wheel.cut_piece(b, ring, sigma, offset))):
                piece = machine_spaces.without_q(piece)
            if lengths is not None and len(written) > len(head) and len(written) + len(piece) - lengths[t] > lengths[t] - len(written):
                break
            if lengths is not None:
                at += 1
            if arrow:
                sigma = (sigma - 1) % NPOS
            if passes is not None:
                piece = piece + machine_spaces.SIXTEEN[b.e16] * int(passes[sigma, letter])
            word += (letter,)
            written += piece
            cut.append(piece)
            sigma = machine_spaces.after_letter(sigma, letter, b.step, b.sense, wheel)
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
        sigma = (sigma + move_of(b, letters_written)) % NPOS
    return out


def plant(page: readback.Page, world: readback.World, machine: machine_spaces.Machine, rng: random.Random, skip: int = 2000, wheel: machine_spaces.Wheel | None = None, log: dict | None = None, qonly: str | None = None, readings: str = "legacy") -> tuple[readback.Page, g2.Truth]:
    """
    geo_readback2.plant under the anchor with the count step's writer: Latin across the words cut at f66r's word
    lengths (verbose: a word a letter), the plant's own column of signs, F 0.1 foreign units, 4 % local slips that
    never make a q; q a jump where f66r has a word with q, a piece that is q alone as qonly says; readings all: the
    words as the manuscript shows them (geo_readback2.lined). log gets the pieces and the beaks.

    Raises:
        ValueError: Under qonly, an empty word (the manuscript has none; the scribe never writes nothing).
    """
    wheel = wheel or Wheel3(world.real)
    column = page.with_signs([rng.choice(page.row_sign) for _ in page.row_sign])
    spec = control.PlantSpec(phi=0.0, errors=readback.ERR, foreign=readback.FOREIGN)
    grouped: list = []
    pieces: list = []
    beaks: list = []
    scribe = lambda word: g2.scribe_without_q(word, world.book, spec, rng)
    if machine.batch.unit == "verbose":
        plain = [(letter,) for letter in world.lm.letters_of(latin17.PLANT_TEXT, page.size, skip=skip)]
        written = write(column, wheel, machine, plain, scribe, grouped=grouped, pieces_log=pieces, beaks=beaks, anchor=True, qonly=qonly)
    else:
        plain = [(letter,) for letter in world.lm.letters_of(latin17.PLANT_TEXT, 8 * page.size, skip=skip)]
        lengths = [len(readback.Page.canonical(word)) for word in page.words]
        written = write(column, wheel, machine, plain, scribe, lengths=lengths, grouped=grouped, pieces_log=pieces, beaks=beaks, anchor=True, qonly=qonly)
    if qonly is not None and not all(written):
        raise ValueError(f"{machine.describe()}: {sum(1 for word in written if not word)} empty words under qonly {qonly}")
    if log is not None:
        log |= {"pieces": pieces, "beaks": beaks, "written": written}
    return column.with_lines(g2.lined(written, column, readings)), g2.Truth(machine, grouped)


@functools.cache
def base_batches() -> tuple[machine_spaces.Batch, ...]:
    """One batch of 2aq per block (its step none): what the count steps are added to."""
    return tuple(b for b in machine_spaces.space_batches(BASE) if b.step == "none")


def with_step(base: machine_spaces.Batch, step: str, count: str, source: str, click: int, nr: int) -> Batch3:
    fields = {f.name: getattr(base, f.name) for f in dataclasses.fields(machine_spaces.Batch)}
    return Batch3(**(fields | {"step": step}), count=count, source=source, click=click, nr=nr)


@functools.cache
def endings(base: machine_spaces.Batch) -> frozenset[str]:
    """
    The endings (n, r) of the a-family units with i that the block's line cuts on the real wheel in some cell of
    its output rings (the first line, as the scribe writes: geo_readback2.Wheel.write_cell).
    """
    wheel = machine_spaces.real_wheel()
    out = set()
    for ring in {base.ring(0), base.ring(1)}:
        pieces = wheel.pieces(ring, base.piece)
        for angle in np.unique(wheel.angles(base.geo, base.shape, ring, base.r1beak, base.input)[0][0]):
            out |= {found.group(2) for unit in pieces.pick(float(angle)) if (found := A_FAMILY.match(unit))}
    return frozenset(out)


def kept(base: machine_spaces.Batch, value: tuple) -> bool:
    """
    Out: an i step where the block's line never cuts an a unit with i on the real wheel (it would turn only by the
    scribe's foreign units, filler); icount_nr where every ending the block writes turns with the sense (nr +1 and
    no r, nr -1 and no n): there it is icount on everything the machine writes.
    """
    step, count, _, _, nr = value
    found = endings(base)
    if count == "i" and not found:
        return False
    return not (step == "icount_nr" and found <= {"n" if nr == 1 else "r"})


@functools.cache
def space_batches() -> tuple[Batch3, ...]:
    """Every batch of 3aq: 2aq's blocks x STEP_VALUES (less what kept() leaves out), the step innermost (a block shares its count tables)."""
    return tuple(with_step(base, *value) for base in base_batches() for value in STEP_VALUES if kept(base, value))


def space_members(geometry: str) -> tuple[machine_spaces.Member, ...]:
    return machine_spaces.space_members(BASE, geometry)


@functools.cache
def space_layout() -> tuple[tuple[int, int], ...]:
    out, at = [], 0
    for batch in space_batches():
        n = len(space_members(batch.geometry))
        out.append((at, n))
        at += n
    return tuple(out)


def space_size() -> int:
    start, n = space_layout()[-1]
    return start + n


@functools.cache
def batch_position() -> dict[Batch3, int]:
    return {batch: k for k, batch in enumerate(space_batches())}


def machine_at(index: int) -> machine_spaces.Machine:
    layout = space_layout()
    k = int(np.searchsorted([start for start, _ in layout], index, side="right")) - 1
    batch = space_batches()[k]
    return machine_spaces.Machine(batch, space_members(batch.geometry)[index - layout[k][0]])


def machine_index(machine: machine_spaces.Machine) -> int:
    k = batch_position()[machine.batch]
    return space_layout()[k][0] + space_members(machine.batch.geometry).index(machine.member)


def counterparts(batch: Batch3) -> tuple[machine_spaces.Batch, ...]:
    """The same lines and keys without the count step: 2aq's batches of the block with step none and the word steps (count as drawn), and the count made but no turn."""
    key = g2.block_key(batch)
    old = tuple(b for b in machine_spaces.space_batches(BASE) if g2.block_key(b) == key and b.step in OLD_STEPS)
    return (*old, with_step(drawn(batch), "none", batch.count, batch.source, 1, 0))


def counterpart_label(batch: machine_spaces.Batch) -> str:
    return f"none [{batch.count} from {batch.source}, no turn]" if isinstance(batch, Batch3) else batch.step


@functools.cache
def blocks(limit: int = 0) -> tuple[tuple[int, ...], ...]:
    out: dict[tuple, list[int]] = {}
    for k, batch in enumerate(space_batches()[: batch_limit(limit)]):
        out.setdefault(g2.block_key(batch), []).append(k)
    return tuple(tuple(v) for v in out.values())


def batch_limit(limit: int) -> int:
    return min(limit, len(space_batches())) if limit else len(space_batches())


def used_size(limit: int) -> int:
    start, n = space_layout()[batch_limit(limit) - 1]
    return start + n


COST_STEP = {"letter": 1.6, "verbose": 1.0}
COST_BUILD = {"letter": 1.0, "verbose": 0.55}
COST_ALTERNATING = 1.12


def batch_cost(batch: Batch3, readings: str = "legacy") -> float:
    """
    Seconds of one batch on f66r at one thread on geo_readback2's reference (x86): timed 27 Oct on blocks of plantC1
    (letter T34 r1 53 s, letter T3 alt13 43 s, verbose T3 alt13 12 s for 16 batches) and scaled by the ratio of
    geo_readback2's own step length on the same host to its model (letter 2.0, verbose 0.9); readings all x
    geo_readback2.READINGS_COST of its unit.
    """
    keys = len(space_members(batch.geometry))
    seconds = COST_STEP[batch.unit] * (0.06 + 0.94 * keys / g2.COST_ROWS) * g2.COST_SHAPE[batch.unit][batch.shape]
    return seconds * (COST_ALTERNATING if batch.alternating else 1.0) * (g2.READINGS_COST[batch.unit] if readings == "all" else 1.0)


def block_cost(block: tuple[int, ...], readings: str = "legacy") -> float:
    """A block's batches and its count tables (3 counts x i / e, twice when the output alternates)."""
    batches = space_batches()
    first = batches[block[0]]
    return COST_BUILD[first.unit] * (2 if first.alternating else 1) + sum(batch_cost(batches[k], readings) for k in block)


def search_cost(limit: int = 0, readings: str = "legacy") -> float:
    return sum(block_cost(block, readings) for block in blocks(limit))


def parts_for(text: str, readings: str = "legacy") -> int:
    return max(1, math.ceil(search_cost(readings=readings) * g2.TEXT_COST[g2.text_kind(text)] / (g2.PART_SECONDS - g2.PART_OVERHEAD)))


@functools.cache
def assignment(shards: int, limit: int = 0, readings: str = "legacy") -> tuple[tuple[int, ...], ...]:
    """geo_readback2.assignment over 3aq: blocks to parts by measured cost, the costliest first to the lightest part."""
    loads = [0.0] * shards
    parts: list[list[int]] = [[] for _ in range(shards)]
    for block in sorted(blocks(limit), key=lambda b: (-block_cost(b, readings), b)):
        k = min(range(shards), key=lambda i: (loads[i], i))
        loads[k] += block_cost(block, readings)
        parts[k] += block
    return tuple(tuple(sorted(part)) for part in parts)


def shard_machines(batches: tuple[int, ...]) -> np.ndarray:
    layout = space_layout()
    return np.concatenate([np.arange(layout[k][0], layout[k][0] + layout[k][1]) for k in batches]) if batches else np.zeros(0, dtype=np.int64)


POWER_CLASS_KEYS = ("geometry", "r1beak", "output", "unit", "step", "count", "source", "nr")


def power_class(batch: Batch3) -> tuple:
    """The class the power is told for: everything but the shape, the piece and the click (drawn per plant)."""
    return tuple(getattr(batch, key) for key in POWER_CLASS_KEYS)


@functools.cache
def power_classes() -> tuple[tuple, ...]:
    return tuple(dict.fromkeys(power_class(b) for b in space_batches()))


PLANTS_OF = {
    "3aq": {
        "plantC1": machine_spaces.Machine(with_step(machine_spaces.Batch("letter", "thread", "whole", "none", "T3", "alt13"), "icount", "i", "state", 1, 0), machine_spaces.Member("line", "place", "next", 1, 7)),
        "plantC2": machine_spaces.Machine(with_step(machine_spaces.Batch("letter", "beak", "whole", "none", "T234", "alt13"), "icount_nr", "i", "place", NPLACE, 1), machine_spaces.Member("block", "place", "reset", -1, 0)),
        "plantC3": machine_spaces.Machine(with_step(machine_spaces.Batch("verbose", "thread", "whole", "none", "T3", "alt13"), "icount_nr", "i", "state", NPLACE, -1), machine_spaces.Member("line", "order", "next", 1, 12)),
        "plantC4": machine_spaces.Machine(with_step(machine_spaces.Batch("letter", "thread", "whole", "none", "T34", "alt13"), "ecount", "e", "place", 1, 0), machine_spaces.Member("line", "place", "reset", -1, 3)),
    },
    "3aq4": {
        "plantC1": machine_spaces.Machine(with_step(machine_spaces.Batch("letter", "thread", "whole", "none", "T4", "alt13", input=4), "icount", "i", "state", 1, 0), machine_spaces.Member("line", "place", "next", 1, 7)),
        "plantC2": machine_spaces.Machine(with_step(machine_spaces.Batch("letter", "beak", "whole", "none", "T34", "alt13", input=4), "icount_nr", "i", "place", NPLACE, 1), machine_spaces.Member("block", "place", "reset", -1, 0)),
        "plantC3": machine_spaces.Machine(with_step(machine_spaces.Batch("verbose", "thread", "whole", "none", "T234", "alt13", input=4), "icount_nr", "i", "state", NPLACE, -1), machine_spaces.Member("line", "order", "next", 1, 12)),
        "plantC4": machine_spaces.Machine(with_step(machine_spaces.Batch("letter", "thread", "whole", "none", "T34", "alt13", input=4), "ecount", "e", "place", 1, 0), machine_spaces.Member("line", "place", "reset", -1, 3)),
    },
}
PLANTS = PLANTS_OF[SPACE]


def enter(space: str) -> None:
    """
    The space this process reads, set once before anything is computed: 3aq (wave 2's 2aq, the letter on the row)
    or 3aq4 (2aq4, the letter on ring 4's alphabet). The space's tables are cached per process, so they are dropped.

    Raises:
        ValueError: An unknown space.
    """
    global SPACE, BASE, PLANTS
    if space not in SPACES3:
        raise ValueError(f"space {space!r}: one of {', '.join(SPACES3)}")
    SPACE, BASE, PLANTS = space, SPACES3[space], PLANTS_OF[space]
    for cached in (base_batches, space_batches, space_layout, batch_position, blocks, assignment, power_classes):
        cached.cache_clear()


def texts() -> tuple[str, ...]:
    return (*PLANTS, *TIMMS, "manuscript")


def make_text(name: str, page: readback.Page, world: readback.World, readings: str = "legacy") -> tuple[readback.Page, g2.Truth | None]:
    """
    f66r and Timm's five seeds as in 2aq (the same texts, geo_readback2.make_text), or a full plant of 3aq.

    Raises:
        ValueError: An unknown text.
    """
    if name == "manuscript" or name in TIMMS:
        return g2.make_text(name, BASE, page, world, readings)
    if name not in PLANTS:
        raise ValueError(f"unknown text {name!r}")
    return plant(page, world, PLANTS[name], random.Random(SEED + sum(map(ord, name))), readings=readings)


class DealtWheels(g2.DealtWheels):
    """geo_readback2.DealtWheels (the k-th draw on which the batch picks qokar) with the count step's wheels."""

    def wheel(self, j: int) -> Wheel3:
        if j in self.wheels:
            self.wheels[j] = self.wheels.pop(j)
        else:
            if len(self.wheels) >= g2.DEALT_KEEP:
                del self.wheels[next(iter(self.wheels))]
            self.wheels[j] = Wheel3(readback.null_draw("wheel", None, self.real.table, j)[1])
        return self.wheels[j]


def null_wheel(family: str, page, real: Wheel3, k: int) -> tuple[object, Wheel3]:
    null_page, table = readback.null_draw(family, page, real.table, k)
    return null_page, real if table is real.table else Wheel3(table)


def search(reader: Reader3, page, wheel_of, batches: tuple[int, ...], progress, label: str, scores: np.ndarray, read: np.ndarray, start: int = 0, stop: int | None = None) -> None:
    """
    geo_readback2.search over 3aq: the part's batches[start:stop] on one page, every batch on its wheel.

    Raises:
        ValueError: A batch that cannot pick qokar on its wheel.
    """
    layout = space_layout()
    at = sum(layout[k][1] for k in batches[:start])
    for i in range(start, len(batches) if stop is None else stop):
        batch = space_batches()[batches[i]]
        members = list(space_members(batch.geometry))
        wheel = wheel_of(batch)
        if not machine_spaces.q_states(wheel, batch).any():
            raise ValueError(f"{label}: {batch.describe()} cannot pick qokar on wheel {wheel.name}")
        total, explained = reader.run(page, wheel, batch, members)
        scores[at : at + len(members)] = total
        read[at : at + len(members)] = explained.mean(1)
        at += len(members)
        progress.advance(1, f"{label} {i + 1}/{len(batches)}")


def language_top(reader: Reader3, page, wheel_of, machines: np.ndarray, scores: np.ndarray, top: int = readback.LANG_TOP) -> list[list]:
    model, names = reader.languages()
    out = []
    for at in np.argsort(-scores)[:top]:
        machine = machine_at(int(machines[at]))
        values, _ = reader.run(page, wheel_of(machine.batch), machine.batch, [machine.member] * len(names), model)
        best = int(values.argmax())
        out.append([int(machines[at]), names[best], round(float(values[best]), 2), round(float(scores[at]), 2)])
    return out


def control_box(readings: str = "legacy") -> control.Control:
    """The registration of a run: geo_readback3's RULE, under --readings all with geo_readback2's READINGS_CHANGES."""
    if readings not in readback.READINGS:
        raise ValueError(f"readings are one of {readback.READINGS}, not {readings!r}")
    rule = RULE if readings == "legacy" else dataclasses.replace(RULE, changes=RULE.changes + "\n" + g2.READINGS_CHANGES)
    return control.Control("geo_readback3", rule, measure, seed=SEED, script=__file__)


def run(args: argparse.Namespace) -> None:
    """A pool piece: some searches of one text over a part of 3aq's batches, under the anchor (as geo_readback2.run)."""
    page = readback.Page.of_f66r()
    box = control_box(args.readings)
    print(box.header(sources.banner(*page.provenance)))
    world = readback.World.build()
    text, _ = make_text(args.text, page, world, args.readings)
    batches = assignment(args.shards, args.limit, args.readings)[args.shard]
    machines = shard_machines(batches)
    path = Path(args.checkpoint) if args.checkpoint else None
    record = g2.load(path, box.sha, args.job) or {"space": SPACE, "text": args.text, "shard": args.shard, "shards": args.shards, "limit": args.limit, "batches": list(batches), "registration": box.sha, "sources": box.registration["sources"], "readings": args.readings, "searches": {}}
    state: dict[str, dict] = {}
    for name, got in record["searches"].items():
        state[name] = {"scores": g2.decode_array(got["scores"]), "read": g2.decode_array(got["read"], np.uint8) / 255, "done": got["done"], "seconds": got["seconds"], "languages": got.get("languages")}

    def checkpoint() -> None:
        record["searches"] = {name: {"scores": g2.encode(s["scores"]), "read": g2.encode(np.round(s["read"] * 255), np.uint8), "done": s["done"], "seconds": s["seconds"], "languages": s["languages"]} for name, s in state.items()}
        if path is not None:
            search_result.save(path, record, push=args.job is not None)

    done = sum(s["done"] for s in state.values())
    progress = report.Progress(report.job_name(path), total=len(args.searches) * len(batches), part=SPACE, unit="batch", done=done, checkpoint=checkpoint)
    reader = Reader3(world, args.tol, anchor=True, readings=args.readings)
    real = Wheel3(world.real)
    dealt = DealtWheels(real)
    for search_name in args.searches:
        s = state.setdefault(search_name, {"scores": np.full(len(machines), np.nan), "read": np.zeros(len(machines)), "done": 0, "seconds": 0.0, "languages": None})
        if s["languages"] is not None:
            continue
        family, _, draw = search_name.partition(":")
        unit, wheel = (text, real) if family == "real" else null_wheel(family, text, real, int(draw))
        wheel_of = (lambda batch, k=int(draw): dealt.draw(batch, k)) if family == "wheel" else (lambda batch, w=wheel: w)
        started = time.time()
        while s["done"] < len(batches):
            search(reader, unit, wheel_of, batches, progress, f"{args.text} {search_name}", s["scores"], s["read"], start=s["done"], stop=s["done"] + 1)
            s["done"] += 1
            s["seconds"] += time.time() - started
            started = time.time()
        s["languages"] = language_top(reader, unit, wheel_of, machines, s["scores"])
        s["seconds"] += time.time() - started
        best = int(np.nanargmax(s["scores"]))
        print(f"{search_name}: best {s['scores'][best]:.1f} ({machine_at(int(machines[best])).describe()}), {s['seconds']:.0f} s", flush=True)
        progress.put(f"{search_name} done", force=True)
    record["finished"] = True
    progress.finish()
    checkpoint()


def excess_of(reader: Reader3, text, real: Wheel3, wheels: list, batch: machine_spaces.Batch, member: machine_spaces.Member) -> tuple[float, float]:
    """A machine's score on the real wheel and its excess over the mean of `wheels`."""
    own, _ = reader.run(text, real, batch, [member])
    null = [reader.run(text, wheel, batch, [member])[0][0] for wheel in wheels]
    return float(own[0]), float(own[0] - np.mean(null))


def distinction(reader: Reader3, text, real: Wheel3, dealt: DealtWheels, machine: machine_spaces.Machine) -> dict[str, float]:
    """
    The machine's excess and its counterparts' (counterparts: no count step) over the first COUNTERPART_DRAWS dealt
    wheels of the batch, and the gap = the machine's less the best counterpart's.
    """
    wheels = [dealt.draw(machine.batch, k) for k in range(1, COUNTERPART_DRAWS + 1)]
    out = {"own": excess_of(reader, text, real, wheels, machine.batch, machine.member)[1]}
    for batch in counterparts(machine.batch):
        out[counterpart_label(batch)] = excess_of(reader, text, real, wheels, batch, machine.member)[1]
    out["gap"] = out["own"] - max(v for k, v in out.items() if k != "own")
    return out


def power(args: argparse.Namespace) -> None:
    """
    The power plants of a slice of classes (geometry x output x unit x step x count x source x nr): per class
    POWER_REPLICATES plants, each written by a machine of the class (shape, piece, click and key drawn) as the full
    plants, under the anchor; its excess over the 10 dealt wheels of its batch, its read back, and the distinction.
    --qonly: a piece that is q alone written and read as q or as the piece one glyph further on (the same machines
    and texts for both).
    """
    page = readback.Page.of_f66r()
    box = control_box(args.readings)
    print(box.header(sources.banner(*page.provenance)))
    world = readback.World.build()
    qonly = getattr(args, "qonly", None)
    classes = power_classes()
    lo, hi = len(classes) * args.shard // args.shards, len(classes) * (args.shard + 1) // args.shards
    path = Path(args.checkpoint) if args.checkpoint else None
    record = g2.load(path, box.sha, args.job) or {"space": SPACE, "mode": "power", "shard": args.shard, "shards": args.shards, "registration": box.sha, "sources": box.registration["sources"], "readings": args.readings, "plants": []} | ({} if qonly is None else {"qonly": qonly})
    if record.get("qonly") != qonly:
        raise ValueError(f"{path}: a checkpoint of qonly {record.get('qonly')}, not {qonly}")

    def checkpoint() -> None:
        if path is not None:
            search_result.save(path, record, push=args.job is not None)

    todo = [(c, r) for c in range(lo, hi) for r in range(POWER_REPLICATES)][: args.limit or None]
    progress = report.Progress(report.job_name(path), total=len(todo), part="power", unit="plant", done=len(record["plants"]), checkpoint=checkpoint)
    reader = Reader3(world, args.tol, anchor=True, qonly=qonly, readings=args.readings)
    real = Wheel3(world.real)
    dealt = DealtWheels(real)
    for c, r in todo[len(record["plants"]) :]:
        rng = random.Random(f"{SEED} power {c} {r}" if SPACE == "3aq" else f"{SEED} power {SPACE} {c} {r}")
        batch = rng.choice([b for b in space_batches() if power_class(b) == classes[c]])
        machine = machine_spaces.Machine(batch, rng.choice(space_members(batch.geometry)))
        text, truth = plant(page, world, machine, rng, skip=2000 + 9000 * (r + 1) + 37 * c, wheel=real, qonly=qonly, readings=args.readings)
        started = time.time()
        apart = distinction(reader, text, real, dealt, machine)
        own, explained = reader.run(text, real, batch, [machine.member])
        null = [reader.run(text, dealt.draw(batch, k), batch, [machine.member])[0][0] for k in range(1, g2.PLANT_DRAWS[0][1] + 1)]
        back = latin17.letters_back(decode(text, reader, real, machine), truth.plain)
        entered = {} if batch.input == 2 else {"input 2": g2.input2_distinction(reader, text, real, dealt, machine, float(own[0]), null)}
        record["plants"].append({"class": c, "replicate": r, "machine": machine_index(machine), "excess": float(own[0] - np.mean(null)), "score": float(own[0]), "null sd": float(np.std(null, ddof=1)), "read": float(explained[0].mean()), "read back": back, "distinction": apart, "seconds": round(time.time() - started, 1)} | entered)
        for wheel in [real, *dealt.wheels.values()]:
            wheel.spans.clear()
        progress.advance(1, f"class {c + 1}/{len(classes)}")
    record["finished"] = True
    progress.finish()
    checkpoint()
    plants = record["plants"]
    entered = [p["input 2"] for p in plants if "input 2" in p]
    apart = f", told apart from input 2 {sum(map(g2.told_apart, entered))} of {len(entered)}" if entered else ""
    print(f"{len(plants)} power plants{f' (qonly {qonly})' if qonly else ''}, classes {lo}..{hi - 1} of {len(classes)}; median excess {np.median([p['excess'] for p in plants]):.1f} bits, median gap to no step {np.median([p['distinction']['gap'] for p in plants]):.1f} bits{apart}, {np.mean([p['seconds'] for p in plants]):.0f} s a plant")


CHANGES = """\
registered 27 Oct 2026 before any measurement of wave 3 (no pool run, no f66r number of this space seen).
His words: 26 Oct (TODO P0, I225) „počet kroků kola, kdy točíš doprava/doleva, nebo z jakého kola čteš“; „co
  následuje za i? … musí se měřit per stránku“. 27 Oct: „souhlasím s agentkou a otočením o počet i, právě tohle mě
  mate [ain proti aiin], tak by to chtělo prověřit. nevím jestli vztáhnout to samý i na počet e“.
The controller's reading (not his words): ain / aiin are one sign of the wheel, the number of i the trace of a turn.
The agent's (axes, not his): the turn after the word by the last a unit's i (icount), its sense by the ending
  (icount_nr, both assignments), by every e of the word (ecount; ch = 2, a bench's two e count: the run is not
  readable under the canon's open bench order); the count made by the scribe from the wheel's piece (a + k i + n /
  r, runs of free e as k e, benches as drawn), k = 1 + beak mod 3 (state) or 1 + the plain letter's row place mod 3
  (place); click 1 row item or 17 (a quarter); iecount not built (one source makes i and e one number, I222).
Before the pool, known from wave 2 and taken over: the floor per machine from Timm's five seeds under the anchor,
  the plants above it + 50, 10 power plants a class, (a) needs read >= 0.15; the check 'best machine is the plant's
  batch but for the unit, a thread for a ruler' (geo_readback2_floor SHAPE_CHANGES: a ruler writes its first line,
  the thread's); power plants under the anchor (wave 2's phase A read them without it); no sieve, no beside.
The distinction (beside, never a check): the plant's machine against its key without the count step (step none and
  the word steps with the count as drawn; the count made but no turn) on the real wheel and 3 dealt wheels; a gap
  <= 50 bits = the step not told apart there, reported per class as power.
before the power under qonly (jobs geo_readback3c_3aq_power_qq_* / _qp_*: none of its plants seen), after
  geo_readback3b's power ran with a piece that is q alone written as nothing (empty verbose words, letters that wrote
  nothing; geo_readback_qonly_probe section 3). RemoteFox (28 Oct), asked what the scribe writes when the piece is q
  alone, (a) nothing or (b) another piece: „mno, nevím. buď opíše q, nebo opíše kus“. The controller: an axis of two
  values, nothing out. Taken over from geo_readback2 (its CHANGES of the same day, the agent's): qonly "q" writes the
  piece as q, "piece" writes the piece one glyph further on (qokar's before pieces q -> qo: o), the reader inverts
  each; the count step is untouched (q and o are no a unit and no e). This script's writer takes the value as
  geo_readback2.write; qonly None = as geo_readback3b ran (run, plants and Timm unchanged bit for bit). The readers of
  qonly read f66r and Timm otherwise than geo_readback3b's runs only where geo_readback2's do (the piece before; Timm
  in verbose under "q"); f66r 3aq lies far below its T + 50 (excess -552 bits, above floor -602, T + 50 = 1611;
  geo_readback3b_run.txt), so the power is told against those runs (geo_readback3_floor QONLY_CHANGES). Predicted:
  both tables near geo_readback3b's power. Job names
  geo_readback3c_3aq_power_qq_* and _qp_* (data/geo_readback3_power_qonly_jobs.txt), 2 x 64 parts as before.
before wave 3 with the letter entered on ring 4 (space 3aq4, jobs geo_readback3d_3aq_*: no text of input 4 read in the
  pool, no f66r number of input 4 seen; the local pass read the plants and Timm only). RemoteFox (TODO T120): 26 Oct,
  the row of ring 2 „4× se opakuje a možná, jak přepisuješ slovo, jdeš do dalších kvadrantů“, ring 4
  „taky má abecedu“; 28 Oct „nemusí to být latinka na 2, možná je na 4, ale spíš na 2“. The axis input of geo_readback2 (its
  CHANGES of the same day, the agent's: ring 4's alphabet of 17 signs on 30 items, the key of wave 2's kind, the item
  under ring 2's pointer or the first after it, the row's glyph in front, static batches out). 3aq4 = 2aq4's blocks
  (the batches of 2a entered on 4 that pick qokar) x the 16 count steps, kept() as 3aq (its endings read on the
  lines of input 4): 2968 batches, 516 672 machines, 224 power classes. 3aq stays bit for bit (enter("3aq"), the
  default). The count source place is the letter's place in ring 4's alphabet. Plants: plantC4 as in 3aq entered on
  4; plantC1 (T3), plantC2 (beak T234), plantC3 (T3) cannot pick qokar on 4 or are static there: the same steps,
  keys and units on T4 (C1), the shape beak on T34 (C2), T234 (C3). The checks as registered. Beside the count step's
  distinction, the one from input 2 (geo_readback2.input2_distinction: the plant read by its batch and key with the
  letter on the row, 3 conditioned dealt wheels each; gap > 50 bits or input 2 cannot pick qokar = told apart), a
  share per class. Runs as geo_readback3b (qonly None), the power under qonly q and piece as geo_readback3c; the
  verdict by geo_readback3_floor.py --space 3aq4 under a registration of its own. Predicted: as 3aq's controls, the
  input 2 twins far below; f66r inside the nulls. Job names geo_readback3d_3aq_* (data/geo_readback3d_*_jobs.txt)."""

PREDICTION = """\
the full plants far above their dealt wheels, the best machine of each its batch but for the unit, read back
  0.2-0.5; plantC4 (ecount: the e of every piece set by the letter's place) the strongest distinction, the i steps
  weaker: the a family is a few pieces of the wheel (aiin x 7, aiir x 1), most words turn by nothing;
Timm under the anchor: the floor as in 2aq (the same texts);
power per class: as 2aq's step none where the count rarely turns (icount, output ring 1 only), the distinction
  small there; higher with ecount; click 17 moves more of the wheel than click 1;
f66r: inside the nulls (excess < 0) in most classes."""

RULE = control.Rule(
    holds="candidate >= 1",
    checks=(
        control.Check("plants above the dealt wheels", tuple(PLANTS), "excess > 0", "every"),
        control.Check("best machine is the plant's batch but for the unit, a thread for a ruler", tuple(PLANTS), "same but unit, ruler as thread >= 1", "every"),
        control.Check("plants read back", tuple(PLANTS), "read back >= 0.15", "every"),
        control.Check("plants above their floor + 50", tuple(PLANTS), "above floor > 0", "every"),
        control.Check("Timm held out below the other seeds' floor + 50", tuple(f"{name} held out" for name in TIMMS), "above floor <= 0", "every"),
    ),
    power=None,
    show=("G", "excess", "above floor", "candidate", "rank", "true rank", "true gap", "same but unit, ruler as thread", "read back", "read", "gap to no step"),
    prediction=g2.MEANING + "\n" + PREDICTION + f"\nPer class: power = the share of its {POWER_REPLICATES} power plants whose machine's excess over its 10 dealt wheels less\n  its Timm floor clears T + {MARGIN:.0f} bits, T = the largest null G of f66r's three families, the full plants and Timm's\n  seeds; 'no' where f66r is not (a) and power >= {POWER_LINE}, else 'below resolution'; told apart = the share whose gap\n  to no step > {MARGIN:.0f} bits.",
    changes=CHANGES,
)

LINE_SHAPES = {"thread", "ruler"}


def measure(data, rng) -> dict[str, object]:
    """
    geo_readback2.measure over 3aq (the floor in the wheel family only, excess = the smallest margin, above floor =
    excess - 50, candidate needs read >= 0.15) and for a plant: its batch the winner but for the unit, a thread for
    a ruler; its rank, gap, read back and the gap to no step (the distinction).
    """
    found, truth, floor, read_back, gap = data
    real = found["real"]
    out: dict[str, object] = {}
    margins, ranks = [], []
    for family in [f for f in FAMILIES if f in found]:
        stats = g2.statistic(real, found[family], floor if family == "wheel" else 0.0)
        out[f"G {family}"] = stats["G"]
        out[f"null G max {family}"] = stats["null G max"]
        margins.append(stats["margin"])
        ranks.append(stats["rank"])
    raw = real - found["wheel"].mean(0)
    wheel = raw - floor
    best = int(wheel.argmax())
    excess = float(min(margins))
    read = float(found["read"][best])
    out |= {"G": float(wheel.max()), "G raw": float(raw.max()), "excess": excess, "above floor": excess - MARGIN, "candidate": int(excess - MARGIN > 0 and read >= READ_LINE), "rank": max(ranks), "best": machine_at(best).describe(), "read": read}
    if truth is not None:
        k = machine_index(truth)
        winner = machine_at(best).batch
        shape = winner.shape if {winner.shape, truth.batch.shape} <= LINE_SHAPES else truth.batch.shape
        out["same but unit, ruler as thread"] = int(winner == dataclasses.replace(truth.batch, unit=winner.unit, shape=shape))
        out["true rank"] = int((wheel > wheel[k]).sum()) + 1 if k < len(wheel) else math.nan
        out["true gap"] = float(wheel.max() - wheel[k]) if k < len(wheel) else math.nan
        out["read back"] = read_back
        out["gap to no step"] = gap
    return out


def show(args: argparse.Namespace) -> None:
    """
    For the eyes, on the real wheel in the wheel's letters: what the scribe writes from every a-family piece with i
    of ring 1 and 3 under each source and the turn that follows; a full plant's first lines (plain, written, beak);
    where the plants' counts come from (the machine's pieces or the scribe's foreign units and slips).
    """
    world = readback.World.build()
    page = readback.Page.of_f66r()
    real = Wheel3(world.real)
    print(control_box().header(sources.banner(*page.provenance)))
    print("1. The wheel's a family with i, written under the count (thread, whole piece, T34; the cell (beak, offset) where the line cuts it):")
    base = machine_spaces.Batch("letter", "thread", "whole", "none", "T34", "alt13")
    for ring in (1, 3):
        seen = set()
        for sigma in range(NPOS):
            for offset in range(NPLACE):
                piece = real.written(base, ring, sigma, offset)[0]
                if not any(A_FAMILY.match(u) for u in piece) or (piece, sigma % 3) in seen:
                    continue
                seen.add((piece, sigma % 3))
                rows = []
                for source in SOURCES:
                    batch = with_step(base, "icount_nr", "i", source, 1, 1)
                    written = real.written(batch, ring, sigma, offset)[0]
                    rows.append(f"{source}: {'.'.join(written):14} turn {turn_of(batch, written):+d} (icount_nr n+; icount {turn_of(with_step(base, 'icount', 'i', source, 1, 0), written):+d})")
                print(f"  ring {ring} beak {sigma:2d} offset {offset:2d}: drawn {'.'.join(piece):12} -> " + " | ".join(rows))
    print("\n   e (ecount): pieces with runs of free e, under the count k (benches as drawn):")
    for item in [it for it in [*world.real.rings[1], *world.real.rings[3]] if any(free_e(u) for u in it.units)][:8]:
        drawn_units = readback.readings_of(item.units)[0]
        print(f"  {item.text:12} drawn {'.'.join(drawn_units):16} " + " ".join(f"k={k}: {'.'.join(readback.readings_of(produce(item.units, 'e', k))[0])}" for k in COUNTS) + f"; ecount turns {drawn_units.count('e')} e as drawn")
    reader = Reader3(world, anchor=True)
    for name, machine in PLANTS.items():
        log: dict = {}
        text, truth = plant(page, world, machine, random.Random(SEED + sum(map(ord, name))), wheel=real, log=log)
        made = sum(1 for cut in log["pieces"] for piece in cut for u in piece if (A_FAMILY.match(u) if machine.batch.count == "i" else u == "e"))
        seen = sum(1 for word in log["written"] for u in word if (A_FAMILY.match(u) if machine.batch.count == "i" else u == "e"))
        turns = [turn_of(machine.batch, w) for w in log["written"]]
        print(f"\n2. {name}: {machine.describe()}")
        print(f"   counted units in the text {seen}, made by the machine's pieces {made} (the rest: the scribe's foreign units and slips, F 0.1, 4 %); words that turn {sum(1 for t in turns if t)} of {len(turns)}, turns {dict(sorted(Counter(turns).items()))}")
        decoded = decode(text, reader, real, machine)
        print(f"   read back {latin17.letters_back(decoded, truth.plain):.2f} of the letters by its own machine on the real wheel")
        at = 0
        for line in page.lines[:3]:
            words = []
            for _ in line:
                plain = "".join(latin17.LETTERS17[x] for x in truth.plain[at])
                read = decoded[at]
                shown = "?" if read is None else "".join(latin17.LETTERS17[x] for x in ((read,) if isinstance(read, int) else read))
                words.append(f"{plain}->{'.'.join(log['written'][at])}@{log['beaks'][at]}{f'{turns[at]:+d}' if turns[at] else ''}={shown}")
                at += 1
            print("   " + " ".join(words))


def jobs(args: argparse.Namespace) -> None:
    """
    The job files (not queued): the controls (Timm x 5, the full plants against 10 dealt wheels, the power plants)
    and f66r against its three nulls x 20. Names geo_readback3b_* since the canon of 26 Oct (sh with y, a new
    registration); the first run was geo_readback3_3aq_* (geo_readback3_controls / manuscript_jobs.txt).
    """
    if SPACE != "3aq":
        raise ValueError(f"jobs writes the job files of 3aq (geo_readback3b_*), not {SPACE}: jobs3 writes 3aq4's")
    controls, manuscript = [], []
    for text in texts():
        searches = ["real"] + [f"{family}:{k}" for family, draws in g2.draws_of(text) for k in range(1, draws + 1)]
        parts = parts_for(text)
        for search_name in searches:
            for shard in range(parts):
                line = f"geo_readback3: run --text {text} --searches {search_name} --shard {shard} --shards {parts} --job geo_readback3b_{SPACE}_{text}_{search_name.replace(':', '')}_{shard:02d}"
                (manuscript if text == "manuscript" else controls).append(line)
    shards = power_parts()
    controls += [f"geo_readback3: power --shard {shard} --shards {shards} --job geo_readback3b_{SPACE}_power_{shard:02d}" for shard in range(shards)]
    for path, lines in ((args.out, controls), (args.out_manuscript, manuscript)):
        Path(path).write_text("\n".join(lines) + "\n")
        print(f"{len(lines)} jobs -> {path}")
    print(f"search cost {search_cost() / 3600:.2f} core-hours a text (f66r; plants and Timm x {g2.TEXT_COST['plant']}); {len(space_batches())} batches, {space_size()} machines, {len(power_classes())} power classes")


POWER_PLANT_SECONDS = 40.0
POWER_QONLY_JOBS = "geo_readback3_power_qonly_jobs.txt"


def jobs2(args: argparse.Namespace) -> None:
    """
    The job file of the power of 3aq for both values of qonly (not queued; names geo_readback3c_3aq_power_qq_* and
    _qp_*): the parts, machines and texts of geo_readback3b's power, a piece that is q alone written and read as q or
    as the next piece.
    """
    if SPACE != "3aq":
        raise ValueError(f"jobs2 writes the power of 3aq (geo_readback3c_*), not {SPACE}: jobs3 writes 3aq4's")
    shards = power_parts()
    lines = [f"geo_readback3: power --qonly {qonly} --shard {shard} --shards {shards} --job geo_readback3c_{SPACE}_power_{g2.QONLY_TAGS[qonly]}_{shard:02d}" for qonly in g2.QONLY for shard in range(shards)]
    Path(POWER_QONLY_JOBS).write_text("\n".join(lines) + "\n")
    print(f"{len(lines)} jobs -> {POWER_QONLY_JOBS}")


INPUT4_PREFIX = "geo_readback3d_3aq"
INPUT4_JOBS = {"controls": "geo_readback3d_controls_jobs.txt", "manuscript": "geo_readback3d_manuscript_jobs.txt", "power": "geo_readback3d_power_jobs.txt"}


def jobs3(args: argparse.Namespace) -> None:
    """
    The job files of wave 3 with the letter entered on ring 4 (3aq4 = 2aq4's blocks x the count steps, not queued;
    names geo_readback3d_3aq_*, the registration of INPUT_CHANGES): the controls (Timm's five seeds and plantC1-C4
    of input 4 against 10 conditioned dealt wheels), f66r against its three nulls x 20, and the power for both
    values of qonly with both distinctions (no count step; input 2).
    """
    enter("3aq4")
    files: dict[str, list[str]] = {kind: [] for kind in INPUT4_JOBS}
    for text in texts():
        searches = ["real"] + [f"{family}:{k}" for family, draws in g2.draws_of(text) for k in range(1, draws + 1)]
        parts = parts_for(text)
        for search_name in searches:
            for shard in range(parts):
                line = f"geo_readback3: run --space {SPACE} --text {text} --searches {search_name} --shard {shard} --shards {parts} --job {INPUT4_PREFIX}_{text}_{search_name.replace(':', '')}_{shard:02d}"
                files["manuscript" if text == "manuscript" else "controls"].append(line)
    shards = power_parts()
    files["power"] = [f"geo_readback3: power --space {SPACE} --qonly {qonly} --shard {shard} --shards {shards} --job {INPUT4_PREFIX}_power_{g2.QONLY_TAGS[qonly]}_{shard:02d}" for qonly in g2.QONLY for shard in range(shards)]
    for kind, lines in files.items():
        Path(INPUT4_JOBS[kind]).write_text("\n".join(lines) + "\n")
        print(f"{len(lines)} jobs -> {INPUT4_JOBS[kind]}")
    print(f"{SPACE}: {len(space_batches())} batches, {space_size()} machines, {len(power_classes())} power classes; search cost {search_cost() / 3600:.2f} core-hours a text (f66r; plants and Timm x {g2.TEXT_COST['plant']})")


def power_parts(readings: str = "legacy") -> int:
    return max(1, math.ceil(power_seconds(readings) / (g2.PART_SECONDS - g2.PART_OVERHEAD)))


def power_seconds(readings: str = "legacy") -> float:
    """The power plants' seconds; readings all x geo_readback2.READINGS_POWER_COST."""
    return len(power_classes()) * POWER_REPLICATES * POWER_PLANT_SECONDS * (g2.READINGS_POWER_COST if readings == "all" else 1.0)


READINGS_PREFIX = "geo_readback3e"
READINGS_JOBS = {"controls": "geo_readback3e_controls_jobs.txt", "manuscript": "geo_readback3e_manuscript_jobs.txt", "power": "geo_readback3e_power_jobs.txt"}


def jobs4(args: argparse.Namespace) -> None:
    """
    The job files of wave 3 again under --readings all (T135; not queued, the rerun is RemoteFox's decision; names
    geo_readback3e_<space>_*, the registration of geo_readback2.READINGS_CHANGES), input 2 (3aq) and input 4 (3aq4):
    the controls (Timm's five seeds and plantC1-C4 against 10 conditioned dealt wheels), f66r against its three nulls
    x 20, the power for both values of qonly; the parts cut and dealt by geo_readback2.READINGS_COST.
    """
    files: dict[str, list[str]] = {kind: [] for kind in READINGS_JOBS}
    costs = []
    entered = SPACE
    for space in SPACES3:
        enter(space)
        for text in texts():
            searches = ["real"] + [f"{family}:{k}" for family, draws in g2.draws_of(text) for k in range(1, draws + 1)]
            parts = parts_for(text, "all")
            for search_name in searches:
                for shard in range(parts):
                    line = f"geo_readback3: run --readings all --space {space} --text {text} --searches {search_name} --shard {shard} --shards {parts} --job {READINGS_PREFIX}_{space}_{text}_{search_name.replace(':', '')}_{shard:02d}"
                    files["manuscript" if text == "manuscript" else "controls"].append(line)
        shards = power_parts("all")
        files["power"] += [f"geo_readback3: power --readings all --space {space} --qonly {qonly} --shard {shard} --shards {shards} --job {READINGS_PREFIX}_{space}_power_{g2.QONLY_TAGS[qonly]}_{shard:02d}" for qonly in g2.QONLY for shard in range(shards)]
        costs.append(rerun_cost(space))
    enter(entered)
    for kind, lines in files.items():
        Path(READINGS_JOBS[kind]).write_text("\n".join(lines) + "\n")
        print(f"{len(lines)} jobs -> {READINGS_JOBS[kind]}")
    print("\n".join(costs))


def rerun_cost(space: str) -> str:
    """The model's core-hours of the entered space's rerun (controls, f66r, the power for both qonly), legacy beside all (x86 one thread)."""
    out = []
    for readings in readback.READINGS:
        searches = {kind: 0.0 for kind in ("controls", "manuscript")}
        for text in texts():
            count = 1 + sum(n for _, n in g2.draws_of(text))
            seconds = search_cost(readings=readings) * g2.TEXT_COST[g2.text_kind(text)] + parts_for(text, readings) * g2.PART_OVERHEAD
            searches["manuscript" if text == "manuscript" else "controls"] += count * seconds
        power = len(g2.QONLY) * (power_seconds(readings) + power_parts(readings) * g2.PART_OVERHEAD)
        total = sum(searches.values()) + power
        out.append(f"{readings} {total / 3600:.0f} (controls {searches['controls'] / 3600:.0f}, f66r {searches['manuscript'] / 3600:.0f}, power {power / 3600:.0f})")
    return f"{space}: core-hours " + "; ".join(out)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mode", choices=("run", "power", "jobs", "jobs2", "jobs3", "jobs4", "show"))
    p.add_argument("--space", choices=tuple(SPACES3), default=SPACE, help="3aq: the letter on the row (wave 2's 2aq); 3aq4: on ring 4's alphabet (2aq4)")
    p.add_argument("--text", default="manuscript")
    p.add_argument("--searches", nargs="+", default=["real"], help="run: real, signs:K, wheel:K, lines:K")
    p.add_argument("--shard", type=int, default=0)
    p.add_argument("--shards", type=int, default=1)
    p.add_argument("--limit", type=int, default=0, help="run: the first LIMIT batches only; power: the first LIMIT plants of the part (0: all)")
    p.add_argument("--tol", type=float, default=search_result.TOL)
    p.add_argument("--qonly", choices=g2.QONLY, default=None, help="power: a piece that is q alone written as q or as the next piece (none: as geo_readback3b ran, nothing)")
    p.add_argument("--readings", choices=readback.READINGS, default="all", help="run, power: every reading of a word (all, T135) or its first canonical one (legacy: wave 3 as it ran)")
    p.add_argument("--checkpoint", default=None)
    p.add_argument("--job", default=None)
    p.add_argument("--out", default="geo_readback3b_controls_jobs.txt")
    p.add_argument("--out-manuscript", default="geo_readback3b_manuscript_jobs.txt")
    args = p.parse_args()
    enter(args.space)
    if args.mode == "run" and args.text not in texts():
        p.error(f"--text {args.text} is not a text of {SPACE}: {', '.join(texts())}")
    return args


def main() -> None:
    args = parse_args()
    {"run": run, "power": power, "jobs": jobs, "jobs2": jobs2, "jobs3": jobs3, "jobs4": jobs4, "show": show}[args.mode](args)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
