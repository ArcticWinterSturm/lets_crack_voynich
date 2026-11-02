"""
The objective of the straightener: a substitution place -> Latin letter scored against the stream of PIECES a paragraph
was read into under one setting, never against one reading of the pieces into places (README, "Unittest").

Why over pieces: where several places write one piece, a hard reading has to pick one, and the substitution then fits
the pick (the alternation read -> solve locks in its first ties: 0.18 to 0.84 letters back depending on the start, on
a plant where the true key gives 1.00 up to duplicates). Here every piece stands for all the places that write it:
P(x y z | key) = sum over the places p q r that write x y z of P(p) P(q | p) P(r | p q).

Three scores, each knowing what the setting can write at all, which is also the rule of the gap: a setting is not
punished for the letters it cannot write (without that the true setting lost to its neighbour on 2 of 6 plants).
  pairs()    bigrams of pieces: cheap, a smooth way down to a start; false keys beat the true one on it.
  triples()  trigrams of pieces taken one by one (a composite likelihood): which settings, which starts. Overlapping
             trigrams are not made to agree, false keys beat the true one by tens of bits.
  exact()    the forward algorithm over the trigram model of places: log2 P(pieces | key) over every path, the gaps
             credited up to GAP_SHARE of a paragraph's letters. What decides.
Tokens a trigram does not cover cost a flat log2(17) each, a word not read reading.SLIP_COST.

Merges: nothing; the Latin of the battery in 23 letters, several places on one letter share it (the homophones'
channel of box.battery.decrypt).
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from box.battery import models
from bruteforcers.short_programs import reading as rd

NP = rd.LETTERS
SIZE = len(models.LATIN)
MOVE = 3
SWAP_SHARE = 0.85
GAP_SHARE = 0.3
GAP_BITS = -math.log2(1 - GAP_SHARE)
FLOOR = 1e-300
FLAT_BITS = -math.log2(NP)


@dataclass
class Stream:
    """
    A paragraph read under one setting: emission [pieces, 17] (the share of a place's choices that write the piece),
    the counts of bigrams, the trigrams with the sparse tables that sum them, what a trigram does not cover.
    """

    emission: np.ndarray
    starts: np.ndarray
    bigrams: np.ndarray
    flat: float
    place_a: np.ndarray
    place_b: np.ndarray
    place_c: np.ndarray
    weight: np.ndarray
    cell_bounds: np.ndarray
    pair_bounds: np.ndarray
    seen_cell: np.ndarray
    seen_pair: np.ndarray
    seen_count: np.ndarray
    writable: np.ndarray
    runs: list[np.ndarray]
    members: list[np.ndarray]
    slips: int

    @classmethod
    def of(
        cls, universe: rd.Universe, table: np.ndarray, words: list[list[tuple[str, ...]] | None], trigrams: bool = True
    ) -> Stream:
        """table [17, choices] of piece ids; words: the pieces per word of a reading (None: a word not read)."""
        ids = np.unique(table[table >= 0]).tolist()
        index = {universe.pieces[piece]: k for k, piece in enumerate(ids)}
        emission = np.array([(table == piece).sum(1) / table.shape[1] for piece in ids]).reshape(len(ids), NP)
        runs = token_runs(words, index)
        size = len(ids)
        starts = np.zeros(size)
        bigrams = np.zeros((size, size))
        counted: dict[int, int] = {}
        for run in runs:
            starts[run[0]] += 1
            np.add.at(bigrams, (run[:-1], run[1:]), 1)
            for a, b, c in zip(run, run[1:], run[2:]):
                cell = (a * size + b) * size + c
                counted[cell] = counted.get(cell, 0) + 1
        tokens = sum(len(run) for run in runs)
        slips = sum(word is None for word in words)
        flat = (tokens - sum(counted.values())) * FLAT_BITS + slips * rd.SLIP_COST
        writable = np.flatnonzero(emission.sum(0) > 0)
        position = {int(place): k for k, place in enumerate(writable)}
        members = [np.array([position[int(p)] for p in np.flatnonzero(row > 0)]) for row in emission]
        return cls(
            emission,
            starts,
            bigrams,
            flat,
            *sum_tables(emission, counted, trigrams),
            writable,
            [np.array(run) for run in runs],
            members,
            slips,
        )


def token_runs(words: list[list[tuple[str, ...]] | None], index: dict[tuple[str, ...], int]) -> list[list[int]]:
    """The pieces in runs of read words, as ids of the stream; a word not read breaks the run."""
    runs: list[list[int]] = []
    run: list[int] = []
    for word in words:
        if word is None:
            if run:
                runs.append(run)
            run = []
            continue
        run += [index[piece] for piece in word]
    if run:
        runs.append(run)
    return runs


def sum_tables(emission: np.ndarray, counted: dict[int, int], trigrams: bool) -> tuple[np.ndarray, ...]:
    """Every triple of (piece, place) sorted by the piece trigram it adds to; where each seen trigram and pair lie."""
    empty = np.zeros(0, dtype=np.int64)
    if not trigrams or not counted:
        return empty, empty, empty, np.zeros(0), empty, empty, empty, empty, np.zeros(0)

    size = len(emission)
    pieces, places = np.nonzero(emission)
    shares = emission[pieces, places]
    a, b, c = (x.reshape(-1) for x in np.meshgrid(*[np.arange(len(pieces))] * 3, indexing="ij"))
    cells = ((pieces[a] * size + pieces[b]) * size + pieces[c]).astype(np.int64)
    order = np.argsort(cells, kind="stable")
    all_cells, cell_bounds = np.unique(cells[order], return_index=True)
    all_pairs, pair_bounds = np.unique(all_cells // size, return_index=True)
    seen = np.array(sorted(counted), dtype=np.int64)
    return (
        places[a][order],
        places[b][order],
        places[c][order],
        (shares[a] * shares[b] * shares[c])[order],
        cell_bounds,
        pair_bounds,
        np.searchsorted(all_cells, seen),
        np.searchsorted(all_pairs, seen // size),
        np.array([counted[int(cell)] for cell in seen], dtype=float),
    )


class Objective:
    """The Latin model as probabilities; the scores of K substitutions at once over a list of streams."""

    def __init__(self, latin: models.Latin) -> None:
        self.uni = 2.0**latin.uni
        self.bi = 2.0**latin.bi
        self.tri = 2.0**latin.tri

    def pairs(self, keys: np.ndarray, streams: list[Stream]) -> np.ndarray:
        """keys [K, 17] -> [K]: the bits of the starts and bigrams of pieces."""
        channel = homophones(keys)
        joint = (
            (self.uni[keys] * channel)[:, :, None] * self.bi[keys[:, :, None], keys[:, None, :]] * channel[:, None, :]
        )
        total = np.zeros(len(keys))
        for stream in streams:
            cells = stream.emission @ joint @ stream.emission.T
            pieces = np.maximum(cells.sum(2), FLOOR)
            total += (np.log2(np.maximum(cells, FLOOR) / pieces[:, :, None]) * stream.bigrams).sum((1, 2))
            total += (np.log2(pieces / pieces.sum(1, keepdims=True)) * stream.starts).sum(1)
        return total

    def triples(self, keys: np.ndarray, streams: list[Stream]) -> np.ndarray:
        """keys [K, 17] -> [K]: the bits of the trigrams of pieces given the two before, the flat part of the stream."""
        channel = homophones(keys)
        total = np.zeros(len(keys))
        for stream in streams:
            total += stream.flat
            if not len(stream.seen_count):
                continue
            a, b, c = keys[:, stream.place_a], keys[:, stream.place_b], keys[:, stream.place_c]
            shares = (
                channel[:, stream.place_a] * channel[:, stream.place_b] * channel[:, stream.place_c] * stream.weight
            )
            cells = np.add.reduceat(
                self.uni[a] * self.bi[a, b] * self.tri[a, b, c] * shares, stream.cell_bounds, axis=1
            )
            pairs = np.add.reduceat(cells, stream.pair_bounds, axis=1)
            total += (np.log2(cells[:, stream.seen_cell] / pairs[:, stream.seen_pair]) * stream.seen_count).sum(1)
        return total

    def exact(self, keys: np.ndarray, streams: list[Stream]) -> np.ndarray:
        """
        keys [K, 17] -> [K]: the forward algorithm per stream over the full model of places, plus per piece read what
        the letters in the setting's gaps free up, -log2 of the share of writable mass, up to GAP_BITS. Not renormalised
        step by step: that frees a false key from paying for frequent letters in a gap and leaves the true key only
        tens of bits instead of hundreds. For a book with one choice per place.
        """
        channel = homophones(keys)
        mass = self.uni[keys] * channel
        total = np.zeros(len(keys))
        for stream in streams:
            total += stream.slips * rd.SLIP_COST
            if not stream.runs:
                continue
            places = keys[:, stream.writable]
            shares = channel[:, stream.writable]
            start = self.uni[places] * shares
            second = self.bi[places[:, :, None], places[:, None, :]] * shares[:, None, :]
            third = (
                self.tri[places[:, :, None, None], places[:, None, :, None], places[:, None, None, :]]
                * shares[:, None, None, :]
            )
            freed = -np.log2(mass[:, stream.writable].sum(1) / mass.sum(1))
            total += forward(start, second, third, stream) + np.minimum(GAP_BITS, freed) * sum(
                len(run) for run in stream.runs
            )
        return total


def forward(start: np.ndarray, second: np.ndarray, third: np.ndarray, stream: Stream) -> np.ndarray:
    """log2 of the sum over every path of the runs of a stream, K keys at once."""
    members = stream.members
    total = np.zeros(len(start))
    cells: dict[tuple[int, int, int], np.ndarray] = {}
    for run in stream.runs:
        state = start[:, members[run[0]]]
        norm = state.sum(1)
        total += np.log2(norm)
        if len(run) == 1:
            continue
        state = (state / norm[:, None])[:, :, None] * second[:, members[run[0]][:, None], members[run[1]][None, :]]
        norm = state.sum((1, 2))
        total += np.log2(norm)
        state = state / norm[:, None, None]
        for a, b, c in zip(run.tolist(), run[1:].tolist(), run[2:].tolist()):
            cell = cells.get((a, b, c))
            if cell is None:
                cell = third[:, members[a][:, None, None], members[b][None, :, None], members[c][None, None, :]]
                cells[(a, b, c)] = cell
            state = (state[:, :, :, None] * cell).sum(1)
            norm = state.sum((1, 2))
            total += np.log2(norm)
            state = state / norm[:, None, None]
    return total


def anneal(
    score, starts: np.ndarray, streams: list[Stream], steps: int, hot: float, cold: float, rng: np.random.Generator
) -> tuple[np.ndarray, np.ndarray]:
    """
    One chain per start, all scored at once: a swap of two places (SWAP_SHARE) or a place to a random letter, kept by
    the Metropolis rule, the temperature geometric from hot to cold bits. Returns each chain's best key and its score.
    """
    keys = starts.copy()
    chains = np.arange(len(keys))
    current = score(keys, streams)
    best, best_keys = current.copy(), keys.copy()
    for step in range(steps):
        temperature = hot * (cold / hot) ** (step / max(1, steps - 1))
        trial = keys.copy()
        a = rng.integers(0, NP, len(keys))
        b = (a + rng.integers(1, NP, len(keys))) % NP
        swap = rng.random(len(keys)) < SWAP_SHARE
        trial[chains[swap], a[swap]], trial[chains[swap], b[swap]] = (
            keys[chains[swap], b[swap]],
            keys[chains[swap], a[swap]],
        )
        trial[chains[~swap], a[~swap]] = rng.integers(0, SIZE, int((~swap).sum()))
        values = score(trial, streams)
        kept = (values >= current) | (rng.random(len(keys)) < np.exp(np.minimum(0.0, values - current) / temperature))
        keys[kept], current[kept] = trial[kept], values[kept]
        better = current > best
        best[better], best_keys[better] = current[better], keys[better]
    return best_keys, best


def homophones(keys: np.ndarray) -> np.ndarray:
    """Per key and place 1/n, n the places on its letter: a letter on n places writes each of them with 1/n."""
    counts = np.stack([np.bincount(key, minlength=SIZE) for key in keys])
    return 1.0 / counts[np.arange(len(keys))[:, None], keys]


def ascend(score, key: np.ndarray, streams: list[Stream], rng: np.random.Generator) -> tuple[np.ndarray, float]:
    """Hill climbing: every place takes its best letter, then the best swap of two places, until nothing improves."""
    pairs = np.array([(a, b) for a in range(NP) for b in range(a + 1, NP)])
    current = float(score(key[None], streams)[0])
    while True:
        improved = False
        for place in rng.permutation(NP):
            trials = np.repeat(key[None], SIZE, 0)
            trials[:, place] = np.arange(SIZE)
            values = score(trials, streams)
            best = int(np.argmax(values))
            if values[best] > current + 1e-9:
                key, current, improved = trials[best], float(values[best]), True
        trials = np.repeat(key[None], len(pairs), 0)
        rows = np.arange(len(pairs))
        trials[rows, pairs[:, 0]], trials[rows, pairs[:, 1]] = key[pairs[:, 1]], key[pairs[:, 0]]
        values = score(trials, streams)
        best = int(np.argmax(values))
        if values[best] > current + 1e-9:
            key, current, improved = trials[best], float(values[best]), True
        if not improved:
            return key, current


def search(
    score, key: np.ndarray, streams: list[Stream], kicks: int, rng: np.random.Generator
) -> tuple[np.ndarray, float]:
    """ascend, then `kicks` times MOVE places to random letters and ascend again, kept when it scores higher."""
    key, current = ascend(score, key, streams, rng)
    for _ in range(kicks):
        trial = key.copy()
        trial[rng.choice(NP, MOVE, replace=False)] = rng.integers(0, SIZE, MOVE)
        trial, value = ascend(score, trial, streams, rng)
        if value > current:
            key, current = trial, value
    return key, current


def frequency_start(streams: list[Stream], latin: models.Latin, rng: np.random.Generator, spread: float) -> np.ndarray:
    """
    The places by their estimated frequency onto the Latin letters by frequency, with log-normal noise: a place's
    frequency is the share of its piece divided among the places of that piece, single places weighing the most.
    """
    numerator = np.zeros(NP)
    weights = np.zeros(NP)
    for stream in streams:
        shares = stream.starts + stream.bigrams.sum(1)
        shares = shares / max(1.0, shares.sum())
        sizes = (stream.emission > 0).sum(1)
        for piece, places in enumerate(stream.emission > 0):
            numerator[places] += shares[piece] / sizes[piece] ** 2
            weights[places] += 1 / sizes[piece]
    noisy = np.maximum(numerator / np.maximum(weights, 1e-9), 1e-4) * np.exp(rng.normal(0, spread, NP))
    key = np.zeros(NP, dtype=np.int64)
    key[np.argsort(-noisy)] = np.argsort(-latin.uni)[:NP]
    return key
