"""
The search of an additive key: every word is a short row of PARAMETERS (a stem and an adjustment; or a stem, a
prefix, the runs of `e` and an ending), the place of the word on the row of seventeen is the sum of the values of
its parameters mod 17, and its letter is the letter the alphabet has at that place. A special case of the
many-to-one key of box.battery.many_to_one (a class of words = a distinct row of parameters), with as many numbers as
there are parameters instead of one free letter per class, so it reads every word whose parameters were all seen.

Score     the same as many_to_one: log2 P(letters) under the padded trigram of a language + the channel of
          homophones, sum n_c log2(n_c / N_letter(c)) over the classes c (distinct rows).
Key       theta: a value 0..16 per parameter; sigma: the letter (0..16 of box.plaintext.folded17) at every place of
          the row. A parameter has a reach (`spans`): its value is one of -span .. span mod 17; 8 is every value.
          A parameter may be FIXED (`fixed`: its value, -1 for a searched one): it is given, not searched (the
          place of a sign on the row of the wheel), no move touches it and no start draws it.
Alphabet  the order of the alphabet on the row is searched WITH the values (a move = two places swapped). The score
          is a language model over letters, so some order has to be held while the values are searched; and with a
          limited reach the order is part of the hypothesis itself (which letters lie within reach of a stem), which
          a relabelling of the finished reading cannot undo. With every value free the order is a gauge (a swap of
          two places is undone by the values), there the swap is only one more move. The battery's solver still
          relabels the seventeen classes of the finished reading freely (decrypt.solve), as after many_to_one.
Search    three stages under a fixed budget (many_to_one.Budget and Stages); annealing of the additive key from a
          random start does not find a planted key (a move of one value moves hundreds of words at once and the
          search freezes in a mixture; tests), a free key over the classes does:
            1  many_to_one.search over the classes of the stream (all of them: a class left out breaks the
               neighbourhood of letters, since every word carries one), with the budget as it is
            2  the additive key fitted to the letters stage 1 gave the classes, by the number of words that agree:
               from `fits` random starts exact single moves until none gains (a parameter to the value in its reach
               under which most words agree, two places of the alphabet swapped); the best start, `polish` times
            3  from each fit coordinate ascent on the full score (every parameter takes its best value in reach,
               every swap that gains is taken, until a sweep changes nothing or `sweeps` are spent), then `kicks`
               times `kick` parameters to random values and an ascent, kept when better. With Stages.warm > 0 the
               ascent is preceded by annealing by single moves from `warm` bits down to the budget's cold (off by
               default: on planted texts it raised the score on the learning part and returned no more letters).
          The best key by the score. The same budget and stages must be given to a text, to its plants and to its
          nulls: a stronger search finds a deeper nonsense.
Native    the moves, the annealing, the ascent and the fit are C (additive_key_native.c through box.native; build()
          after a change of the source). Stream.score and agreement() are the plain numpy references the tests
          hold the C against.
Chains    a chain per page; the letter context does not run from one chain into the next.
Held out  apply() reads other chains with a found key: -1 for a word with a parameter the key has not seen (given
          as a negative number in its row).
"""

from __future__ import annotations

import ctypes
import functools
import dataclasses
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import native
from box.battery import many_to_one
from box.plaintext import folded17

LETTERS = folded17.SIZE
START = folded17.START
FREE = LETTERS // 2
ABI = 3
LIBRARY = native.Library(
    Path(__file__).with_name("additive_key_native.c"), frozenset({"ak_abi", "ak_gain", "ak_search", "ak_fit"})
)
POINTERS = (
    "stream",
    "ends",
    "tri",
    "xlog",
    "counts",
    "parts",
    "pc_start",
    "pc",
    "pw_start",
    "pw",
    "span",
    "theta",
    "sigma",
    "clet",
    "totals",
)
NUMBERS = ("n_ends", "n_parts", "n_classes", "n_params")


class Ctx(ctypes.Structure):
    _fields_ = [(name, ctypes.c_void_p) for name in POINTERS] + [(name, ctypes.c_int) for name in NUMBERS]


@dataclass(frozen=True)
class Key:
    theta: np.ndarray
    sigma: np.ndarray

    def places(self, rows: np.ndarray) -> np.ndarray:
        """Per row the place on the row of seventeen; -1 for a row with a parameter the key has not seen."""
        rows = np.asarray(rows, dtype=np.int64)
        seen = (rows >= 0).all(1)
        return np.where(seen, self.theta[np.where(rows >= 0, rows, 0)].sum(1) % LETTERS, -1)

    def letters(self, rows: np.ndarray) -> np.ndarray:
        places = self.places(rows)
        return np.where(places >= 0, self.sigma[np.where(places >= 0, places, 0)], -1)


