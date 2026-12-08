"""
The many-to-one key of box.battery.many_to_one for a stream whose symbols come in GROUPS that are written apart: a
word that carries two letters, the first by the class of its stem and the second by the class of its adjustment, is
two symbols of two groups, and a letter has its homophones among the stems and, apart, among the adjustments.

Score     log2 P(letters) under the padded trigram + the channel of homophones PER GROUP: sum over the symbols of
          n_s log2(n_s / N(group of s, letter of s)), N the tokens of the group's symbols with that letter. With one
          channel for all symbols (many_to_one) a letter written half by stems and half by adjustments costs one bit
          per token more than a letter written by one group only, so the search is pulled to a key in which every
          letter belongs to one half of the word; per group that pull is gone and the score is the likelihood of
          "the letter at this place of the word is written by one of the homophones of that place".
Search    many_to_one.search as it is (the same Budget), over a Stream of this module; or staged_search(), for a
          stream with a long tail of rare symbols (hundreds of stems, most of them seen a few times), where the
          annealing of all symbols at once does not find a planted key that scores above what it finds:
            1  many_to_one.search over the `top` most frequent symbols alone; every other symbol breaks the chain
            2  the whole stream from that key (the other symbols at random letters), annealed from `warm` bits
               down to the budget's cold over `heats` temperatures (a move of a frequent symbol costs far more than
               `warm`, so stage 1 stands and the rare symbols settle around it), then the ascent, then the kicks
               of the budget
          `runs` times, the best by the score of the whole stream. The annealing of a frequent symbol needs a hot
          start in the order of its count (a move of a symbol seen 300 times costs hundreds of bits): Budget.hot of
          a few bits freezes the frequent symbols where the random start put them.
Native    many_to_one_groups_native.c: the C of many_to_one with the totals per group. many_to_one.py and its C are
          not touched (finished runs carry their prints); with one group the score, the gains and the found key are
          those of many_to_one to the last digit (tests).
Held out  many_to_one.apply and many_to_one.order_gain.
"""

from __future__ import annotations

import ctypes
import functools
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import native
from box.battery import many_to_one
from box.plaintext import folded17

LETTERS = many_to_one.LETTERS
ABI = 1
LIBRARY = native.Library(
    Path(__file__).with_name("many_to_one_groups_native.c"), frozenset({"m21g_abi", "m21g_gain", "m21g_search"})
)
INTS = many_to_one.INTS
DOUBLES = many_to_one.DOUBLES


@dataclass(frozen=True)
class Staged:
    """The stages of staged_search (module, Search)."""

    top: int = 80
    warm: float = 10.0
    heats: int = 100
    runs: int = 2


def build() -> dict[str, str]:
    return native.build(LIBRARY)


@functools.cache
def library() -> ctypes.CDLL:
    """
    The native core.

    Raises:
        native.NativeError: No build for this machine, a stale one, or another ABI.
    """
    lib = native.load(LIBRARY)
    lib.m21g_abi.restype = ctypes.c_int
    if lib.m21g_abi() != ABI:
        raise native.NativeError(f"many_to_one_groups_native: ABI {lib.m21g_abi()}, expected {ABI}: rebuild it")
    lib.m21g_gain.restype = ctypes.c_double
    lib.m21g_gain.argtypes = [INTS, DOUBLES, DOUBLES, INTS, INTS, INTS, INTS, INTS, INTS, ctypes.c_int, ctypes.c_int]
    lib.m21g_search.restype = ctypes.c_int
    lib.m21g_search.argtypes = [
        INTS, ctypes.c_int, DOUBLES, DOUBLES, INTS, INTS, INTS, INTS, INTS, INTS, DOUBLES, ctypes.c_int, ctypes.c_int,
        DOUBLES, ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_uint64),
    ]  # fmt: skip
    return lib


