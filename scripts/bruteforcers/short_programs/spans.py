"""
The span between two threads written as a plant (item 1 of the wheel thread's plan, RemoteFox 5-6 Nov 2026: "písmeno
expanduje na 1-10 písmen", "výplň je lenost", "jezdíš po kole ... nití ... a podle toho kam ti padne odřízneš").

The scribe finds the letter on the row, lays a thread, finds the next letter, lays the next thread, and copies what lies
on the output ring between the two threads clockwise (steps.Composer.span_book, the one implementation; the reading
machine reads the same book packed as a book of cuts, steps.packed_cells). A letter whose span is empty or longer than
steps.SPAN_MAX is left out: the next letter starts from its own thread. No filler, no foreign pieces: every unit written
is a span or a tail. The last letter of a cipher word takes the tail of the axis (`span_one`, `span_item`) or the span
up to the thread of the next word's first letter (`span_next`). A cipher word closes where it reaches the length in
units of the page's word in its place (plant.write's shape); with a tail it closes as soon as the tail reaches it.

Draws    `favourable`: three settings apart and the substitution annealed to lose the fewest letters (the best the
         wheel allows); `valid`: three settings and a substitution at random. Either is kept only when no paragraph
         loses more than plant.LEFT_OUT_MAX of its letters, measured on the plant written (plant.py, "Draws").
"""

from __future__ import annotations

import math
import random
import functools
import itertools
from dataclasses import dataclass

import numpy as np

from vm2 import asm
from box import control
from vm2 import lattices
from box.control import plant as control_plant
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd

TRIOS = 40
ANNEAL_STEPS = 4000
VALID_TRIES = 400
RING_RULES = ("free", "word", "section")
READINGS_CAP = 1000


FREE = st.NP + 1


@dataclass(frozen=True)
class SpanWalk:
    """
    The strict reading of a span book (reading.read_walking asks blocks, compiled_reader, column, column_after): a
    register N keeps the letter the last letter promised (its column, the next letter; SPAN_TAIL: it closed the word;
    FREE: nothing promised, at a section's start or after a word with a tail; a word not read is skipped as hidden
    letters through the letter block, VM2's `slip exact`: `slip block` left a section with such a word no path). A letter other
    than the promised one fails; a word whose last letter promised more fails (the tails), or the promise runs into the
    next word (`*_next`). A letter left out by the writer breaks the promise: the word with it is not read.
    copies > 1 (a span book of `any` or of the thread's points, Composer.span_book): N is the promised row (letter x
    copies + copy, the copy of the next thread), chosen freely where nothing is promised, so the row a letter was
    written from is always the state before it (row()).
    """

    output: str
    copies: int = 1

    @property
    def name(self) -> str:
        return f"strict:{self.output}" + (f":{self.copies}" if self.copies > 1 else "")

    @property
    def blocks(self) -> int:
        return st.NP * self.copies + 1

    def row(self, state: dict, letter: int) -> int:
        """The book's row the letter was written from: the letter itself, or the row promised before it."""
        return letter if self.copies == 1 else state["N"]

    @property
    def drive(self) -> None:
        return None

    @property
    def column_after(self) -> bool:
        return True

    def column(self, state: dict) -> int:
        return state["N"]

    def compiled_reader(self, n_settings: int, choices: int) -> asm.Compiled:
        if self.copies > 1:
            return copies_reader(n_settings, self.output.endswith("_next"), self.copies)
        return span_reader(n_settings, self.output.endswith("_next"))


@functools.cache
def span_reader(n_settings: int, runs_on: bool) -> asm.Compiled:
    """The reading program of SpanWalk: runs_on for `*_next` (no tail, the promise crosses the word's end)."""
    columns = st.NP if runs_on else st.NP + 1
    word = "" if runs_on else f"BR N == #{st.SPAN_TAIL}, closed\n  FAIL\nclosed:\n  MOV N, #{FREE}"
    text = f"""
    reg T state {n_settings}
    reg N state {FREE + 1}
    reg M aux
    reg q aux
    segment:
      CHOOSE T, {n_settings}
      MOV N, #{FREE}
    letter:
      BR N == #{FREE}, open
      BR N != letter, broken
      BR ZERO == #0, open
    broken:
      FAIL
    open:
      CHOOSE M, {columns}
      ADD q, M, letter, #{st.NP + 1}, 0
      READ ZERO, T, q
      MOV N, M
    word:
      {word}
    """
    return asm.compile_program(asm.parse(text), budget=rd.BUDGET)


