"""
The sieve of machines with every axis of 22 Oct 2026 (RemoteFox, 22 Oct: "we are not to pick one hypothesis; we are
to build something that tests all of them, as several families if need be, put it into the pool and learn
something"; and: every scribe (hand) may have used another setting and another algorithm). The machine, its text,
its readback and its targets per hand; the pool family is sieve_pool.py.

Machine   the grammar of sieve_grammar.py (VSTUP . 0-2 of POHYB/UPRAVA . VYSTUP, a rule of turning: driver x k; the
          drivers of 23 Oct 2026, autokey, prevfirst and a skip, in Setting) and,
          as axes, never fixed:
          cell      which item of a cell (a cell is a SIGN, skill rule 5) the scribe writes from: any (at random, as
                    sieve_grammar.generate), one (the first in the ring's order that writes at the turn), beak (the
                    item nearest to the beak, the v of ring 4 at 307 degrees, which turns with the inner wheel),
                    quarter (the item in quarter 1, the row's first repetition from 309 degrees; only without a
                    quarter automaton: with one, the automaton's quarter is control input, see below).
          output    VYSTUP ring 1-4 x (spoke, above, below as sieve_grammar; arc: the stretch of the output ring
                    exactly over the arc of the item the letter sits on after the moves, not a whole item: the
                    exact angle under the letter). The input ring is any of 1-4 already (VSTUP). Span
                    (sieve_grammar, 24 Oct 2026): the output from the unit entered, its own spaces
                    (span_programs, sieve_pool l2u / l2uo).
          quarters  a quarter automaton: none, or a graph over the four quarters of the row (quarter 1 at the top,
                    clockwise, as on the wheel): inscriptions (the eight inscriptions of the centre: every quarter
                    to every other, remotefox_analyza_kola.md "Prechodovy graf stredu"), hands (1->2,4 2->4 3->4
                    4->3), views (1->2->3->4->3), free (any quarter, staying too). Trigger: after a letter, after a
                    word, after a line. The next quarter, where the graph gives a choice, is the successor number
                    (cell of the letter that triggers) mod out-degree: the reader knows that letter. The automaton
                    starts in quarter 1 at every line (trigger letter, word) or page (trigger line). What it
                    controls: input (the cell's item in the current quarter, else the cell rule above), output (the
                    output angle moved to the same place of the row in the current quarter), both.
          scribe    unit C of plain text; nulls (inside, word, seamword) and the state over them (update, skip); q
                    (none: q only from qokar on the wheel or nulls; prefix_o_seam: q before an o-word after a word on -y;
                    prefix_o_next: q before o followed by k, t, p or f; y_to_qo: y- read as qo- in half the words;
                    q_origin.py, 22 Oct: a q before half the o-words at random is refused by the manuscript); the
                    seam is counted on the words with q (q is a unit of the word); the setting marker (none, line_first, word_first, word_last x state,
                    pseudorandom: the semantics of sieve_grammar.Setting by the marker agent, 22 Oct, taken over as
                    an interface, the code is this module's own); F (scanned). Errors ONLY LOCAL (skill voynich,
                    Pisar): per letter ERRORS, half a wrong piece (the piece of another cell at the same turn and
                    quarter), half a copy error inside the piece (one unit replaced by a unit of the wheel); the
                    wheel's state, the letter count and the automaton follow the true letter: never a slipped turn
                    or a left-out step.
          alphabet  the plain alphabet (sieve_grammar, Alphabet): fold (19 letters, the default), merge or drop
                    fitted to the input's cells (alphabet_name), so that a key on fewer cells than 19 letters can
                    be injective (RemoteFox 24 Oct 2026: the axis; the merges and their order the agent's).
Core      program x rule x cell x quarters x alphabet: what the reader must know. The scribe's axes are tried per core.
Readback  as sieve_readback.py, but on LETTERS (RemoteFox, 24 Oct 2026, "oprav obojí"): the reader knows the key, the
          setting (and the automaton's quarter of every letter); the codebook at (turn, quarter) is what the scribe
          writes there (cell any: every item; else the one item the rule picks), each piece standing for every
          letter of the text whose key cell writes it; amb2 = share of letters with more than one candidate
          (letter, end) surviving a look ahead of 2 units: two letters on one cell (a key of 19 letters on fewer
          cells, sieve_grammar.key_of) are ambiguous wherever that cell is written. Until 24 Oct the candidates
          were cells, so a lossy substitution read back with 0.0 (671 of the 914 survivors of l2xd). Pass when
          some of KEYS keys (a language each) has amb2 <= TAU. Markers are cut off by place (the reader reads them
          as the setting). The look ahead past the true cut uses the true contexts (turn, quarter) of the
          following letters: generous to the machine. The letters are those the reader's text has (MEASURE).
          Measure 3 (24 Oct 2026): the reader also knows the language (sieve_lmreader.lmcer_errors: every cut of a
          word read as letter strings, a beam over the line scored by a letter trigram); pass when some key has
          lmcer <= TAU, every key read (judge_readback_lm). The key: drawn (key_of) or designed (key_for).
Nulls     neutral (MEASURE 2, 24 Oct 2026): the scribe writes a null with the wheel, never with the manuscript: a
          null is the piece a random letter's cell writes at the current turn and quarter (Device.write, so cell any
          draws its item); inside = one such piece after the letter, word = a null word of as many such pieces as
          the word before it has letters, seamword = the same, its first piece drawn (up to SEAM_TRIES times) to
          begin with a coarse symbol that follows the word's last one in a line of the manuscript (hands 2+3,
          seam_firsts: the seam rule is an axis, the scribe makes the seam; only the transition is taken, no word).
          A word that writes nothing (every letter lost) is a random item of the wheel (neutral_source). Until 24
          Oct the nulls were words of hands 2+3 (sieve_grammar.foreign_source, seam_source): at F 0.3 to 0.5 half
          the text was the manuscript itself and floors 2+3 matched it by construction.
Targets   per hand 1, 2, 3 (sieve_targets.json, plain and plain_bench_e): band = [min over the six stacks - tol,
          max + tol] of that hand, the hull over the bare bench read as e e and as e (23 Oct 2026, an alternative of
          every word, sieve_targets.py Bench); the text in the shape of the hand's even pages (bucket stack). Hands 4 and 5 (544 and 874 words of
          paragraphs) have no targets: undecidable, never cut.

What RemoteFox said vs what the agent added (axes, not fixed choices): RemoteFox said the cell is a sign with
several items, the centre has quarters and figures that point and look (hands, views), the inscriptions join the
quarters, errors are local, every hand may have its own setting and algorithm. The agent chose: the successor by
the letter's cell mod out-degree, the start in quarter 1, quarter 1 = the repetition from 309 degrees, the beak =
the v of ring 4, arc as an output mode, the letter driver counts written letters only, error rate 4 % split evenly;
and (24 Oct 2026, the controller's fix of the nulls) a null as a random letter's piece, a null word as long in
letters as the word before it, SEAM_TRIES draws for the seam, a random wheel item for a word that writes nothing.
"""

