"""
The decryption scorer of a short program over a page (the cascade of box.battery, each stage with its time).

Stages   0 the flat reading (reading.read; what the program can write at all, no language), and on it the cheap stage:
         a program whose output reads too little or is obvious nonsense (RemoteFox 2 Nov 2026: "aiaiaiaiiiiiaiaaiai ... to
         ani nemá smysl porovnávat s tím jestli je to jazyk") goes no further; its record says why (`dropped`, `shape`), nothing
         leaves without one. Cuts: below every plant measured (README, "Filtr"); straighten (straighten.py):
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
from dataclasses import dataclass

import numpy as np

from box.battery import models
from box.battery import decrypt
from box.control import streams
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import ei_step
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import straighten as sg

SEED = 5802
MIN_LETTERS_READ = 50
MIN_H1 = 1.2
MIN_H2 = 1.0
MAX_TOP2 = 0.9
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
    cuts: str | None = None
    lines: list | None = None
    pages: list | None = None

    @classmethod
    def of(
        cls,
        sections: list,
        wheel: st.Wheel | None = None,
        restarts: int = sg.RESTARTS,
        ties: str = "language",
        cuts: str | None = None,
        lines: list | None = None,
        all_cuts: bool = False,
        ei: bool = False,
    ) -> Context:
        """ei: every e / i variation of every piece in the universe too, for the programs with an e / i step (ei_step)."""
        wheel = wheel or st.Wheel()
        if cuts or all_cuts:
            wheel.add_cuts()
        if ei:
            ei_step.add_variants(wheel)
        universe = rd.Universe.of(wheel)
        return cls(
            wheel,
            st.Composer(wheel),
            universe,
            sections,
            rd.page_of(universe, sections, lines=lines),
            models.languages17(),
            restarts,
            ties,
            cuts,
            lines,
        )

    def with_page(self, sections: list, cuts: str | None = None) -> Context:
        """The same wheel over other words (a plant), read whole or through the cuts of a rule."""
        return Context(
            self.wheel,
            self.composer,
            self.universe,
            sections,
            rd.page_of(self.universe, sections, lines=self.lines),
            self.languages,
            self.restarts,
            self.ties,
            cuts,
            self.lines,
        )

    def book(self, program: st.Program | ei_step.ParaProgram | ei_step.ClockProgram) -> np.ndarray:
        """
        The code book this context reads a program with; an e / i step by paragraph doubles its settings, one by another
        clock lays the varied columns beside the copy's (ei_step.clock_book).
        """
        if isinstance(program, (ei_step.ParaProgram, ei_step.ClockProgram)):
            base = self.book(program.program)
            opposite = self.book(ei_step.with_opposite(program.program)) if program.variation == "opposite" else None
            if isinstance(program, ei_step.ClockProgram):
                return ei_step.clock_book(self.wheel, program, base, opposite)
            return ei_step.para_book(self.wheel, program, base, opposite)
        return self.composer.cut_book(program, self.cuts) if self.cuts else self.composer.codebook(program)

    def reader(self, program: st.Program | ei_step.ParaProgram) -> rd.Reader:
        return rd.reader_of(program, self.cuts is not None)

    def paragraph_pages(self) -> list[rd.Page]:
        """One page per paragraph, built once."""
        if self.pages is None:
            self.pages = [
                rd.page_of(self.universe, [words], lines=[lines])
                for words, lines in zip(self.page.words, self.page.lines)
            ]
        return self.pages


@dataclass
class Stage:
    """One page under the program: the straightened reading and the numbers of its record."""

    got: sg.Straightened | None
    numbers: dict


def output_shape(reading: decrypt.Reading) -> dict:
    """
    The shape of what a program writes, before any language: over the places of the read words (a word not read breaks
    the run) the entropy per letter `h1`, the entropy of a letter given the one before `h2`, the share of the two
    commonest places `top2`, the share of letters repeating the letter two before `again2` (aiaiai, iiiii).
    """
    chains = [chain for s in range(len(reading.sections)) for chain in reading.chains(s)]
    if not chains:
        return {"letters": 0, "h1": 0.0, "h2": 0.0, "top2": 1.0, "again2": 1.0}

    counts = np.bincount(np.concatenate(chains), minlength=decrypt.NP).astype(float)
    pairs = np.zeros((decrypt.NP, decrypt.NP))
    again = two_back = 0
    for chain in chains:
        np.add.at(pairs, (chain[:-1], chain[1:]), 1)
        again += int((chain[2:] == chain[:-2]).sum())
        two_back += max(0, len(chain) - 2)
    return {
        "letters": int(counts.sum()),
        "h1": round(entropy(counts), ROUND),
        "h2": round(entropy(pairs.reshape(-1)) - entropy(pairs.sum(1)), ROUND),
        "top2": round(float(np.sort(counts)[-2:].sum() / counts.sum()), ROUND),
        "again2": round(again / max(1, two_back), ROUND),
    }


def why_dropped(shape: dict) -> str | None:
    """Why a program's output needs no language to be thrown away: `reads_too_little`, `degenerate`, or None."""
    if shape["letters"] < MIN_LETTERS_READ:
        return "reads_too_little"
    if shape["h1"] < MIN_H1 or shape["h2"] < MIN_H2 or shape["top2"] > MAX_TOP2:
        return "degenerate"
    return None


def entropy(counts: np.ndarray) -> float:
    shares = counts[counts > 0] / counts.sum() if counts.sum() else np.ones(1)
    return float(-(shares * np.log2(shares)).sum())


