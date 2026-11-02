"""
The decryption scorer of a short program over a page (the cascade of box.battery, each stage with its time).

Stages   0 the flat reading (reading.read; what the program can write at all, no language); straighten (straighten.py):
         substitution, settings and reading together; C its Latin bits per letter and V the path's bits over the whole
         page; A the 27 period languages in the 17 classes (a reference, the alphabet laid from a start outside the
         search); d1 isomorphs; d2 alphagrams; E the split into Latin forms.
Nulls    by the same code, the same program. `dealt`: the pieces it read dealt among the words it read
         (reading.dealt_pieces): the same fit to the wheel and the same letters, only the order gone. `atoms`: the
         paragraph's atoms dealt among its words (reading.dealt_words): also the fit gone. `words`: the words it read,
         whole, dealt among the places of its read words (reading.dealt_read_words): only what runs across words gone.
Gains    gain_order = V - V(dealt), bits over the page, the main one: zero when the program's words are in no language's
         order however many of them it reads, and growing with how much text it reads as language. A gain per letter
         alone is not enough: a wrong program that reads a sign here and there keeps a stretch of the true stream
         (q1+below+sign on a plant of q1+next2+thread4: +0.79 bits a letter over the atoms null, 0.12 letters back).
         gain_words = V - V(words): the manuscript's words have a rigid inner order, which `dealt` destroys and a free
         substitution likes, so on f58r gain_order grows with the letters read whatever the program (q1+below+sign, not
         Latin to the eye: +548 bits over `dealt`, +2 bits over `words`). A candidate needs both. gain_c_atoms = C -
         C(atoms) beside them. The nulls are drawn from the program's name, so a job moved to
         another machine repeats them.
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
from bruteforcers.short_programs import straighten as sg

SEED = 5802
MIN_LETTERS_READ = 50
ROUND = 4


@dataclass
class Context:
    """What every program of a run shares: the wheel, the composer, the universe, the page's words and lattice."""

    wheel: st.Wheel
    composer: st.Composer
    universe: rd.Universe
    sections: list
    page: rd.Page
    languages: models.Languages17
    restarts: int = sg.RESTARTS
    ties: str = "language"

    @classmethod
    def of(cls, sections: list, wheel: st.Wheel | None = None, restarts: int = sg.RESTARTS, ties: str = "language") -> Context:
        wheel = wheel or st.Wheel()
        universe = rd.Universe.of(wheel)
        return cls(wheel, st.Composer(wheel), universe, sections, rd.page_of(universe, sections), models.languages17(), restarts, ties)

    def with_page(self, sections: list) -> Context:
        """The same wheel over other words (a plant)."""
        return Context(self.wheel, self.composer, self.universe, sections, rd.page_of(self.universe, sections), self.languages, self.restarts, self.ties)


@dataclass
class Stage:
    """One page under the program: the straightened reading and the numbers of its record."""

    got: sg.Straightened | None
    numbers: dict


def score_page(ctx: Context, book: np.ndarray, page: rd.Page, seed: int, seconds: dict) -> Stage:
    """Straighten the page, then the stages over its reading."""
    started = time.perf_counter()
    got = sg.straighten(ctx.universe, book, page, seed, restarts=ctx.restarts, ties=ctx.ties)
    seconds["straighten"] = seconds.get("straighten", 0.0) + time.perf_counter() - started
    if got is None or got.reading.letters() < MIN_LETTERS_READ:
        return Stage(None, {"letters": 0 if got is None else got.reading.letters(), "V": None, "C": None})

    reading = got.reading
    started = time.perf_counter()
    numbers = {
        "letters": reading.letters(),
        "words_read": round(got.read.words_read, ROUND),
        "settings": got.settings,
        "V": round(got.value, 2),
        "C": round(got.solution.per_letter, ROUND),
        "A": np.round(decrypt.languages(reading, "trigram", ctx.languages)[0].sum(0), 2).tolist(),
        "d1": round(decrypt.d1_isomorphs(reading)[0], ROUND),
        "d2": round(decrypt.d2_alphagrams(reading, got.solution), ROUND),
        "E": round(decrypt.segment(got.solution, reading).covered, ROUND),
    }
    seconds["battery"] = seconds.get("battery", 0.0) + time.perf_counter() - started
    return Stage(got, numbers)


def score_program(ctx: Context, program: st.Program, book: np.ndarray | None = None) -> tuple[dict, Stage]:
    """A program over the page and its two nulls: the record of a job, and the Stage of the text (not in the record)."""
    book = ctx.composer.codebook(program) if book is None else book
    seconds: dict = {}
    seed = streams.seed_of(SEED, "straighten", program.name)
    rng = streams.rng(SEED, "nulls", program.name)

    text = score_page(ctx, book, ctx.page, seed, seconds)
    atoms = score_page(ctx, book, rd.page_of(ctx.universe, [rd.dealt_words(s, rng) for s in ctx.sections]), seed + 1, seconds)
    record = {
        "program": program.name,
        "cost": program.cost,
        "steps": len(program.steps),
        "strict_settings": int((book >= 0).any(2).all(1).sum()),
        "text": text.numbers,
        "atoms": atoms.numbers,
        "dealt": {"V": None, "C": None},
        "words": {"V": None, "C": None},
        "mapping": None,
        "seconds": seconds,
    }
    if text.got is not None:
        dealt_page = rd.page_of(ctx.universe, rd.dealt_pieces(ctx.sections, text.got.read.pieces, rng))
        dealt = score_page(ctx, book, dealt_page, seed + 2, seconds)
        record["dealt"] = dealt.numbers
        words_page = rd.page_of(ctx.universe, rd.dealt_read_words(ctx.sections, text.got.read.pieces, rng))
        record["words"] = score_page(ctx, book, words_page, seed + 3, seconds).numbers
        record["mapping"] = text.got.solution.mapping.tolist()
        record["strict_chosen"] = bool(all(s >= 0 and (book[s] >= 0).any(1).all() for s in text.got.settings))
    record["seconds"] = {k: round(v, 2) for k, v in seconds.items()}
    record |= gains_of(record)
    return record, text


def gains_of(record: dict) -> dict:
    """gain_order, gain_words and the per-letter gains of the module; None where a page read too little to straighten."""
    text, dealt, atoms, words = record["text"], record["dealt"], record["atoms"], record["words"]
    return {
        "gain_words": None if text["V"] is None or words["V"] is None else round(text["V"] - words["V"], 2),
        "gain_order": None if text["V"] is None or dealt["V"] is None else round(text["V"] - dealt["V"], 2),
        "gain_c_dealt": None if text["C"] is None or dealt["C"] is None else round(text["C"] - dealt["C"], ROUND),
        "gain_c_atoms": None if text["C"] is None or atoms["C"] is None else round(text["C"] - atoms["C"], ROUND),
    }
