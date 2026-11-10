"""
VM2 for the outer layer of the cipher: a program whose step takes no letter (README.md beside this file, "Krok bez
písmene").

RemoteFox 7 Nov 2026: "to co se v podstate snazime udelat je reverse engineering toho algoritmu / postupu. a ted
matchujeme ciphertext na mista kola a hledame v tom pattern, posledni krok algoritmu, nebo dva." The last step of the
scribe copies pieces off the wheel; which plain letter stood behind a piece is a question of the steps before it.
A program of the last step therefore has no letter: its LETTER block is "take the next piece", driven by the state
of the wheel alone (and by CHOOSE where the scribe is given a choice). RemoteFox 10 Nov 2026: "ty postupy sifrovani
budou porad stejny. muzou mit nejaky if podminky, ala kdyz tohle, tak tohle, ale popis toho jak se s tim sifruje /
desifruje bude pokazdy to samy": the program is one, its branches are BR on its state and on the tables of the
wheel (ITEM, THROUGH, FIRST, LAST of vm2.views), and it is read over every line unchanged.

Nothing in vm2.c changes: the alphabet is a parameter of the core. Here it has one symbol (NO_LETTER) whose start
and bigram cost nothing (NoLetters), so the value of a path is only what the lattice weighs (0 for an exact piece),
and the best path over a section says which words the program writes, from which pieces at which places of the
wheel.

Where it breaks: read() reads a section as far as the program has a path, marks the word it cannot write, and
starts again behind it as at the start of a section (the state at 0, the section's events run again). What the
state of the wheel was after a word nobody can explain is not known, so nothing is assumed about it; the
core's slip (the word read as hidden letters that carry the state on) is off by default, since under a program
with a state it mostly cannot pass and then takes the whole section with it.

A new start is a gift to the program: the state 0 may be a standing of the wheel the scribe would never be in
there, or a free alignment. So the count of written words is not "the program holds over the line": what holds
is the run of words written without a break (longest_run), every word says which start of its section wrote it
(WordRead.start), and read(restart=False) stops a section at its first break.

read() returns that per word, in places of the wheel; describe() prints it for people.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 outer --file ../scripts/vm2/examples/two_pieces.vm2 --pages f66r --lines f66r.54 --holes P=53,T=228,A=r1.before.without,B=r4.after.with,C=r4.after.without
"""

from __future__ import annotations

import argparse
from pathlib import Path
from dataclasses import replace
from dataclasses import dataclass

import numpy as np

from vm2 import asm
from vm2 import core
from vm2 import trace
from vm2 import views
from box import sources
from vm2 import lattices
from vm2 import segments
from box.wheel import cut
from box.wheel import geometry_vm

NO_LETTER = "."
LETTERS = 1
NO_PATH = -2
EVERY_PIECE = (*views.PIECES, *views.RULE_PIECES[cut.BOTH])


def main(args: argparse.Namespace) -> None:
    """`python -m vm2 outer`: a program of steps without a letter read over pages (or some of their lines)."""
    if not args.file:
        raise ValueError("outer: --file with the program")

    tables = geometry_vm.build_tables(args.layout)
    world, tabs = views.geometry_world(tables, pieces=EVERY_PIECE)
    m = machine(Path(args.file).read_text(), world, tabs, args.budget or asm.DEFAULT_STATE_BUDGET)
    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    lay = segments.layout(pages, segments.parse(args.sections) if args.sections else segments.Spec("line"))
    wanted = {name.strip() for name in args.lines.split(",")} if args.lines else set(lay.lines)
    if wanted - set(lay.lines):
        raise ValueError(f"no line {sorted(wanted - set(lay.lines))} on {', '.join(pages)}")

    keep = [k for k in range(len(lay.words)) if lay.lines[lay.line[k]] in wanted]
    begins = lay.seg_start[keep].copy()
    begins[0] = True
    holes = holes_of(m, world, args.holes or "")
    text = core.Text(lay.line[keep].astype(np.int32), begins, np.repeat(np.array([holes], dtype=np.int32), len(lay.lines), axis=0))
    built = lattice([lattices.chains_of(lay.words[k]) for k in keep], world)
    row = [item.text for item in geometry_vm.wheel_items()[geometry_vm.POINTER_RING]]

    print(sources.banner(*[sources.page(name) for name in pages]))
    print(m.compiled.describe())
    print("holes: " + ", ".join(f"{name}={value}" + (f" ({world.names[value]})" if name in view_holes(m) else "") for name, value in zip(m.compiled.holes, holes)))
    print(describe(read(m, built, text, restart=not args.no_restart), [lay.words[k].written for k in keep], lay.lines, row))


