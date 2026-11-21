"""
Reading a short program back over a page: its code book (steps.py) as a world of VM2, the setting of a paragraph as a
free state of the Viterbi (the VM2 brief: "natočení jako volný počáteční stav"), the output a stream of the row's
signs (places 0..16) for the straightener (box.battery). No alphabet inside the search (the brief, "Co nedělat"): the
letters' model is flat, every letter log2(1/17), so a reading is decided by the words the program can write and by the
fewest pieces, never by a language or by an order of the alphabet.

Text      box.sources (his reading where there is one), the words as chains of the wheel's units in the profile
          `wheel` (vm2.lattices.chains_of: sh, ch and a bench gallows signs as written, a bench gallows also the bench
          view's unit [X]), every spelling he wrote; pieces "world": a span of a word is any piece of the universe.
Null      the same paragraph's atoms dealt among its words (dealt_words; the idea of f58r_blind.paragraph.null_page):
          an atom is one unit of a word with its readings, a word with several spellings is one atom of all its
          readings; every word keeps its number of atoms, so the units, their freedom and the lengths stay and what the
          order says goes. Read by the same code under the same program.
Dealt     dealt_pieces: the pieces a program read, dealt among the words it read (the words it slipped on stay): the same
          fit to the wheel, the same letters, without the order: the null that measures the language alone.
Words     dealt_read_words: the words it read, whole, dealt among the places of the words it read: the order inside a word
          stays, only what runs across words goes.
Walks     steps.Walk: a register of the phase beside the setting; the reading tells per letter the quarter it stood
          on (Read.turns). After a word not read a clock of letters takes any phase again: that word hid how many letters
          it had, so the words after it are not lost (a slip still costs SLIP_COST). No alternative is summed here.
Coverage  coverage(): per setting how many words a book can write at all, whatever the state: milliseconds, an upper
          bound on the reading, and the union of the quarters bounds every walk over the same steps.
Ties      where two signs of the row write the same piece under a setting the flat model has no opinion and the order
          of the letters decides (the choice is arbitrary): `order` reverses that order, ties() counts the words it
          changes.
"""

from __future__ import annotations

import math
import random
import functools
import itertools
import dataclasses
from dataclasses import dataclass

import numpy as np

from vm2 import asm
from vm2 import core
from box import sources
from vm2 import lattices
from box.battery import decrypt
from bruteforcers.short_programs import steps as st

LETTERS = st.NP
SLIP_COST = -30.0
SCRIBE_TOLERANCE = lattices.Errors(substitution=8.0, indels=True, protected=("e", "i"))
TOLERANCE: lattices.Errors | None = None
PAGE = "f58r"
BUDGET = 4096
SETTINGS_AT_ONCE = 2048
DEAL_TRIES = 50


@dataclass(frozen=True)
class FlatModel:
    """Every letter log2(1/17) wherever it stands: what lattices.build asks of a model, without any language."""

    unigram: np.ndarray
    bigram: np.ndarray


@functools.cache
def flat_model() -> FlatModel:
    bits = -math.log2(LETTERS)
    return FlatModel(np.full(LETTERS, bits), np.full((LETTERS, LETTERS), bits))


@functools.cache
def compiled_walk(n_settings: int, choices: int, walk: st.Walk, drive_table: tuple[int, ...] | None) -> asm.Compiled:
    """
    The reading program of a walk: the book's cell is letter x (4 x choices) + quarter x choices + choice. A driven walk
    by the piece looks its move up per cell, so such a program is for one setting at a time (drive_table).
    """
    table = f"table DRV {' '.join(map(str, drive_table))}" if drive_table else ""
    letter_move = {
        None: f"ADD W, W, ONE, #{walk.step}, {walk.phases}" if walk.clock == "letter" else "",
        "place": "ADD W, W, letter, #1, 4",
        "placeset": "ADD W, ZERO, letter, #1, 4",
        "gallowsplace": "TAB g, DRV, letter\n  ADD W, W, g, #1, 4",
        "len": "TAB g, DRV, q\n  ADD W, W, g, #1, 4",
        "gallows": "TAB g, DRV, q\n  ADD W, W, g, #1, 4",
        st.TAIL: f"MOV W, #{walk.phases - 1}",
    }[walk.drive]
    if walk.reset == "word":
        word0 = "MOV W, #0"
    else:
        word0 = ""
    line = "MOV W, #0" if walk.reset == "line" else ""
    if walk.clock == "line" and not walk.reset:
        line = f"ADD W, W, ONE, #{walk.step}, {walk.phases}"
    word = f"ADD W, W, ONE, #{walk.step}, {walk.phases}" if walk.clock == "word" else ""
    start = f"CHOOSE W, {walk.phases}" if walk.free_start else ""
    resync = walk.resync_after_slip
    text = f"""
    {"slip block" if resync else ""}
    reg T state {n_settings}
    reg W state {walk.phases}
    reg c aux
    reg g aux
    reg w aux
    reg x aux
    reg q aux
    table QOF {" ".join(map(str, walk.path))}
    {table}
    segment:
      CHOOSE T, {n_settings}
      {start}
    line:
      {line}
    word0:
      {word0}
    letter:
      CHOOSE c, {choices}
      TAB w, QOF, W
      ADD x, w, letter, #{st.QUARTERS}, 0
      ADD q, c, x, #{choices}, 0
      READ ZERO, T, q
      {letter_move}
    word:
      {word}
    {f"slip:{chr(10)}      CHOOSE W, {walk.phases}" if resync else ""}
    """
    return asm.compile_program(asm.parse(text), budget=BUDGET)