from __future__ import annotations

import sys
import json
import random
import itertools
import dataclasses
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus  # noqa: E402
import metrics  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
import sieve_grammar as sg  # noqa: E402
import sieve_targets as st  # noqa: E402
import sieve_data  # noqa: E402
import native_sieve  # noqa: E402
import sieve_lmreader as lmr  # noqa: E402

Word = tuple[str, ...]
Pos = tuple[int, int]

CELLS = ("any", "one", "beak", "quarter")
CELLS_WITH_AUTOMATON = ("any", "one", "beak")
GRAPHS = {
    "none": None,
    "inscriptions": {0: (1, 2, 3), 1: (0, 2, 3), 2: (0, 1, 3), 3: (0, 1, 2)},
    "hands": {0: (1, 3), 1: (3,), 2: (3,), 3: (2,)},
    "views": {0: (1,), 1: (2,), 2: (3,), 3: (2,)},
    "free": {q: (0, 1, 2, 3) for q in range(4)},
}
TRIGGERS = ("char", "word", "line")
CONTROLS = ("input", "output", "both")
OUT_MODES = ("spoke", "above", "below", "arc")
MARKERS = ("none", "line_first", "word_first", "word_last")
MARKER_MODES = ("state", "pseudorandom")
MARKER_SETTINGS = (("none", "state"),) + tuple(itertools.product(MARKERS[1:], MARKER_MODES))
NULLS = ("inside", "word", "seamword")
NULLSTATES = ("update", "skip")
QS = ("none", "prefix_o_seam", "prefix_o_next", "y_to_qo")
Q_NEXT = ("k", "t", "p", "f")
UNITS_OF_C = sg.UNITS_OF_C
HANDS = ("1", "2", "3")
UNDECIDABLE_HANDS = ("4", "5")
BEAK = (4, "v")
ROW = 17
ERRORS = 0.04
AXIS_F = sg.F_GRID
LOOK = 2
TAU = 0.10
KEYS = 3
READ_PAGES = 20
# The measurement a record is made under: 1 = readback on cells, nulls from the manuscript (to 24 Oct 2026);
# 2 = readback on letters, neutral nulls. Records of different measures never merge (sieve_pool.load_records).
# 3 (24 Oct 2026, RemoteFox "asi to udělej"): the readback by a reader with the language, lmcer <= TAU (sieve_lmreader),
# the value in the record; the text and floors 2+3 as measure 2. MEASURE stays the measure of a job that names none
# (the jobs of measure 2 in the queue do not), a job of measure 3 says --measure 3.
# 4 (26 Oct 2026, the review of 25 Oct): measure 3 with the F grid of 25 Oct (sieve_grammar.F_GRID, up to the
# manuscript's foreign share 0.82 to 0.89, I140), the word length M22 as a fixed gate against the manuscript's band
# (sieve_pool.GATES) and the scribes of a core one per unit C (sieve_pool.scribes_for). Measures 2 and 3 scan the grid
# they were checked on (F_GRID_TO_25_OCT), so their jobs and records stay what they were.
MEASURE = 2
MEASURES = (2, 3, 4)
LM_MEASURES = (3, 4)
F_GRID_TO_25_OCT = (0.14, 0.23, 0.32, 0.41, 0.5)
F_GRIDS = {1: F_GRID_TO_25_OCT, 2: F_GRID_TO_25_OCT, 3: F_GRID_TO_25_OCT, 4: sg.F_GRID}


def f_grid(measure: int) -> tuple[float, ...]:
    """The F a scan of floors 2+3 of the measure runs over; its hull is the range of a plant's own F."""
    return F_GRIDS[measure]


# The text the manuscript's bands of a measure are made from (corpus.use_reading): RemoteFox's own reading where he
# has read a page from the scan (skill voynich: his reading is measured there), ZL elsewhere; measures 2 and 3 keep ZL.
READING_OF = {4: "remotefox"}


def reading_of(measure: int) -> str:
    return READING_OF.get(measure, "zl")


def band_readings(measure: int) -> tuple[str, ...]:
    """The variants of sieve_targets.json whose hull is the manuscript's band under the measure (bands)."""
    r = reading_of(measure)
    return BENCH_READINGS if r == "zl" else tuple(f"{v}@{r}" for v in BENCH_READINGS)
# The key of the machine, an axis of measure 3: drawn (sieve_grammar.key_of) or designed (sieve_lmreader.designed_key,
# only where the input has at least as many cells as the alphabet has letters).
KEY_MODES = ("drawn", "designed")
SEAM_TRIES = 8
NEW_DRIVERS = ("autokey", "prevfirst", "letter/w1+1", "letter/w1-1", "letter/w1+k", "letter/w1-k")
DRIVERS = sg.DRIVERS + NEW_DRIVERS
SHIFTS = ("+1", "-1", "+k", "-k")


def driver_parts(driver: str) -> tuple[str, str, int, str]:
    """'letter/w1+1' -> ('letter', 'w', 1, '+1'); 'word/p7-k' -> ('word', 'p', 7, '-k'); 'autokey' -> ('autokey', '', 0, '')."""
    base, _, mod = driver.partition("/")
    if not mod:
        return base, "", 0, ""
    return base, mod[0], int(mod[1:-2]), mod[-2:]


def shift_of(spec: str, step: int) -> int:
    return (1 if spec[0] == "+" else -1) * (1 if spec[1] == "1" else step)


def shifts_for(step: int) -> tuple[str, ...]:
    """The shift specs distinct mod 17 and not zero for a step (kostra_p4c_skip_readback.shifts)."""
    out, seen = [], set()
    for s in SHIFTS:
        d = shift_of(s, step) % sg.STEPS
        if d and d not in seen:
            seen.add(d)
            out.append(s)
    return tuple(out)


def steps_of(driver: str) -> tuple[int, ...]:
    """
    The steps k of a driver. A word skip on the letter driver at k 0 is the word driver at k +-1, and +-k equal
    +-1 at k 1 and 16: those rules are left out (the probe's x1.71 counted them).
    """
    if driver in ("none", "page"):
        return (0,)
    base, kind, _, spec = driver_parts(driver)
    if kind == "w":
        return tuple(k for k in range(sg.STEPS) if spec in shifts_for(k) and (k > 0 if spec[1] == "1" else k not in (1, sg.STEPS - 1)))
    return tuple(range(sg.STEPS))


