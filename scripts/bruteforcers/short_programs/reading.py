"""
Reading a short program back over a page: its code book (steps.py) as a world of VM2, the setting of a paragraph as a
free state of the Viterbi (the VM2 brief: "natočení jako volný počáteční stav"), the output a stream of the row's
signs (places 0..16) for the straightener (box.battery). No alphabet inside the search (the brief, "Co nedělat"): the
letters' model is flat, every letter log2(1/17), so a reading is decided by the words the program can write and by the
fewest pieces, never by a language or by an order of the alphabet.

Text      box.sources (his reading where there is one), the words as chains of the wheel's units in the profile
          `wheel` (vm2.lattices.chains_of: sh and ch signs of the wheel, a bench gallows its canon, opener, ligature or
          the bench unit [X]), every spelling he wrote; pieces "world": a span of a word is any piece of the universe.
Null      the same paragraph's atoms dealt among its words (dealt_words; the idea of f58r_blind.paragraph.null_page):
          an atom is one unit of a word with its readings, a word with several spellings is one atom of all its
          readings; every word keeps its number of atoms, so the units, their freedom and the lengths stay and what the
          order says goes. Read by the same code under the same program.
Dealt     dealt_pieces: the pieces a program read, dealt among the words it read (the words it slipped on stay): the same
          fit to the wheel, the same letters, without the order: the null that measures the language alone.
Words     dealt_read_words: the words it read, whole, dealt among the places of the words it read: the order inside a word
          stays, only what runs across words goes.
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
from vm2 import lattices
from box import sources
from box.battery import decrypt
from bruteforcers.short_programs import steps as st

LETTERS = st.NP
SLIP_COST = -30.0
PAGE = "f58r"
BUDGET = 4096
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

    def under(self, model: FlatModel) -> Page:
        """The same words under other weights of the letters."""
        lattice = dataclasses.replace(self.built.lattice, log_start=model.unigram, log_bigram=model.bigram.reshape(-1))
        return dataclasses.replace(self, built=dataclasses.replace(self.built, lattice=lattice))


def page_of(universe: Universe, sections: list[list[list[lattices.Chain]]], slip_cost: float = SLIP_COST) -> Page:
    """The lattice (flat model, pieces of the universe) and the core's text of words per section."""
    flat = [word for section in sections for word in section]
    built = lattices.build(flat, universe.template(), pieces="world", model=flat_model(), slip_cost=slip_cost)
    seg, first = [], []
    for section in sections:
        first.append(len(seg))
        seg += [1] + [0] * (len(section) - 1)
    text = core.Text(
        np.zeros(len(flat), dtype=np.int32), np.array(seg, dtype=np.uint8), np.zeros((1, 0), dtype=np.int32)
    )
    return Page(sections, built, text, first)


def manuscript_sections(page: str = PAGE, unsure: str = "defined") -> list[list[list[lattices.Chain]]]:
    """Per paragraph its words (lines run together) as chains of the wheel's units (bench units too)."""
    text = sources.page(page, unsure=unsure)[0]
    return [
        [lattices.chains_of(w, bench_units=True) for line in paragraph for w in line] for paragraph in text.paragraphs
    ]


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


def read(universe: Universe, book: np.ndarray, page: Page, order: tuple[int, ...] | None = None) -> Read:
    """
    The program's code book read back over the page. order: the letters renamed before the reading and named back
    after it, which changes only what the order decides among equal paths (ties()). A paragraph with no word read
    has the setting -1.
    """
    if order is not None:
        book = book[:, list(order), :]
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
