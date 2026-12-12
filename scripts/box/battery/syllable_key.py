"""
A key that reads one SYLLABLE of the plain text per symbol (a word of the manuscript, a code of two signs): the cut
of a language into syllables, the model of the language over syllables, the score of a key and its search.

Alphabet  the seventeen letters of box.plaintext.folded17 (`h` left out, `j y` = `i`, `v w` = `u`, `k q` = `c`,
          `x z` = `s`): what box.battery.decrypt takes as places, its solver relabels them anyway.
Cut       cut(text): every vowel `a e i o u` is the nucleus of a syllable (no diphthongs: after the folding `u` is
          also `v` and `i` also `j`); of the consonants between two nuclei the LONGEST LEGAL ONSET goes to the next
          syllable (one consonant, or a mute with a liquid: `b c d f g p t` + `l r`), the rest closes the syllable
          before; the consonants before the first nucleus open it, those after the last close it; a text with no
          vowel is one syllable. The syllables put together are the text, letter for letter.
          `across=True` cuts the text with its spaces taken out (as the battery reads), `across=False` word by word.
Parts     a syllable = onset (its consonants before the vowel) + rhyme (the rest).
Model     trained(language, across): the syllables that cover SHARE of the training text, by frequency, and one
          symbol OTHER for every other; log2 of the unigram and of the bigram of syllables (absolute discounting,
          backed off to the unigram). OTHER costs the bits of its share and of naming one of its kinds.
Key       catalogue    one map symbol -> syllable (many to one: homophones)
          structured   two maps, stem -> onset and edit -> rhyme; the syllable is the two put together, OTHER when
                       the language has no such syllable
Score     log2 P(syllables) by the bigram along every chain + the channel of homophones per map (a symbol by its
          share among the symbols of its value; without it a key that folds everything into a few syllables wins).
Search    annealed Gibbs: a symbol at a time, the score of EVERY value of it exactly, the new value drawn by
          2 ** (gain / T); T falls from `hot` to `cold`, then climbing to a fixed point. Two stages (the staged
          search of many_to_one_groups): the `top` commonest symbols of every map alone first (a token with another
          symbol breaks the chain), then every symbol from that key, annealed from `warm`.
          A structured key goes through a catalogue first (through_catalogue): the `top` commonest pairs (stem,
          edit) as symbols of a catalogue, searched as above; the syllable of every pair votes, by its count, for
          the onset of its stem and the rhyme of its edit; a symbol with no vote is put where it scores best; then
          both maps annealed from `warm`. Annealed together from a random start the two maps do not find a
          planted key, and neither map can be found alone: the order of the rhymes without their onsets (and of
          the onsets without their rhymes) carries a tenth of a bit a syllable, the two together eight tenths.
Merged    nothing; the symbols are the caller's.
"""

from __future__ import annotations

import re
import functools
import collections
from dataclasses import dataclass
from collections.abc import Iterator
from collections.abc import Sequence

import numpy as np

from box import sources
from box.plaintext import folded17

VOWELS = "aeiou"
MUTES = "bcdfgpt"
LIQUIDS = "lr"
ONSET = f"(?:[{MUTES}][{LIQUIDS}]|[^{VOWELS}])"
SYLLABLE = re.compile(f"(?:^[^{VOWELS}]+(?=[{VOWELS}]))?{ONSET}?[{VOWELS}][^{VOWELS}]*?(?=(?:{ONSET})?[{VOWELS}]|$)")
SHARE = 0.99
MOST_KINDS = 1500
TRAIN_LETTERS = 3_000_000
DISCOUNT = 0.75
BLOCK = 2000


@dataclass(frozen=True)
class Model:
    """
    A language over syllables (module, Model): `syllables` by frequency, the id len(syllables) is OTHER; log2 of the
    unigram and of the bigram [before, after].
    """

    language: str
    across: bool
    syllables: tuple[str, ...]
    uni: np.ndarray
    bi: np.ndarray

    @property
    def other(self) -> int:
        return len(self.syllables)

    @functools.cached_property
    def index(self) -> dict[str, int]:
        return {syllable: at for at, syllable in enumerate(self.syllables)}

    def ids(self, syllables: Sequence[str]) -> np.ndarray:
        return np.array([self.index.get(s, self.other) for s in syllables], dtype=np.int64)

    def bits(self, chain: np.ndarray) -> float:
        """log2 of the probability of a chain of syllable ids."""
        if not len(chain):
            return 0.0
        return float(self.uni[chain[0]] + self.bi[chain[:-1], chain[1:]].sum())

    def unigram_bits(self, chain: np.ndarray) -> float:
        return float(self.uni[chain].sum())