def holes_of(m: core.Machine, world: core.World, given: str) -> list[int]:
    """
    `P=53,T=228,A=r1.before.without` as the values of the program's holes in its order: a number, or the name of a
    view of the world.

    Raises:
        ValueError: A hole the program does not have, one left out, a value that is neither a number nor a view.
    """
    ids = world.ids()
    values: dict[str, int] = {}
    for item in (part.strip() for part in given.split(",") if part.strip()):
        name, _, value = item.partition("=")
        if name not in m.compiled.holes:
            raise ValueError(f"the program has no hole {name!r}: {', '.join(m.compiled.holes)}")
        if not value.lstrip("-").isdigit() and value not in ids:
            raise ValueError(f"hole {name}: {value!r} is neither a number nor a view ({', '.join(sorted(ids))})")
        values[name] = ids[value] if value in ids else int(value)
    missing = [name for name in m.compiled.holes if name not in values]
    if missing:
        raise ValueError(f"holes left out: {', '.join(missing)} (--holes NAME=value,...)")
    return [values[name] for name in m.compiled.holes]


def view_holes(m: core.Machine) -> set[str]:
    """The holes the program reads as the view of a READ."""
    return {ins.a for block in m.compiled.program.blocks.values() for ins in block.code if ins.op == "READ"} & set(m.compiled.holes)


def machine(program: asm.Program | str, world: core.World, tabs: dict[str, np.ndarray] | None = None, budget: int = asm.DEFAULT_STATE_BUDGET) -> core.Machine:
    """
    A program of steps without a letter (its text, or an asm.Program) on a world, compiled over the alphabet of one
    symbol. tabs: the tables of the wheel (the second value of views.geometry_world); those the program names in a
    TAB and does not declare itself are given to it, so a branch may ask the wheel (ITEM4, THROUGH4, FIRST4, LAST4:
    index rho x 136 + q).

    Raises:
        asm.AsmError: A program the compiler refuses, or one that reads `letter`.
    """
    if isinstance(program, str):
        program = asm.parse(program)
    reads_letter = [block for block, body in program.blocks.items() if any("letter" in (ins.d, ins.a, ins.b, ins.k) for ins in body.code)]
    if reads_letter:
        raise asm.AsmError(f"{program.name}: a step without a letter reads `letter` in {', '.join(reads_letter)}")
    for name in {ins.label for body in program.blocks.values() for ins in body.code if ins.op == "TAB"}:
        if name not in program.tables and tabs is not None and name in tabs:
            program.table(name, tabs[name].tolist())
    return core.Machine(asm.compile_program(program, nl=LETTERS, budget=budget), world)


def lattice(words: list, world: core.World, pieces: str = "world", slip_cost: float | None = None, **weights) -> lattices.Built:
    """
    The lattice of the words (lattices.chains_of per word) for a program without letters. pieces "world" (the
    default): a span of a word is any piece a view of the world writes, so the wheel alone says what can be copied;
    "envelope": only the pieces of box.wheel.envelope. slip_cost None (the default): no slips, read() finds where
    the program breaks. weights: cost, errors and the rest of lattices.build.
    """
    return lattices.build(words, world, pieces=pieces, slip_cost=slip_cost, model=NoLetters, **weights)


def read(m: core.Machine, built: lattices.Built, text: core.Text, restart: bool = True) -> list[WordRead]:
    """
    Every section of the text read by the program as far as it has a path (the best one, core.sections), word by
    word: the pieces it copied and where on the wheel each was read. The word where the path ends is not written.
    restart True: the reading starts again behind it as at the start of a section (WordRead.start counts the
    starts); False: the rest of the section is not read (WordRead.start None).
    """
    count = len(built.lattice.word_type)
    starts = sorted(set(np.flatnonzero(np.asarray(text.seg_start[:count], dtype=bool)).tolist()) | {0, count})
    sections = np.cumsum(np.asarray(text.seg_start[:count], dtype=bool)) - 1
    out: list[WordRead] = []
    for first, last in zip(starts, starts[1:]):
        at, start = first, 0
        while at < last:
            end = readable(m, built, text, at, last)
            if end > at:
                out += run(m, built, text, at, end, sections, start)
            if end < last:
                out.append(WordRead(end, int(text.line_of_word[end]), int(sections[end]), False, (), None, None, start))
            if not restart:
                out += [WordRead(word, int(text.line_of_word[word]), int(sections[word]), False, (), None, None, None) for word in range(end + 1, last)]
                break
            at, start = end + 1, start + 1
    return out


def longest_run(reads: list[WordRead]) -> int:
    """The most words in a row the program wrote without a break, inside one section and one start."""
    best = length = 0
    before = None
    for one in reads:
        here = (one.section, one.start)
        length = length + 1 if one.written and here == before else int(one.written)
        before = here
        best = max(best, length)
    return best