@functools.cache
def compiled(n_settings: int, choices: int) -> asm.Compiled:
    """The reading program: a setting chosen at the start of a section, the choice of the quarter at every letter."""
    text = f"""
    reg T state {n_settings}
    reg c aux
    reg q aux
    segment:
      CHOOSE T, {n_settings}
    letter:
      CHOOSE c, {choices}
      ADD q, c, letter, #{choices}, 0
      READ ZERO, T, q
    """
    return asm.compile_program(asm.parse(text), budget=BUDGET)


SCOPES = ("letter", "word")
BLOCK_RULES = ("one", "free", "word", "section", "first_rest")


@functools.cache
def blocks_reader(
    n_settings: int, blocks: int, quarters: int, points: int, rule: str, quarter_scope: str, point_scope: str
) -> asm.Compiled:
    """
    The reading program of a code book of blocks, [settings, 17, blocks x quarters x points], the column of a cell
    ((b x quarters + q) x points + p): a block is one program's book (an output ring and a cut, side by side), q the
    quarter of the letter's sign on the row, p the point of the thread in it. The setting is chosen at a section's
    start. q and p are chosen per letter (scope `letter`) or once a word and held by the state through the word (scope
    `word`, chosen in WORD0; the next word chooses again). The block by the rule (BLOCK_RULES): `one` the only block,
    `free` per letter, `word` one a word, `section` one a section, `first_rest` the first letter of a word from block A
    and the others from block Z, A and Z held by the section (f66r 1/4, I290: qok from ring 1 cut before the thread,
    eeody from ring 4 after it). The letter block's choices decode with the first CHOOSE fastest: q (scope letter), p
    (scope letter), b (rule free).

    Raises:
        ValueError: An unknown rule or scope.
    """
    if rule not in BLOCK_RULES or quarter_scope not in SCOPES or point_scope not in SCOPES:
        raise ValueError(f"rule one of {BLOCK_RULES}, scopes one of {SCOPES}: {rule!r} {quarter_scope!r} {point_scope!r}")

    cols = blocks * quarters * points
    regs = [f"reg T state {n_settings}"]
    segment = [f"CHOOSE T, {n_settings}"]
    word0, letter = [], []
    if quarter_scope == "word":
        regs.append(f"reg Q state {quarters}")
        word0.append(f"CHOOSE Q, {quarters}")
        letter.append("MOV q, Q")
    else:
        letter.append(f"CHOOSE q, {quarters}")
    if point_scope == "word":
        regs.append(f"reg P state {points}")
        word0.append(f"CHOOSE P, {points}")
        letter.append("MOV p, P")
    else:
        letter.append(f"CHOOSE p, {points}")
    more_regs, more_segment, more_word0, more_letter = block_code(rule, blocks)
    regs += more_regs
    segment += more_segment
    word0 += more_word0
    letter += more_letter
    regs += ["reg q aux", "reg p aux", "reg b aux", "reg x aux"]
    letter += [
        f"ADD x, q, b, #{quarters}, 0",
        f"ADD x, p, x, #{points}, 0",
        f"ADD x, x, letter, #{cols}, 0",
        "READ ZERO, T, x",
    ]
    blocks_text = [("segment", segment), ("word0", word0), ("letter", letter)]
    text = "\n".join(regs) + "\n" + "\n".join(f"{name}:\n" + "\n".join(f"  {x}" for x in code) for name, code in blocks_text if code)
    return asm.compile_program(asm.parse(text), budget=1 << 20)


def block_code(rule: str, blocks: int) -> tuple[list[str], list[str], list[str], list[str]]:
    """Registers, SEGMENT, WORD0 and LETTER lines that put the block of a letter into b (blocks_reader's rules)."""
    if rule == "one":
        return [], [], [], ["MOV b, #0"]
    if rule == "free":
        return [], [], [], [f"CHOOSE b, {blocks}"]
    if rule in ("word", "section"):
        choose = [f"CHOOSE B, {blocks}"]
        return [f"reg B state {blocks}"], choose if rule == "section" else [], choose if rule == "word" else [], ["MOV b, B"]
    return (
        [f"reg A state {blocks}", f"reg Z state {blocks}", "reg F state 2"],
        [f"CHOOSE A, {blocks}", f"CHOOSE Z, {blocks}"],
        ["MOV F, #1"],
        ["BR F == #0, rest", "MOV b, A", "BR ZERO == #0, chosen", "rest:", "MOV b, Z", "chosen:", "MOV F, #0"],
    )


def offset_word0() -> list[str]:
    """WORD0 of a reader with a rule of the offset: the input `go` (the rule says step before this word) moves O by STEP."""
    return ["BR go == #0, kept", "ADD O, O, STEP, #1, 68", "kept:", "MOV x, #0"]


