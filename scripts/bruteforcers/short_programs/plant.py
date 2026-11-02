"""
The round trip's text: a period text written by a short program under a known setting per paragraph, in the shape of
the page's paragraphs. Only here does a plain letter meet a sign of the row: a permutation of the 17 classes onto the
17 places, which the straightener must find.

A letter whose sign falls into a gap under the paragraph's setting is left out of the text (the controller's choice for
the gate, 2 Nov 2026), and counted. The plain letters run across the words; a cipher word closes where it reaches the
length in units of the page's word in its place, never inside a piece. Scribe's slips by box.control.plant.scribe (a
wrong unit, a unit left out, a start drawn, foreign units), drawn from the units of the page in the wheel's profile.
"""

from __future__ import annotations

import random
import difflib
from collections import Counter
from dataclasses import dataclass

import numpy as np

from vm2 import lattices
from box import control
from box import sources
from box.battery import decrypt
from box.plaintext import latin17
from box.control import plant as control_plant
from bruteforcers.short_programs import reading as rd

SKIP = 2000
ALPHABET = 17


@dataclass
class UnitsOfPage:
    """The part of box.control.plant.Book the scribe needs, in the wheel's units: the page's units by frequency."""

    units: list[str]
    weights: list[int]

    @classmethod
    def of(cls, sections: list[list[list[lattices.Chain]]]) -> UnitsOfPage:
        counts: Counter = Counter()
        for section in sections:
            for word in section:
                for unit in word[0]:
                    counts.update(unit[0][0])
        names = sorted(counts)
        return cls(names, [counts[u] for u in names])

    @property
    def seam(self) -> UnitsOfPage:
        return self

    def draw_overall(self, rng: random.Random) -> tuple[str, ...]:
        return (rng.choices(self.units, self.weights)[0],)


@dataclass
class Plant:
    """The words as written, the plain places per section and word, the settings, what was left out."""

    sections: list[list[list[lattices.Chain]]]
    truth: list[list[tuple[int, ...]]]
    settings: list[int]
    permutation: np.ndarray
    left_out: int
    written: int
    letters_out: list[list[int]]

    def truth_reading(self) -> decrypt.Reading:
        return decrypt.Reading([list(s) for s in self.truth])


def latin_letters(n: int) -> list[int]:
    """n plain letters (17 classes) of the Latin text held out of the battery's models, after the first SKIP."""
    out: list[int] = []
    for line in sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT):
        out += latin17.fold("".join(line))
        if len(out) >= SKIP + n:
            return out[SKIP : SKIP + n]
    raise ValueError(f"{latin17.PLANT_TEXT}: {len(out)} letters, {SKIP + n} needed")


def lengths_of(sections: list[list[list[lattices.Chain]]], foreign: float = 0.0) -> list[list[int]]:
    """The length in units of every word of the page (its first spelling), less what foreign units will add."""
    return [[max(1, round(len(word[0]) * (1 - foreign))) for word in section] for section in sections]


def write(
    universe: rd.Universe,
    book: np.ndarray,
    settings: list[int],
    shape: list[list[int]],
    plain: list[int],
    seed: int,
    errors: float = 0.0,
    foreign: float = 0.0,
    units: UnitsOfPage | None = None,
) -> Plant:
    """
    The plain letters written through the code book under one setting per paragraph.

    Raises:
        ValueError: The plain text ran out, or a setting of the book that writes nothing.
    """
    rng = random.Random(seed)
    permutation = np.random.default_rng(seed).permutation(ALPHABET)
    spec = control.PlantSpec(phi=0.0, errors=errors, foreign=foreign)
    source = iter(plain)
    sections, truth, letters_out = [], [], []
    left_out = written = 0
    for setting, lengths in zip(settings, shape):
        table = book[setting]
        if not (table >= 0).any():
            raise ValueError(f"setting {setting} writes nothing")
        words, plains = [], []
        letters_out.append([int(x) for x in np.flatnonzero(~(table >= 0).any(1))])
        for length in lengths:
            pieces: list[str] = []
            places: list[int] = []
            while len(pieces) < length:
                place = int(permutation[next(source)])
                choices = np.flatnonzero(table[place] >= 0)
                if not len(choices):
                    left_out += 1
                    continue
                pieces += universe.pieces[table[place, rng.choice(choices.tolist())]]
                places.append(place)
                written += 1
            units_out = tuple(pieces)
            if errors or foreign:
                units_out = control_plant.scribe((), units_out, units, spec, rng)
            words.append([lattices.chain_of_units(units_out)])
            plains.append(tuple(places))
        sections.append(words)
        truth.append(plains)
    return Plant(sections, truth, list(settings), permutation, left_out, written, letters_out)


def collisions(book: np.ndarray, setting: int) -> np.ndarray:
    """Per place the smallest place it shares a written piece with under the setting (homophones of the code book)."""
    label = np.arange(ALPHABET)
    table = book[setting]
    changed = True
    while changed:
        changed = False
        for a in range(ALPHABET):
            for b in range(a + 1, ALPHABET):
                shared = np.intersect1d(table[a][table[a] >= 0], table[b][table[b] >= 0])
                if len(shared) and label[a] != label[b]:
                    label[a] = label[b] = min(label[a], label[b])
                    changed = True
    return label


def matched(a: list[int], b: list[int]) -> int:
    """The elements of b found in a, in order (the sum of the longest matching blocks)."""
    return sum(block.size for block in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())


def round_trip(read: rd.Read, made: Plant, book: np.ndarray) -> dict:
    """
    The reading against the plain places, paragraph by paragraph: letters exactly back, and back up to the signs that
    write the same piece under the true setting (the flat model cannot tell those apart), the words read.
    """
    exact = same = total = 0
    for k, (section, truth, setting) in enumerate(zip(read.reading.sections, made.truth, made.settings)):
        got = [x for w in section if w is not None for x in w]
        true = [x for w in truth for x in w]
        label = collisions(book, setting)
        exact += matched(got, true)
        same += matched([int(label[x]) for x in got], [int(label[x]) for x in true])
        total += len(true)
    return {"letters": total, "exact": exact / max(1, total), "up_to_homophones": same / max(1, total), "words_read": read.words_read}


def letters_back(solution: decrypt.Solution, read: rd.Read, made: Plant) -> float:
    """The share of plain letters (17 classes) in the straightener's Latin, in order, paragraph by paragraph."""
    inverse = np.argsort(made.permutation)
    good = total = 0
    for section, truth in zip(solution.text(read.reading), made.truth):
        got = [x for w in section if w for x in latin17.fold(w)]
        true = [int(inverse[x]) for w in truth for x in w]
        good += matched(got, true)
        total += len(true)
    return good / max(1, total)
