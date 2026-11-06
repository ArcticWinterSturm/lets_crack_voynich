"""
Signs and benches as instructions (items 4 and 5 of the wheel thread's plan; RemoteFox 6 Nov 2026: "možná některé
znaky značí speciální operace. možná něco ti říká otoč. možná ti to říká lavice, nebo ti říká ať změníš kvadrant, nebo
ti říká ať změníš prstenec"). An operation of the VM over the position a short program's steps end on
(steps.Composer.position): one implementation that gives the code books the reading, the coverage and the plant use.

Instruction  the sign under the thread of the hit is `v` or a numbered sign (169v, 170, 171, 171', 172; the book never
             writes them; is_instruction). Turns and quarters as instructions were I278 (wheel_rules.sign_ops); here the
             two it did not try.
Machine      two states of the output (0: the program's own, 1: the thread gone on to ring r, steps' `thread<r>` with the
             turn of the setting kept); per state the pieces written keeping the state (`stay`) and those written
             moving to the other (`move`), each a code book [settings, 17, choices]. An operation without state has
             only stay[0].
Operations (who said what: RemoteFox = his words above; agent = the axis the agent of the wheel or this agent added):
  sign_ring<r>   item 4, "změň prstenec", for the one letter: at an instruction its piece is copied from ring r (on
                 ring r already, or a gap or an instruction there: the letter is not written). r in 1, 3, 4 (agent).
  sign_ring      the three rings as the scribe's choice (agent: upper bound of every sign -> ring assignment).
  sign_switch<r> item 4 with state, as I278's sign_ops: an instruction under the thread switches the output between
                 the program's ring and ring r and the letter is taken again in the new state (agent: wheel_rules'
                 retake; two rings toggled, not a cycle of three).
  sign_bench     item 4, "napiš lavici": at an instruction the sign of the row under the thread written in a bench
                 (steps' bench2 as an instruction, not the exception of a gap; only a gallows gives a bench the
                 manuscript has). agent: the row's sign under the thread, as bench2 takes it.
  sign_bench_any at an instruction any of the four benches (agent: ceiling of every rule that picks the gallows).
  bench_row      item 5: a letter may be written as the bench of the row's sign under its thread instead of its piece
                 ("opsal znak řady do lavice místo kusu"); beside the piece (agent: which of the two, not modelled).
  bench_ring<r>  item 5 with state: the bench of bench_row is written and switches the output between the program's
                 ring and ring r for the letters after it ("v tu chvíli písař přešel na jiný prstenec"; agent: toggled).
  loose_rings    no state: every letter from any of the three rings or the program's own, benches of bench_row; the
                 loose union of every bench_ring and sign_switch (agent: shows what the union alone gives).
  ceiling        loose_rings with every bench free.

Run from data/: the module has no main; instructions_coverage.py runs step 0.
"""

from __future__ import annotations

import random
from dataclasses import dataclass

import numpy as np

from box import control
from vm2 import lattices
from box.control import plant as control_plant
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd

OUTPUT_RINGS = st.SPAN_RINGS
SIGN_RINGS = tuple(f"sign_ring{r}" for r in OUTPUT_RINGS)
SIGN_SWITCHES = tuple(f"sign_switch{r}" for r in OUTPUT_RINGS)
BENCH_RINGS = tuple(f"bench_ring{r}" for r in OUTPUT_RINGS)
OPS = (
    "none",
    *SIGN_RINGS,
    "sign_ring",
    *SIGN_SWITCHES,
    "sign_bench",
    "sign_bench_any",
    "bench_row",
    *BENCH_RINGS,
    "loose_rings",
    "ceiling",
)
STATEFUL = (*SIGN_SWITCHES, *BENCH_RINGS)


def is_instruction(sign: str) -> bool:
    return sign == "v" or sign.startswith("@")


@dataclass(frozen=True)
class Machine:
    """stay[s] / move[s]: [settings, 17, choices] pieces written in state s keeping it / then in state 1 - s."""

    stay: tuple[np.ndarray, np.ndarray]
    move: tuple[np.ndarray, np.ndarray]

    @property
    def stateful(self) -> bool:
        return bool((self.stay[1] >= 0).any() or (self.move[0] >= 0).any() or (self.move[1] >= 0).any())

    @property
    def writes(self) -> bool:
        return any((book >= 0).any() for book in (*self.stay, *self.move))

    def fingerprint(self) -> str:
        return "/".join(st.fingerprint(book) for book in (*self.stay, *self.move))

    def union(self) -> np.ndarray:
        """Every piece of every state as one book (the state aside)."""
        return np.concatenate([*self.stay, *self.move], axis=2)


def machine_of(composer: st.Composer, program: st.Program, op: str) -> Machine:
    """
    The program under the operation. Programs of one fixed quarter (q1..q4).

    Raises:
        ValueError: An unknown operation, or a program with a choice of quarters.
    """
    if program.choices != 1 or program.walk is not None:
        raise ValueError(f"{program.name}: one fixed quarter (q1..q4) only")
    return Operations(composer, program.input, program.steps).machine(program.output, op)