@dataclass(frozen=True)
class Stages:
    """
    Stage 1 searches the `classes` most frequent classes freely (None: all of them), `runs` times with the restarts
    of the budget shared out; stage 2 gives `polish` fits, each the best of `fits` starts; stage 3 starts from each,
    annealed from `warm` bits down to the budget's cold when warm > 0.
    """

    classes: int | None = None
    fits: int = 20000
    polish: int = 3
    runs: int = 1
    warm: float = 0.0


@dataclass(frozen=True)
class Found:
    key: Key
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
    lib.ak_abi.restype = ctypes.c_int
    if lib.ak_abi() != ABI:
        raise native.NativeError(f"additive_key_native: ABI {lib.ak_abi()}, expected {ABI}: rebuild it")
    lib.ak_gain.restype = ctypes.c_double
    lib.ak_gain.argtypes = [ctypes.POINTER(Ctx), ctypes.c_int, ctypes.c_int, ctypes.c_int]
    lib.ak_search.restype = ctypes.c_int
    lib.ak_search.argtypes = [
        ctypes.POINTER(Ctx), many_to_one.DOUBLES, ctypes.c_int, ctypes.c_int, many_to_one.DOUBLES, ctypes.c_int,
        ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_uint64),
    ]  # fmt: skip
    lib.ak_fit.restype = ctypes.c_int
    lib.ak_fit.argtypes = [
        many_to_one.INTS, many_to_one.INTS, many_to_one.INTS, ctypes.c_int, ctypes.c_int, many_to_one.INTS,
        many_to_one.INTS, ctypes.c_int, many_to_one.INTS, many_to_one.INTS, ctypes.c_int, many_to_one.INTS,
        many_to_one.INTS, many_to_one.INTS, ctypes.c_int, ctypes.POINTER(ctypes.c_uint64),
    ]  # fmt: skip
    return lib


