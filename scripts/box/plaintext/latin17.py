"""
Latin in the 17 letters of the wheel's row: the folding of a Latin text into them (fold, FOLD17, LETTERS17), its
bigram/trigram model with word lengths (LatinModel, trained on the period texts of box.sources.corpora but the held-out
one), the plant text (PLANT_TEXT) and the share of plain letters a reading gives back (letters_back, edit_distance).

Taken verbatim from geo_readback.py (wave 1) in phase 1b of the refactor.
"""

from __future__ import annotations

import functools
import numpy as np
from dataclasses import field
from collections import Counter
from dataclasses import dataclass

from box import sources

NPLACE = 17
MAX_LETTERS = 10
SLIP_LETTERS = 6
LETTERS17 = "abcdefghilmnorstu"
FOLD17 = {
    "j": "i",
    "y": "i",
    "v": "u",
    "w": "u",
    "k": "c",
    "q": "c",
    "x": "s",
    "z": "s",
    "p": "f",
}
LM_LETTERS = 3_000_000
PLANT_TEXT = "latin_bacon_secretum_secretorum"


@dataclass
class LatinModel:
    """A bigram model of Latin over the 17 letters of the row, and its word lengths (box.sources.corpora)."""

    unigram: np.ndarray
    bigram: np.ndarray
    word_lengths: tuple[tuple[int, float], ...]
    letters: int
    texts: int
    trigram: np.ndarray | None = field(default=None, repr=False)
    _powers: dict = field(default_factory=dict, repr=False)

    @classmethod
    def trained(cls, held_out: str) -> LatinModel:
        counts = np.full((NPLACE, NPLACE), 0.5)
        counts3 = np.full((NPLACE, NPLACE, NPLACE), 0.5)
        single = np.full(NPLACE, 0.5)
        lengths: Counter = Counter()
        seen = 0
        names = [
            text.name
            for text in sources.corpora.texts("latin")
            if text.name != held_out
        ]
        per_text = LM_LETTERS // len(names)
        for name in names:
            previous, before, taken = None, None, 0
            for line in sources.corpora.words("latin", tokenizer="model", only=name):
                for word in line:
                    letters = fold(word)
                    if letters:
                        lengths[min(len(letters), MAX_LETTERS)] += 1
                    for letter in letters:
                        single[letter] += 1
                        if previous is not None:
                            counts[previous, letter] += 1
                        if before is not None:
                            counts3[before, previous, letter] += 1
                        before, previous = previous, letter
                        taken += 1
                if taken >= per_text:
                    break
            seen += taken
        total = sum(lengths.values())
        return cls(
            np.log2(single / single.sum()),
            np.log2(counts / counts.sum(1, keepdims=True)),
            tuple((k, n / total) for k, n in sorted(lengths.items())),
            seen,
            len(names),
            trigram=np.log2(counts3 / counts3.sum(2, keepdims=True)),
        )

    def log2_trigram(self, stream) -> float:
        """
        log2 P of a stream of the 17 classes under the trigram (the first class by the unigram, the second by the bigram).

        Raises:
            ValueError: A model without a trigram (one built by hand).
        """
        if self.trigram is None:
            raise ValueError("this LatinModel has no trigram")
        xs = np.asarray(list(stream), dtype=np.int64)
        if len(xs) == 0:
            return 0.0
        total = float(self.unigram[xs[0]])
        if len(xs) > 1:
            total += float(self.bigram[xs[0], xs[1]])
        if len(xs) > 2:
            total += float(self.trigram[xs[:-2], xs[1:-1], xs[2:]].sum())
        return total

    @functools.cached_property
    def p_unigram(self) -> np.ndarray:
        return np.exp2(self.unigram)

    @functools.cached_property
    def slip_lengths(self) -> tuple[tuple[int, float], ...]:
        """The word lengths a slipped word may hide, those over SLIP_LETTERS lumped into it."""
        lumped = Counter()
        for k, share in self.word_lengths:
            lumped[min(k, SLIP_LETTERS)] += share
        return tuple(sorted(lumped.items()))

    @functools.cached_property
    def p_bigram(self) -> np.ndarray:
        return np.exp2(self.bigram).astype(np.float32)

    def power(self, k: int) -> np.ndarray:
        if k not in self._powers:
            self._powers[k] = np.linalg.matrix_power(
                self.p_bigram.astype(np.float64), k
            ).astype(np.float32)
        return self._powers[k]

    @staticmethod
    def words_of(name: str, n: int, skip: int = 300) -> list[tuple[int, ...]]:
        """n Latin words of a text, folded to the 17 letters, after its first `skip` words (titles, headings)."""
        out: list[tuple[int, ...]] = []
        for line in sources.corpora.words("latin", tokenizer="model", only=name):
            out += [tuple(fold(word)) for word in line if fold(word)]
            if len(out) >= skip + n:
                break
        return out[skip : skip + n]

    @staticmethod
    def letters_of(name: str, n: int, skip: int = 2000) -> list[int]:
        out: list[int] = []
        for line in sources.corpora.words("latin", tokenizer="model", only=name):
            out += fold("".join(line))
            if len(out) >= skip + n:
                break
        return out[skip : skip + n]


def fold(text: str) -> list[int]:
    return [
        LETTERS17.index(c)
        for c in "".join(FOLD17.get(c, c) for c in text)
        if c in LETTERS17
    ]


def letters_back(decoded: list, plain: list[tuple[int, ...]]) -> float:
    """The share of plain letters read back: per word its length minus the edit distance to what was read."""
    good = 0
    for read, word in zip(decoded, plain):
        if read is None:
            continue
        read = (read,) if isinstance(read, int) else read
        good += max(0, len(word) - edit_distance(read, word))
    return good / sum(len(word) for word in plain)


def edit_distance(a: tuple, b: tuple) -> int:
    previous = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        current = [i]
        for k, y in enumerate(b, 1):
            current.append(
                min(previous[k] + 1, current[k - 1] + 1, previous[k - 1] + (x != y))
            )
        previous = current
    return previous[-1]
