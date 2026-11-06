"""
The word composed step by step (RemoteFox 6 Nov 2026: "první znak, co tvoří první část bucketu slova ciphertextu, třeba
opisuješ jen jedno písmeno ze začátku. druhej třeba opisuješ písmeno pod nití. třetí půlku slova"; the brief
voynich-provoz/predavky/zadani_skladba_slova_2026-11-06.md). A word is a few plain letters; every letter is copied by
an operation chosen by its place in the word: the first letter by A, a middle letter by B, the last letter by Z. The
reader sees where words end, so he knows the place, and every unit of the word comes from one of the operations (no
filler).

Roles     A first letter, B every letter between, Z the last letter; a word of one letter is written by A (`abz`) or by Z
          (`abz1z`), an axis (the agent's: his words do not say). Two letters: A Z.
Operation of a role: the thread from the letter's sign (the input on the row, after the shared steps) to the role's
          output ring (thread1, thread3, thread4), then one cut of the item it hits: `item` (whole), `sign` (the sign
          under the thread), `first1` / `first2` (the item's first one / two signs), `before` (start of the item to the
          thread), `after` (thread to the end). The ring is per role (the brief: "výstupní prstenec je u každé zvlášť").
Name      <input>+<steps>+abz:A:B:Z with a role as rule.rRING, e.g. q1+opposite+abz:first1.r3:sign.r1:item.r4.
Book      [settings, 17, 4 roles x 2]: role blocks A, one-letter word, B, Z; both columns of a block hold the same
          piece, the second column is the reader's choice that the next letter closes the word (reading.read_walking
          looks the piece up by the choice). A setting where A, B or Z writes nothing is no setting.
Reading   GrammarWalk.compiled_reader: the role in the state (A or one-letter word chosen at a word's start, after A or B
          the choice says whether the next letter is the last); a word whose last letter was not Z (or a one-letter
          word) does not exist (FAIL in the word block); a slip closes the word. The same machine reads, plants and
          straightens (reading, straighten, pieces through the walk's hooks).
Plant     write(): the plain letters across the words; a word of the page's length in units: A, then B while the
          letter's Z piece would not reach the length, then Z (or one letter, when its piece already fills the word);
          a letter whose piece in its role falls into a gap is left out. Scribe's slips by box.control.plant.scribe,
          no foreign pieces (RemoteFox 6 Nov 2026: no filler).
"""

from __future__ import annotations

import random
import functools
import itertools
import dataclasses
from dataclasses import dataclass

import numpy as np

from vm2 import asm
from box import control
from vm2 import lattices
from box.control import plant as control_plant
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc

RULES = ("item", "sign", "first1", "first2", "before", "after")
RINGS = (1, 3, 4)
KINDS = {"abz": "A", "abz1z": "Z"}
QUARTER_INPUTS = ("q1", "q2", "q3", "q4")
PREFIXES = ((), ("opposite",), ("find1",), ("find3",), ("find4",))
A_ROLES = ("first1.r3", "before.r3", "first1.r1", "sign.r1")
Z_ROLES = ("item.r4", "after.r4", "sign.r4", "first1.r1")
ROLES = 4
ROLE_A, ROLE_ONE, ROLE_B, ROLE_Z = range(ROLES)
CLOSED = ROLES
RULE_WORDS = {
    "item": "celá položka",
    "sign": "znak pod nití",
    "first1": "první znak položky",
    "first2": "první dva znaky položky",
    "before": "od začátku položky po niť",
    "after": "od niti do konce položky",
}


@dataclass(frozen=True)
class Role:
    """One operation: the cut of the item the thread hits on a ring."""

    rule: str
    ring: int

    def __post_init__(self) -> None:
        if self.rule not in RULES or self.ring not in RINGS:
            raise ValueError(f"a role is one of {RULES} on a ring of {RINGS}, not {self.rule}.r{self.ring}")

    @property
    def name(self) -> str:
        return f"{self.rule}.r{self.ring}"

    @property
    def cost(self) -> int:
        return st.COST[self.rule]

    def describe(self) -> str:
        return f"{RULE_WORDS[self.rule]} na {self.ring}"


