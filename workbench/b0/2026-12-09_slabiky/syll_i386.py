"""
The syllable texts of fact I386 (`syll60`, `syll200` of workbench/b0/2026-11-24_meze/meze_battery_limits.py) made
again, and the syllable reader on them: the first gate of the measure.

What I386 did  the held-out Latin cut into syllables word by word (one consonant to the next syllable, two split but
          a mute with a liquid, `ae oe au` one nucleus, `qu gu` before a vowel no nucleus); the 60 or 200 commonest
          syllables are units, any other syllable is written by its letters; EVERY unit (a letter too) is a code of
          TWO signs of the row of seventeen (a random pair, seed 20261124), the units of a word run together. The
          battery's solver read one sign as one letter and never saw it.
Here      the same texts (syllables, syllabic and code_table are copies of that module's; a test holds them to
          it), laid on the lines of his four pages until `places` places. A symbol is the PAIR of places of a unit;
          the reader is the catalogue of box.battery.syllable_key, pair -> unit, over a model of the units of the
          other Latin texts cut and chosen by the same rule. The first half of the lines learning, the second read.
Nulls     words   the words of every line in a new order
          units   the units of every line in a new order
Merged    a unit as the seventeen letters of box.plaintext.folded17 (`h` left out: the unit `h` has no letter and
          counts as not read).
"""

from __future__ import annotations

import random
import functools
import itertools
import collections
from dataclasses import dataclass

import numpy as np

import syll_common as syll
from box import sources
from box.battery import syllable_key
from box.plaintext import latin17
from box.plaintext import folded17

SEED_OF_I386 = 20261124
SKIP_WORDS = 300
VOWELS = set("aeiouy")
DIPHTHONGS = ("ae", "oe", "au")
MUTA_LIQUIDA = {a + b for a in "bcdfgpt" for b in "lr"} | {"ch", "ph", "th", "qu", "gu"}
NULLS = ("words", "units")
TRAIN_WORDS = 600_000
SHARE = 0.999


@dataclass(frozen=True)
class Coded:
    """A text of I386: per unit its symbol (the pair of places), its word, its line and what it writes."""

    name: str
    symbols: np.ndarray
    word: np.ndarray
    line: np.ndarray
    truth: tuple[str, ...]

    def with_units(self, source: np.ndarray) -> Coded:
        """The text with the unit `source[i]` at place i (the words and lines of the places stay)."""
        return Coded(self.name, self.symbols[source], self.word, self.line, tuple(self.truth[at] for at in source))


def coded(name: str, places: int) -> Coded:
    """The text `syll60` or `syll200` of I386 on the lines of his four pages until `places` places (module, Here)."""
    kinds = int(name.removeprefix("syll"))
    plain = syllabic(held_out_latin(), kinds)
    table = code_table(name, plain)
    sizes = [len(line) for page in sources.read_pages() for line in sources.page(page).lines() if line]
    symbols, word_of, line_of, truth = [], [], [], []
    at, total = SKIP_WORDS, 0
    for line, size in enumerate(itertools.cycle(sizes)):
        if total >= places or at >= len(plain):
            break
        for word in plain[at : at + size]:
            for unit in word:
                first, second = table[unit]
                symbols.append(first * latin17.NPLACE + second)
                word_of.append(at)
                line_of.append(line)
                truth.append(spelled(unit))
                total += 2
            at += 1
    return Coded(name, np.array(symbols), np.array(word_of), np.array(line_of), tuple(truth))


def spelled(unit: str) -> str:
    """A unit of I386 in the letters of folded17."""
    return folded17.unfold(folded17.fold(unit.removeprefix("syl:")))


@functools.cache
def model(kinds: int) -> syllable_key.Model:
    """The model of the units of the Latin texts but the held-out one, cut and chosen by the rule of I386 (module, Here)."""
    words: list[str] = []
    for line in sources.corpora.words("latin", tokenizer="model", held_out=latin17.PLANT_TEXT):
        words += line
        if len(words) >= TRAIN_WORDS:
            break
    units = [spelled(unit) for word in syllabic(tuple(words), kinds) for unit in word]
    return syllable_key.model_of("latin", False, [[unit for unit in units if unit]], SHARE)