@functools.cache
def copies_reader(n_settings: int, runs_on: bool, copies: int) -> asm.Compiled:
    """
    The reading program of SpanWalk with copies: N the promised row (rows = 17 x copies, TAIL = rows) chosen at a
    section's start and after a word closed by its tail; the letter must be the promised row's letter. State T x (rows
    + 1): a book of many copies is read one setting (or a few) at a time.
    """
    rows = st.NP * copies
    columns = rows if runs_on else rows + 1
    letter_of = [r // copies for r in range(rows)] + [-1]
    word = "" if runs_on else f"BR N == #{rows}, closed\n  FAIL\nclosed:\n  CHOOSE N, {rows}"
    text = f"""
    reg T state {n_settings}
    reg N state {rows + 1}
    reg M aux
    reg x aux
    reg q aux
    table LETTEROF {" ".join(map(str, letter_of))}
    segment:
      CHOOSE T, {n_settings}
      CHOOSE N, {rows}
    letter:
      TAB x, LETTEROF, N
      BR x == letter, open
      FAIL
    open:
      CHOOSE M, {columns}
      ADD q, M, N, #{rows + 1}, 0
      READ ZERO, T, q
      MOV N, M
    word:
      {word}
    """
    return asm.compile_program(asm.parse(text), budget=rd.BUDGET)


SPAN_BLOCK_RULES = ("one", "free", "word", "section")


@functools.cache
def ring_copies_reader(
    n_settings: int, quarters: int, points: int, rings: int, rule: str, quarter_scope: str, point_scope: str
) -> asm.Compiled:
    """
    The reading program of a span book of copies over several output rings (Composer.ring_span_book; rings = 1 a plain
    span_book): [settings, R, rings x (R + 1)], R = 17 x copies, copies = quarters x points (copy = q x points + p), so
    the VM reads the ring chosen per piece that chain_paths only counted (the brief of positions, 7 Nov 2026). N the
    promised row (as copies_reader); the ring of a piece by the rule: `one` (one ring), `free` per piece, `word` one a
    word (chosen in WORD0), `section` one a section. The quarter and the point of the next thread are the scribe's
    choice per letter (scope `letter`) or the same as the row's through the word (scope `word`: a word stays on one
    quarter or one point; the tail ends the word and the next word's first thread is free). With one ring and both
    scopes `letter` this is copies_reader. The letter block's choices decode with the first CHOOSE fastest: the
    column M (target row, R the tail), then the ring b (rule free).

    Raises:
        ValueError: An unknown rule or scope.
    """
    if rule not in SPAN_BLOCK_RULES or quarter_scope not in rd.SCOPES or point_scope not in rd.SCOPES:
        raise ValueError(f"rule one of {SPAN_BLOCK_RULES}, scopes one of {rd.SCOPES}: {rule!r} {quarter_scope!r} {point_scope!r}")

    copies = quarters * points
    rows = st.NP * copies
    width = rows + 1
    letter_of = [r // copies for r in range(rows)] + [-1]
    quarter_of = [(r % copies) // points for r in range(rows)] + [-1]
    point_of = [r % points for r in range(rows)] + [-1]
    regs = [
        f"reg T state {n_settings}",
        f"reg N state {width}",
        "reg M aux",
        "reg b aux",
        "reg x aux",
        "reg y aux",
        "reg a aux",
        "reg c aux",
        f"table LETTEROF {' '.join(map(str, letter_of))}",
        f"table QOF {' '.join(map(str, quarter_of))}",
        f"table POF {' '.join(map(str, point_of))}",
    ]
    segment = [f"CHOOSE T, {n_settings}", f"CHOOSE N, {rows}"]
    word0: list[str] = []
    letter = ["TAB x, LETTEROF, N", "BR x == letter, open", "FAIL", "open:", f"CHOOSE M, {width}"]
    if rule == "one":
        letter.append("MOV b, #0")
    elif rule == "free":
        letter.append(f"CHOOSE b, {rings}")
    else:
        regs.append(f"reg B state {rings}")
        (word0 if rule == "word" else segment).append(f"CHOOSE B, {rings}")
        letter.append("MOV b, B")
    for scope, table, label in ((quarter_scope, "QOF", "sameq"), (point_scope, "POF", "samep")):
        if scope == "word":
            letter += [f"BR M == #{rows}, {label}", f"TAB a, {table}, N", f"TAB c, {table}, M", f"BR a == c, {label}", "FAIL", f"{label}:"]
    letter += [
        f"ADD y, M, b, #{width}, 0",
        f"ADD y, y, N, #{rings * width}, 0",
        "READ ZERO, T, y",
        "MOV N, M",
    ]
    word = [f"BR N == #{rows}, closed", "FAIL", "closed:", f"CHOOSE N, {rows}"]
    code = [("segment", segment), ("word0", word0), ("letter", letter), ("word", word)]
    text = "\n".join(regs) + "\n" + "\n".join(f"{name}:\n" + "\n".join(f"  {x}" for x in lines) for name, lines in code if lines)
    return asm.compile_program(asm.parse(text), budget=1 << 20)


@functools.cache
def offset_span_reader(n_settings: int, points: int, rings: int, rule: str) -> asm.Compiled:
    """
    The reading program of a span book of copies over rings ([settings, R, rings x (R + 1)], R = 17 x 4 x points,
    ring_copies_reader's layout) under a rule of the offset (reading.offset_reader): the thread of letter x on the place
    (x + O) mod 68 (its row the sign p mod 17, quarter p // 17, point P), O chosen at a section's start and moved by the
    hole STEP before a word whose WORD0 input `go` is 1; T and P holes (offset_reader; holes T, P, STEP). As span_reader: N the promised next letter (FREE nothing
    promised), the letter block chooses the next letter M (NP the tail) and the ring by the rule.

    Raises:
        ValueError: An unknown rule.
    """
    if rule not in SPAN_BLOCK_RULES:
        raise ValueError(f"rule one of {SPAN_BLOCK_RULES}, not {rule!r}")

    copies = st.QUARTERS * points
    rows = st.NP * copies
    width = rows + 1
    place_row = [(p % st.NP) * copies + (p // st.NP) * points for p in range(st.PLACES)]
    regs, segment, word0, letter = rd.block_code(rule, rings)
    regs = [
        f"reg T hole {n_settings}",
        f"reg P hole {points}",
        "reg STEP hole 68",
        "reg O state 68",
        f"reg N state {FREE + 1}",
        "input go 1",
        *regs,
        "reg M aux",
        "reg b aux",
        "reg x aux",
        "reg r aux",
        "reg c aux",
        "reg y aux",
        f"table PLACEROW {' '.join(map(str, place_row))}",
    ]
    segment = ["CHOOSE O, 68", f"MOV N, #{FREE}", *segment]
    word0 = rd.offset_word0() + word0
    letter = [
        f"BR N == #{FREE}, open",
        "BR N != letter, broken",
        "BR ZERO == #0, open",
        "broken:",
        "FAIL",
        "open:",
        f"CHOOSE M, {st.NP + 1}",
        *letter,
        "ADD x, letter, O, #1, 68",
        "TAB r, PLACEROW, x",
        "ADD r, r, P, #1, 0",
        f"BR M == #{st.SPAN_TAIL}, tail",
        "ADD x, M, O, #1, 68",
        "TAB c, PLACEROW, x",
        "ADD c, c, P, #1, 0",
        "BR ZERO == #0, index",
        "tail:",
        f"MOV c, #{rows}",
        "index:",
        f"ADD y, c, b, #{width}, 0",
        f"ADD y, y, r, #{rings * width}, 0",
        "READ ZERO, T, y",
        "MOV N, M",
    ]
    word = [f"BR N == #{st.SPAN_TAIL}, closed", "FAIL", "closed:", f"MOV N, #{FREE}"]
    code = [("segment", segment), ("word0", word0), ("letter", letter), ("word", word)]
    text = "\n".join(regs) + "\n" + "\n".join(f"{name}:\n" + "\n".join(f"  {x}" for x in lines) for name, lines in code)
    return asm.compile_program(asm.parse(text), budget=1 << 22)


@dataclass(frozen=True)
class SpanProgram:
    """A span program read strictly: what scoring.score_program asks of a program (name, cost, steps, input, walk)."""

    program: st.Program
    copies: int = 1

    @property
    def name(self) -> str:
        return self.program.name

    @property
    def cost(self) -> int:
        return self.program.cost

    @property
    def steps(self) -> tuple[str, ...]:
        return self.program.steps

    @property
    def input(self) -> str:
        return self.program.input

    @property
    def output(self) -> str:
        return self.program.output

    @property
    def walk(self) -> SpanWalk:
        return SpanWalk(self.program.output, self.copies)


def family(composer: st.Composer, output: str) -> list[st.Program]:
    """
    The family of a span axis: inputs q1..q4, one to steps.MAX_STEPS steps (no bench2) whose thread ends on ring 1, 3 or
    4 (rule P-A holds by itself), cheapest first; a program whose book another one already has is left out, and one with
    fewer than three different tables (it tells no paragraph apart).
    """
    out, seen = [], set()
    for program in st.programs(outputs=(output,)):
        if program.input == "any" or "bench2" in program.steps:
            continue
        book = composer.span_book(program)
        alive = np.flatnonzero((book >= 0).any((1, 2)))
        if len({book[t].tobytes() for t in alive}) < 3:
            continue
        mark = st.fingerprint(book)
        if mark in seen:
            continue
        seen.add(mark)
        out.append(program)
    return out


@dataclass
class SpanPlant:
    """A plant (plant.Plant) and per paragraph the share of its letters left out."""

    plant: pl.Plant
    lost: list[float]

    @property
    def worst(self) -> float:
        return max(self.lost) if self.lost else 1.0


def write(
    universe: rd.Universe,
    book: np.ndarray,
    output: str,
    settings: list[int],
    shape: list[list[int]],
    plain: list[int],
    seed: int,
    permutation: np.ndarray,
    errors: float = 0.0,
    units: pl.UnitsOfPage | None = None,
    copies: int = 1,
) -> SpanPlant:
    """
    The plain letters (17 classes) written through a span book under one setting per paragraph (module). `allowed` per
    letter written: the classes that write the same piece in the same column under that setting. copies > 1 (a book
    of `any` or of the thread's points): the scribe lays each thread on a copy of his choice at random among those
    that write (write_copies); so does a book of several rings (ring_span_book), the ring of every piece his choice.

    Raises:
        ValueError: The plain text ran out, or an output that is no span.
    """
    if output not in st.SPANS:
        raise ValueError(f"{output!r} is not one of {st.SPANS}")
    if copies > 1 or book.shape[2] != book.shape[1] + 1:
        return write_copies(universe, book, output, settings, shape, plain, seed, permutation, errors, units, copies)

    rng = random.Random(seed)
    inverse = np.argsort(permutation)
    spec = control.PlantSpec(phi=0.0, errors=errors, foreign=0.0)
    places = [int(permutation[x]) for x in plain]
    at = 0
    sections, truth, allowed, lost = [], [], [], []
    left_out = written = 0
    for setting, lengths in zip(settings, shape):
        table = book[setting]
        words, plains, allowed_here = [], [], []
        lost_here = written_here = 0
        for length in lengths:
            pieces: list[str] = []
            letters: list[int] = []
            may: list[frozenset[int]] = []
            while len(pieces) < length:
                if at + 1 >= len(places):
                    raise ValueError(f"the plain text ran out after {at} letters")
                x, y = places[at], places[at + 1]
                at += 1
                column = column_of(table, output, x, y, len(pieces), length, universe)
                if column is None:
                    lost_here += 1
                    continue
                piece = int(table[x, column])
                pieces += universe.pieces[piece]
                letters.append(x)
                may.append(frozenset(int(inverse[p]) for p in np.flatnonzero(table[:, column] == piece)))
                written_here += 1
                if column == st.SPAN_TAIL:
                    break
            units_out = tuple(pieces)
            if errors:
                units_out = control_plant.scribe((), units_out, units, spec, rng)
            words.append([lattices.chain_of_units(units_out)])
            plains.append(tuple(letters))
            allowed_here.append(may)
        sections.append(words)
        truth.append(plains)
        allowed.append(allowed_here)
        lost.append(lost_here / max(1, lost_here + written_here))
        left_out += lost_here
        written += written_here
    made = pl.Plant(sections, truth, list(settings), permutation, left_out, written, [], allowed)
    return SpanPlant(made, lost)


def write_copies(
    universe: rd.Universe,
    book: np.ndarray,
    output: str,
    settings: list[int],
    shape: list[list[int]],
    plain: list[int],
    seed: int,
    permutation: np.ndarray,
    errors: float,
    units: pl.UnitsOfPage | None,
    copies: int,
) -> SpanPlant:
    """
    write() over a book of copies: the thread of a letter lies on the copy the previous letter's span went to; where
    nothing was promised (a paragraph's or a tailed word's start, after a letter left out) the scribe takes any copy
    of the letter that can write; the copy of the next thread at random among those whose span exists, preferring
    one from which the letter after it can be written (a scribe who looks one letter ahead; a promise he cannot keep
    leaves a letter out, and the reader then loses that word).

    Raises:
        ValueError: The plain text ran out.
    """
    rng = random.Random(seed)
    inverse = np.argsort(permutation)
    spec = control.PlantSpec(phi=0.0, errors=errors, foreign=0.0)
    places = [int(permutation[x]) for x in plain]
    rows = st.NP * copies
    at = 0
    sections, truth, allowed, lost = [], [], [], []
    left_out = written = 0
    for setting, lengths in zip(settings, shape):
        table = book[setting]
        row = None
        words, plains, allowed_here = [], [], []
        lost_here = written_here = 0
        for length in lengths:
            pieces: list[str] = []
            letters: list[int] = []
            may: list[frozenset[int]] = []
            while len(pieces) < length:
                if at + 1 >= len(places):
                    raise ValueError(f"the plain text ran out after {at} letters")
                x, y = places[at], places[at + 1]
                at += 1
                if row is None or row // copies != x:
                    row = free_row(table, x, y, copies, rng)
                z = places[at + 1] if at + 1 < len(places) else None
                column = (
                    None
                    if row is None
                    else copy_column(table, output, row, y, len(pieces), length, universe, copies, rng, z)
                )
                if column is None:
                    lost_here += 1
                    row = None
                    continue
                piece = int(table[row, column])
                pieces += universe.pieces[piece]
                letters.append(x)
                may.append(frozenset(int(inverse[r // copies]) for r in np.flatnonzero(table[:, column] == piece)))
                written_here += 1
                target = column % (rows + 1)
                row = None if target == rows else target
                if target == rows:
                    break
            units_out = tuple(pieces)
            if errors:
                units_out = control_plant.scribe((), units_out, units, spec, rng)
            words.append([lattices.chain_of_units(units_out)])
            plains.append(tuple(letters))
            allowed_here.append(may)
        sections.append(words)
        truth.append(plains)
        allowed.append(allowed_here)
        lost.append(lost_here / max(1, lost_here + written_here))
        left_out += lost_here
        written += written_here
    made = pl.Plant(sections, truth, list(settings), permutation, left_out, written, [], allowed)
    return SpanPlant(made, lost)


def free_row(table: np.ndarray, x: int, y: int, copies: int, rng: random.Random) -> int | None:
    """A copy of letter x the scribe may start from: one with a span to some copy of y or a tail, at random."""
    targets = copy_columns(table, y, copies) + tail_columns(table, copies)
    options = [x * copies + c for c in range(copies) if (table[x * copies + c, targets] >= 0).any()]
    return rng.choice(options) if options else None


def copy_columns(table: np.ndarray, y: int, copies: int) -> list[int]:
    """The columns of the copies of letter y, in every block of rings (Composer.ring_span_book)."""
    block = st.NP * copies + 1
    return [r * block + y * copies + c for r in range(table.shape[1] // block) for c in range(copies)]


def tail_columns(table: np.ndarray, copies: int) -> list[int]:
    block = st.NP * copies + 1
    return [r * block + block - 1 for r in range(table.shape[1] // block)]


def copy_column(
    table: np.ndarray,
    output: str,
    row: int,
    y: int,
    so_far: int,
    length: int,
    universe: rd.Universe,
    copies: int,
    rng: random.Random,
    z: int | None = None,
) -> int | None:
    """
    column_of over a row of copies: the next thread's copy at random among those that write (those from which z, the
    letter after y, or a tail can be written first), then the same rule. A table of several rings (ring_span_book):
    the copy in any ring's block, and the tail of any ring, at random among those that write.
    """
    rows = st.NP * copies
    spans = [c for c in copy_columns(table, y, copies) if table[row, c] >= 0]
    if z is not None:
        onward_columns = copy_columns(table, z, copies) + tail_columns(table, copies)
        onward = [c for c in spans if (table[c % (rows + 1), onward_columns] >= 0).any()]
        spans = onward or spans
    column = rng.choice(spans) if spans else None
    if output.endswith("_next"):
        return column
    tails = [c for c in tail_columns(table, copies) if table[row, c] >= 0]
    tail_column = (rng.choice(tails) if len(tails) > 1 else tails[0]) if tails else None
    tail = int(table[row, tail_column]) if tail_column is not None else -1
    span = int(table[row, column]) if column is not None else -1
    closes = so_far + len(universe.pieces[tail]) >= length if tail >= 0 else False
    closes |= span >= 0 and so_far + len(universe.pieces[span]) >= length
    if closes and tail >= 0:
        return tail_column
    return column


def chain_paths(coverage: rd.Coverage, book: np.ndarray, rings: int = 1, rule: str = "free") -> np.ndarray:
    """
    [settings, word types] the scribe's paths through a span book (Composer.span_book, or ring_span_book with `rings`
    blocks of columns): sequences of rows (a letter's thread on a copy) whose pieces spell the word, the piece of a
    letter running to the next letter's row (the chain) and the last one a tail (a book of `*_next` has no tails: the
    word may end on any promised row). Every row may start a word. rule: which ring a piece may take, `free` per
    piece, `word` one ring for the whole word (the paths of each ring summed), `section` one ring per paragraph (the
    result then has settings x rings rows, ring slowest: one setting of ring r is row r x settings + s). Counts as
    floats (exact up to 2^53).

    Raises:
        ValueError: An unknown rule, or columns that are not rings blocks.
    """
    if rule not in RING_RULES:
        raise ValueError(f"rule is one of {RING_RULES}, not {rule!r}")
    n_settings, rows, width = book.shape
    if width % rings or width // rings != rows + 1:
        raise ValueError(f"a book of {width} columns is not {rings} blocks of {rows + 1}")
    if rule == "section":
        stacked = np.concatenate([book[:, :, r * (rows + 1) : (r + 1) * (rows + 1)] for r in range(rings)], axis=0)
        return chain_paths(coverage, stacked)
    if rule == "word":
        return sum(chain_paths(coverage, book[:, :, r * (rows + 1) : (r + 1) * (rows + 1)]) for r in range(rings))

    groups = piece_entries(coverage, book, rows + 1)
    runs_on = not (book[:, :, rows :: rows + 1] >= 0).any()
    out = np.zeros((n_settings, len(coverage.types)))
    for ty, (end, spans) in enumerate(coverage.types):
        ways = np.zeros((end + 1, n_settings, rows))
        ways[0] = 1.0
        total = np.zeros(n_settings)
        for a, b, piece in sorted(spans):
            if piece not in groups or not ways[a].any():
                continue
            s, r, target = groups[piece]
            values = ways[a][s, r]
            tail = target == rows
            if b == end:
                total += np.bincount(s[tail], values[tail], minlength=n_settings)
            on = ~tail
            np.add.at(ways[b], (s[on], target[on]), values[on])
        out[:, ty] = ways[end].sum(1) if runs_on else total
    return out


def piece_entries(coverage: rd.Coverage, book: np.ndarray, block: int) -> dict[int, tuple[np.ndarray, ...]]:
    """Per piece the page's words use: the (setting, row, target row or tail) of every cell of the book that writes it."""
    used = np.array(sorted({piece for _, spans in coverage.types for _, _, piece in spans}), dtype=np.int64)
    s, r, c = np.nonzero(np.isin(book, used))
    pieces = book[s, r, c]
    order = np.argsort(pieces, kind="stable")
    s, r, c, pieces = s[order], r[order], c[order] % block, pieces[order]
    cuts = np.flatnonzero(np.diff(pieces)) + 1
    starts = np.concatenate([[0], cuts])
    ends = np.concatenate([cuts, [len(pieces)]])
    return {int(pieces[a]): (s[a:b], r[a:b], c[a:b]) for a, b in zip(starts, ends) if b > a}


def chain_readings(
    coverage: rd.Coverage, table: np.ndarray, ty: int, copies: int, rings: int = 1, rule: str = "free", cap: int = READINGS_CAP
) -> int:
    """
    The reader's readings of a word type under one setting (table = book[setting]): the different sequences of
    letters (row // copies) of the scribe's paths (chain_paths), at most cap + 1 (more is reported as cap + 1). rule
    `word` the union over the rings taken one at a time; `section` wants the table of the paragraph's ring.

    Raises:
        ValueError: An unknown rule.
    """
    if rule not in RING_RULES:
        raise ValueError(f"rule is one of {RING_RULES}, not {rule!r}")
    rows = table.shape[0]
    if rule == "word" and rings > 1:
        found: set[tuple[int, ...]] = set()
        for r in range(rings):
            found |= readings_of_chain(coverage, table[:, r * (rows + 1) : (r + 1) * (rows + 1)], ty, copies, cap)
        return min(len(found), cap + 1)
    return min(len(readings_of_chain(coverage, table, ty, copies, cap)), cap + 1)


def readings_of_chain(coverage: rd.Coverage, table: np.ndarray, ty: int, copies: int, cap: int) -> set[tuple[int, ...]]:
    rows = table.shape[0]
    end, spans = coverage.types[ty]
    entries: dict[int, list[tuple[int, int]]] = {}
    for _, _, piece in spans:
        if piece not in entries:
            r, c = np.nonzero(table == piece)
            entries[piece] = list(zip(r.tolist(), (c % (rows + 1)).tolist()))
    runs_on = not (table[:, rows :: rows + 1] >= 0).any()
    reach: list[dict[int, set]] = [{} for _ in range(end + 1)]
    reach[0] = {row: {()} for row in range(rows)}
    final: set[tuple[int, ...]] = set()
    for a, b, piece in sorted(spans):
        for row, target in entries[piece]:
            if row not in reach[a]:
                continue
            grown = {t + (row // copies,) for t in reach[a][row]}
            if target == rows:
                if b == end:
                    final |= grown
                continue
            here = reach[b].setdefault(target, set())
            if len(here) <= cap:
                here |= grown
    if runs_on:
        final = set().union(*reach[end].values()) if reach[end] else set()
    return final


def column_of(
    table: np.ndarray, output: str, x: int, y: int, so_far: int, length: int, universe: rd.Universe
) -> int | None:
    """
    The column the scribe writes letter x in (y the next plain letter), None when x is left out. With a tail the letter
    closes the word when its tail reaches the length or its span would; otherwise it writes the span to y.
    """
    span = int(table[x, y])
    if output.endswith("_next"):
        return y if span >= 0 else None
    tail = int(table[x, st.SPAN_TAIL])
    closes = so_far + len(universe.pieces[tail]) >= length if tail >= 0 else False
    closes |= span >= 0 and so_far + len(universe.pieces[span]) >= length
    if closes and tail >= 0:
        return st.SPAN_TAIL
    return y if span >= 0 else None


def pair_shares(plain: list[int]) -> np.ndarray:
    """[17, 17] the shares of the plain text's bigrams (across words: the plant runs the text across its words)."""
    pairs = np.zeros((pl.ALPHABET, pl.ALPHABET))
    np.add.at(pairs, (np.array(plain[:-1]), np.array(plain[1:])), 1)
    return pairs / pairs.sum()


def estimated_loss(misses: np.ndarray, shares: np.ndarray, permutation: np.ndarray) -> float:
    """The share of bigrams whose span cannot be written, the letters through the permutation (an upper bound)."""
    return float((shares * misses[np.ix_(permutation, permutation)]).sum())


def draw(
    universe: rd.Universe,
    book: np.ndarray,
    output: str,
    plain: list[int],
    shape: list[list[int]],
    seed: int,
    favourable: bool,
    max_lost: float = pl.LEFT_OUT_MAX,
) -> tuple[list[int], np.ndarray, float]:
    """
    Settings per paragraph (three apart, cycled over the paragraphs) and a permutation class -> place: the draw of the
    module and the worst paragraph's loss on the plant written. max_lost: the bound (plant.LEFT_OUT_MAX unless a run
    asks for another one and says so).

    Raises:
        ValueError: No draw keeps every paragraph within max_lost; the message has the best loss found.
    """
    rng = random.Random(seed)
    np_rng = np.random.default_rng(seed)
    shares = pair_shares(plain)
    alive = np.flatnonzero((book >= 0).any((1, 2))).tolist()
    distinct: dict[bytes, int] = {}
    for t in alive:
        distinct.setdefault(book[t].tobytes(), t)
    tables = list(distinct.values())
    if len(tables) < 3:
        raise ValueError(f"{len(tables)} different tables, 3 needed")

    best: tuple[float, list[int], np.ndarray] | None = None
    tries = TRIOS if favourable else VALID_TRIES
    for _ in range(tries):
        trio = rng.sample(tables, 3)
        if min(pl.table_distance(book, a, b) for a, b in itertools.combinations(trio, 2)) < pl.MIN_TABLE_DISTANCE:
            continue
        misses = [(book[t, :, : st.NP] < 0).astype(float) for t in trio]
        if favourable:
            permutation = anneal_permutation(misses, shares, np_rng)
        else:
            permutation = np_rng.permutation(pl.ALPHABET)
        settings = [trio[k % 3] for k in range(len(shape))]
        made = write(universe, book, output, settings, shape, plain, seed, permutation)
        if best is None or made.worst < best[0]:
            best = (made.worst, settings, permutation)
        if made.worst <= max_lost:
            return settings, permutation, made.worst
    found = "none" if best is None else f"{best[0]:.3f}"
    kind = "favourable" if favourable else "valid"
    raise ValueError(f"no {kind} draw within {max_lost}: best worst paragraph {found}")


def anneal_permutation(
    misses: list[np.ndarray], shares: np.ndarray, rng: np.random.Generator, steps: int = ANNEAL_STEPS
) -> np.ndarray:
    """A permutation that loses the fewest bigrams over the settings, by annealing swaps."""
    permutation = rng.permutation(pl.ALPHABET)

    def loss(p: np.ndarray) -> float:
        return float(np.mean([estimated_loss(m, shares, p) for m in misses]))

    current = loss(permutation)
    best = (current, permutation.copy())
    for step in range(steps):
        hot = 0.05 * (1 - step / steps) + 1e-4
        i, j = rng.choice(pl.ALPHABET, 2, replace=False)
        permutation[[i, j]] = permutation[[j, i]]
        new = loss(permutation)
        if new <= current or rng.random() < math.exp((current - new) / hot):
            current = new
            if current < best[0]:
                best = (current, permutation.copy())
        else:
            permutation[[i, j]] = permutation[[j, i]]
    return best[1]