def role_named(name: str) -> Role:
    rule, ring = name.split(".r")
    return Role(rule, int(ring))


@dataclass(frozen=True)
class GrammarWalk:
    """What the reader (reading.read_walking) and the straightener ask of a walk: blocks, compiled_reader, column."""

    kind: str

    @property
    def name(self) -> str:
        return self.kind

    @property
    def blocks(self) -> int:
        return ROLES

    @property
    def path(self) -> tuple[int, ...]:
        return tuple(range(ROLES))

    @property
    def drive(self) -> None:
        return None

    @property
    def family(self) -> str:
        return "word grammar"

    def compiled_reader(self, n_settings: int, choices: int) -> asm.Compiled:
        if choices != 2:
            raise ValueError(f"a grammar's book has two columns a role, not {choices}")
        return compiled_grammar(n_settings)

    def column(self, state: dict) -> int:
        return state["W"]


@functools.cache
def compiled_grammar(n_settings: int) -> asm.Compiled:
    """
    The reading program of the grammar. W: 0 first letter (A), 1 the word's only letter, 2 a middle letter (B), 3 the
    last letter (Z), 4 the word closed. The cell is letter x 8 + role x 2 + n, n the choice whether the next letter is
    the last (the same piece in both columns); after the only or the last letter n must be 0, so no path is counted twice.
    """
    text = f"""
    slip block
    reg T state {n_settings}
    reg W state {CLOSED + 1}
    reg n aux
    reg x aux
    reg q aux
    segment:
      CHOOSE T, {n_settings}
    word0:
      CHOOSE W, 2
    letter:
      BR W == #{CLOSED}, dead
      CHOOSE n, 2
      ADD x, W, letter, #{ROLES}, 0
      ADD q, n, x, #2, 0
      READ ZERO, T, q
      BR W == #{ROLE_ONE}, closing
      BR W == #{ROLE_Z}, closing
      ADD W, n, ONE, #{ROLE_B}, 0
      BR ZERO == #0, done
    closing:
      BR n == #1, dead
      MOV W, #{CLOSED}
      BR ZERO == #0, done
    dead:
      FAIL
    done:
    word:
      BR W == #{CLOSED}, closed
      FAIL
    closed:
    slip:
      MOV W, #{CLOSED}
    """
    return asm.compile_program(asm.parse(text), budget=rd.BUDGET)


@dataclass(frozen=True)
class GrammarProgram:
    """Input on one quarter, the shared steps, and the three roles."""

    input: str
    steps: tuple[str, ...]
    a: Role
    b: Role
    z: Role
    kind: str = "abz"

    def __post_init__(self) -> None:
        if self.input not in QUARTER_INPUTS:
            raise ValueError(f"a grammar is listed on one quarter, not {self.input!r}")
        if self.kind not in KINDS:
            raise ValueError(f"kind is one of {tuple(KINDS)}, not {self.kind!r}")

    @property
    def roles(self) -> tuple[Role, Role, Role]:
        return self.a, self.b, self.z

    @property
    def output(self) -> str:
        return f"{self.kind}:{self.a.name}:{self.b.name}:{self.z.name}"

    @property
    def name(self) -> str:
        return "+".join((self.input,) + self.steps + (self.output,))

    @property
    def walk(self) -> GrammarWalk:
        return GrammarWalk(self.kind)

    @property
    def choices(self) -> int:
        return 1

    @property
    def cost(self) -> int:
        """The steps, a thread to each ring used, the cuts, a point for the register of the role."""
        threads = len({role.ring for role in self.roles})
        return (
            st.input_cost(self.input)
            + sum(st.COST[s] for s in self.steps)
            + threads
            + sum(r.cost for r in self.roles)
            + 1
        )

    def part(self, role: Role) -> st.Program:
        return st.Program(self.input, self.steps + (f"thread{role.ring}",), role.rule)

    def describe(self) -> str:
        head = st.Program(self.input, self.steps, "item").describe().rsplit(" → ", 1)[0]
        one = "první" if self.kind == "abz" else "poslední"
        return (
            f"{head} → první písmeno: {self.a.describe()}; prostřední: {self.b.describe()}; "
            f"poslední: {self.z.describe()}; jednopísmenné slovo jako {one}"
        )


