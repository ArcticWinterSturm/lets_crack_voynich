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
    """

    output: str

    @property
    def name(self) -> str:
        return f"strict:{self.output}"

    @property
    def blocks(self) -> int:
        return st.NP + 1

    @property
    def drive(self) -> None:
        return None

    @property
    def column_after(self) -> bool:
        return True

    def column(self, state: dict) -> int:
        return state["N"]

    def compiled_reader(self, n_settings: int, choices: int) -> asm.Compiled:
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


@dataclass(frozen=True)
class SpanProgram:
    """A span program read strictly: what scoring.score_program asks of a program (name, cost, steps, input, walk)."""

    program: st.Program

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
        return SpanWalk(self.program.output)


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
) -> SpanPlant:
    """
    The plain letters (17 classes) written through a span book under one setting per paragraph (module). `allowed` per
    letter written: the classes that write the same piece in the same column under that setting.

    Raises:
        ValueError: The plain text ran out, or an output that is no span.
    """
    if output not in st.SPANS:
        raise ValueError(f"{output!r} is not one of {st.SPANS}")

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