@dataclass(frozen=True)
class Layout:
    """
    How the values of a key's maps make a syllable (module, Key): `values` the number of values of every map,
    `table` None (one map, the value is the syllable) or [onset, rhyme] -> syllable id.
    """

    values: tuple[int, ...]
    table: np.ndarray | None = None
    names: tuple[tuple[str, ...], ...] = ()

    def syllables(self, chosen: np.ndarray) -> np.ndarray:
        """The syllable ids of tokens whose maps chose `chosen` [..., maps]."""
        if self.table is None:
            return chosen[..., 0]
        return self.table[chosen[..., 0], chosen[..., 1]]


@dataclass(frozen=True)
class Stream:
    """
    The symbols to read: chains of tokens, a token a row of one symbol per map of the key ([n, maps]); `sizes` the
    number of symbols of every map. A chain is a stretch the language runs through.
    """

    chains: tuple[np.ndarray, ...]
    sizes: tuple[int, ...]

    @functools.cached_property
    def tokens(self) -> np.ndarray:
        return np.concatenate(self.chains) if self.chains else np.zeros((0, len(self.sizes)), dtype=np.int64)

    @functools.cached_property
    def before(self) -> np.ndarray:
        """Per token the token before it in its chain, -1 at the start of a chain."""
        out = np.arange(len(self.tokens)) - 1
        starts = np.cumsum([0, *map(len, self.chains)])[:-1]
        out[starts[starts < len(out)]] = -1
        return out

    @functools.cached_property
    def after(self) -> np.ndarray:
        out = np.arange(len(self.tokens)) + 1
        ends = np.cumsum([len(chain) for chain in self.chains]) - 1
        out[ends[ends >= 0]] = -1
        return out

    @functools.cached_property
    def counts(self) -> tuple[np.ndarray, ...]:
        return tuple(np.bincount(self.tokens[:, g], minlength=size) for g, size in enumerate(self.sizes))

    @functools.cached_property
    def places(self) -> tuple[tuple[np.ndarray, ...], ...]:
        """Per map, per symbol the tokens that carry it."""
        out = []
        for g, size in enumerate(self.sizes):
            order = np.argsort(self.tokens[:, g], kind="stable")
            cuts = np.searchsorted(self.tokens[order, g], np.arange(size + 1))
            out.append(tuple(order[a:b] for a, b in zip(cuts[:-1], cuts[1:])))
        return tuple(out)

    def only(self, kept: Sequence[np.ndarray]) -> Stream:
        """The stream with every token that has a symbol outside `kept` (a mask per map) taken out, the chain cut there."""
        chains = []
        for chain in self.chains:
            good = np.all([kept[g][chain[:, g]] for g in range(len(self.sizes))], axis=0)
            edges = np.flatnonzero(np.diff(np.concatenate([[False], good, [False]]).astype(np.int8)))
            chains += [chain[a:b] for a, b in zip(edges[::2], edges[1::2])]
        return Stream(tuple(chains), self.sizes)


@dataclass(frozen=True)
class Budget:
    """The work of a search (module, Search)."""

    restarts: int = 1
    top: int = 200
    heats: int = 300
    hot: float = 20.0
    cold: float = 0.5
    warm: float = 10.0
    warm_heats: int = 100
    sweeps: int = 30


@dataclass(frozen=True)
class Found:
    """A key (per map the value of every symbol, -1 a symbol the stream does not have) and its score in bits."""

    key: tuple[np.ndarray, ...]
    score: float


def cut(text: str) -> list[str]:
    """A text of letters of folded17 (no spaces) cut into syllables (module, Cut)."""
    return SYLLABLE.findall(text) or ([text] if text else [])


