"""
A step that changes the copied piece by a state: the number of e or i, or the item across the centre (RemoteFox 3 Nov
2026: "musíme najít něco co vygeneruje qokeedy i qokedy vedle sebe, protože v textu to definitivně je i za sebou";
FAKTA I224: copying pieces of the wheel cannot make the count of i, so a step by a state has to). Every step here is a
program's last step, after its output: the scribe has copied a piece (steps.py) and, by a state, writes it as it is or
varied.

Variations   e+1 / e-1   the last run of e of the piece one longer / shorter (a piece without e stays as it is; e
                         alone shortened is nothing written). e only as a sign of its own: sh and ch are signs of the
                         wheel (canon since 1 Nov), so their e is not touched; an e beside a bench gallows in the word
                         is matched by the lattice's readings of the bench (tee / ete / eet), not here.
             i+1 / i-1   the run of i after an a (the a family) one longer / shorter; before n never under one i (I225:
                         a + 1 to 3 i + n / r; `an` is no form), before r down to none (ar / air); a bare a before r or
                         n takes one i.
             opposite    the item across the centre on the ring the program's last hit is on (steps' `opposite`
                         added after the program's steps). ei_wheel.py: okey r1:12 and okeey r1:37 lie opposite, the
                         only two whole items of the wheel that differ only in e.
Clocks       para        a free state per paragraph: the paragraph is varied or not (I219, I220: the counts go by the
                         page, a setting of the wheel).
             letter      a counter of the letters of the word (reset at its start), period 2 to 4.
             word / line a counter of words / lines, free start per paragraph, period 2 to 4 (up to rotation).
             quarter     the quarter a walk stands on (steps.Walk), a pattern over the four quarters.
             The pattern: per value of the state 1 = varied, 0 = as copied; constant patterns are left out (an always
             varied piece is another book, not a state). Not listed: a pattern driven by the piece or the letter (2^17
             functions of the place), by the previous piece (needs the piece's class as a table per setting, as the
             driven walks do), and a variation of every run of e instead of the last.
Book         [settings, 17, quarters x 2 x choices]: inside a quarter the as-copied columns, then the varied ones, so
             pieces.Stream sees the varied pieces as more choices of a place (as a book of cuts). A cell is varied
             only where the copy writes; a varied cell that writes nothing (e alone, shortened) is -1.
Reading      VM2: a state register E beside T (setting) and W (phase of a walk); the letter block picks the column by
             TAB v, PAT, E (or PAT of the quarter). compiled(), read(), read_sum().
Plant        write(): plant.write with the state, the same rules (a letter in a gap is left out and moves no counter).
By paragraph ParaProgram (wave 2): the clock `para` only, wired into the search. A paragraph's state is chosen at its start
             like its setting, so the book is the program's settings twice, as copied and then varied (para_book), and
             every reader, the straightener, the cascade and plant.write take it as an ordinary book: the reading of
             compiled() for `para` without a machine of its own (tests: the same value). Name `<program>~<variation>@para`.
By clock     ClockProgram (wave 3): letter, word, line, quarter wired into the search as a register of the reading, the
             settings untouched. Fixed quarter: the walk reader over two blocks, copy and varied (clock_walk, clock_book);
             a walk's quarter: some quarters of the book varied; a clock beside a walk: two registers (ClockWalk, the
             reader's hook reading.walk_blocks). Each reads as compiled() does (tests: the same value). Name
             `<program>~<variation>@<clock>:<pattern>`.

Run from data/ (the space and its size): PYTHONPATH=../scripts python3 ../scripts/bruteforcers/short_programs/ei_step.py
"""

from __future__ import annotations

import random
import functools
import itertools
from collections import Counter
from dataclasses import dataclass

import numpy as np

from vm2 import asm
from vm2 import core
from vm2 import lattices
from box import control
from box.battery import decrypt
from box.control import plant as control_plant
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd

VARIATIONS = ("e+1", "e-1", "i+1", "i-1", "opposite")
CLOCKS = ("para", "letter", "word", "line", "quarter")
PERIODS = (2, 3, 4)
V = 2
BUDGET = 8192
A_TAILS_WITHOUT_I = ("r", "n")
PARA_MARK = "~"
DRAW_ATTEMPTS = 20