@functools.cache
def offset_reader(n_settings: int, blocks: int, points: int, rule: str) -> asm.Compiled:
    """
    The reading program of a code book of blocks [settings, 17, blocks x 4 x points] (blocks_reader's layout) under a
    rule of the offset (the brief of positions, 7 Nov 2026, RemoteFox: "půjde po čtvrtkách a půlkách, nebo po znacích
    nadtím a podtím"): the scribe lays the thread of letter x on the place (x + O) mod 68 of the row, the place p
    standing for the sign p mod 17 in the quarter p // 17 (O = 17 q is the copy q of blocks_reader); the point P and
    the setting T are holes, held by the section (a table of SEGMENT is states x choices of it, so choosing them there
    would square it: the caller reads every (T, P) and keeps the best). O is chosen at a section's start; before a word
    whose WORD0 input `go` is 1 (the rule's step falls there: every k words, or a new line) O moves by the hole STEP
    (mod 68: 1, 67, 17, 51, 34). Holes in this order: T, P, STEP.
    The block by the rule (BLOCK_RULES). No choice is left to a letter but the block under `free`.

    Raises:
        ValueError: An unknown rule.
    """
    if rule not in BLOCK_RULES:
        raise ValueError(f"rule one of {BLOCK_RULES}, not {rule!r}")

    cols = blocks * st.QUARTERS * points
    regs, segment, word0, letter = block_code(rule, blocks)
    regs = [f"reg T hole {n_settings}", f"reg P hole {points}", "reg STEP hole 68", "reg O state 68", "input go 1", *regs]
    regs += [
        "reg b aux",
        "reg x aux",
        "reg s aux",
        "reg q aux",
        "reg y aux",
        f"table SIGN {' '.join(str(p % 17) for p in range(68))}",
        f"table QUARTER {' '.join(str(p // 17) for p in range(68))}",
    ]
    segment = ["CHOOSE O, 68", *segment]
    word0 = offset_word0() + word0
    letter = [
        *letter,
        "ADD x, letter, O, #1, 68",
        "TAB s, SIGN, x",
        "TAB q, QUARTER, x",
        f"ADD y, q, b, #{st.QUARTERS}, 0",
        f"ADD y, P, y, #{points}, 0",
        f"ADD y, y, s, #{cols}, 0",
        "READ ZERO, T, y",
    ]
    code = [("segment", segment), ("word0", word0), ("letter", letter)]
    text = "\n".join(regs) + "\n" + "\n".join(f"{name}:\n" + "\n".join(f"  {x}" for x in lines) for name, lines in code)
    return asm.compile_program(asm.parse(text), budget=1 << 22)


MOVE_CENTRE = 8
WALK_PAIRS = ("double", "item")
WALK_LINES = ("free", "carry")
WALK_SLIPS = ("free", "stay")


def thread_walk_model() -> FlatModel:
    """
    The letters of a thread walk (thread_walk_reader): letter l moves the thread by l - MOVE_CENTRE places of the row, its
    value is minus the move's length. The best path is then the shortest walk among those that write the most words
    (a slip costs more than any walk): a cost of the scribe's hand, not a language.
    """
    cost = -np.abs(np.arange(LETTERS) - MOVE_CENTRE).astype(float)
    return FlatModel(cost, np.tile(cost, (LETTERS, 1)))