def parts(syllable: str) -> tuple[str, str]:
    """The onset and the rhyme of a syllable (module, Parts)."""
    vowel = next((at for at, letter in enumerate(syllable) if letter in VOWELS), len(syllable))
    return syllable[:vowel], syllable[vowel:]


def syllables_of(lines: Iterator[list[str]], across: bool) -> Iterator[list[str]]:
    """The syllables of lines of words, a list per block of BLOCK lines (module, Cut: across)."""
    block: list[str] = []
    for count, line in enumerate(lines, 1):
        block += [folded17.unfold(folded17.fold(word)) for word in line]
        if count % BLOCK == 0:
            yield cut_words(block, across)
            block = []
    if block:
        yield cut_words(block, across)


def cut_words(words: Sequence[str], across: bool) -> list[str]:
    if across:
        return cut("".join(words))
    return [syllable for word in words for syllable in cut(word)]


def language_syllables(
    language: str, across: bool, only: str | None = None, held_out: str | None = None
) -> Iterator[list[str]]:
    """The syllables of a language's period texts (or of its one text `only`; `held_out` left out), in blocks."""
    lines = sources.corpora.words(language, tokenizer="model", only=only, held_out=held_out)
    return syllables_of(lines, across)


def plain(language: str, across: bool, count: int, skip: int = 1000) -> list[str]:
    """
    `count` syllables of the held-out text of a language after its first `skip`.

    Raises:
        ValueError: The held-out text is shorter than that.
    """
    found: list[str] = []
    for block in language_syllables(language, across, only=folded17.held_out_text(language)):
        found += block
        if len(found) >= skip + count:
            return found[skip : skip + count]
    raise ValueError(f"{folded17.held_out_text(language)}: {len(found)} syllables, fewer than {skip + count}")


@functools.cache
def trained(
    language: str, across: bool = True, share: float = SHARE, letters: int = TRAIN_LETTERS, most: int = MOST_KINDS
) -> Model:
    """The model of a language (module, Model) from its period texts but the held-out one, about `letters` letters."""
    chains, taken = [], 0
    for block in language_syllables(language, across, held_out=folded17.held_out_text(language)):
        chains.append(block)
        taken += sum(map(len, block))
        if taken >= letters:
            break
    return model_of(language, across, chains, share, most)


def model_of(
    language: str, across: bool, chains: Sequence[Sequence[str]], share: float = SHARE, most: int = MOST_KINDS
) -> Model:
    """The model of chains of syllables: the kinds that cover `share` of them (at most `most`), the rest OTHER."""
    counts = collections.Counter(syllable for chain in chains for syllable in chain)
    ranked = [syllable for syllable, _ in counts.most_common()]
    covered = np.cumsum([counts[s] for s in ranked]) / max(1, sum(counts.values()))
    size = min(most, int(np.searchsorted(covered, share) + 1), len(ranked))
    kept = tuple(ranked[:size])
    index = {syllable: at for at, syllable in enumerate(kept)}
    other_kinds = max(1, len(ranked) - size)

    uni = np.zeros(size + 1)
    pairs = np.zeros((size + 1, size + 1))
    for chain in chains:
        ids = np.array([index.get(s, size) for s in chain], dtype=np.int64)
        np.add.at(uni, ids, 1)
        np.add.at(pairs, (ids[:-1], ids[1:]), 1)

    p_uni = (uni + 0.5) / (uni + 0.5).sum()
    rows = np.maximum(pairs.sum(1, keepdims=True), 1.0)
    kinds_after = (pairs > 0).sum(1, keepdims=True)
    p_bi = np.maximum(pairs - DISCOUNT, 0.0) / rows + (DISCOUNT * np.maximum(kinds_after, 1) / rows) * p_uni[None, :]
    p_bi /= p_bi.sum(1, keepdims=True)
    log_uni, log_bi = np.log2(p_uni), np.log2(p_bi)
    log_uni[size] -= np.log2(other_kinds)
    log_bi[:, size] -= np.log2(other_kinds)
    return Model(language, across, kept, log_uni, log_bi.astype(np.float32))