@dataclass(frozen=True)
class EiStep:
    """A variation of the copied piece by a clock's state: per value of the state 1 varied, 0 as copied."""

    variation: str
    clock: str
    pattern: tuple[int, ...]

    @property
    def name(self) -> str:
        return f"{self.variation}@{self.clock}:{''.join(map(str, self.pattern))}"

    @property
    def period(self) -> int:
        return len(self.pattern)

    @property
    def cost(self) -> int:
        """One point the variation, one the counter (a paragraph's state is the setting's, free)."""
        return 1 + (self.clock != "para")

    @property
    def family(self) -> str:
        return f"{self.variation} by {self.clock}"


@dataclass(frozen=True)
class ParaProgram:
    """A program whose paragraphs the scribe writes as copied or varied, by a state chosen per paragraph."""

    program: st.Program
    variation: str

    def __post_init__(self) -> None:
        if self.variation not in VARIATIONS:
            raise ValueError(f"variation is one of {VARIATIONS}, not {self.variation!r}")

    @property
    def step(self) -> EiStep:
        return EiStep(self.variation, "para", (0, 1))

    @property
    def name(self) -> str:
        return f"{self.program.name}{PARA_MARK}{self.variation}@para"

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
        return self.program.walk

    @property
    def choices(self) -> int:
        return self.program.choices

    @property
    def cost(self) -> int:
        return self.program.cost + self.step.cost


def clock_walk(step: EiStep) -> st.Walk:
    """
    The state of an e / i clock on a fixed quarter as the phase of a walk over two blocks of the book, 0 as copied and 1
    varied (clock_book): the reading's register W counts the letters of the word (reset at its start), the words or the
    lines (a free start per paragraph), exactly as ei_step.compiled's E does (test: the same bits).
    """
    reset = "word" if step.clock == "letter" else None
    name = f"ei{''.join(map(str, step.pattern))}.{step.clock}" + (".word" if reset else "")
    return st.Walk(name, step.pattern, step.clock, reset=reset)


@dataclass(frozen=True)
class ClockWalk:
    """
    A walk of the quarters and an e / i clock of its own beside it (two registers, W and E): the book has per quarter the
    copy's columns, then the varied ones (book_of), and a letter is read in the block quarter x 2 + variant. What the
    reader (reading.read_walking) asks of a walk: blocks, compiled_reader, column.
    """

    walk: st.Walk
    step: EiStep

    def __post_init__(self) -> None:
        if self.walk.drive is not None:
            raise ValueError(f"a driven walk ({self.walk.name}) takes the e / i clock `quarter` only")
        if self.step.clock in ("para", "quarter"):
            raise ValueError(f"the clock {self.step.clock!r} needs no register of its own")

    @property
    def name(self) -> str:
        return f"{self.walk.name}{PARA_MARK}{self.step.name}"

    @property
    def blocks(self) -> int:
        return st.QUARTERS * V

    @property
    def drive(self) -> None:
        return None

    @property
    def family(self) -> str:
        return self.walk.family

    def compiled_reader(self, n_settings: int, choices: int) -> asm.Compiled:
        return compiled(n_settings, choices, self.walk, self.step)

    def column(self, state: dict) -> int:
        return self.walk.path[state["W"]] * V + self.step.pattern[state["E"]]