@functools.cache
def thread_walk_reader(
    n_settings: int,
    step: int,
    kinds: tuple[tuple[int, str], ...],
    points: int,
    pieces: tuple[int, int] | None,
    pair: str,
    line: str,
    slip: str,
) -> asm.Compiled:
    """
    The reading program of a thread walking along the row (the brief of the walk, 7 Nov 2026; RemoteFox: "půjde po
    čtvrtkách a půlkách, nebo po znacích nadtím a podtím", "krokovalo se po znacích"): a book [settings, 68, blocks x
    points], the column (block x points + point) of place N. The thread stands on a place N of the row (state, 68);
    every piece moves it by the letter (l - MOVE_CENTRE, at most `step` places either way, across the seams of the
    quarters) and the scribe copies what lies under it: a block (kinds: per block its ring's index and its output
    `item`, `before`, `after` or `sign`) at a point of the sign (a choice per piece). The setting T is a hole (the
    discs held by the section; a table of SEGMENT is states x choices, so choosing T there would multiply it: the
    caller reads the candidate settings one by one and keeps the best), the thread is free at a section's start. pieces (lo, hi): a word has lo to hi pieces (a counter K, WORD fails
    below lo); None: any number. pair `item`: `before` and then `after` of one ring under one thread (move 0, the same
    point) is the item and no pair, so the reader may not take it as two pieces (L remembers the last `before`, within
    the word); `double`: the pair writes the sign under the thread twice. line `free`: the thread is free again at a
    new line inside a section; `carry`: it goes on. slip `free`: after a word the scribe slipped the thread is free;
    `stay`: it stays. The letters' values are thread_walk_model's.

    Raises:
        ValueError: A step over MOVE_CENTRE (a letter moves at most that far), or an unknown pair, line or slip.
    """
    if not 0 <= step <= MOVE_CENTRE:
        raise ValueError(f"a letter moves the thread at most {MOVE_CENTRE} places, not {step}")
    if pair not in WALK_PAIRS or line not in WALK_LINES or slip not in WALK_SLIPS:
        raise ValueError(f"pair {WALK_PAIRS}, line {WALK_LINES}, slip {WALK_SLIPS}: {pair!r} {line!r} {slip!r}")

    blocks = len(kinds)
    regs = [f"reg T hole {n_settings}", f"reg N state {st.PLACES}"]
    word0, word, slipped, guard, after = [], [], [], [], []
    if pieces is not None:
        lo, hi = pieces
        regs.append(f"reg K state {hi + 1}")
        word0.append("MOV K, #0")
        word += [f"BR K >= #{lo}, enough", "FAIL", "enough:"]
        slipped.append(f"MOV K, #{lo}")
        guard.append(f"BR K >= #{hi}, dead")
        after.append("ADD K, K, ONE, #1, 0")
    if pair == "item":
        regs.append(f"reg L state {1 + 3 * points}")
        regs += [
            f"table KIND {' '.join(str(('item', 'before', 'after', 'sign').index(out)) for _, out in kinds)}",
            f"table RING {' '.join(str(ring) for ring, _ in kinds)}",
            "reg o aux",
            "reg r aux",
            "reg z aux",
        ]
        word0.append("MOV L, #0")
        guard += [
            f"BR letter != #{MOVE_CENTRE}, apart",
            "TAB o, KIND, b",
            "BR o != #2, apart",
            "TAB r, RING, b",
            f"ADD z, ONE, r, #{points}, 0",
            "ADD z, z, p, #1, 0",
            "BR z == L, dead",
            "apart:",
        ]
        after += [
            "MOV L, #0",
            "TAB o, KIND, b",
            "BR o != #1, remembered",
            "TAB r, RING, b",
            f"ADD L, ONE, r, #{points}, 0",
            "ADD L, L, p, #1, 0",
            "remembered:",
        ]
    if slip == "free":
        slipped.append(f"CHOOSE N, {st.PLACES}")
    regs += ["reg p aux", "reg b aux", "reg y aux"]
    slipped = slipped or ["MOV y, #0"]
    letter = [
        f"BR letter < #{MOVE_CENTRE - step}, dead",
        f"BR letter >= #{MOVE_CENTRE + step + 1}, dead",
        f"CHOOSE p, {points}",
        f"CHOOSE b, {blocks}",
        *guard,
        "ADD N, N, letter, #1, 68",
        f"ADD N, N, ONE, #{st.PLACES - MOVE_CENTRE}, 68",
        *after,
        f"ADD y, b, N, #{blocks}, 0",
        f"ADD y, p, y, #{points}, 0",
        "READ ZERO, T, y",
        "BR ZERO == #0, done",
        "dead:",
        "FAIL",
        "done:",
    ]
    code = [
        ("segment", [f"CHOOSE N, {st.PLACES}"]),
        ("line", [f"CHOOSE N, {st.PLACES}"] if line == "free" else []),
        ("word0", word0),
        ("letter", letter),
        ("word", word),
        ("slip", slipped),
    ]
    text = "slip block\n" + "\n".join(regs) + "\n"
    text += "\n".join(f"{name}:\n" + "\n".join(f"  {x}" for x in lines) for name, lines in code if lines)
    return asm.compile_program(asm.parse(text), budget=1 << 22)



@dataclass(frozen=True)
class Reader:
    """How a book is read: under a walk, or with `any`'s choices each with a share, or as a book of cuts."""

    walk: st.Walk | None = None
    shares: bool = False
    cuts: bool = False


def reader_of(program: st.Program, cuts: bool = False) -> Reader:
    return Reader(program.walk, program.input == "any", cuts)


@dataclass
class Universe:
    """The pieces of the wheel (steps.Wheel.universe): a world's units and cores, shared by every program."""

    pieces: list[tuple[str, ...]]
    units: list[str]
    core_off: np.ndarray
    core_units: np.ndarray

    @classmethod
    def of(cls, wheel: st.Wheel) -> Universe:
        pieces = list(wheel.universe)
        units = sorted({u for p in pieces for u in p})
        unit_id = {u: k for k, u in enumerate(units)}
        off = np.concatenate([[0], np.cumsum([len(p) for p in pieces])])
        return cls(pieces, units, off, np.array([unit_id[u] for p in pieces for u in p]))

    def extended(self, extra: tuple[tuple[str, ...], ...]) -> Universe:
        """
        The same universe with more pieces after its own (round_trip_prefix's piece of two cuts): the ids of its own
        pieces stay, the extra ones follow in the given order.

        Raises:
            ValueError: An extra piece of a unit the universe lacks, or one it already has.
        """
        known = set(self.pieces)
        unit_id = {u: k for k, u in enumerate(self.units)}
        if any(piece in known for piece in extra) or len(set(extra)) != len(extra):
            raise ValueError("an extra piece the universe already has, or one given twice")
        if any(u not in unit_id for piece in extra for u in piece):
            raise ValueError("an extra piece of a unit the universe lacks")

        pieces = list(self.pieces) + list(extra)
        off = np.concatenate([self.core_off, self.core_off[-1] + np.cumsum([len(p) for p in extra], dtype=self.core_off.dtype)])
        units = np.concatenate([self.core_units, np.array([unit_id[u] for p in extra for u in p], dtype=self.core_units.dtype)])
        return Universe(pieces, list(self.units), off, units)

    def world(self, book: np.ndarray) -> core.World:
        """The code book [settings, 17, choices] as one grid view: a setting x (letter, choice) -> the piece."""
        cells = np.ascontiguousarray(book).reshape(-1)
        return core.World(
            names=["book"],
            view_kind=np.ones(1),
            view_a=np.array([book.shape[0]]),
            view_b=np.array([book.shape[1] * book.shape[2]]),
            view_cell_off=np.array([0, len(cells)]),
            cell_col=cells,
            pick_core=np.maximum(cells, 0),
            pick_glyph=np.full(len(cells), -1),
            core_off=self.core_off,
            core_units=self.core_units,
            units=self.units,
            unit_feat=np.zeros((1, len(self.units))),
        )

    def template(self) -> core.World:
        """Every piece once: what the lattice's rows are built against."""
        n = len(self.pieces)
        return self.world(np.arange(n).reshape(1, n, 1))


