"""
The straightener over a program: one free substitution place -> Latin letter for the page, one setting per paragraph,
and the reading itself, found together by alternating. The search stays without an alphabet: the core first reads under
the flat model, and any language after that comes from a substitution learned from the program's own output, never
from an order of the alphabet laid on the row (the VM2 brief: "Teprve nad výstupem rovnák").

Why it has to alternate (measured on plants, README "Brána"):
- Under the flat model a setting that can write a paragraph's words reads it fully, and another such setting differs
  mostly by which sign it names for a piece: a substitution, which the straightener absorbs. So the flat model cannot
  choose a setting (a plant written under 117, 130, 217 was read fully under 55, 66, 13); only the substitution shared
  by the paragraphs can.
- Where several signs write one piece under a setting, the flat model leaves the choice to the order of the letters,
  and that wrong choice breaks the objective itself: the true key scored below the found one (-4.05 against -3.82 bits
  a letter on a synthetic book with 3 collisions a setting), no search can repair that. The choice belongs to the
  language.

Rounds     substitution -> the core reads the page again under the Latin model seen through it, the setting a free state
           of the Viterbi (reading.Page.under) -> substitution from that reading, warm, with a few kicks. From a
           substitution solved on one paragraph under its flat reading; `restarts` such starts, the best by the path's
           value. ties "order" (Ot. 7's first answer, a parameter) keeps the flat reading of the letters and lets the
           model choose only the settings.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from box.battery import models
from box.battery import decrypt
from box.control import streams
from bruteforcers.short_programs import reading as rd

START_KICKS = 24
ROUND_KICKS = 12
ROUNDS = 6
RESTARTS = 6
QUICK = {"restarts": 3, "start_kicks": 12, "round_kicks": 6, "rounds": 4}
SEED = 5803
TIES = ("language", "order")


@dataclass
class Straightened:
    """The read page under the model of the substitution, the substitution as a Solution (test C), the path's bits, rounds."""

    read: rd.Read
    solution: decrypt.Solution
    value: float
    rounds: int

    @property
    def settings(self) -> list[int]:
        return self.read.settings

    @property
    def reading(self) -> decrypt.Reading:
        return self.read.reading


def model_of(mapping: np.ndarray, latin: models.Latin) -> rd.FlatModel:
    """The Latin of the battery seen on the places: letters through the substitution, the homophones' channel 1/n."""
    channel = np.log2(np.maximum(1, np.bincount(mapping, minlength=len(models.LATIN))))[mapping]
    return rd.FlatModel(latin.uni[mapping] - channel, latin.bi[mapping][:, mapping] - channel[None, :])


def straighten(
    universe: rd.Universe,
    book: np.ndarray,
    page: rd.Page,
    seed: int,
    restarts: int = RESTARTS,
    start_kicks: int = START_KICKS,
    round_kicks: int = ROUND_KICKS,
    rounds: int = ROUNDS,
    ties: str = "language",
) -> Straightened | None:
    """
    The best of `restarts` alternations; None when the flat reading reads no letter of the page.

    Raises:
        ValueError: An unknown ties.
    """
    if ties not in TIES:
        raise ValueError(f"ties is one of {TIES}, not {ties!r}")

    latin = models.latin()
    rng = streams.np_rng(SEED, "straighten", seed)
    flat = rd.read(universe, book, page)
    letters = [sum(len(w) for w in section if w) for section in flat.reading.sections]
    if not sum(letters):
        return None

    best = None
    by_richness = np.argsort(letters)[::-1].tolist()
    for restart in range(restarts):
        start = decrypt.Reading([flat.reading.sections[by_richness[restart % len(by_richness)]]])
        mapping = solve_warm(start, None, start_kicks, rng, latin)
        done = None
        seen = None
        for count in range(1, rounds + 1):
            done = read_under(universe, book, page, mapping, latin, ties, flat)
            key = (done.settings, done.reading.sections)
            if key == seen:
                break
            seen = key
            mapping = solve_warm(done.reading, mapping, round_kicks, rng, latin)
        done = read_under(universe, book, page, mapping, latin, ties, flat)
        if best is None or done.value > best.value:
            best = Straightened(done, solution_of(done.reading, mapping, latin), done.value, count)
    return best


def read_under(universe: rd.Universe, book: np.ndarray, page: rd.Page, mapping: np.ndarray, latin: models.Latin, ties: str, flat: rd.Read) -> rd.Read:
    """The page under the substitution's model: every setting free; ties "order": the letters as the flat model takes them."""
    got = rd.read(universe, book, page.under(model_of(mapping, latin)))
    if ties == "language":
        return got
    words = [rd.read(universe, book[t : t + 1], page).reading.sections[p] if t >= 0 else got.reading.sections[p] for p, t in enumerate(got.settings)]
    return rd.Read(decrypt.Reading(words), got.settings, got.values, got.pieces)


def solution_of(reading: decrypt.Reading, mapping: np.ndarray, latin: models.Latin) -> decrypt.Solution:
    zero = np.zeros(len(reading.sections), dtype=np.int64)
    value = decrypt.Solver(reading, shifts=False, latin=latin).score(mapping, zero)
    return decrypt.Solution(mapping, zero, value, reading.letters())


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
