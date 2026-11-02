"""
The decryption scorer of a short program over a page (the cascade of box.battery, each stage with its time): stage 0
the reading under the flat model, A the 27 period languages in the 17 classes (reference, the alphabet laid from a
start outside the search), d1 isomorphs, B the straightener (free substitution place -> Latin letter), C its bits per
letter, d2 alphagrams, E the split into Latin forms.

Null     two by the same code. `atoms`: the paragraphs' atoms dealt among their words (reading.dealt_words) and read
         anew under the same program, every stage again: is a page in this order read better than its own units out of
         order? `dealt`: the places of the text's own reading dealt among its read words (decrypt.Reading.dealt): the
         same letters and the same word lengths, so the same freedom per letter for the straightener: is the order
         Latin? C over few letters is inflated by the 17 free places, and a null that reads fewer letters than the
         text flatters itself, so a gain counts only over the higher of the two: gain = C - max(C atoms, C dealt).
"""

from __future__ import annotations

import time
import random
from dataclasses import dataclass

import numpy as np

from box.battery import models
from box.battery import decrypt
from box.control import streams
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd

SEED = 5802
MIN_LETTERS_READ = 50
ROUND = 4


@dataclass
class Context:
    """What every program of a run shares: the wheel, the composer, the universe, the page."""

    wheel: st.Wheel
    composer: st.Composer
    universe: rd.Universe
    sections: list
    page: rd.Page
    languages: models.Languages17
    restarts: int = decrypt.RESTARTS
    kicks: int = decrypt.KICKS

    @classmethod
    def of(cls, sections: list, restarts: int = decrypt.RESTARTS, kicks: int = decrypt.KICKS, wheel: st.Wheel | None = None) -> Context:
        wheel = wheel or st.Wheel()
        universe = rd.Universe.of(wheel)
        return cls(wheel, st.Composer(wheel), universe, sections, rd.page_of(universe, sections), models.languages17(), restarts, kicks)

    def null_page(self, name: str, draw: int = 0) -> rd.Page:
        """The null page of a program, its draw fixed by the program's name (so a job moved to a machine repeats it)."""
        rng = streams.rng(SEED, "atoms", name, draw)
        return rd.page_of(self.universe, [rd.dealt_words(section, rng) for section in self.sections])


@dataclass
class Stage:
    """One text under the program: reading, solution, every number (None when too little was read to solve)."""

    read: rd.Read
    solution: decrypt.Solution | None
    numbers: dict


def score_text(ctx: Context, reading: decrypt.Reading, seed: int, seconds: dict, read: rd.Read | None = None, language: bool = True) -> Stage:
    """The stages after the reading on one reading."""
    numbers: dict = {"letters": reading.letters()}
    if language:
        started = time.perf_counter()
        numbers["A"] = np.round(decrypt.languages(reading, "trigram", ctx.languages)[0].sum(0), 2).tolist()
        seconds["A"] = seconds.get("A", 0.0) + time.perf_counter() - started
        numbers["d1"] = round(decrypt.d1_isomorphs(reading)[0], ROUND)
    if reading.letters() < MIN_LETTERS_READ:
        return Stage(read, None, numbers | {"C": None})

    started = time.perf_counter()
    solution = decrypt.solve(reading, ctx.restarts, ctx.kicks, seed)
    seconds["B"] = seconds.get("B", 0.0) + time.perf_counter() - started
    started = time.perf_counter()
    numbers["C"] = round(solution.per_letter, ROUND)
    numbers["d2"] = round(decrypt.d2_alphagrams(reading, solution), ROUND)
    numbers["E"] = round(decrypt.segment(solution, reading).covered, ROUND)
    seconds["E"] = seconds.get("E", 0.0) + time.perf_counter() - started
    return Stage(read, solution, numbers)


def score_program(ctx: Context, program: st.Program, book: np.ndarray | None = None) -> tuple[dict, Stage]:
    """
    A program over the page and its nulls: the record of a job. The Stage of the text beside it (not in the record).
    """
    book = ctx.composer.codebook(program) if book is None else book
    seconds: dict = {}
    seed = streams.seed_of(SEED, "solve", program.name)
    rng = streams.np_rng(SEED, "dealt", program.name)

    started = time.perf_counter()
    text_read = rd.read(ctx.universe, book, ctx.page)
    seconds["read"] = time.perf_counter() - started
    text = score_text(ctx, text_read.reading, seed, seconds, text_read)

    started = time.perf_counter()
    null_read = rd.read(ctx.universe, book, ctx.null_page(program.name))
    seconds["read"] += time.perf_counter() - started
    atoms = score_text(ctx, null_read.reading, seed + 1, seconds)
    dealt = score_text(ctx, text_read.reading.dealt(rng), seed + 2, seconds, language=False)

    strict = (book >= 0).any(2).all(1)
    record = {
        "program": program.name,
        "cost": program.cost,
        "steps": len(program.steps),
        "settings": text_read.settings,
        "values": [round(v, 2) for v in text_read.values],
        "words_read": round(text_read.words_read, ROUND),
        "strict_settings": int(strict.sum()),
        "strict_chosen": bool(all(s >= 0 and strict[s] for s in text_read.settings)),
        "text": text.numbers,
        "atoms": atoms.numbers | {"words_read": round(null_read.words_read, ROUND)},
        "dealt": dealt.numbers,
        "mapping": None if text.solution is None else text.solution.mapping.tolist(),
        "shifts": None if text.solution is None else text.solution.shifts.tolist(),
        "seconds": {k: round(v, 3) for k, v in seconds.items()},
    }
    record["gain"] = gain_of(record)
    return record, text


def gain_of(record: dict) -> float | None:
    """C of the text over the higher of its two nulls (module); None when one of them read too little to solve."""
    values = (record["text"].get("C"), record["atoms"].get("C"), record["dealt"].get("C"))
    if any(v is None for v in values):
        return None
    return round(values[0] - max(values[1:]), ROUND)