@dataclass
class Page:
    """A page's words per section (chains of the wheel's units) with what the core reads them under."""

    words: list[list[list[lattices.Chain]]]
    built: lattices.Built
    text: core.Text
    first_word: list[int]
    lines: list[list[int]]

    def under(self, model: FlatModel) -> Page:
        """The same words under other weights of the letters."""
        lattice = dataclasses.replace(self.built.lattice, log_start=model.unigram, log_bigram=model.bigram.reshape(-1))
        return dataclasses.replace(self, built=dataclasses.replace(self.built, lattice=lattice))


def page_of(
    universe: Universe,
    sections: list[list[list[lattices.Chain]]],
    slip_cost: float = SLIP_COST,
    lines: list[list[int]] | None = None,
    tolerance: lattices.Errors | None = None,
) -> Page:
    """
    The lattice (flat model, pieces of the universe) and the core's text of words per section, with their lines.
    tolerance: a piece read one unit off at a cost (the switch of the scribe's slips, SCRIBE_TOLERANCE); None takes the
    module's TOLERANCE, which is None, the exact reading, unless a run sets it.
    """
    flat = [word for section in sections for word in section]
    lines = lines or [[0] * len(section) for section in sections]
    errors = tolerance if tolerance is not None else TOLERANCE
    built = lattices.build(
        flat, universe.template(), pieces="world", model=flat_model(), slip_cost=slip_cost, errors=errors
    )
    seg, first = [], []
    for section in sections:
        first.append(len(seg))
        seg += [1] + [0] * (len(section) - 1)
    line_of_word = np.array([k * 1000 + line for k, row in enumerate(lines) for line in row], dtype=np.int32)
    _, line_of_word = np.unique(line_of_word, return_inverse=True)
    n_lines = int(line_of_word.max()) + 1 if len(line_of_word) else 1
    text = core.Text(
        line_of_word.astype(np.int32), np.array(seg, dtype=np.uint8), np.zeros((n_lines, 0), dtype=np.int32)
    )
    return Page(sections, built, text, first, lines)


def manuscript_sections(page: str = PAGE, unsure: str = "defined") -> list[list[list[lattices.Chain]]]:
    """Per paragraph its words (lines run together) as chains of the wheel's units (bench units too)."""
    text = sources.page(page, unsure=unsure)[0]
    return [
        [lattices.chains_of(w, bench_units=True) for line in paragraph for w in line] for paragraph in text.paragraphs
    ]


def manuscript_lines(page: str = PAGE, unsure: str = "defined") -> list[list[int]]:
    """Per paragraph the line of every word of manuscript_sections."""
    text = sources.page(page, unsure=unsure)[0]
    return [[k for k, line in enumerate(paragraph) for _ in line] for paragraph in text.paragraphs]


def manuscript_words(page: str = PAGE, unsure: str = "defined") -> list[list[sources.Word]]:
    """The words of the sections of manuscript_sections, for people."""
    text = sources.page(page, unsure=unsure)[0]
    return [[w for line in paragraph for w in line] for paragraph in text.paragraphs]


def atoms_of(word: list[lattices.Chain]) -> list[lattices.Unit]:
    """A word's atoms: its units, or, written in several spellings, one unit of all its readings."""
    if len(word) == 1:
        return list(word[0])
    readings: dict[lattices.Option, None] = {}
    for chain in word:
        for picks in itertools.product(*chain):
            letters = tuple(x for option in picks for x in option[0])
            readings[(letters, False)] = None
    return [tuple(readings)]


def dealt_words(section: list[list[lattices.Chain]], rng: random.Random) -> list[list[lattices.Chain]]:
    """
    The null of a section: its atoms dealt among its words, every word keeps its number of atoms (the module).

    Raises:
        ValueError: No deal in DEAL_TRIES whose words all fit the core.
    """
    atoms = [atoms_of(word) for word in section]
    pool = [a for word in atoms for a in word]
    for _ in range(DEAL_TRIES):
        rng.shuffle(pool)
        out, at = [], 0
        for word in atoms:
            out.append([tuple(pool[at : at + len(word)])])
            at += len(word)
        if all(lattices.Graph.of((word[0],)).end <= core.MAXNODE for word in out):
            return out
    raise ValueError(f"no deal of {len(pool)} atoms fits {core.MAXNODE} nodes a word in {DEAL_TRIES} tries")


