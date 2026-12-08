"""
The readers of 5 and 7 Dec 2026 (homofon, anchor and shift, section setting, anchor over words) run as they are, with
the search of the key exchanged: the search they were registered with (a start of 6 bits) or the staged search with
a hot start of box.battery.many_to_one_groups (fact I431). Shared by staged_sample.py, staged_gate.py and the tests.

Exchange  searching(kind, seed) puts another function under the names many_to_one.search and additive_key.search
          for the time of a `with` block, so every reader, plant, null and battery call of the old modules runs
          unchanged and only the search differs. The files of the old searches are not touched.
            old     the functions as they are (seed 1 is then the finished run to the last digit)
            staged  many_to_one: many_to_one_groups.staged_search over the same chains, one group, the caller's
                    budget made hot (start HOT bits, end COLD, three times the temperatures; restarts, moves and
                    kicks as the caller gave them, so a quick search stays quick). additive_key: its three stages
                    from its own public functions (fitted, Stream.climb, the kicks of its search), the first stage,
                    free letters of the classes, by the same staged search (pair_common.wheel_search of I430 with
                    one group).
            direct  additive_key: no free letters at all; the additive key itself annealed from a random key,
                    from HOT bits down to COLD (Stream.climb), then the ascent and the kicks, the best of the
                    budget's restarts by the score. For a stream whose classes are seen once or twice (a short
                    stretch), where free letters of the classes say nothing. many_to_one: as staged.
Seeds     seed 1 searches with the generator the reader hands over; seed n > 1 with a generator seeded by one draw
          of it and n, so the text, the plant and the draws of a null stay the same and only the search differs.
Record    every search called from a reader is kept (stream, found key) while the block runs: the score of the
          planted key over the same stream is counted from it.
Planted   planted_score(): per symbol (class of words) of a recorded stream the letter most of its words were
          written as, and the score of that key by the stream's own formula. A found key that scores UNDER it was
          not found by the search (the text holds it); a found key that scores above it is a limit of the text or of
          the score, no search would return the planted one. Scores are bits per letter of the learning part,
          language + channel of homophones WITHOUT the constant sum n log2 n of the class counts (the same text
          under two tables of a reader then has comparable scores).
"""

from __future__ import annotations

import contextlib
import dataclasses
from dataclasses import dataclass
from collections.abc import Iterator

import numpy as np

from box.battery import many_to_one
from box.battery import additive_key
from box.battery import many_to_one_groups
from box.plaintext import folded17

LETTERS = folded17.SIZE
HOT = 300.0
COLD = 0.1
HEATS_TIMES = 3
STAGED = many_to_one_groups.Staged(top=80, warm=10.0, heats=100, runs=2)
KINDS = ("old", "staged", "direct")
OLD_FREE = many_to_one.search
OLD_ADDITIVE = additive_key.search


@dataclass
class Searched:
    """One search a reader called: its stream and what was found."""

    stream: many_to_one.Stream | additive_key.Stream
    found: many_to_one.Found | additive_key.Found


@dataclass
class Mode:
    kind: str = "old"
    seed: int = 1
    record: list[Searched] = dataclasses.field(default_factory=list)


MODE = Mode()


@contextlib.contextmanager
def searching(kind: str, seed: int = 1) -> Iterator[list[Searched]]:
    """
    The searches of every reader exchanged inside the block (module, Exchange); gives the record of the searches.

    Raises:
        ValueError: Another kind.
    """
    if kind not in KINDS:
        raise ValueError(f"search {kind!r}, expected one of {KINDS}")

    MODE.kind, MODE.seed, MODE.record = kind, seed, []
    many_to_one.search, additive_key.search = free_search, additive_search
    try:
        yield MODE.record
    finally:
        many_to_one.search, additive_key.search = OLD_FREE, OLD_ADDITIVE
        MODE.kind, MODE.seed, MODE.record = "old", 1, []