def read(text: Coded, rng: np.random.Generator) -> syll.Read:
    """The catalogue searched on the first half of the lines, every line read by it."""
    found = model(int(text.name.removeprefix("syll")))
    layout = syllable_key.catalogue(found)
    learning = text.line < (text.line.max() + 1) // 2
    numbers, tokens = np.unique(text.symbols, return_inverse=True)
    tokens = tokens.reshape(-1, 1)
    stream = syllable_key.Stream((tokens[learning],), (len(numbers),))
    key = syllable_key.search(stream, found, layout, syll.BUDGET, rng)
    every = syllable_key.apply(key.key, tokens, found, layout)
    symbols = int((stream.counts[0] > 0).sum())
    return syll.Read(every, ~learning, np.zeros(len(tokens), dtype=np.int64), int(learning.sum()), key.score, symbols)


def planted_score(text: Coded) -> float:
    """The score of the planted key on the learning half, in bits (a unit the model does not have: its commonest)."""
    found = model(int(text.name.removeprefix("syll")))
    learning = text.line < (text.line.max() + 1) // 2
    numbers, tokens = np.unique(text.symbols, return_inverse=True)
    key = np.zeros(len(numbers), dtype=np.int64)
    key[tokens] = [found.index.get(unit, 0) for unit in text.truth]
    stream = syllable_key.Stream((tokens.reshape(-1, 1)[learning],), (len(numbers),))
    return syllable_key.score(stream, (key,), found, syllable_key.catalogue(found))


def units_back(found: syll.Read, text: Coded) -> float:
    """The share of the held-out units read as what they write."""
    names = [*model(int(text.name.removeprefix("syll"))).syllables, "\0"]
    held = np.flatnonzero(found.held)
    return float(np.mean([names[found.every[at]] == text.truth[at] for at in held]))


def null_text(text: Coded, kind: str, rng: np.random.Generator) -> Coded:
    """
    A text under a null (module, Nulls).

    Raises:
        ValueError: An unknown null.
    """
    if kind not in NULLS:
        raise ValueError(f"unknown null {kind!r}")

    source = []
    every = np.arange(len(text.symbols))
    for line in np.split(every, np.flatnonzero(np.diff(text.line)) + 1):
        if kind == "units":
            source += rng.permutation(line).tolist()
            continue

        words = np.split(line, np.flatnonzero(np.diff(text.word[line])) + 1)
        source += [at for number in rng.permutation(len(words)) for at in words[number].tolist()]
    return text.with_units(np.array(source, dtype=np.int64))


@functools.cache
def held_out_latin() -> tuple[str, ...]:
    return tuple(
        word for line in sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT) for word in line
    )


def folded(word: str) -> tuple[str, ...]:
    return tuple(latin17.LETTERS17[x] for x in latin17.fold(word))


def syllabic(raw: tuple[str, ...], kinds: int) -> list[tuple[str, ...]]:
    """The words cut into syllables, the `kinds` commonest syllables units, every other syllable its letters (I386)."""
    cut = [[s for s in syllables(word) if folded(s)] for word in raw]
    counts = collections.Counter(s for word in cut for s in word)
    kept = {s for s, _ in counts.most_common(kinds)}
    out = []
    for word in cut:
        units = tuple(u for s in word for u in ((f"syl:{s}",) if s in kept else folded(s)))
        if units:
            out.append(units)
    return out


def syllables(word: str) -> list[str]:
    """A Latin word cut into syllables by the rule of I386 (module, What I386 did)."""
    nuclei, at = [], 0
    while at < len(word):
        if word[at] in VOWELS and not (
            word[at] == "u" and at and word[at - 1] in "qg" and at + 1 < len(word) and word[at + 1] in VOWELS
        ):
            end = at + 2 if word[at : at + 2] in DIPHTHONGS else at + 1
            nuclei.append((at, end))
            at = end
            continue
        at += 1
    if len(nuclei) < 2:
        return [word]

    cuts = []
    for (_, end), (start, _) in itertools.pairwise(nuclei):
        between = word[end:start]
        if len(between) <= 1:
            cuts.append(end)
        elif between[-2:] in MUTA_LIQUIDA:
            cuts.append(start - 2)
        else:
            cuts.append(start - 1)
    bounds = [0, *cuts, len(word)]
    return [word[a:b] for a, b in itertools.pairwise(bounds) if b > a]


def code_table(name: str, plain: list[tuple[str, ...]]) -> dict[str, tuple[int, int]]:
    """The substitution of a syllable text of I386: every unit a random pair of places (its seed and its order)."""
    rng = random.Random(f"{SEED_OF_I386} {name} key")
    order = list(range(latin17.NPLACE))
    rng.shuffle(order)
    pairs = [(a, b) for a in range(latin17.NPLACE) for b in range(latin17.NPLACE)]
    rng.shuffle(pairs)
    return {unit: pairs.pop() for unit in sorted({unit for word in plain for unit in word})}
