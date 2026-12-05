"""
The search of a many-to-one key: every symbol of a stream (a class of words, a homophone) stands for one of the
seventeen letters of box.plaintext.folded17, several symbols may share a letter.

Score     log2 P(letters) under the padded trigram of a language + log2 P(symbol | letter), the channel of
          homophones at their own frequencies: sum n_s log2(n_s / N_letter(s)). Without the channel a key that
          folds every symbol into a few common letters outscores the true one (box.battery README, "Bez kanálu
          homofonů"); with it the score is the likelihood of the stream under "a letter is written by one of its
          homophones, drawn by frequency".
Search    a fixed budget (Budget): from a random key, annealing by single moves (`heats` temperatures cooling
          geometrically from `hot` to `cold` bits, at each `moves` proposals per symbol of a random symbol to a
          random letter, taken when the gain is at least -T x an exponential variate in bits), then coordinate
          ascent (every symbol takes its best of the seventeen letters until a sweep changes nothing or `sweeps`
          are spent); then `kicks` times a kick of `kick` symbols to random letters and an ascent, kept when
          better. The best of `restarts` by the score. The same budget must be given to a text, to its plants and
          to its nulls: a stronger search finds a deeper nonsense.
Native    the gain of a move, the annealing and the ascent are C (many_to_one_native.c through box.native;
          build() after a change of the source). Stream.score and Stream.candidates are the plain numpy reference
          the tests hold the C against.
Chains    the stream comes in chains (a page each); the letter context does not run from one chain into the next.
Held out  apply() reads other chains with a found key; order_gain() is what the trigram says over the unigram per
          letter there. A many-to-one key matches the letter frequencies of any language for free, so only what
          stands on pairs of letters and longer may be read as language.
"""

from __future__ import annotations

import ctypes
import functools
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import native
from box.plaintext import folded17

LETTERS = folded17.SIZE
START = folded17.START
ABI = 2
EXPO = 4096
LIBRARY = native.Library(Path(__file__).with_name("many_to_one_native.c"), frozenset({"m21_abi", "m21_gain", "m21_search"}))
INTS = np.ctypeslib.ndpointer(dtype=np.int32, flags="C_CONTIGUOUS")
DOUBLES = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")


@dataclass(frozen=True)
class Budget:
    restarts: int = 8
    heats: int = 60
    moves: int = 40
    hot: float = 6.0
    cold: float = 0.3
    kicks: int = 10
    kick: int = 3
    sweeps: int = 30


@dataclass(frozen=True)
class Found:
    key: np.ndarray
    score: float
    letters: int

    @property
    def per_letter(self) -> float:
        return self.score / max(1, self.letters)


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
    lib.m21_abi.restype = ctypes.c_int
    if lib.m21_abi() != ABI:
        raise native.NativeError(f"many_to_one_native: ABI {lib.m21_abi()}, expected {ABI}: rebuild it")
    lib.m21_gain.restype = ctypes.c_double
    lib.m21_gain.argtypes = [INTS, DOUBLES, DOUBLES, INTS, INTS, INTS, INTS, INTS, ctypes.c_int, ctypes.c_int]
    lib.m21_search.restype = ctypes.c_int
    lib.m21_search.argtypes = [
        INTS, ctypes.c_int, DOUBLES, DOUBLES, INTS, INTS, INTS, INTS, INTS, DOUBLES, ctypes.c_int, ctypes.c_int,
        DOUBLES, ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_uint64),
    ]  # fmt: skip
    return lib