def free_search(
    stream: many_to_one.Stream, model: folded17.Model, budget: many_to_one.Budget, rng: np.random.Generator
) -> many_to_one.Found:
    """many_to_one.search as the mode says; the staged search's own first stage is the old function."""
    if isinstance(stream, many_to_one_groups.Stream):
        return OLD_FREE(stream, model, budget, rng)

    rng = seeded(rng)
    if MODE.kind == "old":
        found = OLD_FREE(stream, model, budget, rng)
    else:
        found = staged_free(stream, model, hot(budget), rng)
    MODE.record.append(Searched(stream, found))
    return found


def additive_search(
    stream: additive_key.Stream,
    model: folded17.Model,
    budget: many_to_one.Budget,
    rng: np.random.Generator,
    stages: additive_key.Stages | None = None,
) -> additive_key.Found:
    """additive_key.search as the mode says."""
    rng = seeded(rng)
    if MODE.kind == "old":
        many_to_one.search = OLD_FREE
        try:
            found = OLD_ADDITIVE(stream, model, budget, rng, stages)
        finally:
            many_to_one.search = free_search
    elif MODE.kind == "staged":
        found = staged_additive(stream, model, hot(budget), rng, stages or additive_key.Stages())
    else:
        found = direct_additive(stream, model, hot(budget), rng)
    MODE.record.append(Searched(stream, found))
    return found


def seeded(rng: np.random.Generator) -> np.random.Generator:
    if MODE.seed == 1:
        return rng
    return np.random.default_rng([int(rng.integers(0, 2**62)), MODE.seed])


def hot(budget: many_to_one.Budget) -> many_to_one.Budget:
    return dataclasses.replace(budget, hot=HOT, cold=COLD, heats=HEATS_TIMES * budget.heats)


def staged_free(
    stream: many_to_one.Stream, model: folded17.Model, budget: many_to_one.Budget, rng: np.random.Generator
) -> many_to_one.Found:
    """The staged search over the chains of a many_to_one.Stream, all symbols one group."""
    chains = chains_of(stream.symbols, stream.size)
    groups = np.zeros(stream.size, dtype=np.int64)
    return many_to_one_groups.staged_search(chains, stream.size, groups, model, budget, rng, STAGED)


def staged_additive(
    stream: additive_key.Stream,
    model: folded17.Model,
    budget: many_to_one.Budget,
    rng: np.random.Generator,
    stages: additive_key.Stages,
) -> additive_key.Found:
    """
    The three stages of additive_key.search with the staged search as the first (module, Exchange): free letters of
    the classes, the additive key fitted to them, the ascent on the full score with the kicks of the budget.
    """
    if not stream.letters:
        return additive_key.Found(stream.random_key(rng), 0.0, 0)

    chains = chains_of(stream.stream, stream.n_classes)
    groups = np.zeros(stream.n_classes, dtype=np.int64)
    wanted = many_to_one_groups.staged_search(chains, stream.n_classes, groups, model, budget, rng, STAGED).key
    none = np.zeros(0)
    best, most = None, -np.inf
    for start in additive_key.fitted(stream, wanted, rng, stages.fits, stages.polish):
        key = stream.climb(start, model, rng, none, budget.moves, budget.sweeps)
        value = stream.score(key, model)
        for _ in range(budget.kicks):
            theta = key.theta.copy()
            where = rng.choice(stream.n_params, size=min(budget.kick, stream.n_params), replace=False)
            theta[where] = stream.random_values(where, rng)
            kicked = stream.climb(additive_key.Key(theta, key.sigma), model, rng, none, 0, budget.sweeps)
            found = stream.score(kicked, model)
            if found > value:
                key, value = kicked, found
        if value > most:
            best, most = key, value
    return additive_key.Found(best, float(most), stream.letters)


def direct_additive(
    stream: additive_key.Stream, model: folded17.Model, budget: many_to_one.Budget, rng: np.random.Generator
) -> additive_key.Found:
    """The additive key annealed from a hot start, no stage of free letters (module, Exchange)."""
    if not stream.letters:
        return additive_key.Found(stream.random_key(rng), 0.0, 0)

    heats = np.geomspace(budget.hot, budget.cold, budget.heats)
    none = np.zeros(0)
    best, most = None, -np.inf
    for _ in range(budget.restarts):
        key = stream.climb(stream.random_key(rng), model, rng, heats, budget.moves, budget.sweeps)
        value = stream.score(key, model)
        for _ in range(budget.kicks):
            theta = key.theta.copy()
            where = rng.choice(stream.n_params, size=min(budget.kick, stream.n_params), replace=False)
            theta[where] = stream.random_values(where, rng)
            kicked = stream.climb(additive_key.Key(theta, key.sigma), model, rng, none, 0, budget.sweeps)
            found = stream.score(kicked, model)
            if found > value:
                key, value = kicked, found
        if value > most:
            best, most = key, value
    return additive_key.Found(best, float(most), stream.letters)