def lettered(model: Model, letters: folded17.Model) -> Model:
    """
    The model with the same syllables whose bigram is not learned over syllables but read from the LETTER trigram of
    the language run across the border of two syllables: P(after | before) = P(the letters of `after` | the last
    two letters of `before`), made to sum to one over the syllables (so a short syllable is not cheaper than a long
    one); the unigram the same from the start of a chain. OTHER keeps its learned share and row.
    """
    size = len(model.syllables)
    folded = [folded17.fold(syllable) for syllable in model.syllables]
    contexts = sorted({(folded17.START, folded17.START)} | {context_of(chain) for chain in folded})
    rows = np.zeros((len(contexts), size))
    for row, context in enumerate(contexts):
        for at, chain in enumerate(folded):
            padded = np.concatenate([context, chain])
            rows[row, at] = letters.tri[padded[:-2], padded[1:-1], padded[2:]].sum()
    rows -= np.log2(np.exp2(rows).sum(axis=1, keepdims=True))

    kept = np.log2(1.0 - np.exp2(model.bi[:size, size].max()))
    where = {context: row for row, context in enumerate(contexts)}
    uni = model.uni.copy()
    uni[:size] = rows[where[(folded17.START, folded17.START)]] + kept
    bi = model.bi.copy()
    for at, chain in enumerate(folded):
        bi[at, :size] = rows[where[context_of(chain)]] + kept
        bi[at, size] = model.uni[size]
    return Model(model.language, model.across, model.syllables, uni, bi.astype(np.float32))


def context_of(chain: np.ndarray) -> tuple[int, int]:
    """The two letters a syllable leaves before the next one (START before a syllable of one letter)."""
    if len(chain) >= 2:
        return int(chain[-2]), int(chain[-1])
    return folded17.START, int(chain[-1])


def catalogue(model: Model) -> Layout:
    """The layout of a key with one map symbol -> syllable of the model (OTHER is no value)."""
    return Layout((len(model.syllables),), None, (model.syllables,))


def structured(model: Model) -> Layout:
    """The layout of a key of two maps, stem -> onset and edit -> rhyme, over the onsets and rhymes of the model."""
    split = [parts(syllable) for syllable in model.syllables]
    onsets = tuple(dict.fromkeys(onset for onset, _ in split))
    rhymes = tuple(dict.fromkeys(rhyme for _, rhyme in split))
    table = np.full((len(onsets), len(rhymes)), model.other, dtype=np.int64)
    for at, (onset, rhyme) in enumerate(split):
        table[onsets.index(onset), rhymes.index(rhyme)] = at
    return Layout((len(onsets), len(rhymes)), table, (onsets, rhymes))


def score(stream: Stream, key: Sequence[np.ndarray], model: Model, layout: Layout) -> float:
    """The score of a key on a stream in bits (module, Score); every symbol of the stream must have a value."""
    total = channel(stream, key, layout)
    for chain in stream.chains:
        total += model.bits(read(chain, key, layout))
    return total


def channel(stream: Stream, key: Sequence[np.ndarray], layout: Layout) -> float:
    total = 0.0
    for counts, chosen, values in zip(stream.counts, key, layout.values):
        seen = counts > 0
        mass = np.bincount(chosen[seen], weights=counts[seen], minlength=values)
        total += float((counts[seen] * (np.log2(counts[seen]) - np.log2(mass[chosen[seen]]))).sum())
    return total


def read(chain: np.ndarray, key: Sequence[np.ndarray], layout: Layout) -> np.ndarray:
    """The syllable ids of a chain of tokens under a key."""
    chosen = np.stack([key[g][chain[:, g]] for g in range(chain.shape[1])], axis=-1)
    return layout.syllables(chosen)


def apply(key: Sequence[np.ndarray], chain: np.ndarray, model: Model, layout: Layout) -> np.ndarray:
    """A chain read by a key: per token its syllable id, -1 where a symbol has no value or the syllable is OTHER."""
    chosen = np.stack([key[g][chain[:, g]] for g in range(chain.shape[1])], axis=-1)
    known = (chosen >= 0).all(axis=1)
    out = np.full(len(chain), -1, dtype=np.int64)
    out[known] = layout.syllables(chosen[known])
    out[out == model.other] = -1
    return out


