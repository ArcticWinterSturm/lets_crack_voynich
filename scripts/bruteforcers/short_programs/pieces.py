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
  exact()    the forward algorithm over the trigram model of places: log2 P(pieces | key) over every path of places, the
             gaps credited up to GAP_SHARE of a paragraph's letters. What decides.
Under a walk (steps.Walk) a token is a piece in the quarter the reading put it in, so a walk is the same objective over
more tokens; the key stays one, a sign is one letter in every quarter. A book of cuts: a place writes every cut of what it
hits, the same objective over more places per piece. Which pieces a word splits into comes from a reading, not from a sum
(straighten.Tables.reread); what sums over the splits too is the machine's "sum" mode (straighten.path_sum).
Tokens a trigram does not cover cost a flat log2(17) each, a word not read reading.SLIP_COST.

Merges: nothing; the Latin of the battery in 23 letters, several places on one letter share it (the homophones'
channel of box.battery.decrypt).
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from box.battery import models
from bruteforcers.short_programs import steps as st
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
    A paragraph read under one setting: emission [tokens, 17] (a token = a piece, or under a walk a piece in a quarter;
    the share of a place's choices that write it, in a book of cuts 0 or 1), per token its quarter, per quarter the
    share of a place's choices that write anything, the counts of bigrams, the trigrams with what sums them.
    """

    emission: np.ndarray
    quarter: np.ndarray
    cover: np.ndarray
    starts: np.ndarray
    bigrams: np.ndarray
    flat: float
    numerator: tuple[np.ndarray, ...]
    denominator: tuple[np.ndarray, ...]
    seen_cell: np.ndarray
    seen_pair: np.ndarray
    seen_count: np.ndarray
    writable: np.ndarray
    runs: list[np.ndarray]
    members: list[np.ndarray]
    slips: int
    tokens_per_quarter: np.ndarray

    @classmethod
    def of(
        cls,
        universe: rd.Universe,
        table: np.ndarray,
        words: list[list[tuple[str, ...]] | None],
        trigrams: bool = True,
        turns: list[list[tuple[int, int]] | None] | None = None,
        walk: st.Walk | None = None,
        shares: bool = False,
    ) -> Stream:
        """
        table [17, choices] of piece ids; words: the pieces per word of a reading (None: a word not read); turns and
        walk: per letter its quarter and the next, the table then [17, 4 x choices]. shares: the choices of `any`,
        each with its share; otherwise a place writes a piece or does not.
        """
        emission, quarter, cover, token = emission_of(universe, table, words, turns, walk, shares)
        runs = token_runs(words, turns, token)
        size = len(emission)
        starts = np.zeros(size)
        bigrams = np.zeros((size, size))
        counted: dict[int, int] = {}
        per_quarter = np.zeros(len(cover))
        for run in runs:
            starts[run[0]] += 1
            np.add.at(bigrams, (run[:-1], run[1:]), 1)
            np.add.at(per_quarter, quarter[run], 1)
            for a, b, c in zip(run, run[1:], run[2:]):
                cell = (a * size + b) * size + c
                counted[cell] = counted.get(cell, 0) + 1
        tokens = sum(len(run) for run in runs)
        slips = sum(word is None for word in words)
        flat = (tokens - sum(counted.values())) * FLAT_BITS + slips * rd.SLIP_COST
        writable = np.flatnonzero((cover > 0).any(0))
        position = {int(place): k for k, place in enumerate(writable)}
        members = [np.array([position[int(p)] for p in np.flatnonzero(row > 0)], dtype=np.int64) for row in emission]
        return cls(
            emission,
            quarter,
            cover,
            starts,
            bigrams,
            flat,
            *sum_tables(emission, quarter, cover, counted, trigrams),
            writable,
            [np.array(run) for run in runs],
            members,
            slips,
            per_quarter,
        )


def emission_of(
    universe: rd.Universe,
    table: np.ndarray,
    words: list[list[tuple[str, ...]] | None],
    turns: list[list[tuple[int, int]] | None] | None,
    walk: st.Walk | None,
    shares: bool,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, dict]:
    """The tokens of a stream: without a walk every piece of the table, under a walk the pieces seen in their quarter."""
    if walk is None:
        ids = np.unique(table[table >= 0]).tolist()
        if shares:
            rows = [(table == piece).sum(1) / table.shape[1] for piece in ids]
            cover = (table >= 0).sum(1, keepdims=True).T / table.shape[1]
        else:
            rows = [(table == piece).any(1).astype(float) for piece in ids]
            cover = (table >= 0).any(1, keepdims=True).T.astype(float)
        token = {universe.pieces[piece]: k for k, piece in enumerate(ids)}
        emission = np.array(rows).reshape(len(ids), NP)
        return emission, np.zeros(len(ids), dtype=np.int64), cover, token

    shaped = table.reshape(NP, rd.walk_blocks(walk), -1)
    cover = (shaped >= 0).any(2).T.astype(float)
    ids = {piece: k for k, piece in enumerate(universe.pieces)}
    driven = walk.drive in st.PLACE_DRIVES
    token: dict = {}
    rows, quarter = [], []
    for word, moved in zip(words, turns):
        for piece, (now, after) in zip(word or (), moved or ()):
            key = (piece, now, after if driven else -1)
            if key in token:
                continue
            row = (shaped[:, now] == ids[piece]).any(1)
            if driven:
                row &= np.array([walk.moved(now, place, piece) == after for place in range(NP)])
            token[key] = len(rows)
            rows.append(row.astype(float))
            quarter.append(now)
    emission = np.array(rows).reshape(len(rows), NP)
    return emission, np.array(quarter, dtype=np.int64), cover, token


def token_runs(
    words: list[list[tuple[str, ...]] | None],
    turns: list[list[tuple[int, int]] | None] | None,
    token: dict,
) -> list[list[int]]:
    """The tokens in runs of read words; a word not read breaks the run."""
    driven = turns is not None and any(len(key) == 3 and key[2] >= 0 for key in token)
    runs: list[list[int]] = []
    run: list[int] = []
    for k, word in enumerate(words):
        if word is None:
            if run:
                runs.append(run)
            run = []
            continue
        if turns is None:
            run += [token[piece] for piece in word]
        else:
            run += [token[(piece, now, after if driven else -1)] for piece, (now, after) in zip(word, turns[k])]
    if run:
        runs.append(run)
    return runs


def sum_tables(
    emission: np.ndarray, quarter: np.ndarray, cover: np.ndarray, counted: dict[int, int], trigrams: bool
) -> tuple:
    """
    Per seen trigram of tokens the triples of places it sums; per seen pair of tokens and quarter of the third the
    triples of places its denominator sums (every place the quarter can write). Only what the text has: a book of cuts
    has too many pieces to list the whole table.
    """
    empty = np.zeros(0, dtype=np.int64)
    zero = np.zeros(0)
    nothing = (empty, empty, empty, zero, empty)
    if not trigrams or not counted:
        return nothing, nothing, empty, empty, zero

    size = len(emission)
    places = [np.flatnonzero(row) for row in emission]
    seen = sorted(counted)
    pair_at: dict[tuple[int, int, int], int] = {}
    num = [[], [], [], [], []]
    den = [[], [], [], [], []]
    seen_pair = []
    for k, cell in enumerate(seen):
        a, b, c = cell // size // size, cell // size % size, cell % size
        add_triples(num, k, places[a], places[b], places[c], emission[a], emission[b], emission[c])
        where = (a, b, int(quarter[c]))
        if where not in pair_at:
            pair_at[where] = len(pair_at)
            third = cover[where[2]]
            add_triples(
                den, pair_at[where], places[a], places[b], np.flatnonzero(third), emission[a], emission[b], third
            )
        seen_pair.append(pair_at[where])
    return (
        table_of_triples(num),
        table_of_triples(den),
        np.arange(len(seen)),
        np.array(seen_pair),
        np.array([counted[cell] for cell in seen], dtype=float),
    )


def add_triples(into: list, group: int, xs, ys, zs, ex, ey, ez) -> None:
    grid = np.meshgrid(xs, ys, zs, indexing="ij")
    weights = ex[grid[0]] * ey[grid[1]] * ez[grid[2]]
    for out, values in zip(into, (*grid, weights)):
        out.append(values.reshape(-1))
    into[4].append(np.full(weights.size, group))


def table_of_triples(lists: list) -> tuple[np.ndarray, ...]:
    x, y, z, weight, group = (np.concatenate(values) for values in lists)
    bounds = np.searchsorted(group, np.arange(group[-1] + 1)) if len(group) else np.zeros(0, dtype=np.int64)
    return x, y, z, weight, bounds


class Objective:
    """The Latin model as probabilities; the scores of K substitutions at once over a list of streams."""

    def __init__(self, latin: models.Latin) -> None:
        self.uni = 2.0**latin.uni
        self.bi = 2.0**latin.bi
        self.tri = 2.0**latin.tri

    def pairs(self, keys: np.ndarray, streams: list[Stream]) -> np.ndarray:
        """keys [K, 17] -> [K]: the bits of the starts and bigrams of tokens, each given the quarter it stands in."""
        channel = homophones(keys)
        joint = (
            (self.uni[keys] * channel)[:, :, None] * self.bi[keys[:, :, None], keys[:, None, :]] * channel[:, None, :]
        )
        total = np.zeros(len(keys))
        rows = np.arange(len(keys))[:, None]
        for stream in streams:
            first, second = np.nonzero(stream.bigrams)
            counts = stream.bigrams[first, second]
            cells = np.einsum("ax,kxy,by->kab", stream.emission, joint, stream.emission, optimize=True)
            given = np.stack([(joint @ cover) @ stream.emission.T for cover in stream.cover], axis=2)
            pieces = np.maximum(given, FLOOR)
            values = np.log2(np.maximum(cells[:, first, second], FLOOR) / pieces[:, first, stream.quarter[second]])
            total += (values * counts).sum(1)
            begun = np.flatnonzero(stream.starts)
            if len(begun):
                at = stream.quarter[begun]
                mass = np.stack([(cover * (joint @ cover)).sum(1) for cover in stream.cover], axis=1)
                total += (np.log2(pieces[:, begun, at] / mass[rows, at[None]]) * stream.starts[begun]).sum(1)
        return total

    def triples(self, keys: np.ndarray, streams: list[Stream]) -> np.ndarray:
        """keys [K, 17] -> [K]: the bits of the trigrams of tokens given the two before, the flat part of the stream."""
        channel = homophones(keys)
        total = np.zeros(len(keys))
        for stream in streams:
            total += stream.flat
            if not len(stream.seen_count):
                continue
            cells = self.summed(keys, channel, stream.numerator)
            pairs = self.summed(keys, channel, stream.denominator)
            total += (np.log2(cells[:, stream.seen_cell] / pairs[:, stream.seen_pair]) * stream.seen_count).sum(1)
        return total

    def summed(self, keys: np.ndarray, channel: np.ndarray, table: tuple[np.ndarray, ...]) -> np.ndarray:
        x, y, z, weight, bounds = table
        a, b, c = keys[:, x], keys[:, y], keys[:, z]
        shares = channel[:, x] * channel[:, y] * channel[:, z] * weight
        return np.add.reduceat(self.uni[a] * self.bi[a, b] * self.tri[a, b, c] * shares, bounds, axis=1)

    def exact(self, keys: np.ndarray, streams: list[Stream]) -> np.ndarray:
        """
        keys [K, 17] -> [K]: the forward algorithm per stream over the full model of places, plus per token read what
        the letters in the gaps of its quarter free up, -log2 of the share of writable mass, up to GAP_BITS. Not
        renormalised step by step: that frees a false key from paying for frequent letters in a gap and leaves the true
        key only tens of bits instead of hundreds. Every place writes a token with weight 1: a book of cuts pays nothing
        for its cuts here, and a walk's quarter per token comes from the reading.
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
            total += forward(start, second, third, stream)
            for cover, count in zip(stream.cover, stream.tokens_per_quarter):
                if count:
                    freed = -np.log2(mass[:, cover > 0].sum(1) / mass.sum(1))
                    total += np.minimum(GAP_BITS, freed) * count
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