def program_named(name: str) -> GrammarProgram | st.Program:
    """A grammar (`q1+opposite+abz:first1.r3:sign.r1:item.r4`), or a plain program of the earlier waves."""
    parts = name.split("+")
    if ":" not in parts[-1]:
        return st.Program(parts[0], tuple(parts[1:-1]), parts[-1])
    kind, a, b, z = parts[-1].split(":")
    return GrammarProgram(parts[0], tuple(parts[1:-1]), role_named(a), role_named(b), role_named(z), kind)


def book_of(composer: st.Composer, program: GrammarProgram) -> np.ndarray:
    """The grammar's book [settings, 17, ROLES x 2] from the books of its three roles (module, Book)."""
    a, b, z = (single_book(composer, program.part(role)) for role in program.roles)
    one = a if program.kind == "abz" else z
    out = np.full((a.shape[0], st.NP, ROLES, 2), -1, dtype=np.int64)
    for role, book in ((ROLE_A, a), (ROLE_ONE, one), (ROLE_B, b), (ROLE_Z, z)):
        out[:, :, role, :] = book
    dead = ~(a >= 0).any((1, 2)) | ~(b >= 0).any((1, 2)) | ~(z >= 0).any((1, 2))
    out[dead] = -1
    return out.reshape(a.shape[0], st.NP, ROLES * 2)


def single_book(composer: st.Composer, part: st.Program) -> np.ndarray:
    book = composer.codebook(part)
    if book.shape[2] != 1:
        raise ValueError(f"{part.name}: a role writes one piece a cell, not {book.shape[2]}")
    return book


@dataclass
class Context(sc.Context):
    """scoring.Context that also builds the books of the grammars."""

    def book(self, program) -> np.ndarray:
        if isinstance(program, GrammarProgram):
            return book_of(self.composer, program)
        return super().book(program)

    def with_page(self, sections: list, cuts: str | None = None) -> Context:
        base = super().with_page(sections, cuts)
        return Context(**{f.name: getattr(base, f.name) for f in dataclasses.fields(base)})


def context(page: str = rd.PAGE, unsure: str = "defined") -> Context:
    """A page (his reading where there is one) and the wheel with the tables of the fixed cuts."""
    sections = rd.manuscript_sections(page, unsure)
    lines = rd.manuscript_lines(page, unsure)
    return Context.of(sections, wheel=st.Wheel(fixed_cuts=True), lines=lines)


def write(
    universe: rd.Universe,
    book: np.ndarray,
    settings: list[int],
    shape: list[list[int]],
    plain: list[int],
    seed: int,
    errors: float = 0.0,
    units: pl.UnitsOfPage | None = None,
    permutation: np.ndarray | None = None,
) -> pl.Plant:
    """
    The plain letters written by a grammar's book under one setting per paragraph (module, Plant); `allowed` per letter:
    the plain classes that write the same piece in the same role, so the measure asks nothing of how the text is read.

    Raises:
        ValueError: The plain text ran out, or a setting of the book that writes nothing.
    """
    rng = random.Random(seed)
    permutation = np.random.default_rng(seed).permutation(pl.ALPHABET) if permutation is None else permutation
    inverse = np.argsort(permutation)
    spec = control.PlantSpec(phi=0.0, errors=errors, foreign=0.0)
    source = iter(plain)
    sections, truth, letters_out, allowed = [], [], [], []
    counter = {"left_out": 0, "written": 0}
    for setting, lengths in zip(settings, shape):
        roles = book[setting].reshape(st.NP, ROLES, 2)[:, :, 0]
        if not (roles >= 0).any():
            raise ValueError(f"setting {setting} writes nothing")
        letters_out.append([int(x) for x in np.flatnonzero(~(roles >= 0).any(1))])
        words, plains, allowed_here = [], [], []
        for length in lengths:
            pieces, places, may = write_word(universe, roles, length, source, permutation, inverse, counter)
            units_out = tuple(pieces)
            if errors:
                units_out = control_plant.scribe((), units_out, units, spec, rng)
            words.append([lattices.chain_of_units(units_out)])
            plains.append(tuple(places))
            allowed_here.append(may)
        sections.append(words)
        truth.append(plains)
        allowed.append(allowed_here)
    return pl.Plant(
        sections,
        truth,
        list(settings),
        permutation,
        counter["left_out"],
        counter["written"],
        letters_out,
        allowed,
    )