@dataclass(frozen=True)
class ClockProgram:
    """
    A program whose copied piece is written as it is or varied by a clock's state (EiStep, not `para`): on a fixed quarter
    a walk of two blocks (clock_walk), on a walk by the quarter it stands on (a book with some quarters varied) or with a
    register of its own (ClockWalk). Name `<program>~<variation>@<clock>:<pattern>`.
    """

    program: st.Program
    step: EiStep

    def __post_init__(self) -> None:
        if self.step.variation not in VARIATIONS:
            raise ValueError(f"variation is one of {VARIATIONS}, not {self.step.variation!r}")
        if self.step.clock not in CLOCKS[1:]:
            raise ValueError(f"clock is one of {CLOCKS[1:]}, not {self.step.clock!r}")
        walk = self.program.walk
        if self.step.clock == "quarter" and (walk is None or len(self.step.pattern) != st.QUARTERS):
            raise ValueError(f"the clock `quarter` needs a walk and {st.QUARTERS} values, not {self.name}")
        if self.step.clock != "quarter" and walk is not None and walk.drive is not None:
            raise ValueError(f"a driven walk takes the e / i clock `quarter` only, not {self.name}")

    @property
    def name(self) -> str:
        return f"{self.program.name}{PARA_MARK}{self.step.name}"

    @property
    def variation(self) -> str:
        return self.step.variation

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
    def choices(self) -> int:
        return self.program.choices

    @property
    def cost(self) -> int:
        return self.program.cost + self.step.cost

    @property
    def walk(self) -> st.Walk | ClockWalk:
        if self.step.clock == "quarter":
            return self.program.walk
        if self.program.walk is None:
            return clock_walk(self.step)
        return ClockWalk(self.program.walk, self.step)


def program_named(name: str) -> st.Program | ParaProgram | ClockProgram:
    """A program of the list, with or without its e / i step (`...~i+1@para`, `...~e-1@word:011`)."""
    head, mark, rest = name.partition(PARA_MARK)
    parts = head.split("+")
    program = st.Program(parts[0], tuple(parts[1:-1]), parts[-1])
    if not mark:
        return program
    if rest.endswith("@para"):
        return ParaProgram(program, rest.split("@")[0])
    return ClockProgram(program, step_named(rest))