def chains_of(padded: np.ndarray, pad: int) -> list[np.ndarray]:
    """The chains of a stream laid out with two pads before every chain."""
    breaks = np.flatnonzero(padded == pad)[::2]
    chains = [chain[chain != pad] for chain in np.split(padded, breaks)]
    return [chain for chain in chains if len(chain)]


def words_of(stream: many_to_one.Stream | additive_key.Stream) -> np.ndarray:
    """Per word of the stream, in its order, the number of its symbol (class)."""
    if isinstance(stream, additive_key.Stream):
        return stream.stream[stream.stream != stream.n_classes]
    return stream.symbols[stream.symbols != stream.size]


def letters_of(searched: Searched) -> np.ndarray:
    """Per symbol (class) of the stream the letter the found key gives it."""
    if isinstance(searched.stream, additive_key.Stream):
        return searched.stream.class_letters(searched.found.key)
    return np.asarray(searched.found.key, dtype=np.int64)


def score_of(stream: many_to_one.Stream | additive_key.Stream, letters: np.ndarray, model: folded17.Model) -> float:
    """
    Bits per letter of the stream with every symbol (class) read as `letters` says: the trigram of the language and
    the channel of homophones without the constant of the class counts (module, Planted).
    """
    additive = isinstance(stream, additive_key.Stream)
    padded = stream.stream if additive else stream.symbols
    size = stream.n_classes if additive else stream.size
    read = np.append(letters, folded17.START)[padded]
    ends = stream.ends
    language = float(model.tri[read[ends - 2], read[ends - 1], read[ends]].sum())
    totals = np.bincount(letters, weights=stream.counts[:size], minlength=LETTERS)
    return (language - float(many_to_one.xlog(totals).sum())) / max(1, stream.letters)


@dataclass(frozen=True)
class Planted:
    """The planted key over a recorded stream: its score, the found key's, and how the found key agrees with it."""

    planted: float
    found: float
    consistent: float
    as_planted: float


def planted_score(searched: Searched, truth: np.ndarray, model: folded17.Model) -> Planted | None:
    """
    The planted key over the stream of a search (module, Planted); None when the stream is not the words `truth`
    was written for (another number of words).

    Args:
        truth: Per word of the stream, in its order, the letter the plant wrote; -1 where it wrote none.
    """
    stream = searched.stream
    words = words_of(stream)
    if len(words) != len(truth):
        return None

    size = int(stream.n_classes if isinstance(stream, additive_key.Stream) else stream.size)
    found = letters_of(searched)
    known = truth >= 0
    votes = np.zeros((size, LETTERS))
    np.add.at(votes, (words[known], truth[known]), 1)
    planted = np.where(votes.sum(1) > 0, votes.argmax(1), found)
    consistent = float((planted[words[known]] == truth[known]).mean()) if known.any() else float("nan")
    as_planted = float((found[words[known]] == truth[known]).mean()) if known.any() else float("nan")
    return Planted(score_of(stream, planted, model), score_of(stream, found, model), consistent, as_planted)


def best_planted(record: list[Searched], truth: np.ndarray | None, model: folded17.Model) -> Planted | None:
    """
    Over the searches of one reading: the planted key on the stream where it is most consistent (the table the
    plant was written under), and beside it the best found score of all the streams of the same words.
    """
    if truth is None:
        return None

    scored = [found for found in (planted_score(searched, truth, model) for searched in record) if found is not None]
    if not scored:
        return None

    own = max(scored, key=lambda one: (one.consistent, one.planted))
    top = max(scored, key=lambda one: one.found)
    return Planted(own.planted, top.found, own.consistent, top.as_planted)