def score_page(
    ctx: Context, book: np.ndarray, page: rd.Page, seed: int, seconds: dict, reader: rd.Reader | None = None
) -> Stage:
    """Straighten the page, then the stages over its reading."""
    started = time.perf_counter()
    got = sg.straighten(ctx.universe, book, page, seed, restarts=ctx.restarts, ties=ctx.ties, reader=reader)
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
    book = ctx.book(program) if book is None else book
    reader = ctx.reader(program)
    seconds: dict = {}
    seed = streams.seed_of(SEED, "straighten", program.name)
    rng = streams.rng(SEED, "nulls", program.name)

    started = time.perf_counter()
    shape = output_shape(flat_reading(ctx, book, program, reader))
    seconds["shape"] = time.perf_counter() - started
    dropped = why_dropped(shape)
    if dropped is not None:
        return dropped_record(program, book, shape, dropped, seconds), Stage(None, {})

    text = score_page(ctx, book, ctx.page, seed, seconds, reader)
    atoms = score_page(
        ctx,
        book,
        rd.page_of(ctx.universe, [rd.dealt_words(s, rng) for s in ctx.sections], lines=ctx.lines),
        seed + 1,
        seconds,
        reader,
    )
    record = {
        "program": program.name,
        "cost": program.cost,
        "steps": len(program.steps),
        "strict_settings": int((book >= 0).any(2).all(1).sum()),
        "dropped": None,
        "shape": shape,
        "text": text.numbers,
        "atoms": atoms.numbers,
        "dealt": {"V": None, "C": None},
        "words": {"V": None, "C": None},
        "mapping": None,
        "seconds": seconds,
    }
    if text.got is not None:
        dealt_page = rd.page_of(ctx.universe, rd.dealt_pieces(ctx.sections, text.got.read.pieces, rng), lines=ctx.lines)
        dealt = score_page(ctx, book, dealt_page, seed + 2, seconds, reader)
        record["dealt"] = dealt.numbers
        words_page = rd.page_of(
            ctx.universe, rd.dealt_read_words(ctx.sections, text.got.read.pieces, rng), lines=ctx.lines
        )
        record["words"] = score_page(ctx, book, words_page, seed + 3, seconds, reader).numbers
        record["mapping"] = text.got.solution.mapping.tolist()
        record["qo"] = qo_repeats(ctx.sections, text.got.read)
        record["strict_chosen"] = bool(all(s >= 0 and (book[s] >= 0).any(1).all() for s in text.got.settings))
    record["seconds"] = {k: round(v, 2) for k, v in seconds.items()}
    record |= gains_of(record)
    return record, text


def flat_reading(ctx: Context, book: np.ndarray, program: st.Program, reader: rd.Reader) -> rd.decrypt.Reading:
    """What the cheap stage looks at: the flat reading, per paragraph under the setting that reads the most words."""
    if reader.walk is None and not reader.cuts:
        return rd.read(ctx.universe, book, ctx.page).reading
    tables = sg.Tables.of(ctx.universe, book, ctx.page, reader)
    sections = [
        tables.flat[k][leading[0]].reading.sections[0] for k, leading in enumerate(tables.candidates) if leading
    ]
    return rd.decrypt.Reading(sections or [[]])


def word_starts_with_q(word: list) -> bool:
    return any(option[0][:1] == ("q",) for chain in word for option in chain[0])


def qo_repeats(sections: list, read: rd.Read) -> dict:
    """
    RemoteFox 3 Nov 2026: `q` stands once on the wheel (qokar), so "buď teda při tom textu musí často za sebou padnout ten
    samý výstup nebo je naše teorie ... blbě". A fact beside the output, no filter: the words on q- of the page and of
    them read; which letters and how many different places of the wheel they wanted; the longest run of q- words next to
    each other; the share of consecutive q- words (of those read) on the same letter.
    """
    letters: list[int] = []
    words = read_words = run = longest = 0
    for section, row in zip(sections, read.reading.sections):
        run = 0
        for word, places in zip(section, row):
            if not word_starts_with_q(word):
                run = 0
                continue
            words += 1
            run += 1
            longest = max(longest, run)
            if places:
                read_words += 1
                letters.append(int(places[0]))
    same = sum(a == b for a, b in zip(letters, letters[1:]))
    return {
        "words": words,
        "read": read_words,
        "letters": sorted(set(letters)),
        "longest_run_next_to_each_other": longest,
        "same_letter_as_previous": round(same / max(1, len(letters) - 1), 3),
    }


def dropped_record(program: st.Program, book: np.ndarray, shape: dict, dropped: str, seconds: dict) -> dict:
    """The record of a program the cheap stage stopped: the same fields, nothing scored."""
    empty = {"letters": shape["letters"], "V": None, "C": None}
    record = {
        "program": program.name,
        "cost": program.cost,
        "steps": len(program.steps),
        "strict_settings": int((book >= 0).any(2).all(1).sum()),
        "dropped": dropped,
        "shape": shape,
        "text": dict(empty),
        "atoms": dict(empty),
        "dealt": {"V": None, "C": None},
        "words": {"V": None, "C": None},
        "mapping": None,
        "seconds": {k: round(v, 2) for k, v in seconds.items()},
    }
    return record | gains_of(record)


def gains_of(record: dict) -> dict:
    """gain_order, gain_words and the per-letter gains of the module; None where a page read too little to straighten."""
    text, dealt, atoms, words = record["text"], record["dealt"], record["atoms"], record["words"]
    return {
        "gain_words": None if text["V"] is None or words["V"] is None else round(text["V"] - words["V"], 2),
        "gain_order": None if text["V"] is None or dealt["V"] is None else round(text["V"] - dealt["V"], 2),
        "gain_c_dealt": None if text["C"] is None or dealt["C"] is None else round(text["C"] - dealt["C"], ROUND),
        "gain_c_atoms": None if text["C"] is None or atoms["C"] is None else round(text["C"] - atoms["C"], ROUND),
    }