def clock_book(wheel: st.Wheel, program: ClockProgram, base: np.ndarray, opposite: np.ndarray | None) -> np.ndarray:
    """
    The book of a ClockProgram from the program's own book (and, for `opposite`, the book with `opposite` after its
    steps); a varied cell only where the copy writes. Fixed quarter: [settings, 17, 4 x choices], the blocks copy, varied
    and two empty (the walk machinery's four, clock_walk's path never stands on them). Clock `quarter`: the program's
    four quarters, quarter q varied where the pattern says 1. ClockWalk: per quarter the copy, then the varied (book_of).
    """
    other = opposite.copy() if program.variation == "opposite" else mapped(wheel, base, program.variation)
    other[base < 0] = -1
    s, n, c = base.shape
    if program.program.walk is None:
        pad = np.full_like(base, -1)
        return np.ascontiguousarray(np.concatenate([base, other, pad, pad], axis=2))
    shaped = (base.reshape(s, n, st.QUARTERS, -1), other.reshape(s, n, st.QUARTERS, -1))
    if program.step.clock == "quarter":
        out = np.where(np.array(program.step.pattern, dtype=bool)[None, None, :, None], shaped[1], shaped[0])
        return np.ascontiguousarray(out.reshape(s, n, c))
    return np.ascontiguousarray(np.stack(shaped, axis=3).reshape(s, n, st.QUARTERS * V * (c // st.QUARTERS)))


def clock_varies(program: ClockProgram, book: np.ndarray, base: np.ndarray) -> bool:
    """Whether the clock's book writes something other than the program's own; else it is that program."""
    if program.step.clock != "quarter":
        s, n, _ = base.shape
        quarters = 1 if program.program.walk is None else st.QUARTERS
        blocks = book.reshape(s, n, -1, base.shape[2] // quarters)
        varied = blocks[:, :, 1] if quarters == 1 else blocks[:, :, 1::2]
        copied = blocks[:, :, 0] if quarters == 1 else blocks[:, :, 0::2]
        return bool((varied != copied).any())
    return bool((book != base).any())


def with_opposite(program: st.Program) -> st.Program:
    """The program with the step across the centre after its own steps (the varied copy of `opposite`)."""
    return st.Program(program.input, program.steps + ("opposite",), program.output)


def mapped(wheel: st.Wheel, base: np.ndarray, variation: str) -> np.ndarray:
    """
    The book with every piece under an e / i variation, -1 where nothing is written.

    Raises:
        ValueError: A varied piece not in the universe (add_variants before Universe.of).
    """
    pieces = list(wheel.universe)
    ids = np.unique(base[base >= 0])
    table = np.full(int(ids.max(initial=-1)) + 1, -1, dtype=np.int64)
    for pid in ids.tolist():
        got = varied(pieces[pid], variation)
        if got is None:
            continue
        if got not in wheel.universe:
            raise ValueError(
                f"{''.join(got)} ({variation} of {''.join(pieces[pid])}) is not a piece: add_variants first"
            )
        table[pid] = wheel.universe[got]
    return np.where(base >= 0, table[np.maximum(base, 0)], -1)


def para_book(wheel: st.Wheel, program: ParaProgram, base: np.ndarray, opposite: np.ndarray | None) -> np.ndarray:
    """
    [2 x settings, 17, choices]: the program's book, then the same settings varied (opposite: the book of the program with
    `opposite` after its steps, given). A varied cell only where the copy writes; the gap rule `letter` over the varied
    settings as over any.
    """
    other = opposite.copy() if program.variation == "opposite" else mapped(wheel, base, program.variation)
    other[base < 0] = -1
    st.with_gap_rule(other, "letter", program.walk is not None)
    return np.concatenate([base, other])


def varies(book: np.ndarray) -> bool:
    """
    Whether some setting of the varied half of a para_book writes and differs from the copy; else the program with the
    step is the program itself (a varied half all in the gaps, as the opposite of ring 4, reads nothing more).
    """
    half = len(book) // 2
    alive = (book[half:] >= 0).any((1, 2))
    return bool(((book[:half] != book[half:]).any((1, 2)) & alive).any())


def draw(
    book: np.ndarray, plain: list[int], seed: int, walk: st.Walk | None, favourable: bool
) -> tuple[list[int], np.ndarray]:
    """
    A plant's draw for a para_book, both states among the three paragraphs (settings of the varied half are numbered
    after the copy's). Valid: plant.valid_draw over the whole book until both halves are in it. Favourable:
    plant.favourable_draw over the whole book; when its three are of one half, the copy's favourable three with a state
    per paragraph, a varied paragraph losing no more than LEFT_OUT_MAX of the text to its gaps.

    Raises:
        ValueError: No such draw in DRAW_ATTEMPTS.
    """
    half = len(book) // 2

    def mixed(settings: list[int]) -> bool:
        return min(settings) < half <= max(settings)

    if not favourable:
        for attempt in range(DRAW_ATTEMPTS):
            settings, permutation = pl.valid_draw(book, plain, seed + 1000 * attempt, walk)
            if mixed(settings):
                return settings, permutation
        raise ValueError(f"no valid draw with both states in {DRAW_ATTEMPTS} attempts")

    settings, permutation = pl.favourable_draw(book, plain, seed, walk)
    if mixed(settings):
        return settings, permutation
    shares = np.bincount(plain[: pl.PAGE_LETTERS], minlength=pl.ALPHABET) / pl.PAGE_LETTERS
    for attempt in range(DRAW_ATTEMPTS):
        trio, permutation = pl.favourable_draw(book[:half], plain, seed + 1000 * attempt, walk)
        settings = [t + ((seed + attempt + k) % 2) * half for k, t in enumerate(trio)]
        by_place = shares[np.argsort(permutation)]
        if all(
            (book[s] >= 0).any() and pl.lost_share(book, s, by_place, walk) <= pl.LEFT_OUT_MAX
            for s in settings
            if s >= half
        ):
            return settings, permutation
    raise ValueError(f"no favourable draw with both states in {DRAW_ATTEMPTS} attempts")


def step_named(name: str) -> EiStep:
    variation, rest = name.split("@")
    clock, pattern = rest.split(":")
    return EiStep(variation, clock, tuple(int(x) for x in pattern))


def binary_patterns(n: int, up_to_rotation: bool) -> list[tuple[int, ...]]:
    """Non-constant 0/1 sequences of length n that are no shorter one repeated; one per rotation when the start is free."""
    primitive = set(st.primitive_paths(n))
    found = [p for p in itertools.product((0, 1), repeat=n) if len(set(p)) > 1 and p in primitive]
    if up_to_rotation:
        found = sorted({min(p[k:] + p[:k] for k in range(n)) for p in found})
    return found


def ei_steps(walking: bool = False) -> list[EiStep]:
    """Every step of the module's list; `quarter` only for a program on a walk."""
    out = []
    for variation in VARIATIONS:
        out.append(EiStep(variation, "para", (0, 1)))
        out += [EiStep(variation, "letter", p) for n in PERIODS for p in binary_patterns(n, False)]
        for clock in ("word", "line"):
            out += [EiStep(variation, clock, p) for n in PERIODS for p in binary_patterns(n, True)]
        if walking:
            out += [
                EiStep(variation, "quarter", p)
                for p in itertools.product((0, 1), repeat=st.QUARTERS)
                if len(set(p)) > 1
            ]
    return out


def last_run(piece: tuple[str, ...], sign: str, after: str | None = None) -> tuple[int, int] | None:
    """The last run of `sign` in the piece (after `after` when given): [start, end)."""
    found = None
    k = 0
    while k < len(piece):
        if piece[k] == sign and (after is None or (k > 0 and piece[k - 1] == after)):
            end = k
            while end < len(piece) and piece[end] == sign:
                end += 1
            found = (k, end)
            k = end
        else:
            k += 1
    return found


def varied(piece: tuple[str, ...], variation: str) -> tuple[str, ...] | None:
    """The piece under an e / i variation; None where nothing is written."""
    sign = variation[0]
    run = last_run(piece, "e") if sign == "e" else last_run(piece, "i", after="a")
    if run is None and sign == "i":
        bare = [k for k in range(1, len(piece)) if piece[k - 1] == "a" and piece[k] in A_TAILS_WITHOUT_I]
        if bare and variation.endswith("+1"):
            return piece[: bare[-1]] + ("i",) + piece[bare[-1] :]
        return piece
    if run is None:
        return piece
    a, b = run
    if variation.endswith("+1"):
        return piece[:b] + (sign,) + piece[b:]
    if sign == "i" and b - a < 2 and not (b < len(piece) and piece[b] in A_TAILS_WITHOUT_I and piece[b] != "n"):
        return piece
    out = piece[: b - 1] + piece[b:]
    return out or None


def add_variants(wheel: st.Wheel) -> int:
    """Every e / i variation of every piece of the wheel's universe as a piece of it (before rd.Universe.of); new pieces."""
    before = len(wheel.universe)
    for piece in list(wheel.universe):
        for variation in VARIATIONS[:4]:
            got = varied(piece, variation)
            if got is not None:
                wheel.piece(got)
    return len(wheel.universe) - before


def context(sections: list, lines: list | None = None):
    """scoring.Context over a wheel with its cuts and every e / i variation of its pieces in the universe."""
    from bruteforcers.short_programs import scoring as sc

    wheel = st.Wheel()
    wheel.add_cuts()
    add_variants(wheel)
    return sc.Context.of(sections, wheel=wheel, lines=lines, all_cuts=True)


def other_book(
    wheel: st.Wheel, composer: st.Composer, program: st.Program, base: np.ndarray, variation: str
) -> np.ndarray:
    """The varied cells of a book, [settings, 17, choices] beside `base` (-1 where the copy writes nothing)."""
    wheel.require_one_point("ei_step")
    if variation == "opposite":
        if program.output not in st.OUTPUTS:
            raise ValueError(f"opposite of a fixed cut ({program.output}) is not built")
        pos = composer.position(program.input, program.steps + ("opposite",))
        ids = st.finish(wheel, pos, program.output)
        other = ids.reshape(base.shape)
    else:
        lookup = {}
        pieces = {i: p for p, i in wheel.universe.items()}
        for pid in np.unique(base[base >= 0]).tolist():
            got = varied(pieces[pid], variation)
            lookup[pid] = -1 if got is None else wheel.piece(got)
        other = np.vectorize(lambda x: lookup.get(x, -1), otypes=[np.int64])(base) if lookup else base.copy()
    other = other.copy()
    other[base < 0] = -1
    return other


def book_of(
    wheel: st.Wheel, composer: st.Composer, program: st.Program, step: EiStep, gap: str = "letter"
) -> np.ndarray:
    """[settings, 17, quarters x 2 x choices]: per quarter the copy's columns, then the varied ones."""
    wheel.require_one_point("ei_step")
    base = composer.codebook(program, gap)
    other = other_book(wheel, composer, program, base, step.variation)
    quarters = st.QUARTERS if program.walk is not None else 1
    s, n, c = base.shape
    both = np.stack([base.reshape(s, n, quarters, c // quarters), other.reshape(s, n, quarters, c // quarters)], axis=3)
    return np.ascontiguousarray(both.reshape(s, n, quarters * V * (c // quarters)))


@functools.cache
def compiled(n_settings: int, choices: int, walk: st.Walk | None, step: EiStep) -> asm.Compiled:
    """
    The reading program: T the setting, W the walk's phase, E the clock; the cell is
    letter x (quarters x 2 x choices) + quarter x (2 x choices) + variant x choices + choice.
    """
    if walk is not None and walk.drive is not None:
        raise ValueError(f"a driven walk ({walk.name}) is not built with a state of e / i")
    if step.clock == "quarter" and walk is None:
        raise ValueError("the clock `quarter` needs a walk")
    quarters = st.QUARTERS if walk is not None else 1
    e_states = step.period
    regs = [f"reg T state {n_settings}"]
    segment = [f"CHOOSE T, {n_settings}"]
    line, word0, letter_end, word, slip = [], [], [], [], []
    tables = []
    if walk is not None:
        regs.append(f"reg W state {walk.phases}")
        tables.append(f"table QOF {' '.join(map(str, walk.path))}")
        if walk.free_start:
            segment.append(f"CHOOSE W, {walk.phases}")
        if walk.clock == "letter":
            letter_end.append(f"ADD W, W, ONE, #{walk.step}, {walk.phases}")
        if walk.reset == "word":
            word0.append("MOV W, #0")
        if walk.reset == "line":
            line.append("MOV W, #0")
        if walk.clock == "line" and not walk.reset:
            line.append(f"ADD W, W, ONE, #{walk.step}, {walk.phases}")
        if walk.clock == "word":
            word.append(f"ADD W, W, ONE, #{walk.step}, {walk.phases}")
        if walk.resync_after_slip:
            slip.append(f"CHOOSE W, {walk.phases}")
    if step.clock != "quarter":
        regs.append(f"reg E state {e_states}")
        if step.clock in ("para", "word", "line"):
            segment.append(f"CHOOSE E, {e_states}")
        if step.clock == "letter":
            word0.append("MOV E, #0")
            letter_end.append(f"ADD E, E, ONE, #1, {e_states}")
        if step.clock == "word":
            word.append(f"ADD E, E, ONE, #1, {e_states}")
        if step.clock == "line":
            line.append(f"ADD E, E, ONE, #1, {e_states}")
    tables.append(f"table PAT {' '.join(map(str, step.pattern))}")
    quarter = "TAB w, QOF, W" if walk is not None else "MOV w, #0"
    pick = "TAB v, PAT, w" if step.clock == "quarter" else "TAB v, PAT, E"
    text = "\n".join(
        (["slip block"] if slip else [])
        + regs
        + ["reg c aux", "reg v aux", "reg w aux", "reg x aux", "reg y aux", "reg q aux"]
        + tables
        + ["segment:"]
        + [f"  {x}" for x in segment]
        + (["line:"] + [f"  {x}" for x in line] if line else [])
        + (["word0:"] + [f"  {x}" for x in word0] if word0 else [])
        + [
            "letter:",
            f"  CHOOSE c, {choices}",
            f"  {quarter}",
            f"  {pick}",
            f"  ADD x, c, v, #{choices}, 0",
            f"  ADD y, x, w, #{V * choices}, 0",
            f"  ADD q, y, letter, #{quarters * V * choices}, 0",
            "  READ ZERO, T, q",
        ]
        + [f"  {x}" for x in letter_end]
        + (["word:"] + [f"  {x}" for x in word] if word else [])
        + (["slip:"] + [f"  {x}" for x in slip] if slip else [])
    )
    return asm.compile_program(asm.parse(text), budget=max(BUDGET, n_settings * e_states))


def trimmed(book: np.ndarray, quarters: int) -> np.ndarray:
    """A book without the columns only padding fills, per quarter and variant (reading.trimmed one level down)."""
    return rd.trimmed(book, quarters * V)


@dataclass
class EiRead:
    """A reading with the state: rd.Read and per letter read the variant (1 varied) it was read in."""

    read: rd.Read
    variants: list[list[list[int] | None]]


def read(universe: rd.Universe, book: np.ndarray, page: rd.Page, walk: st.Walk | None, step: EiStep) -> EiRead:
    """The book with variants read back over the page by the program of the state (compiled)."""
    quarters = st.QUARTERS if walk is not None else 1
    book = trimmed(book, quarters)
    choices = book.shape[2] // (quarters * V)
    program = compiled(book.shape[0], choices, walk, step)
    machine = core.Machine(program, universe.world(book))
    got = core.sections(machine, page.built.lattice, page.text, "best")
    states: dict[int, dict] = {}

    def decoded(state: int) -> dict:
        if state not in states:
            states[state] = program.decode_state(state)
        return states[state]

    sections, settings, values, pieces, turns, variants = [], [], [], [], [], []
    ends = page.first_word[1:] + [len(got.letters)]
    for first, end in zip(page.first_word, ends):
        settings.append(next((decoded(got.path[t][0][0])["T"] for t in range(first, end) if got.path[t]), -1))
        values.append(float(got.section_value[first]))
        row, shown, moved, used = [], [], [], []
        for t in range(first, end):
            letters = got.letters[t]
            if letters is None or got.way[t] == -2:
                row.append(None)
                shown.append(None)
                moved.append(None)
                used.append(None)
                continue
            word_pieces, word_turns, word_used = [], [], []
            for x, path_step in zip(letters, got.path[t]):
                before, after = decoded(path_step[0]), decoded(path_step[1])
                quarter = walk.path[before["W"]] if walk is not None else 0
                v = step.pattern[quarter if step.clock == "quarter" else before["E"]]
                cell = quarter * V * choices + v * choices + path_step[4]
                word_pieces.append(universe.pieces[book[before["T"], x, cell]])
                word_turns.append((quarter, walk.path[after["W"]] if walk is not None else 0))
                word_used.append(v)
            row.append(letters)
            shown.append(word_pieces)
            moved.append(word_turns)
            used.append(word_used)
        sections.append(row)
        pieces.append(shown)
        turns.append(moved)
        variants.append(used)
    return EiRead(rd.Read(decrypt.Reading(sections), settings, values, pieces, turns if walk else None), variants)


def read_sum(universe: rd.Universe, book: np.ndarray, page: rd.Page, walk: st.Walk | None, step: EiStep) -> float:
    quarters = st.QUARTERS if walk is not None else 1
    book = trimmed(book, quarters)
    program = compiled(book.shape[0], book.shape[2] // (quarters * V), walk, step)
    got = core.sections(core.Machine(program, universe.world(book)), page.built.lattice, page.text, "sum")
    return float(got.section_value[0])


def write(
    universe: rd.Universe,
    book: np.ndarray,
    settings: list[int],
    shape: list[list[int]],
    plain: list[int],
    seed: int,
    walk: st.Walk | None,
    step: EiStep,
    lines: list[list[int]] | None = None,
    errors: float = 0.0,
    foreign: float = 0.0,
    units: pl.UnitsOfPage | None = None,
    permutation: np.ndarray | None = None,
) -> tuple[pl.Plant, list[list[list[int]]]]:
    """
    plant.write with the state of the step beside the walk's phase: the column of the quarter, then of the variant the
    state picks. A letter that cannot be written in that column is left out and moves no counter. Also per word the
    variants used (1 varied).

    Raises:
        ValueError: The plain text ran out (plant.next_letter).
    """
    rng = random.Random(seed)
    permutation = np.random.default_rng(seed).permutation(pl.ALPHABET) if permutation is None else permutation
    inverse = np.argsort(permutation)
    spec = control.PlantSpec(phi=0.0, errors=errors, foreign=foreign)
    quarters = st.QUARTERS if walk is not None else 1
    source = iter(plain)
    sections, truth, letters_out, allowed, phases, used_all = [], [], [], [], [], []
    left_out = written = 0
    lines = lines or [[0] * len(lengths) for lengths in shape]
    for setting, lengths, word_lines in zip(settings, shape, lines):
        table = book[setting].reshape(pl.ALPHABET, quarters, V, -1)
        if not (table >= 0).any():
            raise ValueError(f"setting {setting} writes nothing")
        words, plains, allowed_here, used_here = [], [], [], []
        letters_out.append([int(x) for x in np.flatnonzero(~(table[:, :, 0] >= 0).any((1, 2)))])
        phase = rng.randrange(walk.phases) if walk is not None and walk.free_start else 0
        state = rng.randrange(step.period) if step.clock in ("para", "word", "line") else 0
        phases.append(phase)
        line_before = word_lines[0] if word_lines else 0
        for length, line in zip(lengths, word_lines):
            if line != line_before:
                if walk is not None:
                    phase = 0 if walk.reset == "line" else phase
                    phase = (phase + walk.step) % walk.phases if walk.clock == "line" and not walk.reset else phase
                state = (state + 1) % step.period if step.clock == "line" else state
            line_before = line
            phase = 0 if walk is not None and walk.reset == "word" else phase
            state = 0 if step.clock == "letter" else state
            pieces: list[str] = []
            places: list[int] = []
            may: list[frozenset[int]] = []
            used: list[int] = []
            while len(pieces) < length:
                place = int(permutation[pl.next_letter(source, written + left_out)])
                quarter = walk.path[phase] if walk is not None else 0
                v = step.pattern[quarter if step.clock == "quarter" else state]
                column = table[:, quarter, v]
                choices = np.flatnonzero(column[place] >= 0)
                if not len(choices):
                    left_out += 1
                    continue
                piece_id = int(column[place, rng.choice(choices.tolist())])
                piece = universe.pieces[piece_id]
                pieces += piece
                places.append(place)
                used.append(v)
                may.append(frozenset(int(inverse[p]) for p in np.flatnonzero((column == piece_id).any(1))))
                written += 1
                phase = walk.moved(phase, place, piece) if walk is not None else phase
                state = (state + 1) % step.period if step.clock == "letter" else state
            if walk is not None and walk.clock == "word":
                phase = (phase + walk.step) % walk.phases
            state = (state + 1) % step.period if step.clock == "word" else state
            units_out = tuple(pieces)
            if errors or foreign:
                units_out = control_plant.scribe((), units_out, units, spec, rng)
            words.append([lattices.chain_of_units(units_out)])
            plains.append(tuple(places))
            allowed_here.append(may)
            used_here.append(used)
        sections.append(words)
        truth.append(plains)
        allowed.append(allowed_here)
        used_all.append(used_here)
    made = pl.Plant(sections, truth, list(settings), permutation, left_out, written, letters_out, allowed, phases)
    return made, used_all


def ei_pairs_written(made: pl.Plant) -> tuple[int, int]:
    """Neighbouring words of the plant that differ only in the count of e or i (ei_wheel.pair_kind), of all pairs."""
    from bruteforcers.short_programs import ei_wheel

    found = total = 0
    for section in made.sections:
        letters = [tuple(u[0][0][0] for u in word[0]) for word in section]
        for a, b in zip(letters, letters[1:]):
            total += 1
            found += ei_wheel.pair_kind(a, b) is not None
    return found, total


def main() -> None:
    fixed, walking = ei_steps(False), ei_steps(True)
    print(f"e / i steps for a program on a fixed quarter: {len(fixed)}; on a walk: {len(walking)}")
    for name, steps in (("fixed", fixed), ("walk", walking)):
        families = Counter(s.family for s in steps)
        print(f"  {name}: " + ", ".join(f"{k} {v}" for k, v in sorted(families.items())))
    print(
        "cost per step (points): " + ", ".join(f"{k} {v}" for k, v in sorted(Counter(s.cost for s in walking).items()))
    )


if __name__ == "__main__":
    main()