class Stream:
    """Chains of symbols 0..size-1 laid out for scoring: two pads before every chain, the windows of every symbol."""

    def __init__(self, chains: list[np.ndarray], size: int) -> None:
        self.size = size
        parts = []
        for chain in chains:
            if len(chain):
                parts += [np.array([size, size], dtype=np.int64), np.asarray(chain, dtype=np.int64)]
        self.symbols = np.concatenate(parts) if parts else np.zeros(0, dtype=np.int64)
        self.counts = np.bincount(self.symbols, minlength=size + 1)[:size].astype(np.float64)
        self.letters = int(self.counts.sum())
        self.ends = np.flatnonzero(self.symbols != size)
        self.windows = []
        for symbol in range(size):
            at = np.flatnonzero(self.symbols == symbol)
            near = np.unique(np.concatenate([at, at + 1, at + 2]))
            near = near[near < len(self.symbols)]
            self.windows.append(near[self.symbols[near] != size])
        self.native_symbols = np.ascontiguousarray(self.symbols, dtype=np.int32)
        self.native_counts = np.ascontiguousarray(np.append(self.counts, 0), dtype=np.int32)
        self.native_starts = np.ascontiguousarray(np.cumsum([0, *map(len, self.windows)]), dtype=np.int32)
        self.native_windows = np.ascontiguousarray(np.concatenate([*self.windows, np.zeros(1, dtype=np.int64)]), dtype=np.int32)
        self.xlog = np.ascontiguousarray(xlog(np.arange(self.letters + 1, dtype=np.float64)))

    def padded(self, key: np.ndarray) -> np.ndarray:
        return np.concatenate([key, [START]])

    def language_bits(self, key: np.ndarray, model: folded17.Model) -> float:
        letters = self.padded(key)[self.symbols]
        ends = self.ends
        return float(model.tri[letters[ends - 2], letters[ends - 1], letters[ends]].sum())

    def totals(self, key: np.ndarray) -> np.ndarray:
        return np.bincount(key, weights=self.counts, minlength=LETTERS)

    def channel_bits(self, key: np.ndarray) -> float:
        return float(xlog(self.counts).sum() - xlog(self.totals(key)).sum())

    def score(self, key: np.ndarray, model: folded17.Model) -> float:
        return self.language_bits(key, model) + self.channel_bits(key)

    def candidates(self, key: np.ndarray, symbol: int, model: folded17.Model) -> np.ndarray:
        """The score of the key with `symbol` moved to every letter, minus the score as it is: seventeen numbers."""
        ends = self.windows[symbol]
        letters = self.padded(key)[self.symbols]
        choice = np.arange(LETTERS)[:, None]
        sides = []
        for back in (2, 1, 0):
            at = ends - back
            sides.append(np.where(self.symbols[at] == symbol, choice, letters[at]))
        language = model.tri[sides[0], sides[1], sides[2]].sum(1)
        language -= language[key[symbol]]

        count = self.counts[symbol]
        totals = self.totals(key)
        without = totals[key[symbol]] - count
        moved = xlog(totals + count) - xlog(totals) + xlog(np.array([without])) - xlog(totals[[key[symbol]]])
        moved[key[symbol]] = 0.0
        return language - moved

    def native_gain(self, key: np.ndarray, symbol: int, letter: int, model: folded17.Model) -> float:
        """The same gain as candidates()[letter], by the C core."""
        padded = np.ascontiguousarray(self.padded(key), dtype=np.int32)
        totals = np.ascontiguousarray(self.totals(key), dtype=np.int32)
        tri = np.ascontiguousarray(model.tri)
        return library().m21_gain(
            self.native_symbols, tri, self.xlog, self.native_counts, self.native_starts, self.native_windows, padded,
            totals, symbol, letter,
        )  # fmt: skip

    def climb(self, key: np.ndarray, model: folded17.Model, rng: np.random.Generator, heats: np.ndarray, moves: int, sweeps: int) -> np.ndarray:
        """The key after annealing over `heats` (none: only the ascent) and the ascent, by the C core."""
        padded = np.ascontiguousarray(self.padded(key), dtype=np.int32)
        totals = np.ascontiguousarray(self.totals(key), dtype=np.int32)
        expo = np.ascontiguousarray(-np.log2(1.0 - rng.random(EXPO)))
        state = ctypes.c_uint64(int(rng.integers(1, 2**63 - 1)))
        library().m21_search(
            self.native_symbols, self.size, np.ascontiguousarray(model.tri), self.xlog, self.native_counts,
            self.native_starts, self.native_windows, padded, totals, np.ascontiguousarray(heats, dtype=np.float64),
            len(heats), moves * self.size, expo, EXPO, sweeps, ctypes.byref(state),
        )  # fmt: skip
        return padded[: self.size].astype(np.int64)


def xlog(values: np.ndarray) -> np.ndarray:
    safe = np.where(values > 0, values, 1.0)
    return values * np.log2(safe)


def search(stream: Stream, model: folded17.Model, budget: Budget, rng: np.random.Generator) -> Found:
    """The best key the budget finds (module, Search)."""
    best_key = np.zeros(stream.size, dtype=np.int64)
    best = -np.inf
    if not stream.letters:
        return Found(best_key, 0.0, 0)

    heats = np.geomspace(budget.hot, budget.cold, budget.heats) if budget.heats else np.zeros(0)
    none = np.zeros(0)
    for _ in range(budget.restarts):
        key = stream.climb(rng.integers(0, LETTERS, stream.size), model, rng, heats, budget.moves, budget.sweeps)
        value = stream.score(key, model)
        for _ in range(budget.kicks):
            kicked = key.copy()
            where = rng.choice(stream.size, size=min(budget.kick, stream.size), replace=False)
            kicked[where] = rng.integers(0, LETTERS, len(where))
            kicked = stream.climb(kicked, model, rng, none, 0, budget.sweeps)
            found = stream.score(kicked, model)
            if found > value:
                key, value = kicked, found
        if value > best:
            best_key, best = key, value
    return Found(best_key, float(best), stream.letters)


def apply(key: np.ndarray, chains: list[np.ndarray]) -> list[np.ndarray]:
    """Chains of symbols read with a key; a symbol the key does not have (negative) is left out."""
    return [key[chain[chain >= 0]] for chain in map(np.asarray, chains)]


def order_gain(chains: list[np.ndarray], model: folded17.Model) -> float:
    """Trigram minus unigram, bits per letter, over chains of letters; nan with no letter."""
    letters = sum(len(chain) for chain in chains)
    if not letters:
        return float("nan")
    return sum(model.bits(chain) - model.unigram_bits(chain) for chain in chains) / letters