def positional_dealt(section: list, rng: random.Random) -> list:
    """
    The atoms of a paragraph dealt among its words within their place in the word: first atoms among first places,
    last among last, middle among middle, the words of one atom among themselves. Every word keeps its number of
    atoms and the paragraph its inventory of starts and ends; what goes is which start, middle and end make one word.
    (From word_grammar_family.py, skladba 959b495a: the null for anything that depends on the place in the word.)

    Raises:
        ValueError: No deal in DEAL_TRIES whose words all fit the core.
    """
    atoms = [atoms_of(word) for word in section]
    slots = [place_of(i, len(word)) for word in atoms for i in range(len(word))]
    for _ in range(DEAL_TRIES):
        pools = {
            kind: [a for word in atoms for i, a in enumerate(word) if place_of(i, len(word)) == kind]
            for kind in set(slots)
        }
        for pool in pools.values():
            rng.shuffle(pool)
        taken = {kind: iter(pool) for kind, pool in pools.items()}
        out = [[tuple(next(taken[place_of(i, len(word))]) for i in range(len(word)))] for word in atoms]
        if all(lattices.Graph.of((word[0],)).end <= core.MAXNODE for word in out):
            return out
    raise ValueError(f"no positional deal fits {core.MAXNODE} nodes a word in {DEAL_TRIES} tries")


def place_of(i: int, length: int) -> str:
    if length == 1:
        return "only"
    return "first" if i == 0 else "last" if i == length - 1 else "middle"


def dealt_pieces(
    sections: list[list[list[lattices.Chain]]], pieces: list[list[list[tuple[str, ...]] | None]], rng: random.Random
) -> list[list[list[lattices.Chain]]]:
    """The null dealt_pieces of the module: per paragraph the pieces read, a word keeps how many it has."""
    out = []
    for words, read_words in zip(sections, pieces):
        pool = [piece for word in read_words if word is not None for piece in word]
        rng.shuffle(pool)
        at, row = 0, []
        for chains, word in zip(words, read_words):
            if word is None:
                row.append(chains)
                continue
            units = tuple(x for piece in pool[at : at + len(word)] for x in piece)
            at += len(word)
            row.append([lattices.chain_of_units(units)])
        out.append(row)
    return out


def dealt_read_words(
    sections: list[list[list[lattices.Chain]]], pieces: list[list[list[tuple[str, ...]] | None]], rng: random.Random
) -> list[list[list[lattices.Chain]]]:
    """The null dealt_read_words of the module, per paragraph."""
    out = []
    for words, read_words in zip(sections, pieces):
        pool = [word for word in read_words if word is not None]
        rng.shuffle(pool)
        dealt = iter(pool)
        out.append(
            [
                chains if word is None else [lattices.chain_of_units(tuple(x for piece in next(dealt) for x in piece))]
                for chains, word in zip(words, read_words)
            ]
        )
    return out


@dataclass
class Read:
    """A program's best reading of a page: the places per section and word, the settings it chose, the path's bits."""

    reading: decrypt.Reading
    settings: list[int]
    values: list[float]
    pieces: list[list[list[tuple[str, ...]] | None]]
    turns: list[list[list[tuple[int, int]] | None]] | None = None

    @property
    def letters(self) -> int:
        return self.reading.letters()

    @property
    def words_read(self) -> float:
        total = sum(len(s) for s in self.reading.sections)
        return sum(w is not None for s in self.reading.sections for w in s) / max(1, total)

    @property
    def value(self) -> float:
        return float(sum(self.values))


def read(
    universe: Universe,
    book: np.ndarray,
    page: Page,
    order: tuple[int, ...] | None = None,
    walk: st.Walk | None = None,
    packed: bool = False,
) -> Read:
    """
    The program's code book read back over the page. order: the letters renamed before the reading and named back
    after it, which changes only what the order decides among equal paths (ties()). A paragraph with no word read
    has the setting -1. walk: the book has four quarters [settings, 17, 4 x choices] and Read.turns says, per letter
    read, the quarter it stood on and the quarter after it. packed: a book of cuts, whose padding is cut off first.
    """
    if walk is not None:
        return read_walking(universe, book, page, walk)
    if book.shape[0] > SETTINGS_AT_ONCE:
        return read_in_batches(universe, book, page, order, packed)
    if order is not None:
        book = book[:, list(order), :]
    book = trimmed(book, 1) if packed else book
    machine = core.Machine(compiled(book.shape[0], book.shape[2]), universe.world(book))
    got = core.sections(machine, page.built.lattice, page.text, "best")
    sections, settings, values, pieces = [], [], [], []
    ends = page.first_word[1:] + [len(got.letters)]
    for first, end, words in zip(page.first_word, ends, page.words):
        settings.append(next((int(got.path[t][0][0]) for t in range(first, end) if got.path[t]), -1))
        values.append(float(got.section_value[first]))
        row, shown = [], []
        for t in range(first, end):
            letters = got.letters[t]
            if letters is None or got.way[t] == -2:
                row.append(None)
                shown.append(None)
                continue
            named = tuple(order[x] for x in letters) if order is not None else letters
            row.append(named)
            shown.append([universe.pieces[book[step[0], x, step[4]]] for x, step in zip(letters, got.path[t])])
        sections.append(row)
        pieces.append(shown)
    return Read(decrypt.Reading(sections), settings, values, pieces)