class Stream:
    """
    Chains of rows of parameters laid out for scoring.

    Args:
        chains: Per chain an array (words, parts) of parameter numbers 0..len(spans)-1.
        spans: Per parameter its reach (FREE: every value).
        fixed: Per parameter its given value, -1 for a searched one; left out, every parameter is searched.
    """

    def __init__(self, chains: list[np.ndarray], spans: np.ndarray, fixed: np.ndarray | None = None) -> None:
        self.spans = np.asarray(spans, dtype=np.int64)
        self.n_params = len(self.spans)
        self.fixed = np.full(self.n_params, -1, dtype=np.int64) if fixed is None else np.asarray(fixed, dtype=np.int64)
        chains = [np.asarray(chain, dtype=np.int64) for chain in chains if len(chain)]
        self.n_parts = chains[0].shape[1] if chains else 1
        rows = np.concatenate(chains) if chains else np.zeros((0, self.n_parts), dtype=np.int64)
        self.classes, of_row = (
            np.unique(rows, axis=0, return_inverse=True) if len(rows) else (rows, np.zeros(0, dtype=np.int64))
        )
        of_row = of_row.reshape(-1)
        self.n_classes = len(self.classes)
        self.letters = len(rows)
        self.counts = np.bincount(of_row, minlength=self.n_classes).astype(np.float64)

        pad = np.array([self.n_classes, self.n_classes], dtype=np.int64)
        parts = []
        at = 0
        for chain in chains:
            parts += [pad, of_row[at : at + len(chain)]]
            at += len(chain)
        self.stream = np.concatenate(parts) if parts else np.zeros(0, dtype=np.int64)
        self.ends = np.flatnonzero(self.stream != self.n_classes)

        classes_of: list[list[int]] = [[] for _ in range(self.n_params)]
        for number, row in enumerate(self.classes):
            for param in row:
                classes_of[param].append(number)
        windows = []
        for found in classes_of:
            at = np.flatnonzero(np.isin(self.stream, found))
            near = np.unique(np.concatenate([at, at + 1, at + 2]))
            near = near[near < len(self.stream)]
            windows.append(near[self.stream[near] != self.n_classes])

        self.arrays = {
            "stream": self.stream,
            "ends": self.ends,
            "counts": np.append(self.counts, 0),
            "parts": self.classes.reshape(-1) if self.n_classes else np.zeros(1),
            "pc_start": np.cumsum([0, *map(len, classes_of)]),
            "pc": np.array([number for found in classes_of for number in found] + [0]),
            "pw_start": np.cumsum([0, *map(len, windows)]),
            "pw": np.concatenate([*windows, np.zeros(1, dtype=np.int64)]),
            "span": np.where(self.fixed >= 0, -1, self.spans),
        }
        self.arrays = {name: np.ascontiguousarray(found, dtype=np.int32) for name, found in self.arrays.items()}
        self.xlog = np.ascontiguousarray(many_to_one.xlog(np.arange(self.letters + 1, dtype=np.float64)))

    def class_letters(self, key: Key) -> np.ndarray:
        return key.sigma[key.theta[self.classes].sum(1) % LETTERS] if self.n_classes else np.zeros(0, dtype=np.int64)

    def language_bits(self, key: Key, model: folded17.Model) -> float:
        letters = np.append(self.class_letters(key), START)[self.stream]
        ends = self.ends
        return float(model.tri[letters[ends - 2], letters[ends - 1], letters[ends]].sum())

    def channel_bits(self, key: Key) -> float:
        totals = np.bincount(self.class_letters(key), weights=self.counts, minlength=LETTERS)
        return float(many_to_one.xlog(self.counts).sum() - many_to_one.xlog(totals).sum())

    def score(self, key: Key, model: folded17.Model) -> float:
        return self.language_bits(key, model) + self.channel_bits(key)

    def random_key(self, rng: np.random.Generator) -> Key:
        return Key(self.random_values(np.arange(self.n_params), rng), rng.permutation(LETTERS))

    def random_values(self, params: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        spans = self.spans[params]
        drawn = np.where(
            spans >= FREE, rng.integers(0, LETTERS, len(params)), rng.integers(-spans, spans + 1) % LETTERS
        )
        return np.where(self.fixed[params] >= 0, self.fixed[params], drawn)

    def in_reach(self, key: Key) -> bool:
        value = np.minimum(key.theta, LETTERS - key.theta)
        return bool(np.where(self.fixed >= 0, key.theta == self.fixed, value <= self.spans).all())

    def context(self, key: Key, model: folded17.Model) -> tuple[Ctx, dict[str, np.ndarray]]:
        """The C context of a key and the arrays it points into (kept alive by the caller)."""
        letters = self.class_letters(key)
        held = dict(self.arrays)
        held["theta"] = np.ascontiguousarray(key.theta, dtype=np.int32)
        held["sigma"] = np.ascontiguousarray(key.sigma, dtype=np.int32)
        held["clet"] = np.ascontiguousarray(np.append(letters, START), dtype=np.int32)
        held["totals"] = np.ascontiguousarray(
            np.bincount(letters, weights=self.counts, minlength=LETTERS), dtype=np.int32
        )
        held["tri"] = np.ascontiguousarray(model.tri)
        held["xlog"] = self.xlog
        ctx = Ctx(
            **{name: held[name].ctypes.data for name in POINTERS},
            n_ends=len(self.ends),
            n_parts=self.n_parts,
            n_classes=self.n_classes,
            n_params=self.n_params,
        )
        return ctx, held

    def native_gain(self, key: Key, model: folded17.Model, kind: int, a: int, b: int) -> float:
        """The gain of a move by the C core: kind 0 = parameter a to the value b, kind 1 = places a and b swapped."""
        ctx, _alive = self.context(key, model)
        return library().ak_gain(ctypes.byref(ctx), kind, a, b)

    def climb(
        self,
        key: Key,
        model: folded17.Model,
        rng: np.random.Generator,
        heats: np.ndarray,
        moves: int,
        sweeps: int,
        frozen: np.ndarray | None = None,
        swaps: bool = True,
    ) -> Key:
        """
        The key after annealing over `heats` (none: only the ascent) and the ascent, by the C core.

        Args:
            frozen: Per parameter whether no move may touch it.
            swaps: Whether the order of the alphabet may change.
        """
        ctx, held = self.context(key, model)
        if frozen is not None:
            held["span"] = np.ascontiguousarray(np.where(frozen | (self.fixed >= 0), -1, self.spans), dtype=np.int32)
            ctx.span = held["span"].ctypes.data
        expo = np.ascontiguousarray(-np.log2(1.0 - rng.random(many_to_one.EXPO)))
        state = ctypes.c_uint64(int(rng.integers(1, 2**63 - 1)))
        library().ak_search(
            ctypes.byref(ctx), np.ascontiguousarray(heats, dtype=np.float64), len(heats),
            moves * (self.n_params + LETTERS), expo, many_to_one.EXPO, sweeps, int(swaps), ctypes.byref(state),
        )  # fmt: skip
        return Key(held["theta"].astype(np.int64), held["sigma"].astype(np.int64))


def search(
    stream: Stream,
    model: folded17.Model,
    budget: many_to_one.Budget,
    rng: np.random.Generator,
    stages: Stages | None = None,
) -> Found:
    """The best key the budget finds (module, Search)."""
    if not stream.letters:
        return Found(stream.random_key(rng), 0.0, 0)
    stages = stages or Stages()

    free = dataclasses.replace(budget, restarts=max(1, budget.restarts // stages.runs))
    heats = np.geomspace(stages.warm, budget.cold, budget.heats) if stages.warm > 0 else np.zeros(0)
    none = np.zeros(0)
    best, most = None, -np.inf
    for _ in range(stages.runs):
        wanted = free_letters(stream, model, free, rng, stages.classes)
        for start in fitted(stream, wanted, rng, stages.fits, stages.polish):
            key = stream.climb(start, model, rng, heats, budget.moves, budget.sweeps)
            value = stream.score(key, model)
            for _ in range(budget.kicks):
                theta = key.theta.copy()
                where = rng.choice(stream.n_params, size=min(budget.kick, stream.n_params), replace=False)
                theta[where] = stream.random_values(where, rng)
                kicked = stream.climb(Key(theta, key.sigma), model, rng, none, 0, budget.sweeps)
                found = stream.score(kicked, model)
                if found > value:
                    key, value = kicked, found
            if value > most:
                best, most = key, value
    return Found(best, float(most), stream.letters)


def free_letters(
    stream: Stream, model: folded17.Model, budget: many_to_one.Budget, rng: np.random.Generator, classes: int | None
) -> np.ndarray:
    """
    Stage 1: per class of the stream the letter a free many-to-one key gives it, -1 for a class outside the
    `classes` most frequent (their words are left out of that search, the letters of their neighbours meet).
    """
    top = np.argsort(-stream.counts, kind="stable")[:classes]
    number = np.full(stream.n_classes + 1, -1, dtype=np.int64)
    number[top] = np.arange(len(top))
    symbols = number[stream.stream]
    breaks = np.flatnonzero(stream.stream == stream.n_classes)[::2]
    chains = [chain[chain >= 0] for chain in np.split(symbols, breaks)]
    found = many_to_one.search(many_to_one.Stream(chains, len(top)), model, budget, rng)
    wanted = np.full(stream.n_classes, -1, dtype=np.int64)
    wanted[top] = found.key
    return wanted


def fitted(stream: Stream, wanted: np.ndarray, rng: np.random.Generator, tries: int, keep: int) -> list[Key]:
    """
    Stage 2: `keep` keys whose classes carry the wanted letters as far as an additive key can (-1: no wish), each
    the best of `tries` random starts by the number of words that agree (the C core: exact single moves until none
    gains). Parameters of no wished class stay random, fixed parameters stay as given.
    """
    wished = np.flatnonzero(wanted >= 0)
    ints = functools.partial(np.ascontiguousarray, dtype=np.int32)
    rows = stream.classes[wished]
    used = np.unique(rows)
    used = used[stream.fixed[used] < 0]
    of_param = [np.flatnonzero((rows == param).any(1)) for param in used]
    out = []
    for _ in range(keep):
        start = stream.random_key(rng)
        theta, sigma = ints(start.theta), ints(start.sigma)
        state = ctypes.c_uint64(int(rng.integers(1, 2**63 - 1)))
        library().ak_fit(
            ints(rows.reshape(-1)), ints(wanted[wished]), ints(stream.counts[wished]), len(rows), stream.n_parts,
            stream.arrays["span"], ints(used), len(used), ints(np.cumsum([0, *map(len, of_param)])),
            ints(np.concatenate([*of_param, [0]])), tries, theta, sigma, np.zeros(stream.n_params, dtype=np.int32),
            stream.n_params, ctypes.byref(state),
        )  # fmt: skip
        out.append(Key(theta.astype(np.int64), sigma.astype(np.int64)))
    return out


def agreement(stream: Stream, key: Key, wanted: np.ndarray) -> float:
    """The words of the classes with a wished letter whose class the key reads as that letter."""
    return float(stream.counts[(wanted >= 0) & (stream.class_letters(key) == wanted)].sum())


def apply(key: Key, chains: list[np.ndarray]) -> list[np.ndarray]:
    """Chains of rows read with a key: per word its letter, -1 where a parameter of the row is negative (unseen)."""
    return [key.letters(chain) if len(chain) else np.zeros(0, dtype=np.int64) for chain in chains]