def readable(m: core.Machine, built: lattices.Built, text: core.Text, first: int, last: int) -> int:
    """
    The end of the longest run of words from `first` (at most to `last`) the program has a path over, `first` when
    it does not write even that word. A path over a run is a path over every shorter one, so the end is bisected.
    """
    low, high = first, last
    while low < high:
        middle = (low + high + 1) // 2
        lattice, part = piece_of_text(built, text, first, middle)
        if (core.sections(m, lattice, part, "best").way == NO_PATH).any():
            high = middle - 1
        else:
            low = middle
    return low


def run(m: core.Machine, built: lattices.Built, text: core.Text, first: int, end: int, sections: np.ndarray, start: int) -> list[WordRead]:
    """The words [first, end) the program has a path over, each with the pieces of the best path; `start` is which start of the section this is."""
    lattice, part = piece_of_text(built, text, first, end)
    got = core.sections(m, lattice, part, "best")
    out: list[WordRead] = []
    pieces: list[PieceRead] = []
    span_units = lambda word, a, b, view, column: built.span_letters(word + first, a, b, view, column)
    for record in trace.decode_records(m, part, got, NO_LETTER * LETTERS, ops=False, span_units=span_units):
        if record["step"] == "letter":
            place, side = divmod(record["q"], views.SIDES)
            pieces.append(
                PieceRead(record["view"], record["rho"], place % views.PLACES, place // views.PLACES, side, record["written"].replace(" ", ""), record["units"].replace(" ", ""), record["choice"], record["state_before"], record["state_after"])
            )
            continue

        word = record["word"] + first
        written = record["read"] is not None
        out.append(WordRead(word, int(text.line_of_word[word]), int(sections[word]), written, tuple(pieces) if written else (), record["state_before"], record["state_after"], start))
        pieces = []
    return out


def piece_of_text(built: lattices.Built, text: core.Text, first: int, end: int) -> tuple[core.Lattice, core.Text]:
    """The words [first, end) as a text of one section: the lattice with only their types in order, their lines and holes."""
    lattice = replace(built.lattice, word_type=built.lattice.word_type[first:end])
    begins = np.zeros(end - first, dtype=bool)
    begins[0] = True
    inputs = None if text.w0_inputs is None else text.w0_inputs[first:end]
    return lattice, core.Text(np.asarray(text.line_of_word[first:end]), begins, text.holes, inputs)


def describe(reads: list[WordRead], words: list[str], lines: list[str], row: list[str] | None = None) -> str:
    """
    Line by line, every word as the pieces the program copied (`piece(view place)`, + between them), `~word` where
    the program does not write it, `//` where the reading starts again behind a break, `-word` a word not read
    (read(restart=False)). words: the words as written; lines: the name of every line; row: the signs of the row by
    place, to name the place the pointer stood on. The last line: the words written, the longest run of them
    without a break, and how many of them only a new start wrote.
    """
    out = []
    for line in sorted({one.line for one in reads}):
        shown = []
        start = 0
        for one in (one for one in reads if one.line == line):
            if one.start is None:
                shown.append(f"-{words[one.word]}")
                continue
            if one.start != start and one.start:
                shown.append("//")
            start = one.start
            if not one.written:
                shown.append(f"~{words[one.word]}")
                continue
            parts = " + ".join(f"{piece.text}({piece.view} {piece.where(row)})" for piece in one.pieces)
            shown.append(f"{words[one.word]} = {parts}")
        out.append(f"{lines[line]:9s} " + "   ".join(shown))
    count = sum(one.written for one in reads)
    after = sum(one.written and bool(one.start) for one in reads)
    out.append(f"written {count} of {len(reads)} words; longest run without a break {longest_run(reads)}; {after} written only after a new start")
    return "\n".join(out)


class NoLetters:
    """The language of a step without a letter: one symbol, its start and its bigram cost 0 bits."""

    unigram = np.zeros(LETTERS)
    bigram = np.zeros((LETTERS, LETTERS))


@dataclass(frozen=True)
class PieceRead:
    """
    One piece the program copied: the view that wrote it, the rotation index of the view's ring (rho), the place of
    the row the pointer stood on (with its row point where the tables have them), the side of the line (0 the
    thread's, 1 across the centre), the piece as the wheel has it and as the word has it (they differ only under a
    tolerance of the lattice), the scribe's choice, the state before and after.
    """

    view: str
    rho: int
    place: int
    point: int
    side: int
    text: str
    written: str
    choice: int
    before: dict[str, int]
    after: dict[str, int]

    def where(self, row: list[str] | None = None) -> str:
        sign = f" {row[self.place]}" if row else ""
        return f"r2:{self.place}{sign}" + (" back" if self.side else "") + (f" turn {self.rho}" if self.rho else "")


@dataclass(frozen=True)
class WordRead:
    """
    A word of the text under the program: written (its pieces) or not, the state at its start and after it, and
    which start of its section read it (0 from the section's start, k after k breaks, None not read at all).
    """

    word: int
    line: int
    section: int
    written: bool
    pieces: tuple[PieceRead, ...]
    before: dict[str, int] | None
    after: dict[str, int] | None
    start: int | None