def read_in_batches(
    universe: Universe, book: np.ndarray, page: Page, order: tuple[int, ...] | None, packed: bool
) -> Read:
    """
    read() over a book with more settings than the machine's budget holds (two turns, two_turns.py): the setting is
    chosen once per section, so the best path is the best of the batches' best paths, section by section.
    """
    parts = [
        (start, read(universe, book[start : start + SETTINGS_AT_ONCE], page, order, packed=packed))
        for start in range(0, book.shape[0], SETTINGS_AT_ONCE)
    ]
    sections, settings, values, pieces = [], [], [], []
    for k in range(len(page.words)):
        start, best = max(parts, key=lambda part: part[1].values[k])
        sections.append(best.reading.sections[k])
        settings.append(best.settings[k] + start if best.settings[k] >= 0 else -1)
        values.append(best.values[k])
        pieces.append(best.pieces[k])
    return Read(decrypt.Reading(sections), settings, values, pieces)


def trimmed(book: np.ndarray, quarters: int) -> np.ndarray:
    """A book without the columns only padding fills: what the machine pays for is the number of choices."""
    if book.shape[2] == quarters:
        return book
    shaped = book.reshape(*book.shape[:2], quarters, -1)
    used = max(1, int(np.max(np.count_nonzero(shaped >= 0, axis=3), initial=1)))
    return shaped[..., :used].reshape(*book.shape[:2], quarters * used)


def drive_table_of(universe: Universe, book: np.ndarray, walk: st.Walk) -> tuple[int, ...] | None:
    """The moves of a driven walk: per letter (the place's), or per cell of a book of one setting (the piece's)."""
    if walk.drive == "gallowsplace":
        return tuple(st.drive_of(walk.drive, place, ()) for place in range(LETTERS))
    if walk.drive not in ("len", "gallows"):
        return None
    if book.shape[0] != 1:
        raise ValueError(f"a walk driven by the piece reads one setting at a time, not {book.shape[0]}")
    return tuple(
        st.drive_of(walk.drive, 0, universe.pieces[cell]) % st.QUARTERS if cell >= 0 else 0
        for cell in book[0].reshape(-1).tolist()
    )


def walk_blocks(walk) -> int:
    """The blocks of columns a walk's book has: the four quarters, or what a walk with a register of its own lays out."""
    return getattr(walk, "blocks", st.QUARTERS)


def walk_reader(universe: Universe, book: np.ndarray, walk) -> asm.Compiled:
    """The reading program of a trimmed walk's book; a walk with a register of its own (ei_step.ClockWalk) brings it."""
    choices = book.shape[2] // walk_blocks(walk)
    if hasattr(walk, "compiled_reader"):
        return walk.compiled_reader(book.shape[0], choices)
    return compiled_walk(book.shape[0], choices, walk, drive_table_of(universe, book, walk))


def read_walking(universe: Universe, book: np.ndarray, page: Page, walk: st.Walk) -> Read:
    """
    read() under a walk. A walk with `column_after` (spans.SpanWalk) writes a letter in the column its own block
    chose and kept in the state (the next letter it promised), so the piece's column is the state after the letter.
    """
    blocks = walk_blocks(walk)
    book = trimmed(book, blocks)
    choices = book.shape[2] // blocks
    program = walk_reader(universe, book, walk)
    column = getattr(walk, "column", None)
    promised = getattr(walk, "column_after", False)
    machine = core.Machine(program, universe.world(book))
    got = core.sections(machine, page.built.lattice, page.text, "best")
    states: dict[int, dict] = {}

    def decoded(state: int) -> dict:
        if state not in states:
            states[state] = program.decode_state(state)
        return states[state]

    sections, settings, values, pieces, turns = [], [], [], [], []
    ends = page.first_word[1:] + [len(got.letters)]
    for first, end in zip(page.first_word, ends):
        settings.append(next((decoded(got.path[t][0][0])["T"] for t in range(first, end) if got.path[t]), -1))
        values.append(float(got.section_value[first]))
        row, shown, moved = [], [], []
        for t in range(first, end):
            letters = got.letters[t]
            if letters is None or got.way[t] == -2:
                row.append(None)
                shown.append(None)
                moved.append(None)
                continue
            word_pieces, word_turns = [], []
            for x, step in zip(letters, got.path[t]):
                before, after = decoded(step[0]), decoded(step[1])
                if promised:
                    quarter = column(after)
                    cell = quarter * choices
                else:
                    quarter = column(before) if column else walk.path[before["W"]]
                    cell = quarter * choices + step[4]
                book_row = walk.row(before, x) if hasattr(walk, "row") else x
                word_pieces.append(universe.pieces[book[before["T"], book_row, cell]])
                word_turns.append((quarter, column(after) if column else walk.path[after["W"]]))
            row.append(letters)
            shown.append(word_pieces)
            moved.append(word_turns)
        sections.append(row)
        pieces.append(shown)
        turns.append(moved)
    return Read(decrypt.Reading(sections), settings, values, pieces, turns)


