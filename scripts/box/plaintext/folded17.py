"""
A period language in seventeen letters that keep all five vowels: `a b c d e f g i l m n o p r s t u`, with `j y` read
as `i`, `v w` as `u`, `k q` as `c`, `x z` as `s` and `h` left out. The folding of a text (fold) and its letter model
(Model: unigram, bigram and trigram, letters run across the spaces of the text).

This is NOT the alphabet of latin17 (the row's seventeen, which keeps `h` and reads `p` as `f`); a reader that maps
units of the manuscript many to one into letters uses this one, the battery's solver relabels the letters anyway.

Model     counts + 0.5 as box.battery.models, log2. `tri` is padded for the start of a chain: the index START (17)
          stands before the first letter, tri[START, START, c] is the unigram, tri[START, a, c] the bigram, so a
          chain of letters is scored by one gather over (18, 18, 18).
Held out  the text named is left out of the training (the plant of a control is taken from it: plain()).
"""

from __future__ import annotations

import functools
from dataclasses import dataclass

import numpy as np

from box import sources

LETTERS = "abcdefgilmnoprstu"
FOLD = {"j": "i", "y": "i", "v": "u", "w": "u", "k": "c", "q": "c", "x": "s", "z": "s"}
SIZE = len(LETTERS)
START = SIZE
TRAIN_LETTERS = 1_000_000
MIN_LETTERS = 50_000
TABLE = np.full(256, -1, dtype=np.int64)
for _letter in "abcdefghijklmnopqrstuvwxyz":
    _folded = FOLD.get(_letter, _letter)
    if _folded in LETTERS:
        TABLE[ord(_letter)] = LETTERS.index(_folded)


@dataclass(frozen=True)
class Model:
    """The letter model of one language: log2 of the unigram, the bigram and the padded trigram (module, Model)."""

    language: str
    held_out: str | None
    letters: int
    uni: np.ndarray
    bi: np.ndarray
    tri: np.ndarray

    def bits(self, chain: np.ndarray) -> float:
        """log2 of the probability of a chain of letters (0..16) under the trigram, the start padded."""
        if not len(chain):
            return 0.0
        padded = np.concatenate([[START, START], chain])
        return float(self.tri[padded[:-2], padded[1:-1], padded[2:]].sum())

    def unigram_bits(self, chain: np.ndarray) -> float:
        return float(self.uni[chain].sum()) if len(chain) else 0.0


def fold(text: str) -> np.ndarray:
    """The letters of a text as numbers 0..16; everything that is not a letter of the alphabet is dropped."""
    raw = np.frombuffer(text.lower().encode("latin-1", errors="replace"), dtype=np.uint8)
    found = TABLE[raw]
    return found[found >= 0]


def unfold(chain) -> str:
    return "".join(LETTERS[k] for k in chain)


def held_out_text(language: str) -> str:
    """The text of a language kept out of its model: the battery's plant text for Latin, else the first by name."""
    from box.plaintext import latin17

    if language == "latin":
        return latin17.PLANT_TEXT
    return sources.corpora.texts(language)[0].name


@functools.cache
def trained(language: str, held_out: str | None = None, letters: int = TRAIN_LETTERS) -> Model:
    """
    The model of a language from its period texts but the held-out one, its first `letters` letters.

    Raises:
        ValueError: The language has fewer than MIN_LETTERS letters outside the held-out text.
    """
    uni = np.full(SIZE, 0.5)
    bi = np.full((SIZE, SIZE), 0.5)
    tri = np.full((SIZE, SIZE, SIZE), 0.5)
    taken = 0
    for chain in chains_of(language, held_out=held_out):
        chain = chain[: letters - taken]
        np.add.at(uni, chain, 1)
        np.add.at(bi, (chain[:-1], chain[1:]), 1)
        np.add.at(tri, (chain[:-2], chain[1:-1], chain[2:]), 1)
        taken += len(chain)
        if taken >= letters:
            break
    if taken < MIN_LETTERS:
        raise ValueError(f"{language}: {taken} letters outside {held_out!r}, fewer than {MIN_LETTERS}")

    log_uni = np.log2(uni / uni.sum())
    log_bi = np.log2(bi / bi.sum(1, keepdims=True))
    padded = np.zeros((SIZE + 1, SIZE + 1, SIZE + 1))
    padded[:SIZE, :SIZE, :SIZE] = np.log2(tri / tri.sum(2, keepdims=True))
    padded[START, START, :SIZE] = log_uni
    padded[START, :SIZE, :SIZE] = log_bi
    return Model(language, held_out, taken, log_uni, log_bi, padded)


def chains_of(language: str, only: str | None = None, held_out: str | None = None, block: int = 2000):
    """The letters of a language's texts in chains of about `block` lines, streamed."""
    lines: list[str] = []
    for line in sources.corpora.words(language, tokenizer="model", only=only, held_out=held_out):
        lines.append("".join(line))
        if len(lines) >= block:
            yield fold("".join(lines))
            lines = []
    if lines:
        yield fold("".join(lines))


def plain(language: str, letters: int, skip: int = 2000) -> np.ndarray:
    """
    `letters` letters of the held-out text of a language after its first `skip` letters.

    Raises:
        ValueError: The held-out text is shorter than that.
    """
    found: list[np.ndarray] = []
    have = 0
    for chain in chains_of(language, only=held_out_text(language)):
        found.append(chain)
        have += len(chain)
        if have >= skip + letters:
            return np.concatenate(found)[skip : skip + letters]
    raise ValueError(f"{held_out_text(language)}: {have} letters, {skip + letters} asked")