def letters_of(ids: np.ndarray, model: Model) -> list[np.ndarray]:
    """Per syllable id its letters 0..16 (an id of -1: no letters)."""
    return [folded17.fold(model.syllables[at]) if at >= 0 else np.zeros(0, dtype=np.int64) for at in ids]


def order_gain(stream: Stream, key: Sequence[np.ndarray], model: Model, layout: Layout) -> float:
    """Bits per token the bigram gives over the unigram: what the ORDER of the read syllables carries."""
    gain = 0.0
    for chain in stream.chains:
        ids = read(chain, key, layout)
        gain += model.bits(ids) - model.unigram_bits(ids)
    return gain / max(1, len(stream.tokens))


def search(stream: Stream, model: Model, layout: Layout, budget: Budget, rng: np.random.Generator) -> Found:
    """The best key of `budget.restarts` staged searches (module, Search)."""
    best: Found | None = None
    for _ in range(budget.restarts):
        found = (staged if layout.table is None else through_catalogue)(stream, model, layout, budget, rng)
        if best is None or found.score > best.score:
            best = found
    return masked(stream, best)


def through_catalogue(stream: Stream, model: Model, layout: Layout, budget: Budget, rng: np.random.Generator) -> Found:
    """A structured key from the votes of a catalogue of its commonest pairs, then annealed (module, Search)."""
    pairs, of_token = np.unique(stream.tokens, axis=0, return_inverse=True)
    cuts = np.cumsum([len(chain) for chain in stream.chains])[:-1]
    whole = Stream(tuple(np.split(of_token.reshape(-1, 1), cuts)), (len(pairs),))
    kept = commonest(whole.counts[0], budget.top)
    flat = Layout((len(model.syllables),))
    found = staged(whole.only([kept]), model, flat, budget, rng).key[0]

    size = len(model.syllables)
    votes = [np.zeros((symbols, values)) for symbols, values in zip(stream.sizes, layout.values)]
    part_of = [np.zeros(size, dtype=np.int64), np.zeros(size, dtype=np.int64)]
    for onset, row in enumerate(layout.table):
        named = row < size
        part_of[0][row[named]] = onset
        part_of[1][row[named]] = np.flatnonzero(named)
    for pair in np.flatnonzero(kept):
        for g in range(2):
            votes[g][pairs[pair, g], part_of[g][found[pair]]] += whole.counts[0][pair]

    key = [
        np.where(vote.sum(axis=1) > 0, vote.argmax(axis=1), rng.integers(0, vote.shape[1], len(vote))) for vote in votes
    ]
    walk = Walk(stream, model, layout, key)
    walk.settle([vote.sum(axis=1) == 0 for vote in votes])
    walk.anneal(budget.warm, budget.cold, budget.warm_heats, rng)
    walk.climb(budget.sweeps)
    return Found(tuple(walk.key), score(stream, walk.key, model, layout))


def staged(stream: Stream, model: Model, layout: Layout, budget: Budget, rng: np.random.Generator) -> Found:
    kept = [commonest(counts, budget.top) for counts in stream.counts]
    key = [rng.integers(0, values, size) for values, size in zip(layout.values, stream.sizes)]
    if any((~mask & (counts > 0)).any() for mask, counts in zip(kept, stream.counts)):
        walk = Walk(stream.only(kept), model, layout, key)
        walk.anneal(budget.hot, budget.cold, budget.heats, rng)
        walk.climb(budget.sweeps)
        walk = Walk(stream, model, layout, walk.key)
        walk.settle([~mask for mask in kept])
        walk.anneal(budget.warm, budget.cold, budget.warm_heats, rng)
    else:
        walk = Walk(stream, model, layout, key)
        walk.anneal(budget.hot, budget.cold, budget.heats, rng)
    walk.climb(budget.sweeps)
    return Found(tuple(walk.key), score(stream, walk.key, model, layout))


def commonest(counts: np.ndarray, top: int) -> np.ndarray:
    """A mask of the `top` commonest symbols (ties by number)."""
    mask = np.zeros(len(counts), dtype=bool)
    mask[np.argsort(-counts, kind="stable")[:top]] = True
    return mask & (counts > 0)


