"""
Does a stream of letters look like a language? A detector for the breakers of the wheel (RemoteFox, 12 Oct 2026:
"narvat na konec nějaké detektory všech jazyků"), usable from any script.

A `Language` is a group of texts from data/period (the part of the file name before the first `_`), read through a
fold of the alphabet: a dict letter -> class, letters mapped to "" are dropped. Diacritics are stripped first, so
old Czech `ě` is `e`. Three measures on a stream of symbols (any hashables; for the trigram and the lexicon the
symbols must be the classes of the fold):
  - `ioc(stream)`: index of coincidence, one alphabet or not; order-free, so it survives a cipher that shuffles
    inside the word. `Language.ioc` is the value of the language itself.
  - `Language.bits(stream)`: mean bits per symbol under an interpolated trigram model (trigram, bigram, unigram,
    add-one). A language scores around 2 to 2.5 bits, a random stream of the same letters above 4. Sees order and
    needs no word spaces, so words run together do no harm.
  - `Language.segment(stream)`: the stream cut into lexicon words by Viterbi over word unigram log-probabilities
    (the expensive stage, for the candidates that passed); returns the words and the share of symbols covered by
    lexicon words of at least `min_len` symbols.
Calibration: `shuffled(stream, rng)` keeps the multiset of symbols and loses the order; `threshold(score, stream,
rng, draws, q)` is the q-quantile of a score over such shuffles. `Language.control(n, rng)` is a window of n
symbols of held-out text of the language (the last tenth of its text is never trained on), to push through a
transform and see that the detector still sees it.

Silent set (RemoteFox, 17 Oct 2026: the scribe left out a few letters of the plain text, say the vowels): `silent`
names classes of the fold that the plain text never writes, dropped from every word after the fold, both from the
training text and from the held-out text, so the model, `control()` and `fold_text()` all see the text as the
scribe wrote it. "none" (default, nothing dropped), "vowels" (the classes a e i o u y; under the medieval fold u
stands for u v w and y is already i), "top<N>" (the N most frequent classes of the group after the fold, counted
over all its words, held-out text included, ties broken alphabetically). `silent_tag()` gives the suffix a job and
its checkpoint carry ("", "_sv", "_st<N>").

Run from data/ to print the calibration for some groups:
PYTHONPATH=../scripts uv run --project .. python ../scripts/language_model.py latin oldczech mhg italianmed > language_model_run.txt
"""

from __future__ import annotations

import math
import random
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Callable, Hashable, Sequence

WORD = re.compile(r"[^\W\d_]+")

FOLDS: dict[str, dict[str, str]] = {
    "none": {},
    "uv_ij": {"v": "u", "j": "i"},
    "medieval": {"v": "u", "w": "u", "j": "i", "y": "i", "k": "c", "z": "s", "x": "s"},
    "medieval_no_h": {"v": "u", "w": "u", "j": "i", "y": "i", "k": "c", "z": "s", "x": "s", "h": ""},
}

HELD_OUT = 0.1
UNKNOWN_WORD_BITS = 12.0
VOWELS = frozenset("aeiouy")
SILENT = re.compile(r"none|vowels|top([1-9]\d*)")


def silent_tag(silent: str) -> str:
    """The suffix of a job and checkpoint name for a silent set: '' for none, '_sv' for vowels, '_st<N>' for top<N>."""
    match = SILENT.fullmatch(silent)
    if not match:
        raise ValueError(f"silent set {silent!r}: none, vowels or top<N>")
    if silent == "none":
        return ""
    return "_sv" if silent == "vowels" else f"_st{match.group(1)}"


def strip_diacritics(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))


def ioc(stream: Sequence[Hashable]) -> float:
    n = len(stream)
    if n < 2:
        return 0.0
    c = Counter(stream)
    return sum(k * (k - 1) for k in c.values()) / (n * (n - 1))


def shuffled(stream: Sequence[Hashable], rng: random.Random) -> list:
    out = list(stream)
    rng.shuffle(out)
    return out