class Stream(many_to_one.Stream):
    """
    A many_to_one.Stream whose symbols have a group each.

    Args:
        chains: Chains of symbols 0..size-1.
        size: The number of symbols.
        groups: Per symbol its group, 0..n-1.

    Raises:
        ValueError: Not one group per symbol.
    """

    def __init__(self, chains: list[np.ndarray], size: int, groups: np.ndarray) -> None:
        super().__init__(chains, size)
        self.groups = np.asarray(groups, dtype=np.int64)
        if len(self.groups) != size:
            raise ValueError(f"{len(self.groups)} groups for {size} symbols")

        self.n_groups = int(self.groups.max()) + 1 if size else 1
        self.native_offset = np.ascontiguousarray(np.append(self.groups * LETTERS, 0), dtype=np.int32)

    def totals(self, key: np.ndarray) -> np.ndarray:
        """Per group and letter the tokens of the group's symbols with that letter, flat (group x LETTERS + letter)."""
        return np.bincount(self.groups * LETTERS + key, weights=self.counts, minlength=self.n_groups * LETTERS)

    def candidates(self, key: np.ndarray, symbol: int, model: folded17.Model) -> np.ndarray:
        """The score of the key with `symbol` moved to every letter, minus the score as it is: seventeen numbers."""
        gains = np.zeros(LETTERS)
        base = self.score(key, model)
        for letter in range(LETTERS):
            moved = key.copy()
            moved[symbol] = letter
            gains[letter] = self.score(moved, model) - base
        return gains

    def native_gain(self, key: np.ndarray, symbol: int, letter: int, model: folded17.Model) -> float:
        padded = np.ascontiguousarray(self.padded(key), dtype=np.int32)
        totals = np.ascontiguousarray(self.totals(key), dtype=np.int32)
        return library().m21g_gain(
            self.native_symbols, np.ascontiguousarray(model.tri), self.xlog, self.native_counts, self.native_starts,
            self.native_windows, padded, totals, self.native_offset, symbol, letter,
        )  # fmt: skip

    def climb(
        self,
        key: np.ndarray,
        model: folded17.Model,
        rng: np.random.Generator,
        heats: np.ndarray,
        moves: int,
        sweeps: int,
    ) -> np.ndarray:
        padded = np.ascontiguousarray(self.padded(key), dtype=np.int32)
        totals = np.ascontiguousarray(self.totals(key), dtype=np.int32)
        expo = np.ascontiguousarray(-np.log2(1.0 - rng.random(many_to_one.EXPO)))
        state = ctypes.c_uint64(int(rng.integers(1, 2**63 - 1)))
        library().m21g_search(
            self.native_symbols, self.size, np.ascontiguousarray(model.tri), self.xlog, self.native_counts,
            self.native_starts, self.native_windows, padded, totals, self.native_offset,
            np.ascontiguousarray(heats, dtype=np.float64), len(heats), moves * self.size, expo, many_to_one.EXPO,
            sweeps, ctypes.byref(state),
        )  # fmt: skip
        return padded[: self.size].astype(np.int64)


def staged_search(
    chains: list[np.ndarray],
    size: int,
    groups: np.ndarray,
    model: folded17.Model,
    budget: many_to_one.Budget,
    rng: np.random.Generator,
    stages: Staged | None = None,
) -> many_to_one.Found:
    """The best key of the whole stream the stages find (module, Search)."""
    stages = stages or Staged()
    groups = np.asarray(groups, dtype=np.int64)
    whole = Stream(chains, size, groups)
    if not whole.letters:
        return many_to_one.Found(np.zeros(size, dtype=np.int64), 0.0, 0)

    top = np.argsort(-whole.counts, kind="stable")[: stages.top]
    top = top[whole.counts[top] > 0]
    number = np.full(size, -1, dtype=np.int64)
    number[top] = np.arange(len(top))
    frequent = Stream(top_runs(chains, number), len(top), groups[top])
    heats = np.geomspace(stages.warm, budget.cold, stages.heats)
    none = np.zeros(0)
    best, most = None, -np.inf
    for _ in range(stages.runs):
        key = rng.integers(0, LETTERS, size)
        key[top] = many_to_one.search(frequent, model, budget, rng).key
        key = whole.climb(key, model, rng, heats, budget.moves, budget.sweeps)
        value = whole.score(key, model)
        for _ in range(budget.kicks):
            kicked = key.copy()
            where = rng.choice(size, size=min(budget.kick, size), replace=False)
            kicked[where] = rng.integers(0, LETTERS, len(where))
            kicked = whole.climb(kicked, model, rng, none, 0, budget.sweeps)
            found = whole.score(kicked, model)
            if found > value:
                key, value = kicked, found
        if value > most:
            best, most = key, value
    return many_to_one.Found(best, float(most), whole.letters)


def top_runs(chains: list[np.ndarray], number: np.ndarray) -> list[np.ndarray]:
    """The chains renumbered by `number` and cut where a symbol has none (-1)."""
    out = []
    for chain in chains:
        mapped = number[np.asarray(chain, dtype=np.int64)]
        cuts = np.flatnonzero(mapped < 0)
        out += [piece[piece >= 0] for piece in np.split(mapped, cuts)]
    return [piece for piece in out if len(piece)]