def read_sum(universe: Universe, book: np.ndarray, page: Page, reader: Reader) -> float:
    """log2 of the sum over every path of a section (book of one setting): the same machine in its "sum" mode."""
    if reader.walk is not None:
        book = trimmed(book, walk_blocks(reader.walk))
        program = walk_reader(universe, book, reader.walk)
    else:
        book = trimmed(book, 1) if reader.cuts else book
        program = compiled(book.shape[0], book.shape[2])
    got = core.sections(core.Machine(program, universe.world(book)), page.built.lattice, page.text, "sum")
    return float(got.section_value[0])


class Coverage:
    """A page's word types as graphs over the universe's pieces: which words a set of pieces can write at all."""

    def __init__(self, universe: Universe, page: Page) -> None:
        self.size = len(universe.pieces)
        self.pieces = universe.pieces
        ids = {piece: k for k, piece in enumerate(universe.pieces)}
        lattice = page.built.lattice
        rows = [ids[row] for row in page.built.rows]
        self.types = []
        for ty in range(len(lattice.type_len)):
            lo, hi = int(lattice.span_off[ty]), int(lattice.span_off[ty + 1])
            spans = [(int(lattice.span_a[k]), int(lattice.span_b[k]), rows[lattice.span_row[k]]) for k in range(lo, hi)]
            self.types.append((int(lattice.type_len[ty]), spans))
        self.word_type = np.asarray(lattice.word_type)
        self.bounds = page.first_word + [len(self.word_type)]

    def per_setting(self, book: np.ndarray) -> np.ndarray:
        """[settings, sections]: the words every setting can write, the state and the order of the letters aside."""
        by_word = self.written(book)[:, self.word_type]
        return np.stack([by_word[:, a:b].sum(1) for a, b in zip(self.bounds, self.bounds[1:])], axis=1)

    def written(self, book: np.ndarray) -> np.ndarray:
        """[settings, word types]: whether a setting can write the type at all, with any letters and choices."""
        has = np.zeros((book.shape[0], self.size), dtype=bool)
        s, letter, choice = np.nonzero(book >= 0)
        has[s, book[s, letter, choice]] = True
        return self.written_by(has)

    def written_by(self, has: np.ndarray) -> np.ndarray:
        """[settings, word types] from has [settings, pieces]: the pieces every setting can write."""
        written = np.zeros((has.shape[0], len(self.types)), dtype=bool)
        for ty, (end, spans) in enumerate(self.types):
            reach = np.zeros((has.shape[0], end + 1), dtype=bool)
            reach[:, 0] = True
            for a, b, piece in spans:
                reach[:, b] |= reach[:, a] & has[:, piece]
            written[:, ty] = reach[:, end]
        return written

    def paths(self, book: np.ndarray) -> np.ndarray:
        """
        [settings, word types] the scribe's paths: the segmentations of the word into pieces times, per piece, the
        cells (letter, choice) of the book that write it under the setting (a piece written by three choices counts
        three). Floats, exact up to 2^53.
        """
        count = np.zeros((book.shape[0], self.size))
        s, letter, choice = np.nonzero(book >= 0)
        np.add.at(count, (s, book[s, letter, choice]), 1.0)
        out = np.zeros((book.shape[0], len(self.types)))
        for ty, (end, spans) in enumerate(self.types):
            ways = np.zeros((book.shape[0], end + 1))
            ways[:, 0] = 1.0
            for a, b, piece in sorted(spans):
                ways[:, b] += ways[:, a] * count[:, piece]
            out[:, ty] = ways[:, end]
        return out

    def readings(self, table: np.ndarray, ty: int, cap: int = 1000) -> int:
        """
        The reader's readings of a word type under one setting (table = book[setting], [17, choices]): the different
        letter sequences that write it, whatever the segmentation or the choice; at most cap + 1.
        """
        letters: dict[int, set[int]] = {}
        for letter, choice in zip(*np.nonzero(table >= 0)):
            letters.setdefault(int(table[letter, choice]), set()).add(int(letter))
        end, spans = self.types[ty]
        reach: list[set[tuple[int, ...]]] = [set() for _ in range(end + 1)]
        reach[0] = {()}
        for a, b, piece in sorted(spans):
            if not reach[a] or piece not in letters or len(reach[b]) > cap:
                continue
            for t in reach[a]:
                reach[b].update(t + (x,) for x in letters[piece])
                if len(reach[b]) > cap:
                    break
        return min(len(reach[end]), cap + 1)


def ties(universe: Universe, book: np.ndarray, page: Page, first: Read | None = None) -> dict:
    """
    What the flat model leaves to the order (question 7): the same book read with the letters' order reversed; the
    words read differently, the settings that differ, the value (must be the same).
    """
    first = first or read(universe, book, page)
    second = read(universe, book, page, tuple(range(LETTERS - 1, -1, -1)))
    total = changed = 0
    for a, b in zip(first.reading.sections, second.reading.sections):
        for x, y in zip(a, b):
            total += 1
            changed += x != y
    return {
        "words": total,
        "changed": changed,
        "settings_changed": sum(a != b for a, b in zip(first.settings, second.settings)),
        "value": first.value,
        "value_reversed": second.value,
    }