def threshold(score: Callable[[Sequence], float], stream: Sequence[Hashable], rng: random.Random, draws: int = 100, q: float = 0.05) -> float:
    """q-quantile of `score` over shuffles of `stream` (q = 0.05 for a score where the language is low, 0.95 where it is high)."""
    values = sorted(score(shuffled(stream, rng)) for _ in range(draws))
    return values[min(len(values) - 1, int(q * len(values)))]


class Language:
    def __init__(self, group: str, fold: dict[str, str] | str = "none", min_word: int = 1, max_word: int = 12, held_out_from: str | None = None, silent: str = "none"):
        """`held_out_from` names one file of period/ (its stem): that file is never trained on and its whole text is
        the held-out text, so a control can be drawn from another genre than the model is trained on. `silent`: the
        classes the plain text never writes (see the module)."""
        self.group = group
        self.fold = FOLDS[fold] if isinstance(fold, str) else dict(fold)
        self.fold_name = fold if isinstance(fold, str) else "custom"
        self.held_out_from = held_out_from
        self.silent_name = silent
        self.silent: frozenset[str] = frozenset()
        self.silent = self._silent_set(silent, held_out_from)
        words = self._words(exclude=held_out_from)
        if not words:
            raise ValueError(f"no words for group {group!r} in period/")
        if held_out_from:
            train, self.held_out = words, self._words(only=held_out_from)
            if not self.held_out:
                raise ValueError(f"no words in period/{held_out_from}.txt")
        else:
            cut = int(len(words) * (1 - HELD_OUT))
            train, self.held_out = words[:cut], words[cut:]
        self.lexicon: Counter = Counter(w for w in train if min_word <= len(w) <= max_word)
        self.lexicon = Counter({w: c for w, c in self.lexicon.items() if c >= 2})
        self._lex_total = sum(self.lexicon.values())
        self._lex_bits = {w: -math.log2(c / self._lex_total) for w, c in self.lexicon.items()}
        self._max_word = max((len(w) for w in self.lexicon), default=1)
        stream = [s for w in train for s in w]
        self.alphabet = sorted(set(stream))
        self.uni = Counter(stream)
        self.bi = Counter(zip(stream, stream[1:]))
        self.tri = Counter(zip(stream, stream[1:], stream[2:]))
        self.n_uni = len(stream)
        self._bi_ctx = Counter(stream[:-1])
        self._tri_ctx = Counter(zip(stream, stream[1:]))
        self.ioc = ioc(stream)
        self.train_symbols = self.n_uni

    def _silent_set(self, silent: str, exclude: str | None) -> frozenset[str]:
        tag = silent_tag(silent)
        if not tag:
            return frozenset()
        if silent == "vowels":
            return VOWELS
        counts = Counter(c for w in self._words(exclude=exclude) for c in w)
        if exclude:
            counts.update(c for w in self._words(only=exclude) for c in w)
        ranked = sorted(counts, key=lambda c: (-counts[c], c))
        return frozenset(ranked[: int(tag.removeprefix("_st"))])

    def _words(self, exclude: str | None = None, only: str | None = None) -> list[str]:
        words = []
        paths = [Path("period") / f"{only}.txt"] if only else sorted(Path("period").glob(f"{self.group}_*.txt"))
        for path in paths:
            if exclude and path.stem == exclude:
                continue
            text = strip_diacritics(path.read_text(encoding="utf-8", errors="replace").lower())
            for raw in WORD.findall(text):
                w = self.written(raw)
                if w:
                    words.append(w)
        return words

    def fold_word(self, word: str) -> str:
        return "".join(self.fold.get(c, c) for c in word)

    def written(self, word: str) -> str:
        """The word folded, without the silent classes: what the scribe wrote of it."""
        return "".join(c for c in self.fold_word(word) if c not in self.silent)

    def fold_text(self, text: str) -> list[str]:
        """A text in the language -> stream of classes, spaces and silent classes dropped (what a decoder would produce)."""
        return [s for w in WORD.findall(strip_diacritics(text.lower())) for s in self.written(w)]

    def prob(self, a, b, c) -> float:
        v = len(self.alphabet) + 1
        p1 = (self.uni.get(c, 0) + 1) / (self.n_uni + v)
        p2 = (self.bi.get((b, c), 0) + 1) / (self._bi_ctx.get(b, 0) + v)
        p3 = (self.tri.get((a, b, c), 0) + 1) / (self._tri_ctx.get((a, b), 0) + v)
        return 0.6 * p3 + 0.3 * p2 + 0.1 * p1

    def bits(self, stream: Sequence[Hashable]) -> float:
        """Mean bits per symbol under the trigram model; the first two symbols are scored by what is available."""
        if not stream:
            return 0.0
        total = 0.0
        prev2 = prev1 = None
        for s in stream:
            total -= math.log2(self.prob(prev2, prev1, s))
            prev2, prev1 = prev1, s
        return total / len(stream)

    def segment(self, stream: Sequence[str], min_len: int = 5) -> tuple[list[str], float]:
        """Viterbi cut of the stream into lexicon words; symbols no word covers become one-letter pieces at
        UNKNOWN_WORD_BITS each. Returns (pieces, share of symbols inside lexicon words of >= min_len symbols)."""
        n = len(stream)
        best = [math.inf] * (n + 1)
        back = [0] * (n + 1)
        best[0] = 0.0
        for i in range(1, n + 1):
            for k in range(1, min(self._max_word, i) + 1):
                piece = "".join(stream[i - k:i])
                cost = self._lex_bits.get(piece)
                if cost is None:
                    if k != 1:
                        continue
                    cost = UNKNOWN_WORD_BITS
                if best[i - k] + cost < best[i]:
                    best[i] = best[i - k] + cost
                    back[i] = k
        pieces, i = [], n
        while i > 0:
            pieces.append("".join(stream[i - back[i]:i]))
            i -= back[i]
        pieces.reverse()
        covered = sum(len(p) for p in pieces if p in self.lexicon and len(p) >= min_len)
        return pieces, covered / n if n else 0.0

    def control(self, n: int, rng: random.Random) -> list[str]:
        """n symbols of held-out text of the language, as a stream without spaces."""
        stream = [s for w in self.held_out for s in w]
        if len(stream) <= n:
            return stream
        start = rng.randrange(len(stream) - n)
        return stream[start:start + n]

    def __repr__(self) -> str:
        silent = f", silent={self.silent_name!r}" if self.silent else ""
        return f"Language({self.group!r}, fold={self.fold_name!r}{silent}, alphabet={len(self.alphabet)}, symbols={self.train_symbols}, lexicon={len(self.lexicon)})"


def main() -> None:
    groups = sys.argv[1:] or ["latin"]
    rng = random.Random(1)
    n = 1500
    langs = {g: Language(g, "medieval") for g in groups}
    for g, lang in langs.items():
        print(f"== {lang}")
        own = lang.control(n, rng)
        sh = shuffled(own, rng)
        print(f"   ioc of the language {lang.ioc:.4f}; held-out window of {len(own)}: ioc {ioc(own):.4f}, shuffled {ioc(sh):.4f}")
        print(f"   bits per symbol: own held-out {lang.bits(own):.2f}, shuffled {lang.bits(sh):.2f}, threshold (5 % of 100 shuffles) {threshold(lang.bits, own, rng):.2f}")
        for other, ol in langs.items():
            if other != g:
                print(f"   bits on {other} held-out: {lang.bits(ol.control(n, rng)):.2f}")
        pieces, share = lang.segment(own[:300])
        print(f"   segment of 300 own symbols: share in lexicon words >= 5: {share:.2f}; first pieces: {' '.join(pieces[:12])}")
        pieces, share = lang.segment(sh[:300])
        print(f"   segment of 300 shuffled symbols: share {share:.2f}; first pieces: {' '.join(pieces[:12])}")
        print()


if __name__ == "__main__":
    main()