def twin_of(core: "Core") -> "Core | None":
    """The core without the new axis: autokey -> letter, prevfirst -> prevword, a skip -> its base driver."""
    base, kind, _, _ = driver_parts(core.driver)
    if kind:
        return dataclasses.replace(core, driver=base)
    return {"autokey": dataclasses.replace(core, driver="letter"), "prevfirst": dataclasses.replace(core, driver="prevword")}.get(core.driver)


@dataclass(frozen=True)
class Core:
    """What the reader must know: program, rule, the cell rule and the quarter automaton."""

    program: sg.Program
    driver: str
    step: int
    cell: str = "any"
    graph: str = "none"
    trigger: str = "word"
    control: str = "input"
    alphabet: str = "fold"
    key: str = "drawn"

    def __str__(self) -> str:
        quarters = "quarters none" if self.graph == "none" else f"quarters {self.graph} {self.trigger} {self.control}"
        tail = "" if self.alphabet == "fold" else f" | alphabet {self.alphabet}"
        tail += "" if self.key == "drawn" else f" | key {self.key}"
        return f"{self.program} | {self.driver} k{self.step} | cell {self.cell} | {quarters}{tail}"


@dataclass(frozen=True)
class Scribe:
    """The scribe's axes, tried per core."""

    unit: str = "group"
    null: str = "inside"
    nullstate: str = "update"
    q: str = "none"
    marker: str = "none"
    marker_mode: str = "state"

    def __str__(self) -> str:
        return f"{self.unit} null {self.null} state {self.nullstate} q {self.q} marker {self.marker} {self.marker_mode}"


SCRIBES = tuple(Scribe(u, n, s, q, m, mm) for u in UNITS_OF_C for n in NULLS for s in NULLSTATES for q in QS for m, mm in MARKER_SETTINGS)


def cores_of_program(program: sg.Program):
    """Every rule x cell x automaton for a program, in a fixed order."""
    for rule in rules():
        for extra in automata():
            yield Core(program, *rule, *extra)


def rules(drivers: tuple[str, ...] = DRIVERS) -> list[tuple[str, int]]:
    return [(d, k) for d in drivers for k in steps_of(d)]


def automata() -> list[tuple[str, str, str, str]]:
    out = [(c, "none", "word", "input") for c in CELLS]
    out += [(c, g, t, ctl) for g in GRAPHS if g != "none" for t in TRIGGERS for ctl in CONTROLS for c in CELLS_WITH_AUTOMATON]
    return out


def programs(length: int):
    for vin in itertools.product(sg.RINGS, sg.GRAINS):
        for vout in itertools.product(sg.RINGS, OUT_MODES):
            for mids in itertools.product(sg.MIDS, repeat=length - 2):
                yield sg.Program(vin, mids, vout)


SPAN_SIDES = ("same", "other")


def span_programs(side: str) -> list[sg.Program]:
    """
    The programs of length 2 with the output from the unit entered (sieve_grammar.SPAN_MODES): input by unit on ring
    1-4; side same = the output on the input ring (RemoteFox's "from aiin on"), other = on another ring, from the
    unit nearest to the entered unit's angle. In order: input ring, output ring, mode.
    """
    if side not in SPAN_SIDES:
        raise ValueError(f"side {side!r}: one of {SPAN_SIDES}")
    return [sg.Program((r, "unit"), (), (ring, mode)) for r in sg.RINGS for ring in sg.RINGS if (ring == r) == (side == "same") for mode in sg.SPAN_MODES]


def program_count(length: int) -> int:
    return len(sg.RINGS) * len(sg.GRAINS) * len(sg.RINGS) * len(OUT_MODES) * len(sg.MIDS) ** (length - 2)


