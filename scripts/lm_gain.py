"""
Held-out bits per word under three interpolated language models (one weight each, best on a grid): unigram, class bigram and word bigram.

The class of a word is its first sign after the gallows prefix (qo-, o-, q-) and its last sign; for the
languages its first and last letter. Class bigram: P(class | previous class) * P(word | class). Word
bigram: P(word | previous word) interpolated with the class bigram. Trained on
even chunks, tested on odd chunks; unseen words get the unigram floor of the class. The gain of the word
bigram over the class bigram is what the identity of the previous word adds.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/lm_gain.py
"""

from __future__ import annotations

import re
import math
import unicodedata
from pathlib import Path
from collections import Counter
from collections import defaultdict
from lines import voynich_paragraphs
from period_battery import load_period_samples

CHUNK = 200
TEXTS = (
    "latin_platearius_practica",
    "latin_herbarium_egerton747",
    "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento",
    "italianmed_aldobrandino_libro_cura_malattie",
    "hebrew_rashi_torah",
    "arabic_razi_mansuri",
)

Line = list[str]


def main() -> None:
    print(f"  {'':<34}{'unigram':>9}{'class bi':>10}{'word bi':>9}{'class gain':>12}{'word gain':>11}   (held-out bits/word)")
    for language in ("B", "A"):
        lines = [["".join(w) for w in line] for p in voynich_paragraphs(language) for line in p]
        report(f"Voynich {language}", lines, voynich_class)
    samples = load_period_samples(Path("period"))
    for name in ("italian", "latin", "castilian", "mhg", "oldczech"):
        words = samples[name]
        report(name, chunked(words, 10), letter_class)
    for name in TEXTS:
        report(name[:34], chunked(read_text(name)[:40_000], 10), letter_class)


def voynich_class(word: str) -> str:
    stem = word[2:] if word.startswith("qo") and len(word) > 2 else word[1:] if word[:1] in ("o", "q") and len(word) > 1 and word[1] in "kp" else word
    head = "ch" if stem.startswith(("ch", "sh")) else stem[0]
    return head + word[-1]


def letter_class(word: str) -> str:
    return word[0] + word[-1]


def read_text(name: str) -> list[str]:
    text = unicodedata.normalize("NFD", Path(f"period/{name}.txt").read_text().lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.findall(r"[^\W\d_]+", text)


def chunked(words: list[str], size: int) -> list[Line]:
    return [words[i : i + size] for i in range(0, len(words), size)]


def report(name: str, lines: list[Line], cls) -> None:
    blocks = [lines[i : i + CHUNK // 10] for i in range(0, len(lines), CHUNK // 10)]
    train = [line for i, b in enumerate(blocks) if i % 2 == 0 for line in b]
    test = [line for i, b in enumerate(blocks) if i % 2 == 1 for line in b]
    uni, cbi, wbi = evaluate(train, test, cls)
    print(f"  {name:<34}{uni:9.2f}{cbi:10.2f}{wbi:9.2f}{uni - cbi:12.2f}{cbi - wbi:11.2f}")


def evaluate(train: list[Line], test: list[Line], cls, context=lambda w: w) -> tuple[float, float, float]:
    words = Counter(w for line in train for w in line)
    total = sum(words.values())
    in_class = defaultdict(Counter)
    for w, c in words.items():
        in_class[cls(w)][w] += c
    class_count = {k: sum(v.values()) for k, v in in_class.items()}
    transitions = defaultdict(Counter)
    successors = defaultdict(Counter)
    for line in train:
        for a, b in zip(line, line[1:]):
            transitions[cls(a)][cls(b)] += 1
            successors[context(a)][b] += 1
    classes = Counter(cls(w) for line in train for w in line)
    class_total = sum(classes.values())
    vocabulary = len(words) + 1

    def p_unigram(w: str) -> float:
        return (words[w] + 0.5) / (total + 0.5 * vocabulary)

    def p_in_class(w: str) -> float:
        k = cls(w)
        size = len(in_class[k]) + 1
        return (in_class[k][w] + 0.5) / (class_count.get(k, 0) + 0.5 * size)

    def p_class(k: str, previous: str | None, mu: float) -> float:
        base = (classes[k] + 0.5) / (class_total + 0.5 * (len(classes) + 1))
        row = transitions[cls(previous)] if previous else None
        if not row:
            return base
        return mu * row[k] / sum(row.values()) + (1 - mu) * base

    def p_word(w: str, previous: str | None, mu: float, lam: float) -> float:
        backoff = p_class(cls(w), previous, mu) * p_in_class(w)
        row = successors.get(context(previous)) if previous else None
        if not row or not lam:
            return backoff
        return lam * row[w] / sum(row.values()) + (1 - lam) * backoff

    events = [(previous, w) for line in test for previous, w in zip([None] + line[:-1], line)]
    bits = lambda f: -sum(math.log2(f(prev, w)) for prev, w in events) / len(events)
    grid = [0, 0.005, 0.01, 0.02, 0.03] + [i / 20 for i in range(1, 20)]
    unigram = bits(lambda prev, w: p_unigram(w))
    mu = min(grid, key=lambda m: bits(lambda prev, w: p_word(w, prev, m, 0)))
    class_bigram = bits(lambda prev, w: p_word(w, prev, mu, 0))
    word_bigram = min(bits(lambda prev, w: p_word(w, prev, mu, lam)) for lam in grid)
    return unigram, class_bigram, word_bigram


if __name__ == "__main__":
    main()