def masked(stream: Stream, found: Found) -> Found:
    return Found(tuple(np.where(c > 0, k, -1) for c, k in zip(stream.counts, found.key)), found.score)


class Walk:
    """A key walking over a stream: the syllables of the tokens under it and the mass of every value (module, Search)."""

    def __init__(self, stream: Stream, model: Model, layout: Layout, key: Sequence[np.ndarray]) -> None:
        self.stream = stream
        self.model = model
        self.layout = layout
        self.key = [np.array(chosen, dtype=np.int64) for chosen in key]
        self.ids = read(stream.tokens, self.key, layout) if len(stream.tokens) else np.zeros(0, dtype=np.int64)
        self.mass = [
            np.bincount(chosen, weights=counts, minlength=values)
            for chosen, counts, values in zip(self.key, stream.counts, layout.values)
        ]
        self.order = [
            (g, int(symbol))
            for g, counts in enumerate(stream.counts)
            for symbol in np.argsort(-counts, kind="stable")
            if counts[symbol] > 0
        ]

    def anneal(self, hot: float, cold: float, heats: int, rng: np.random.Generator) -> None:
        for heat in np.geomspace(hot, cold, max(1, heats)):
            for g, symbol in self.order:
                gains = self.gains(g, symbol)
                drawn = rng.random(len(gains))
                self.put(g, symbol, int(np.argmax(gains / heat - np.log2(-np.log2(drawn)))))

    def climb(self, sweeps: int) -> None:
        for _ in range(sweeps):
            moved = False
            for g, symbol in self.order:
                best = int(np.argmax(self.gains(g, symbol)))
                if best != self.key[g][symbol]:
                    gains = self.gains(g, symbol)
                    if gains[best] > gains[self.key[g][symbol]] + 1e-9:
                        self.put(g, symbol, best)
                        moved = True
            if not moved:
                return

    def settle(self, loose: Sequence[np.ndarray]) -> None:
        """Every symbol of `loose` (a mask per map) put, once, where it scores best with the others as they are."""
        for g, symbol in self.order:
            if loose[g][symbol]:
                self.put(g, symbol, int(np.argmax(self.gains(g, symbol))))

    def gains(self, g: int, symbol: int) -> np.ndarray:
        """The score of the key with `symbol` of map g at every value, up to a constant: language + channel."""
        stream, bi = self.stream, self.model.bi
        at = stream.places[g][symbol]
        values = self.layout.values[g]
        chosen = np.stack([self.key[k][stream.tokens[at, k]] for k in range(len(self.key))], axis=-1)
        tried = np.broadcast_to(chosen, (values, *chosen.shape)).copy()
        tried[:, :, g] = np.arange(values)[:, None]
        new = self.layout.syllables(tried)

        before, after = stream.before[at], stream.after[at]
        mine = np.full(len(stream.tokens) + 1, -1, dtype=np.int64)
        mine[at] = np.arange(len(at))
        left_own, right_own = mine[before], mine[after]
        left = np.where(left_own >= 0, new[:, np.maximum(left_own, 0)], self.ids[np.maximum(before, 0)])
        language = np.where(before >= 0, bi[left, new], self.model.uni[new]).sum(axis=1)
        outer = (after >= 0) & (right_own < 0)
        if outer.any():
            language += bi[new[:, outer], self.ids[after[outer]]].sum(axis=1)

        count = stream.counts[g][symbol]
        mass = self.mass[g].copy()
        mass[self.key[g][symbol]] -= count
        grown = mass + count
        fill = grown * np.log2(grown) - np.where(mass > 0, mass * np.log2(np.maximum(mass, 1e-300)), 0.0)
        return language - fill

    def put(self, g: int, symbol: int, value: int) -> None:
        old = self.key[g][symbol]
        if old == value:
            return

        count = self.stream.counts[g][symbol]
        self.mass[g][old] -= count
        self.mass[g][value] += count
        self.key[g][symbol] = value
        at = self.stream.places[g][symbol]
        self.ids[at] = read(self.stream.tokens[at], self.key, self.layout)
