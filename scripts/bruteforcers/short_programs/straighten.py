"""
The straightener over a program's readings: one free substitution place -> Latin letter for the page and one setting
per paragraph, found together. The core reads under the flat model, without any language; a language enters only here,
over its output (the VM2 brief: "Teprve nad výstupem rovnák").

Why the settings are chosen here. Under the flat model a setting that can write a paragraph's words reads it fully,
and another such setting differs mostly by which sign it names for a piece: a substitution, which the straightener
absorbs. So the flat model cannot choose a setting (a plant written under 117, 130, 217 was read fully under 55, 66, 13);
only the one substitution shared by the paragraphs can. Hence: every setting read once by the flat model (cheap:
reading.all_settings), then alternately the substitution under the chosen settings and the settings under the
substitution, from a substitution solved on one paragraph alone.

Objective  the Solver's score (log2 P(Latin letters) + log2 P(place | letter), the homophones' channel) plus, per
           paragraph, the flat reading's bits for the words it could not write (the slips): a setting is not paid for
           reading less.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from box.battery import models
from box.battery import decrypt
from box.control import streams
from bruteforcers.short_programs import reading as rd

START_KICKS = 12
ROUND_KICKS = 6
ROUNDS = 4
RESTARTS = 3
FLAT_LETTER = math.log2(rd.LETTERS)
SEED = 5803


@dataclass
class Straightened:
    """The chosen setting per paragraph, the substitution, the objective, the Latin bits per letter (test C)."""

    settings: list[int]
    solution: decrypt.Solution
    reading: decrypt.Reading
    objective: float
    rounds: int


@dataclass
class Choices:
    """Per paragraph and setting (alive ones) its reading, the n-gram counts of its places, the bits of its slips."""

    settings: list[list[int]]
    words: list[list[list[decrypt.Word]]]
    counts: list[list[decrypt.Counts]]
    places: list[list[np.ndarray]]
    slips: list[np.ndarray]
    letters: list[np.ndarray]

    @classmethod
    def of(cls, by_setting: rd.AllSettings) -> Choices:
        settings, words, counts, places, slips, letters = [], [], [], [], [], []
        for p, rows in enumerate(by_setting.words):
            keep = [t for t, row in rows.items() if any(w for w in row)]
            settings.append(keep)
            words.append([rows[t] for t in keep])
            one = [decrypt.Reading([rows[t]]) for t in keep]
            counts.append([decrypt.Counts.of(r.chains(0)) for r in one])
            places.append([np.bincount([x for w in rows[t] if w for x in w], minlength=decrypt.NP).astype(float) for t in keep])
            n = np.array([r.letters() for r in one], dtype=float)
            letters.append(n)
            slips.append(np.array([by_setting.values[p][t] for t in keep]) + FLAT_LETTER * n)
        return cls(settings, words, counts, places, slips, letters)

    def alive(self) -> bool:
        return all(self.settings)

    def dealt(self, rng: np.random.Generator) -> Choices:
        """The null of the readings: in every reading its places dealt among its read words (decrypt.Reading.dealt)."""
        words = [[decrypt.Reading([row]).dealt(rng).sections[0] for row in rows] for rows in self.words]
        counts = [[decrypt.Counts.of(decrypt.Reading([row]).chains(0)) for row in rows] for rows in words]
        return Choices(self.settings, words, counts, self.places, self.slips, self.letters)

    def paragraph_scores(self, p: int, mapping: np.ndarray, latin: models.Latin) -> np.ndarray:
        """The objective of every setting of paragraph p under the substitution."""
        homophones = np.log2(np.maximum(1, np.bincount(mapping, minlength=len(models.LATIN))))
        out = np.zeros(len(self.settings[p]))
        for k, c in enumerate(self.counts[p]):
            u, cu = c.starts
            a, b, cf = c.first_pairs
            x, y, z, ct = c.triples
            out[k] = (
                latin.uni[mapping[u]] @ cu
                + latin.bi[mapping[a], mapping[b]] @ cf
                + latin.tri[mapping[x], mapping[y], mapping[z]] @ ct
                - homophones[mapping] @ self.places[p][k]
            )
        return out + self.slips[p]

    def under(self, chosen: list[int]) -> decrypt.Reading:
        return decrypt.Reading([self.words[p][k] for p, k in enumerate(chosen)])

    def choose(self, mapping: np.ndarray, latin: models.Latin) -> tuple[list[int], float]:
        chosen, total = [], 0.0
        for p in range(len(self.settings)):
            scores = self.paragraph_scores(p, mapping, latin)
            k = int(np.argmax(scores))
            chosen.append(k)
            total += float(scores[k])
        return chosen, total


def straighten(by_setting: rd.AllSettings, seed: int, restarts: int = RESTARTS, start_kicks: int = START_KICKS, round_kicks: int = ROUND_KICKS) -> Straightened | None:
    """The best of `restarts` alternations; None when some paragraph has no setting that reads a word."""
    choices = Choices.of(by_setting)
    return straighten_choices(choices, seed, restarts, start_kicks, round_kicks) if choices.alive() else None


def straighten_choices(choices: Choices, seed: int, restarts: int = RESTARTS, start_kicks: int = START_KICKS, round_kicks: int = ROUND_KICKS) -> Straightened:
    latin = models.latin()
    rng = streams.np_rng(SEED, "straighten", seed)
    best = None
    richest = int(np.argmax([float(n.max()) for n in choices.letters]))
    for restart in range(restarts):
        paragraph = (richest + restart) % len(choices.settings)
        order = np.argsort(-choices.slips[paragraph] * 0 - choices.letters[paragraph], kind="stable")
        k = int(order[min(restart, len(order) - 1)])
        mapping = solve_warm(decrypt.Reading([choices.words[paragraph][k]]), None, start_kicks, rng, latin)
        chosen, objective, rounds = None, -math.inf, 0
        for rounds in range(1, ROUNDS + 1):
            next_chosen, _ = choices.choose(mapping, latin)
            if next_chosen == chosen:
                break
            chosen = next_chosen
            mapping = solve_warm(choices.under(chosen), mapping, round_kicks, rng, latin)
        chosen, objective = choices.choose(mapping, latin)
        if best is None or objective > best.objective:
            reading = choices.under(chosen)
            solver = decrypt.Solver(reading, shifts=False, latin=latin)
            value = solver.score(mapping, np.zeros(len(reading.sections), dtype=np.int64))
            solution = decrypt.Solution(mapping, np.zeros(len(reading.sections), dtype=np.int64), value, reading.letters())
            settings = [choices.settings[p][k] for p, k in enumerate(chosen)]
            best = Straightened(settings, solution, reading, objective, rounds)
    return best


def solve_warm(reading: decrypt.Reading, mapping: np.ndarray | None, kicks: int, rng: np.random.Generator, latin: models.Latin) -> np.ndarray:
    """Coordinate ascent from the mapping (or from the frequencies), then `kicks` kicks kept when they score higher."""
    solver = decrypt.Solver(reading, shifts=False, latin=latin)
    start = solver.frequency_start() if mapping is None else mapping
    zero = np.zeros(len(reading.sections), dtype=np.int64)
    current_map, _, current = solver.ascend(start, zero, rng)
    for _ in range(kicks):
        trial = current_map.copy()
        trial[rng.choice(decrypt.NP, decrypt.KICK, replace=False)] = rng.integers(0, len(models.LATIN), decrypt.KICK)
        trial, _, value = solver.ascend(trial, zero, rng)
        if value > current:
            current_map, current = trial, value
    return current_map