def program_at(index: int, lengths: tuple[int, ...]) -> sg.Program:
    """The program number `index` over the lengths in order, without listing them."""
    for length in lengths:
        n = program_count(length)
        if index < n:
            mids_n = len(sg.MIDS) ** (length - 2)
            head, rest = divmod(index, mids_n)
            vin_i, vout_i = divmod(head, len(sg.RINGS) * len(OUT_MODES))
            vin = (sg.RINGS[vin_i // len(sg.GRAINS)], sg.GRAINS[vin_i % len(sg.GRAINS)])
            vout = (sg.RINGS[vout_i // len(OUT_MODES)], OUT_MODES[vout_i % len(OUT_MODES)])
            mids = []
            for _ in range(length - 2):
                rest, j = divmod(rest, len(sg.MIDS))
                mids.append(sg.MIDS[j])
            return sg.Program(vin, tuple(reversed(mids)), vout)
        index -= n
    raise IndexError(index)


def parse_core(text: str) -> Core:
    parts = [x.strip() for x in text.split(" | ")]
    tokens = parts[0].split()
    vin = (int(tokens[0][2]), tokens[0][3:])
    vout = (int(tokens[-1][3]), tokens[-1][4:])
    mids = tuple(t for t in tokens[1:-1] if t != ".")
    driver, step = parts[1].split()
    cell = parts[2].split()[1]
    q = parts[3].split()[1:]
    tail = dict(x.split() for x in parts[4:])
    alphabet, key = tail.get("alphabet", "fold"), tail.get("key", "drawn")
    if q[0] == "none":
        return Core(sg.Program(vin, mids, vout), driver, int(step[1:]), cell, alphabet=alphabet, key=key)
    return Core(sg.Program(vin, mids, vout), driver, int(step[1:]), cell, q[0], q[1], q[2], alphabet, key)


class Device(sg.Device):
    """sieve_grammar.Device with the arc output, the quarter of a position and the output moved into a quarter."""

    def __init__(self, wheel, program: sg.Program) -> None:
        super().__init__(wheel, program)
        self.beak = next(wheel.mid[BEAK[0]][i] for i, (t, _, _) in enumerate(wheel.rings[BEAK[0]]) if t == BEAK[1])
        self.cell_place = [round(wheel.mid[ps[0][0]][ps[0][1]] / kolo.CLICK) % sg.STEPS for ps in self.cells]
        self.quarters: dict[tuple[Pos, int], int] = {}
        self.place_cache: dict[float, int] = {}
        self.cache: dict = {}

    def outer_angle(self, pos: Pos, turn: int) -> float:
        a = self.wheel.mid[pos[0]][pos[1]]
        return (a + turn * kolo.CLICK) % 360 if pos[0] >= 3 else a

    def row_place(self, angle: float) -> int:
        key = round(angle, 3)
        if key not in self.place_cache:
            self.place_cache[key] = self.wheel.nearest(2, angle)
        return self.place_cache[key]

    def quarter_of(self, pos: Pos, turn: int) -> int:
        key = (pos, turn)
        if key not in self.quarters:
            self.quarters[key] = self.row_place(self.outer_angle(pos, turn)) // ROW
        return self.quarters[key]

    def beak_distance(self, pos: Pos, turn: int) -> float:
        d = (self.outer_angle(pos, turn) - (self.beak + turn * kolo.CLICK)) % 360
        return min(d, 360 - d)

    def piece(self, pos: Pos, turn: int, quarter: int | None = None) -> Word | None:
        key = (*pos, turn, quarter)
        if key not in self.cache:
            self.cache[key] = self.compute(pos, turn, quarter)
        return self.cache[key]

    def quarter_shift(self, p: Pos, turn: int, quarter: int) -> float:
        """The angle the quarter automaton moves the output of item p by: to the same place of the row in `quarter`."""
        w = self.wheel
        r, i = p
        outer = (w.mid[r][i] + (turn * kolo.CLICK if r >= 3 else 0.0)) % 360
        place = self.row_place(outer)
        return (w.mid[2][place % ROW + ROW * quarter] - w.mid[2][place]) % 360

    def compute(self, pos: Pos, turn: int, quarter: int | None = None) -> Word | None:
        if self.span is not None:
            return self.compute_span(pos, turn, None if quarter is None else lambda p: self.quarter_shift(p, turn, quarter))
        w = self.wheel
        p: Pos | None = pos
        for m in self.program.mids:
            if m in sg.wp.MOVES:
                p = w.move(p, m, turn)
                if p is None:
                    return None
        ring, mode = self.program.vout
        r, i = p
        shift = 0.0
        if quarter is not None:
            outer = (w.mid[r][i] + (turn * kolo.CLICK if r >= 3 else 0.0)) % 360
            place = self.row_place(outer)
            target = place % ROW + ROW * quarter
            shift = (w.mid[2][target] - w.mid[2][place]) % 360
        frame = 0.0
        if r <= 2 < ring:
            frame = -turn * kolo.CLICK
        elif ring <= 2 < r:
            frame = turn * kolo.CLICK
        if mode == "arc":
            _, s, e = w.rings[r][i]
            s, e = (s + frame + shift) % 360, (e + frame + shift) % 360
            text = arc_text(w, ring, s, e)
            out = (ring, w.nearest(ring, (s + ((e - s) % 360) / 2) % 360))
        else:
            if ring == r and not shift:
                out = (r, i)
            else:
                out = (ring, w.nearest(ring, (w.mid[r][i] + frame + shift) % 360))
            text = w.emit(out, sg.EMIT_OF[mode], turn)
        if not text:
            return None
        units = sg.units_of(text)
        for m in self.program.mids:
            if m not in sg.wp.MOVES:
                units = sg.edit(units, m, w, out, turn)
                if not units:
                    return None
        return units

    def ordered(self, cell: int, turn: int, quarter: int, core: Core, rng: random.Random | None) -> list[Pos]:
        """The cell's positions in the order the scribe tries them (cell rule, automaton on the input)."""
        ps = list(self.cells[cell])
        if core.cell == "any":
            if rng is not None:
                rng.shuffle(ps)
        elif core.cell == "beak":
            ps.sort(key=lambda p: self.beak_distance(p, turn))
        elif core.cell == "quarter":
            ps.sort(key=lambda p: self.quarter_of(p, turn) != 0)
        if core.graph != "none" and core.control in ("input", "both"):
            ps.sort(key=lambda p: self.quarter_of(p, turn) != quarter)
        return ps

    def write(self, cell: int, turn: int, quarter: int, core: Core, rng: random.Random | None) -> Word | None:
        out_q = quarter if core.graph != "none" and core.control in ("output", "both") else None
        for p in self.ordered(cell, turn, quarter, core, rng):
            piece = self.piece(p, turn, out_q)
            if piece:
                return piece
        return None

    def options(self, cell: int, turn: int, quarter: int, core: Core) -> set[Word]:
        """Every piece the scribe may write for the cell here: the reader's codebook entry."""
        out_q = quarter if core.graph != "none" and core.control in ("output", "both") else None
        ps = self.ordered(cell, turn, quarter, core, None)
        if core.cell != "any":
            piece = next((x for x in (self.piece(p, turn, out_q) for p in ps) if x), None)
            return {piece} if piece else set()
        if core.graph != "none" and core.control in ("input", "both"):
            inside = [p for p in ps if self.quarter_of(p, turn) == quarter]
            got = {x for x in (self.piece(p, turn, out_q) for p in inside) if x}
            if got:
                return got
        return {x for x in (self.piece(p, turn, out_q) for p in ps) if x}


def arc_text(wheel, ring: int, s: float, e: float) -> str | None:
    out = []
    for j, (_, s2, e2) in enumerate(wheel.rings[ring]):
        gl = wheel.glyphs[ring][j]
        span = (e2 - s2) % 360
        for k, glyph in enumerate(gl):
            a = (s2 + span * (k + 0.5) / len(gl)) % 360
            if (a - s) % 360 <= (e - s) % 360:
                out.append((a, glyph))
    return "".join(g for _, g in sorted(out, key=lambda x: (x[0] - s) % 360)) or None


class Automaton:
    """The quarter the scribe is in; moves by the graph on its trigger, the successor by the letter's cell."""

    def __init__(self, core: Core) -> None:
        self.graph = GRAPHS[core.graph]
        self.trigger = core.trigger
        self.quarter = 0

    def fire(self, cell: int, event: str) -> None:
        if self.graph is not None and event == self.trigger:
            succ = self.graph[self.quarter]
            self.quarter = succ[cell % len(succ)]

    def reset(self, event: str) -> None:
        """Start of a line or page: back to quarter 1 (line for trigger letter/word, page for trigger line)."""
        if (event == "line" and self.trigger in ("char", "word")) or (event == "page" and self.trigger == "line"):
            self.quarter = 0


class Setting:
    """
    The wheel's turn through one line, by the rule and the setting marker (the semantics of the marker agent's
    sieve_grammar.Setting, 22 Oct 2026): a pseudorandom marker is a row sign the scribe picks and sets the wheel to
    its row place for the marker's scope (line_first the line, word_first the word, word_last the next word); a
    state marker copies the row sign at the current turn. The letter driver counts written letters.

    The drivers of 23 Oct 2026 (RemoteFox's decision): autokey = the turn of a letter is the place of the cell of
    the previous WRITTEN plain letter + k, back to the line's turn at every word start (a scribe's error stays in
    its word); prevfirst = the place of the first unit of the previous cipher word + k (the whole previous word;
    the sum of its units' places mod 17 + k is the other option, not built: one copy error anywhere in the word
    would move the next word); a skip (driver/wN or /pN with a shift +-1 or +-k) adds the shift to an offset of the
    line before the first letter of every N-th word (w) or before the letter j >= 1 of the line with
    (phase + j) % N == 0 (p, phase drawn per line, the reader knows it); a marker that sets the wheel clears it.
    """

    def __init__(self, device: Device, core: Core, scribe: Scribe, rng: random.Random, page_turn: int, line_no: int) -> None:
        self.device, self.core, self.scribe, self.rng, self.page_turn = device, core, scribe, rng, page_turn
        self.pseudo = scribe.marker_mode == "pseudorandom"
        k = core.step
        self.base, self.skip, self.every, spec = driver_parts(core.driver)
        self.shift = shift_of(spec, k) if self.skip else 0
        self.line_turn = rng.randrange(sg.STEPS) if self.base in ("word", "letter", "prevword", "autokey", "prevfirst") else (page_turn + k * line_no) % sg.STEPS
        self.indicator = None
        if self.base == "indicator":
            self.indicator = rng.choice(sg.ROW_SIGNS)
            self.line_turn = sg.row_place(self.indicator)
        self.line_marker = None
        if scribe.marker == "line_first" and self.pseudo:
            self.line_marker = rng.choice(sg.ROW_SIGNS)
            self.line_turn = sg.row_place(self.line_marker)
        self.phase = rng.randrange(self.every) if self.skip == "p" else 0
        self.turn = self.line_turn
        self.letter_base, self.letter_no = self.line_turn, 0
        self.line_letters = 0
        self.off = 0
        self.forced: int | None = None
        self.prev_last: str | None = None
        self.prev_first: str | None = None
        self.prev_cell: int | None = None
        self.word_no = -1

    def start_word(self) -> list[str]:
        c, s, k, base = self.core, self.scribe, self.core.step, self.base
        self.word_no += 1
        self.prev_cell = None
        sign = None
        if self.forced is not None:
            self.reset(self.forced)
            self.forced = None
        elif s.marker == "word_first" and self.pseudo:
            sign = self.rng.choice(sg.ROW_SIGNS)
            self.reset(sg.row_place(sign))
        elif base == "none":
            self.turn = self.line_turn if self.line_marker else 0
        elif base == "page":
            self.turn = self.line_turn if self.line_marker else self.page_turn
        elif base in ("word", "indicator"):
            self.turn = (self.line_turn + k * self.word_no) % sg.STEPS
        elif base == "autokey":
            self.turn = self.line_turn
        elif base in ("prevword", "prevfirst"):
            prev = self.prev_last if base == "prevword" else self.prev_first
            place = self.device.places.get(prev) if prev is not None else None
            if place is not None:
                self.turn = (place + k) % sg.STEPS
        if self.skip == "w" and self.word_no and self.word_no % self.every == 0:
            self.off += self.shift
        front: list[str] = []
        if self.indicator is not None and self.word_no == 0:
            front.append(self.indicator)
        if s.marker == "line_first" and self.word_no == 0:
            front += [self.line_marker] if self.pseudo else row_sign(self.current())
        if s.marker == "word_first":
            front += [sign] if self.pseudo else row_sign(self.current())
        return front

    def reset(self, turn: int) -> None:
        self.turn = self.letter_base = turn
        self.letter_no = 0
        self.off = 0

    def current(self) -> int:
        if self.base == "letter":
            t = self.letter_base + self.core.step * self.letter_no
        elif self.base == "autokey" and self.prev_cell is not None:
            t = self.device.cell_place[self.prev_cell] + self.core.step
        else:
            t = self.turn
        return (t + self.off) % sg.STEPS

    def advance(self, cell: int | None = None) -> None:
        self.letter_no += 1
        self.line_letters += 1
        self.prev_cell = cell
        if self.skip == "p" and (self.phase + self.line_letters) % self.every == 0:
            self.off += self.shift

    def end_word(self, last_unit: str, first_unit: str | None = None) -> list[str]:
        self.prev_last = last_unit
        if first_unit is not None:
            self.prev_first = first_unit
        if self.scribe.marker != "word_last":
            return []
        if not self.pseudo:
            return row_sign(self.current())
        sign = self.rng.choice(sg.ROW_SIGNS)
        self.forced = sg.row_place(sign)
        return [sign]


def rule_blind(device: Device, core: Core) -> bool:
    """
    The scribe's piece and the reader's codebook do not depend on the turn: no rule of turning can show in the text
    but through the scribe's state markers (text_group). The rule enters the text only by the turn passed to
    Device.write and Device.options (Setting.current); this holds when, in every cell and every quarter the
    automaton can be in: a cell rule other than any writes the same piece at every turn (it takes no randomness);
    under any, every position writes the same piece at every turn and the automaton's input sort (by the quarter of
    the position, which turns for rings 3, 4) is the same at every turn, or all pieces the cell can write are one.
    """
    automaton = core.graph != "none"
    out_q = automaton and core.control in ("output", "both")
    in_q = automaton and core.control in ("input", "both")
    turns = range(sg.STEPS)
    for c, ps in enumerate(device.cells):
        for q in range(4) if automaton else (0,):
            if core.cell != "any":
                if len({device.write(c, t, q, core, None) for t in turns}) > 1:
                    return False
                continue
            table = [[device.piece(p, t, q if out_q else None) for p in ps] for t in turns]
            same = all(row == table[0] for row in table)
            sorted_alike = not in_q or all([device.quarter_of(p, t) != q for p in ps] == [device.quarter_of(p, 0) != q for p in ps] for t in turns)
            one = len({x for row in table for x in row if x}) <= 1 and len({any(row) for row in table}) == 1
            if not ((same and sorted_alike) or one):
                return False
    return True


STATE_DRAWS = ("word", "letter", "prevword", "autokey", "prevfirst")


def text_group(core: Core, scribe: Scribe) -> str:
    """
    For a rule-blind core: rules with the same group write bit for bit the same text (and the reader the same
    readback) from the same random stream. What tells rules apart then is only what Setting draws and writes:
    the line's turn is drawn for STATE_DRAWS (none, page, line compute it), indicator draws and writes its sign, a
    periodic skip draws a phase in [0, N); a state marker writes the sign of the current turn: at word_first and
    word_last that follows the rule (a group of its own), at line_first it is the turn of the line's first word,
    the drawn line turn for STATE_DRAWS, 0 for none, the page's turn for page, page + k x line for line.
    """
    base, kind, every, _ = driver_parts(core.driver)
    state = scribe.marker != "none" and scribe.marker_mode == "state"
    own = f"{core.driver} k{core.step}"
    if state and scribe.marker in ("word_first", "word_last"):
        return own
    if base == "indicator":
        return "indicator"
    draws = base in STATE_DRAWS
    if state and not draws:
        return own
    return ("draw" if draws else "fixed") + (f"/p{every}" if kind == "p" else "")


def row_sign(place: int) -> list[str]:
    return list(sg.units_of(sg.wheel().rings[2][place % sg.STEPS][0]))


_UNIT_POOL: tuple[str, ...] | None = None


def unit_pool() -> tuple[str, ...]:
    """Every unit the wheel writes: what a copy error can put in a piece."""
    global _UNIT_POOL
    if _UNIT_POOL is None:
        w = sg.wheel()
        _UNIT_POOL = tuple(sorted({u for r in w.rings for t, _, _ in w.rings[r] for u in sg.units_of(t)}))
    return _UNIT_POOL


_NEUTRAL: dict[str, list[Word]] = {}


def neutral_source() -> list[Word]:
    """Every item of the wheel (all rings) as units, under the bench reading in force: the scribe's material."""
    if sg.BENCH not in _NEUTRAL:
        w = sg.wheel()
        _NEUTRAL[sg.BENCH] = [u for r in sorted(w.rings) for t, _, _ in w.rings[r] if (u := sg.units_of(t))]
    return _NEUTRAL[sg.BENCH]


_SEAM_FIRSTS: list = [None, None]


def seam_firsts() -> dict[str, list[str]]:
    """For the last coarse symbol of a word, the first coarse symbols of the words after it (sieve_grammar.seam_source)."""
    seams = sg.seam_source()
    if _SEAM_FIRSTS[0] is not seams:
        _SEAM_FIRSTS[:] = [seams, {last: [st.coarse(w)[0] for w in words] for last, words in seams.items()}]
    return _SEAM_FIRSTS[1]


@dataclass
class Written:
    """
    A word as the reader gets it: units (markers cut off), the true cut (cell, length) and the context of every
    letter, and the plain letter of every cut.
    """

    units: Word
    cut: list[tuple[int, int]]
    ctx: list[tuple[int, int]]
    chars: list[str] = dataclasses.field(default_factory=list)


_SHAPES: dict[str, list[list[int]]] = {}


def shape(hand: str) -> list[list[int]]:
    """Words per line of the hand's even pages (bucket stack)."""
    if hand not in _SHAPES:
        pages = st.manuscript(metrics.STACKS["bucket"], hand, False)[0::2]
        _SHAPES[hand] = [[len(line) for line in page] for page in pages]
    return _SHAPES[hand]


def key_for(device: Device, core: Core, group: str, rng: random.Random, alphabet: str) -> dict[str, int]:
    """The machine's key: drawn from rng (sieve_grammar.key_of), or the designed key (no draw)."""
    if core.key == "drawn":
        return sg.key_of(device, group, rng, alphabet)
    key = lmr.designed_key(device, core, group, alphabet)
    if key is None:
        raise ValueError(f"{core}: the input has fewer cells ({len(device.cells)}) than {alphabet} has letters, no designed key")
    return key


def key_applies(cells: int, alphabet: str, key: str) -> bool:
    """A designed key needs at least as many cells as letters: under fold FOLD_LETTERS, under merge / drop always (fitted)."""
    return key == "drawn" or alphabet != "fold" or cells >= sg.FOLD_LETTERS


def walk(device: Device, core: Core, scribe: Scribe, group: str, rng: random.Random, pages_shape: list[list[int]], f: float, errors: float, clean: bool, twin: Core | None = None):
    """
    The machine's text: yields (page, line, word) records. clean=True is the reader's view: no nulls, no q, no
    errors, markers cut off (they still set the wheel). Returns via StopIteration nothing; the share of lost
    letters is in the last record ('lost'). twin (clean only): the contexts of the words are the turns a reader
    with the twin's rule would set (same line turn, fed the true letters): the text read without the axis.
    """
    alphabet = sg.alphabet_name(core.alphabet, len(device.cells))
    key = key_for(device, core, group, rng, alphabet)
    letters = list(key)
    source = neutral_source()
    seams = seam_firsts() if scribe.null == "seamword" and not clean else None

    def null_piece(turn: int, quarter: int) -> Word | None:
        return device.write(key[rng.choice(letters)], turn, quarter, core, rng)

    def null_word(n_letters: int, last: str | None, turn: int, quarter: int) -> Word:
        firsts = seams.get(last) if last is not None else None
        target = rng.choice(firsts) if firsts else None
        out: list[str] = []
        for j in range(max(1, n_letters)):
            p = null_piece(turn, quarter)
            if j == 0 and target is not None:
                for _ in range(SEAM_TRIES - 1):
                    if p and st.coarse(p)[0] == target:
                        break
                    p = null_piece(turn, quarter)
            if p:
                out.extend(p)
        return tuple(out) if out else rng.choice(source)
    chunks = sg.plain_chunks(group, scribe.unit, rng, alphabet)
    pool = unit_pool()
    auto = Automaton(core)
    lost = done = 0
    for page_shape in pages_shape:
        page_turn = rng.randrange(sg.STEPS)
        auto.reset("page")
        for line_no, n_words in enumerate(page_shape):
            reader = None
            if twin is not None:
                clone = random.Random()
                clone.setstate(rng.getstate())
                reader = Setting(device, twin, scribe, clone, page_turn, line_no)
            setting = Setting(device, core, scribe, rng, page_turn, line_no)
            before_last = None
            auto.reset("line")
            words = 0
            last_cell = 0
            while words < n_words:
                marks_front = setting.start_word()
                if reader is not None:
                    reader.start_word()
                units: list[str] = []
                cut: list[tuple[int, int]] = []
                ctx: list[tuple[int, int]] = []
                chars: list[str] = []
                front: list[str] = []
                back: list[str] = []
                null_words = 0
                true_last = true_first = None
                for _ in range(8):
                    for c in next(chunks):
                        done += 1
                        cell = key.get(c)
                        turn, quarter = setting.current(), auto.quarter
                        piece = device.write(cell, turn, quarter, core, rng) if cell is not None else None
                        if not piece:
                            lost += 1
                            continue
                        read_turn = reader.current() if reader is not None else turn
                        setting.advance(cell)
                        if reader is not None:
                            reader.advance(cell)
                        true_last = piece[-1]
                        if true_first is None:
                            true_first = piece[0]
                        written = piece
                        if not clean:
                            roll = rng.random()
                            if roll < errors / 2:
                                other = rng.choice(letters)
                                written = device.write(key[other], turn, quarter, core, rng) or piece
                            elif roll < errors:
                                j = rng.randrange(len(piece))
                                written = piece[:j] + (rng.choice(pool),) + piece[j + 1 :]
                        units.extend(written)
                        cut.append((cell, len(written)))
                        ctx.append((read_turn, quarter))
                        chars.append(c)
                        auto.fire(cell, "char")
                        last_cell = cell
                        if clean:
                            continue
                        while rng.random() < f:
                            if scribe.null == "inside":
                                extra = null_piece(turn, quarter)
                                if extra:
                                    units.extend(extra)
                            else:
                                null_words += 1
                    if units:
                        break
                if not units:
                    if clean:
                        setting.end_word(setting.prev_last or "o")
                        if reader is not None:
                            reader.end_word(reader.prev_last or "o")
                        words += 1
                        continue
                    units = list(rng.choice(source))
                    true_last, true_first = units[-1], units[0]
                auto.fire(last_cell, "word")
                if not clean:
                    if scribe.q == "prefix_o_seam" and units[0] == "o" and before_last == "y":
                        units.insert(0, "q")
                    elif scribe.q == "prefix_o_next" and units[0] == "o" and len(units) > 1 and units[1] in Q_NEXT:
                        units.insert(0, "q")
                    elif scribe.q == "y_to_qo" and units[0] == "y" and rng.random() < 0.5:
                        units[0:1] = ["q", "o"]
                marks_back = setting.end_word(true_last, true_first)
                if reader is not None:
                    reader.end_word(true_last, true_first)
                words += 1
                if clean:
                    yield ("word", Written(tuple(units), cut, ctx, chars))
                else:
                    yield ("word", st.coarse(tuple(marks_front + front + units + back + marks_back)))
                    before_last = (back + marks_back or units)[-1]
                for _ in range(null_words):
                    if words < n_words:
                        null = null_word(len(cut), st.coarse(tuple(units))[-1] if seams is not None else None, setting.current(), auto.quarter)
                        words += 1
                        yield ("word", st.coarse(null))
                        before_last = null[-1]
                        if scribe.nullstate == "update":
                            setting.prev_last, setting.prev_first = null[-1], null[0]
            auto.fire(last_cell, "line")
            yield ("line", None)
        yield ("page", None)
    yield ("lost", lost / done if done else 0.0)


def generate(device: Device, core: Core, scribe: Scribe, group: str, f: float, rng: random.Random, hand: str, errors: float = ERRORS) -> tuple[list, float]:
    """One text of the machine with the scribe, in the shape of the hand: pages of lines of coarse words."""
    if native_sieve.active():
        native = native_sieve.generate(device, core, scribe, group, f, rng, hand, errors)
        if native is not None:
            return native
    pages: list = []
    page: list = []
    line: list = []
    lost = 0.0
    for kind, value in walk(device, core, scribe, group, rng, shape(hand), f, errors, clean=False):
        if kind == "word":
            line.append(value)
        elif kind == "line":
            page.append(line)
            line = []
        elif kind == "page":
            pages.append(page)
            page = []
        else:
            lost = value
    return pages, lost


class Reader:
    """
    The codebook of a device for the cells of a key at (turn, quarter), indexed by the first unit; letters: the
    number of the text's letters on every cell (the key puts several letters on one cell when it has fewer cells).
    """

    def __init__(self, device: Device, core: Core, cells: set[int], letters: dict[int, int]) -> None:
        self.device, self.core, self.cells, self.letters = device, core, sorted(cells), letters
        self.books: dict[tuple[int, int], dict[str, list[tuple[Word, frozenset[int]]]]] = {}

    def book(self, ctx: tuple[int, int]) -> dict[str, list[tuple[Word, frozenset[int]]]]:
        if ctx not in self.books:
            pieces: dict[Word, set[int]] = {}
            for c in self.cells:
                for p in self.device.options(c, ctx[0], ctx[1], self.core):
                    pieces.setdefault(tuple(p), set()).add(c)
            first: dict[str, list[tuple[Word, frozenset[int]]]] = {}
            for p, cs in pieces.items():
                first.setdefault(p[0], []).append((p, frozenset(cs)))
            self.books[ctx] = first
        return self.books[ctx]

    def ambiguous(self, w: Written) -> tuple[int, int]:
        """
        Letters of the word with more than one candidate (letter, end) surviving the look ahead LOOK on the true cut
        (a piece stands for every letter of its cells), and letters whose surviving candidates are not exactly the
        true (letter, end): with the true contexts the true one always survives, so both counts are equal; with a
        twin's contexts the second counts misreads and unread letters.
        """
        u, n_units = w.units, len(w.units)
        memo: dict[tuple[int, int, int], bool] = {}

        def ctx(n: int) -> tuple[int, int]:
            return w.ctx[min(n, len(w.ctx) - 1)]

        def ok(i: int, n: int, target: int) -> bool:
            if i >= target:
                return True
            key = (i, n, target)
            if key not in memo:
                found = False
                for p, _ in self.book(ctx(n)).get(u[i], ()):
                    e = i + len(p)
                    if e > target:
                        if target < n_units and p[: target - i] == u[i:target]:
                            found = True
                            break
                        continue
                    if p == u[i:e] and ok(e, n + 1, target):
                        found = True
                        break
                memo[key] = found
            return memo[key]

        amb = wrong = 0
        i = 0
        for n, (cell, length) in enumerate(w.cut):
            alive = set()
            count = 0
            for p, cells in self.book(ctx(n)).get(u[i], ()):
                e = i + len(p)
                if e <= n_units and p == u[i:e] and ok(e, n + 1, min(n_units, e + LOOK)):
                    for c in cells:
                        alive.add((c, e))
                        count += self.letters[c]
                    if count > 1:
                        break
            amb += count > 1
            wrong += not (count == 1 and alive == {(cell, i + length)})
            i += length
        return amb, wrong


def readback(device: Device, core: Core, group: str, seed: int, pages: int = READ_PAGES, twin: Core | None = None, measure: int | None = None) -> dict:
    """
    The reader's text of one key: amb2 and wrong (Reader.ambiguous); measure 3 also lmcer, the share of letters the
    reader with the language reads wrong (sieve_lmreader.lmcer_errors over the lines of the text).
    """
    if twin is None and native_sieve.active():
        native = native_sieve.readback(device, core, group, seed, pages, measure)
        if native is not None:
            return native
    rng = random.Random(seed)
    lines: list[list[Written]] = [[]]
    lost = 0.0
    for kind, value in walk(device, core, Scribe(), group, rng, shape("2")[:pages], 0.0, 0.0, clean=True, twin=twin):
        if kind == "word":
            lines[-1].append(value)
        elif kind == "line":
            lines.append([])
        elif kind == "lost":
            lost = value
    words = [w for line in lines for w in line]
    on_cell: dict[int, set[str]] = {}
    for w in words:
        for (c, _), ch in zip(w.cut, w.chars):
            on_cell.setdefault(c, set()).add(ch)
    reader = Reader(device, core, set(on_cell), {c: len(chs) for c, chs in on_cell.items()})
    letters = sum(len(w.cut) for w in words)
    amb = wrong = 0
    for w in words:
        a, b = reader.ambiguous(w)
        amb, wrong = amb + a, wrong + b
    out = {"amb2": amb / max(1, letters), "wrong": wrong / max(1, letters), "lost": lost, "letters": letters}
    if measure == 3:
        alphabet = sg.alphabet_name(core.alphabet, len(device.cells))
        sorted_on_cell = {c: sorted(chs) for c, chs in on_cell.items()}
        out["lmcer"] = lmr.lmcer_errors([x for x in lines if x], reader, sorted_on_cell, lmr.trigram(group, alphabet)) / max(1, letters)
    return out


def judge_readback(device: Device, core: Core, seed: int, keys: int = KEYS, pages: int = READ_PAGES, twin: Core | None = None, measure: int | None = None) -> dict:
    """
    KEYS texts, a language and key each; pass when some text has amb2 <= TAU (the true machine has one key). With
    a twin the text of `core` is read with the twin's turns and judged by the share of letters not read exactly
    (wrong): the reader without the axis must fail.

    Measure 3 and 4 (no twin): pass when some text has lmcer <= TAU; every key is read (no stop at the first that
    passes), so that the record's lmcer (the least) and lmk (per key) hold under any later threshold; amb2 the
    least of the keys, lost and letters those of the key with the least lmcer.
    """
    if measure in LM_MEASURES and twin is None:
        return judge_readback_lm(device, core, seed, keys, pages)
    rng = random.Random(seed)
    measure = "wrong" if twin is not None else "amb2"
    best = None
    for group in rng.sample(sg.LANGUAGES, keys):
        r = readback(device, core, group, rng.randrange(2**31), pages, twin)
        if best is None or r[measure] < best[measure]:
            best = r
        if best[measure] <= TAU:
            break
    return {**best, "passed": best[measure] <= TAU}


def judge_readback_lm(device: Device, core: Core, seed: int, keys: int, pages: int) -> dict:
    rng = random.Random(seed)
    per_key = [readback(device, core, group, rng.randrange(2**31), pages, measure=3) for group in rng.sample(sg.LANGUAGES, keys)]
    best = min(per_key, key=lambda r: r["lmcer"])
    return {**best, "amb2": min(r["amb2"] for r in per_key), "lmk": [r["lmcer"] for r in per_key], "passed": best["lmcer"] <= TAU}


BENCH_READINGS = ("plain", "plain_bench_e")
_BANDS: dict[tuple[str, ...], dict] = {}


def bands(readings: tuple[str, ...] = BENCH_READINGS) -> dict[str, dict[str, tuple[float | None, float | None]]]:
    """
    Per hand and condition the band of the manuscript: [min over stacks - tol, max + tol] by direction, the hull
    over the readings of the bare bench (sieve_targets, Bench: e e and e are alternatives of every word, a mixture
    lies between them); each reading with its own tol.
    """
    if readings in _BANDS:
        return _BANDS[readings]
    data = sieve_data.load("sieve_targets")
    conditions = data["conditions"]
    out: dict[str, dict[str, tuple[float | None, float | None]]] = {}
    for hand in HANDS:
        out[hand] = {}
        for code in data["variants"]["plain"]["targets"]:
            los, his = [], []
            for name in readings:
                variant = data["variants"][name]
                t = variant["targets"][code]
                vals = [variant["values"][stack][hand]["all"][code] for stack in variant["values"]]
                vals = [v for v in vals if v == v]
                if vals:
                    los.append(min(vals) - t["tol"])
                    his.append(max(vals) + t["tol"])
            d = conditions[code]["direction"]
            lo = min(los) if los and d in ("range", "min") else None
            hi = max(his) if his and d in ("range", "max") else None
            out[hand][code] = (lo, hi)
    _BANDS[readings] = out
    return out


def floors23(device: Device, core: Core, scribe: Scribe, hand: str, kept: list[str], rng: random.Random, langs: tuple[str, ...] = sg.LANGUAGES, fs: tuple[float, ...] = AXIS_F) -> dict:
    """Some language (fresh key) at some F gives ONE text with every kept condition inside the hand's band."""
    band = bands()[hand]
    order = list(langs)
    rng.shuffle(order)
    fails_every: set[str] | None = None
    texts = 0
    for group in order:
        key_seed = rng.randrange(2**31)
        for f in fs:
            pages, _ = generate(device, core, scribe, group, f, random.Random(key_seed), hand)
            values = st.measures(pages, rng, set(kept))
            texts += 1
            fails = {c for c in kept if not sg.inside(values[c], *band[c])}
            fails_every = fails if fails_every is None else fails_every & fails
            if not fails:
                return {"passed": True, "texts": texts, "at": f"{group} F {f}"}
    return {"passed": False, "texts": texts, "fails": sorted(fails_every or ())}


def static(device: Device, core: Core) -> dict[str, float]:
    """Floor 1 on the program with the core's output control: over all cells x turns x (quarters if it moves the output)."""
    quarters = range(4) if core.graph != "none" and core.control in ("output", "both") else (0,)
    written = total = two = 0
    lengths = []
    for c in range(len(device.cells)):
        for t in range(sg.STEPS):
            for q in quarters:
                total += 1
                piece = device.write(c, t, q, core, None)
                if piece is None:
                    continue
                written += 1
                cw = st.coarse(piece)
                lengths.append(len(cw))
                two += sum(s in st.GALLOWS_SYMBOLS for s in cw) >= 2
    distinct = len({device.write(c, 0, 0, core, None) for c in range(len(device.cells))} - {None})
    return {"writable": written / total if total else 0.0, "distinct": distinct, "two_gallows": two / written if written else 0.0, "length": sum(lengths) / len(lengths) if lengths else 0.0}


def floor1(stat: dict[str, float]) -> list[str]:
    """sieve_grammar.floor1 against the widest band of the three hands (a property of the program, not of a hand)."""
    m19 = max(bands()[h]["M19"][1] for h in HANDS)
    m22 = max(bands()[h]["M22"][1] for h in HANDS)
    return sg.floor1(stat, m19, m22)


def axis_values(core: Core) -> dict[str, str]:
    p = core.program
    return {
        "length": str(p.length), "in": f"{p.vin[0]}{p.vin[1]}", "in_ring": str(p.vin[0]), "out": f"{p.vout[0]}{p.vout[1]}", "out_ring": str(p.vout[0]),
        "out_mode": p.vout[1], "middle": " ".join(p.mids) or ".", "driver": core.driver, "rule": f"{core.driver} k{core.step}", "cell": core.cell,
        "graph": core.graph, "trigger": core.trigger if core.graph != "none" else "-", "control": core.control if core.graph != "none" else "-",
    }


def scribe_values(s: Scribe) -> dict[str, str]:
    return {"unit": s.unit, "null": s.null, "nullstate": s.nullstate, "q": s.q, "marker": f"{s.marker} {s.marker_mode}" if s.marker != "none" else "none"}


def hand_word_counts() -> Counter:
    c: Counter = Counter()
    for p in corpus.paragraph_tokens():
        for line in p:
            for t in line:
                c[t.hand] += 1
    return c


def replace(core: Core, **kw) -> Core:
    return dataclasses.replace(core, **kw)
