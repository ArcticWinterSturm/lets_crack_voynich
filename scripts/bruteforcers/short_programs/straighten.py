"""
The straightener over a program: one free substitution place -> Latin letter for the page, one setting per paragraph,
and the reading itself. The search stays without an alphabet: any language comes through a substitution found from the
program's own output, never from an order of the alphabet laid on the row (the VM2 brief: "Teprve nad výstupem rovnák").

What is known about the problem (measured on plants, README "Unittest"):
- Under the flat model a setting that can write a paragraph's words reads it fully, and another such setting differs
  mostly by which sign it names for a piece: a substitution. So the flat model only narrows the settings
  (Tables: per paragraph the tables with the fewest words not read, the true one among the first CANDIDATES); only the
  substitution shared by the paragraphs chooses.
- Where several signs write one piece any one reading is arbitrary and a substitution fitted to it keeps that (the
  former alternation read -> solve: 0.35 to 0.98 up to duplicates by the start). So the key is searched over the pieces
  with the ties summed (pieces.py), and read only at the end. The best path overfits as well: a false key outscores the
  true one on the Viterbi reading; the sum over paths (exact) is what decides.

Stages   1  per paragraph in turn, per its leading tables: a key from that paragraph alone (pairs, then triples), the
            best table of every paragraph under it, ascent over all of them: which settings, which starts.
         2  under the best two sets of settings: restarts over the whole text from the places' frequencies, stopped when
            the same optimum comes twice: more starts.
         3  annealing K chains on exact() in rounds, the settings chosen again by exact() after each.
         All of it in ATTEMPTS independent runs, the best by exact(): a run that settled on false settings (the worst
         start of a plant, 0.48 against 0.99) loses on exact() to the one that did not.
         The Viterbi reading under the key and settings comes last, with its path's bits (`value`, the same measure as
         before, what the gains of scoring.py subtract); `fit` is what the search chose by.
ties     "language": the reading under the key's Latin; "order" keeps the flat reading of the letters (Ot. 7's first
         answer, a parameter).
Input any  no trigrams and no exact() (the sum over 68 places cubed per table): the key by pairs() alone, no power is
           claimed for it.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass

import numpy as np

from box.battery import models
from box.battery import decrypt
from box.control import streams
from bruteforcers.short_programs import pieces as pc
from bruteforcers.short_programs import reading as rd

CANDIDATES = 16
LEADING_TABLES = 3
RESTARTS = 6
WHOLE = 3
PARAGRAPH_KICKS = 4
WHOLE_KICKS = 2
SPREAD = 0.35
CHAIN_SPREAD = 0.5
CHAINS = 16
STEPS = 1200
HOT = 25.0
COLD = 1.5
ROUNDS = 3
ATTEMPTS = 2
QUICK = {"restarts": 3, "whole": 2, "chains": 8, "steps": 300, "attempts": 1}
SEED = 5803
TIES = ("language", "order")


def straighten(
    universe: rd.Universe,
    book: np.ndarray,
    page: rd.Page,
    seed: int,
    restarts: int = RESTARTS,
    whole: int = WHOLE,
    chains: int = CHAINS,
    steps: int = STEPS,
    attempts: int = ATTEMPTS,
    ties: str = "language",
    reader: rd.Reader | None = None,
    tables: Tables | None = None,
) -> Straightened | None:
    """
    The stages of the module; None when no setting reads a letter of the page.

    Raises:
        ValueError: An unknown ties.
    """
    if ties not in TIES:
        raise ValueError(f"ties is one of {TIES}, not {ties!r}")

    latin = models.latin()
    tables = tables or Tables.of(universe, book, page, reader)
    if not tables.letters():
        return None

    objective = pc.Objective(latin)
    score = objective.triples if tables.trigrams else objective.pairs
    rng = streams.np_rng(SEED, "straighten", seed)
    best = None
    for _ in range(attempts):
        found = settings_from_paragraphs(tables, objective, score, restarts, latin, rng)
        found += keys_over_the_whole_text(tables, objective, score, found, whole, latin, rng)
        got = max(found, key=lambda row: row[0])
        if tables.trigrams:
            got = anneal_over_settings(tables, objective, found, chains, steps, latin, rng)
        if best is None or got[0] > best[0]:
            best = got
    fit, key, chosen = best
    done = tables.read(key, chosen, latin, ties)
    return Straightened(done, solution_of(done.reading, key, latin), done.value, fit)


def settings_from_paragraphs(
    tables: Tables, objective: pc.Objective, score, restarts: int, latin: models.Latin, rng: np.random.Generator
) -> list[tuple[float, np.ndarray, list[int]]]:
    """Stage 1: (fit, key, settings) from a key found on one paragraph under one of its leading tables."""
    found = []
    by_richness = tables.by_richness()
    for restart in range(restarts):
        paragraph = by_richness[restart % len(by_richness)]
        leading = tables.candidates[paragraph][:LEADING_TABLES]
        stream = [tables.stream(paragraph, leading[(restart // len(by_richness)) % len(leading)])]
        key = pc.frequency_start(stream, latin, rng, SPREAD)
        key, _ = pc.search(objective.pairs, key, stream, PARAGRAPH_KICKS, rng)
        key, _ = pc.ascend(score, key, stream, rng)
        chosen = tables.choose(score, key)
        key, fit = pc.ascend(score, key, tables.streams(chosen), rng)
        found.append((fit, key, chosen))
    return found


def keys_over_the_whole_text(
    tables: Tables,
    objective: pc.Objective,
    score,
    found: list,
    whole: int,
    latin: models.Latin,
    rng: np.random.Generator,
) -> list[tuple[float, np.ndarray, list[int]]]:
    """Stage 2: restarts under the best two sets of settings of stage 1, each until an optimum comes twice."""
    sets: list[list[int]] = []
    for _, _, chosen in sorted(found, key=lambda row: -row[0]):
        if chosen not in sets:
            sets.append(chosen)
    out = []
    for chosen in sets[:2]:
        text = tables.streams(chosen)
        seen: set[float] = set()
        for _ in range(whole):
            key = pc.frequency_start(text, latin, rng, SPREAD)
            key, _ = pc.search(objective.pairs, key, text, WHOLE_KICKS, rng)
            key, fit = pc.ascend(score, key, text, rng)
            out.append((fit, key, chosen))
            if round(fit, 3) in seen:
                break
            seen.add(round(fit, 3))
    return out


def anneal_over_settings(
    tables: Tables,
    objective: pc.Objective,
    found: list,
    chains: int,
    steps: int,
    latin: models.Latin,
    rng: np.random.Generator,
) -> tuple[float, np.ndarray, list[int]]:
    """Stage 3: half the chains from the best keys under the best settings, the others from the frequencies."""
    chosen = max(found, key=lambda row: row[0])[2]
    text = tables.streams(chosen)
    ranked = sorted((row for row in found if row[2] == chosen), key=lambda row: -row[0])
    starts = [row[1] for row in ranked[: chains // 2]]
    while len(starts) < chains:
        starts.append(pc.frequency_start(text, latin, rng, CHAIN_SPREAD))
    keys = np.stack(starts)
    ladder = np.geomspace(HOT, COLD, ROUNDS + 1)
    for hot, cold in itertools.pairwise(ladder):
        keys, values = pc.anneal(objective.exact, keys, text, steps // ROUNDS, hot, cold, rng)
        tables.reread(keys[int(np.argmax(values))], latin)
        chosen = tables.choose(objective.exact, keys[int(np.argmax(values))])
        text = tables.streams(chosen)
    values = objective.exact(keys, text)
    key, fit = pc.ascend(objective.exact, keys[int(np.argmax(values))], text, rng)
    return fit, key, chosen


def read_under(
    universe: rd.Universe,
    book: np.ndarray,
    page: rd.Page,
    mapping: np.ndarray,
    settings: list[int],
    latin: models.Latin,
    ties: str,
    reader: rd.Reader | None = None,
    tolerance: rd.lattices.Errors | None = None,
) -> rd.Read:
    """
    The page read again under a substitution and the settings the search chose (Straightened.settings, a record's
    text.settings). The settings are not chosen again under the final key: the search chose them under an earlier one
    (and, for walks and cuts, on streams read again), and the objective under the final key may prefer other tables
    with fewer bits on the path (wave 1, any+next2+below+opposite+wprev2: -6917.27 chosen again, -6596.43 the job's).
    tolerance: read with the scribe's slips (the second stage, tolerance.py); None reads exactly.

    Raises:
        ValueError: A paragraph whose setting read nothing (-1): which table the search chose there is not known.
    """
    if any(s < 0 for s in settings):
        raise ValueError(f"settings {settings}: a paragraph read nothing, its table is not known")
    tables = Tables.of(universe, book, page, reader, tolerance, list(settings))
    return tables.read(mapping, list(settings), latin, ties)


def model_of(mapping: np.ndarray, latin: models.Latin) -> rd.FlatModel:
    """The Latin of the battery seen on the places: letters through the substitution, the homophones' channel 1/n."""
    channel = np.log2(np.maximum(1, np.bincount(mapping, minlength=len(models.LATIN))))[mapping]
    return rd.FlatModel(latin.uni[mapping] - channel, latin.bi[mapping][:, mapping] - channel[None, :])


def solution_of(reading: decrypt.Reading, mapping: np.ndarray, latin: models.Latin) -> decrypt.Solution:
    zero = np.zeros(len(reading.sections), dtype=np.int64)
    value = decrypt.Solver(reading, shifts=False, latin=latin).score(mapping, zero)
    return decrypt.Solution(mapping, zero, value, reading.letters())


@dataclass
class Straightened:
    """The page read under the substitution's model, the substitution as a Solution (test C), path bits, the fit."""

    read: rd.Read
    solution: decrypt.Solution
    value: float
    fit: float

    @property
    def settings(self) -> list[int]:
        return self.read.settings

    @property
    def reading(self) -> decrypt.Reading:
        return self.read.reading


class Tables:
    """
    A book's distinct tables per paragraph: each paragraph's page, its flat readings, the candidates among them. Every
    distinct table is read: under a walk the union of the quarters writes nearly every word under most settings, so a
    bound by coverage would drop the true one (measured on the first walk plant).
    """

    def __init__(
        self,
        universe: rd.Universe,
        book: np.ndarray,
        page: rd.Page,
        reader: rd.Reader | None = None,
        tolerance: rd.lattices.Errors | None = None,
        settings: list[int] | None = None,
    ) -> None:
        """
        tolerance: the paragraphs' pages read with the scribe's slips (reading.page_of). settings: only these are read
        flat (a reading under settings already chosen, read_under), not every distinct table.
        """
        self.universe = universe
        self.book = book
        self.reader = reader or rd.Reader(shares=book.shape[2] > 1)
        self.trigrams = not self.reader.shares
        self.pages = [
            rd.page_of(universe, [section], lines=[lines], tolerance=tolerance)
            for section, lines in zip(page.words, page.lines)
        ]
        self.flat: list[dict[int, rd.Read]] = []
        self.candidates: list[list[int]] = []
        self.cache: dict[tuple[int, int], pc.Stream] = {}
        distinct: dict[bytes, int] = {}
        for setting in np.flatnonzero((book >= 0).any((1, 2))).tolist():
            distinct.setdefault(book[setting].tobytes(), setting)
        settings = list(distinct.values()) if settings is None else sorted(set(settings))
        for one in self.pages:
            reads = {setting: self.read_one(setting, one) for setting in settings}
            self.flat.append(reads)
            ranked = sorted(
                reads, key=lambda s: (sum(w is None for w in reads[s].reading.sections[0]), -reads[s].value, s)
            )
            self.candidates.append(ranked[:CANDIDATES])

    @classmethod
    def of(
        cls,
        universe: rd.Universe,
        book: np.ndarray,
        page: rd.Page,
        reader: rd.Reader | None = None,
        tolerance: rd.lattices.Errors | None = None,
        settings: list[int] | None = None,
    ) -> Tables:
        return cls(universe, book, page, reader, tolerance, settings)

    def read_one(self, setting: int, one: rd.Page) -> rd.Read:
        return rd.read(
            self.universe, self.book[setting : setting + 1], one, walk=self.reader.walk, packed=self.reader.cuts
        )

    def letters(self) -> int:
        return sum(reads[leading[0]].letters for reads, leading in zip(self.flat, self.candidates) if leading)

    def by_richness(self) -> list[int]:
        """The paragraphs by the letters of their best flat reading."""
        letters = [self.flat[k][c[0]].letters for k, c in enumerate(self.candidates)]
        return np.argsort(letters)[::-1].tolist()

    def stream(self, paragraph: int, setting: int) -> pc.Stream:
        key = (paragraph, setting)
        if key not in self.cache:
            flat = self.flat[paragraph][setting]
            self.cache[key] = pc.Stream.of(
                self.universe,
                self.book[setting],
                flat.pieces[0],
                self.trigrams,
                flat.turns[0] if flat.turns else None,
                self.reader.walk,
                self.reader.shares,
            )
        return self.cache[key]

    def streams(self, chosen: list[int]) -> list[pc.Stream]:
        return [self.stream(k, setting) for k, setting in enumerate(chosen)]

    def choose(self, score, key: np.ndarray) -> list[int]:
        """Per paragraph the candidate table that fits the key best."""
        out = []
        for k, candidates in enumerate(self.candidates):
            values = [float(score(key[None], [self.stream(k, setting)])[0]) for setting in candidates]
            out.append(candidates[int(np.argmax(values))])
        return out

    def reread(self, key: np.ndarray, latin: models.Latin) -> None:
        """
        Where a word splits into pieces and which quarter a letter stood on, read again under a key: the flat reading
        only knows the fewest pieces. Nothing to do for whole items in a fixed quarter (one split almost always, and the
        flat reading is what they were measured on).
        """
        if self.reader.walk is None and not self.reader.cuts:
            return
        model = model_of(key, latin)
        self.cache.clear()
        for k, one in enumerate(self.pages):
            under = one.under(model)
            for setting in self.candidates[k]:
                self.flat[k][setting] = self.read_one(setting, under)

    def read(self, key: np.ndarray, chosen: list[int], latin: models.Latin, ties: str) -> rd.Read:
        """The Viterbi reading of every paragraph under its setting; ties "order": the flat reading of the letters."""
        model = model_of(key, latin)
        sections, settings, values, shown, turns = [], [], [], [], []
        for k, (one, setting) in enumerate(zip(self.pages, chosen)):
            got = self.read_one(setting, one.under(model))
            text = self.flat[k][setting] if ties == "order" else got
            sections.append(text.reading.sections[0])
            settings.append(setting if got.settings[0] >= 0 else -1)
            values.append(got.values[0])
            shown.append(text.pieces[0])
            turns.append(text.turns[0] if text.turns else None)
        return rd.Read(decrypt.Reading(sections), settings, values, shown, turns)


def path_sum(tables: Tables, key: np.ndarray, chosen: list[int], latin: models.Latin) -> float:
    """
    log2 P(page | key, settings, program) over EVERY path, splits of words and quarters included, in the bigram model:
    the machine's forward pass. The number that says how much a key is worth once a word may be read many ways.
    """
    model = model_of(key, latin)
    total = 0.0
    for setting, one in zip(chosen, tables.pages):
        total += rd.read_sum(tables.universe, tables.book[setting : setting + 1], one.under(model), tables.reader)
    return total