def book_of(composer: st.Composer, program: st.Program, op: str) -> np.ndarray:
    """The book of an operation without state (stay[0]).

    Raises:
        ValueError: A stateful operation.
    """
    if op in STATEFUL:
        raise ValueError(f"{op} has a state: machine_of")
    return machine_of(composer, program, op).stay[0]


class Operations:
    """Every operation over one position: the derived positions and what each output copies there, computed once."""

    def __init__(self, composer: st.Composer, inp: str, steps: tuple[str, ...]) -> None:
        self.composer = composer
        self.wheel = composer.wheel
        self.inp = inp
        self.steps = steps
        self.pos = composer.position(inp, steps)
        self.size = len(self.pos.ring)
        self.hit = instruction_hits(self.wheel, self.pos)
        every = np.ones(self.size, dtype=bool)
        self.positions = {"bare": self.pos, "bench_at_hit": benched(self.wheel, self.pos, self.hit)}
        for r in OUTPUT_RINGS:
            self.positions[f"hit{r}"] = switched(self.wheel, self.pos, self.hit, r)
            self.positions[f"all{r}"] = switched(self.wheel, self.pos, every, r)
        self.hit_there = {r: instruction_hits(self.wheel, self.positions[f"all{r}"]) for r in OUTPUT_RINGS}
        self.row = bench_column(self.wheel, self.pos, self.pos.alive.copy())
        self.bench_at_hit = any_bench(self.wheel, self.hit)
        self.bench_free = any_bench(self.wheel, self.pos.alive)
        self.signs_filled: dict[str, st.Position] = {}
        self.copied: dict[tuple[str, str], np.ndarray] = {}

    def written(self, key: str, output: str) -> np.ndarray:
        """[elements, cuts] what the output copies at the derived position `key`."""
        if (key, output) not in self.copied:
            self.copied[(key, output)] = self.copy(key, output)
        return self.copied[(key, output)]

    def copy(self, key: str, output: str) -> np.ndarray:
        if output not in st.FIXED_CUTS:
            return st.finish(self.wheel, self.positions[key], output)[:, None]
        if key not in self.signs_filled:
            self.signs_filled[key] = with_thread_signs(self.wheel, self.positions[key])
        whole = st.Program(self.inp, self.steps, "item")
        book = self.composer.cut_book_at(self.signs_filled[key], whole, output, "none")
        return book.reshape(self.size, book.shape[2])

    def machine(self, output: str, op: str) -> Machine:
        if op not in OPS:
            raise ValueError(f"op is one of {OPS}, not {op!r}")
        bare = self.written("bare", output)
        stay1 = move0 = move1 = none_written(self.size)
        if op == "none":
            stay0 = bare
        elif op in SIGN_RINGS:
            stay0 = self.written(f"hit{op[-1]}", output)
        elif op == "sign_ring":
            stay0 = np.concatenate([self.written(f"hit{r}", output) for r in OUTPUT_RINGS], axis=1)
        elif op in SIGN_SWITCHES:
            r = int(op[-1])
            there, hit_there = self.written(f"all{r}", output), self.hit_there[r]
            stay0 = only(bare, ~self.hit)
            move0 = only(there, self.hit & ~hit_there)
            stay1 = only(there, ~hit_there)
            move1 = only(bare, hit_there & ~self.hit)
        elif op == "sign_bench":
            stay0 = self.written("bench_at_hit", output)
        elif op == "sign_bench_any":
            stay0 = np.concatenate([bare, self.bench_at_hit], axis=1)
        elif op == "bench_row":
            stay0 = np.concatenate([bare, self.row], axis=1)
        elif op in BENCH_RINGS:
            stay0, stay1 = bare, self.written(f"all{op[-1]}", output)
            move0 = move1 = self.row
        else:
            rings = [self.written(f"all{r}", output) for r in OUTPUT_RINGS]
            benches = self.row if op == "loose_rings" else self.bench_free
            stay0 = np.concatenate([bare, benches, *rings], axis=1)
        books = [self.as_book(cells) for cells in (stay0, stay1, move0, move1)]
        alive = np.zeros(len(self.wheel.settings), dtype=bool)
        for book in books:
            alive |= (book >= 0).any((1, 2))
        for book in books:
            book[~alive] = -1
        return Machine((books[0], books[1]), (books[2], books[3]))

    def as_book(self, cells: np.ndarray) -> np.ndarray:
        return cells.reshape(len(self.wheel.settings), st.NP, cells.shape[1]).copy()


@dataclass
class Written:
    """The plant's words as chains (sections) and as the units written (raw), letters left out, switches of state."""

    sections: list
    raw: list[list[tuple[str, ...]]]
    left_out: int
    switches: int