def write_word(
    universe: rd.Universe,
    roles: np.ndarray,
    length: int,
    source,
    permutation: np.ndarray,
    inverse: np.ndarray,
    counter: dict,
) -> tuple[list[str], list[int], list[frozenset[int]]]:
    """One word of `length` units (at least): the units, the places of its letters, the classes each piece allows."""
    pieces: list[str] = []
    places: list[int] = []
    may: list[frozenset[int]] = []
    role = None
    while role not in (ROLE_ONE, ROLE_Z):
        place = int(permutation[pl.next_letter(source, counter["written"] + counter["left_out"])])
        role = role_of_next(universe, roles, place, len(pieces), length, first=not places)
        if role is None:
            counter["left_out"] += 1
            continue
        piece_id = int(roles[place, role])
        pieces += universe.pieces[piece_id]
        places.append(place)
        may.append(frozenset(int(inverse[p]) for p in np.flatnonzero(roles[:, role] == piece_id)))
        counter["written"] += 1
    return pieces, places, may


def role_of_next(
    universe: rd.Universe,
    roles: np.ndarray,
    place: int,
    units: int,
    length: int,
    first: bool,
) -> int | None:
    """The role the next letter takes: the closing one when its piece reaches the length, else A or B; None: a gap."""
    closing, going_on = (ROLE_ONE, ROLE_A) if first else (ROLE_Z, ROLE_B)
    close = int(roles[place, closing])
    if close >= 0 and units + len(universe.pieces[close]) >= length:
        return closing
    if roles[place, going_on] >= 0:
        return going_on
    return None


def grammars(
    steps: tuple[str, ...] = (),
    inputs: tuple[str, ...] = QUARTER_INPUTS,
    a_roles: tuple[str, ...] | None = None,
    b_roles: tuple[str, ...] | None = None,
    z_roles: tuple[str, ...] | None = None,
    kinds: tuple[str, ...] = tuple(KINDS),
) -> list[GrammarProgram]:
    """Every grammar over the given roles (names rule.rRING; None: every rule on every ring)."""
    every = tuple(f"{rule}.r{ring}" for rule in RULES for ring in RINGS)
    a_roles, b_roles, z_roles = (r if r is not None else every for r in (a_roles, b_roles, z_roles))
    return [
        GrammarProgram(inp, steps, role_named(a), role_named(b), role_named(z), kind)
        for inp, a, b, z, kind in itertools.product(inputs, a_roles, b_roles, z_roles, kinds)
    ]


def grammar_list(composer: st.Composer | None = None) -> tuple[list[str], int]:
    """The names of the wave, the grammars with the same four role books dropped; and how many were dropped."""
    composer = composer or st.Composer(st.Wheel(fixed_cuts=True))
    role_prints: dict[str, str | None] = {}
    seen: set[tuple] = set()
    names: list[str] = []
    dropped = 0
    for steps in PREFIXES:
        for program in grammars(steps, a_roles=A_ROLES, z_roles=Z_ROLES):
            prints = tuple(role_print(composer, program, role, role_prints) for role in program.roles)
            key = prints + (prints[0] if program.kind == "abz" else prints[2],)
            if key in seen or None in prints:
                dropped += 1
                continue
            seen.add(key)
            names.append(program.name)
    return names, dropped


def role_print(composer: st.Composer, program: GrammarProgram, role: Role, cache: dict) -> str | None:
    """The fingerprint of a role's book (None: it writes nothing under any setting)."""
    part = program.part(role)
    if part.name not in cache:
        book = single_book(composer, part)
        cache[part.name] = st.fingerprint(np.ascontiguousarray(book)) if (book >= 0).any() else None
    return cache[part.name]