def write(
    universe: rd.Universe,
    machine: Machine,
    settings: list[int],
    shape: list[list[int]],
    plain: list[int],
    seed: int,
    permutation: np.ndarray,
    errors: float = 0.0,
    units: pl.UnitsOfPage | None = None,
) -> Written:
    """
    The plain letters (classes 0..16, `permutation` class -> place of the row) written through the machine, one setting
    per paragraph, state 0 at the start of a paragraph: a letter takes one of the pieces its state offers (keeping or
    moving it) at random, or is left out when there is none (the reader cannot see a letter that is not there). Slips
    (control's scribe, `errors` of the words) change the word, not the state. No filler.
    """
    rng = random.Random(seed)
    spec = control.PlantSpec(phi=0.0, errors=errors)
    source = iter(plain)
    sections, raw, left_out, switches = [], [], 0, 0
    for setting, lengths in zip(settings, shape):
        state = 0
        words, units_written = [], []
        for length in lengths:
            pieces: list[str] = []
            while len(pieces) < length:
                place = int(permutation[pl.next_letter(source, left_out)])
                options = [(piece, state) for piece in machine.stay[state][setting, place] if piece >= 0]
                options += [(piece, 1 - state) for piece in machine.move[state][setting, place] if piece >= 0]
                if not options:
                    left_out += 1
                    continue
                piece, after = rng.choice(options)
                switches += after != state
                state = after
                pieces += universe.pieces[piece]
            out = tuple(pieces)
            if errors:
                out = control_plant.scribe((), out, units, spec, rng)
            words.append([lattices.chain_of_units(out)])
            units_written.append(out)
        sections.append(words)
        raw.append(units_written)
    return Written(sections, raw, left_out, switches)


def none_written(size: int) -> np.ndarray:
    return np.full((size, 1), -1, dtype=np.int64)


def only(cells: np.ndarray, where: np.ndarray) -> np.ndarray:
    out = cells.copy()
    out[~where] = -1
    return out


def instruction_hits(wheel: st.Wheel, pos: st.Position) -> np.ndarray:
    """Per element whether the thread of the hit passes through `v` or a numbered sign."""
    out = np.zeros(len(pos.ring), dtype=bool)
    hit = pos.alive & (pos.item >= 0)
    for ring in np.unique(pos.ring[hit]).tolist():
        m = hit & (pos.ring == ring)
        signs = st.sign_under_thread(wheel, pos, m, ring)
        items = wheel.rings[ring].signs
        out[np.flatnonzero(m)] = [is_instruction(items[p][s]) for p, s in zip(pos.item[m].tolist(), signs.tolist())]
    return out


def switched(wheel: st.Wheel, pos: st.Position, where: np.ndarray, ring: int) -> st.Position:
    """The position with the thread gone on to `ring` (the turn kept) where `where`; dead where it was on it already."""
    on = st.apply(wheel, pos, f"thread{ring}")
    out = pos.copy()
    for name in out.__dataclass_fields__:
        getattr(out, name)[where] = getattr(on, name)[where]
    return out


def benched(wheel: st.Wheel, pos: st.Position, where: np.ndarray) -> st.Position:
    """The position with the hit replaced by the bench of the row's sign under the thread where `where` (bench2's rule)."""
    gap = pos.copy()
    gap.item[where] = -1
    gap.bench[where] = -1
    benches = st.apply(wheel, gap, "bench2")
    out = pos.copy()
    out.item[where] = -1
    out.bench[where] = benches.bench[where]
    return out


def bench_column(wheel: st.Wheel, pos: st.Position, where: np.ndarray) -> np.ndarray:
    """[elements, 1] the bench of the row's sign under the thread where `where`, -1 where that sign is no gallows."""
    moved = benched(wheel, pos, where)
    ids = np.full(len(pos.ring), -1, dtype=np.int64)
    m = where & moved.alive & (moved.bench >= 0)
    ids[m] = [wheel.bench_id[st.GALLOWS[b]] for b in moved.bench[m].tolist()]
    return ids[:, None]


def any_bench(wheel: st.Wheel, where: np.ndarray) -> np.ndarray:
    """[elements, 4] every bench where `where`."""
    out = np.full((len(where), len(st.GALLOWS)), -1, dtype=np.int64)
    out[where] = [wheel.bench_id[x] for x in st.GALLOWS]
    return out


def with_thread_signs(wheel: st.Wheel, pos: st.Position) -> st.Position:
    """
    The position with the sign under the thread filled in where the thread falls between two signs: what cut_book_at
    computes for every cut rule, once (the `sign` output keeps the position as it is: it writes no sign there).
    """
    out = pos.copy()
    hit = pos.alive & (pos.item >= 0) & (pos.sign < 0)
    for ring in np.unique(pos.ring[hit]).tolist():
        m = hit & (pos.ring == ring)
        out.sign[m] = st.sign_under_thread(wheel, pos, m, ring)
    return out
