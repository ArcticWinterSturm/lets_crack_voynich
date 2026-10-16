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
import numpy
import unicodedata
from pathlib import Path
from collections import Counter
from collections import defaultdict
from lines import voynich_paragraphs
from period_battery import load_period_samples

CHUNK = 200
GRID = (0, 0.005, 0.01, 0.02, 0.03) + tuple(i / 20 for i in range(1, 20))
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
    """
    Held-out bits per word of the unigram, the class bigram (its weight mu best on GRID) and the word bigram (its
    weight lambda best on GRID, over the class bigram at that mu). Every test event's counts are read once; the
    grid is a matrix over the events.
    """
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
    transition_totals = {k: sum(row.values()) for k, row in transitions.items()}
    successor_totals = {k: sum(row.values()) for k, row in successors.items()}
    classes = Counter(cls(w) for line in train for w in line)
    class_total = sum(classes.values())
    vocabulary = len(words) + 1

    events = [(previous, w) for line in test for previous, w in zip([None] + line[:-1], line)]
    if not events:
        raise ZeroDivisionError("no test words")

    n = len(events)
    unigram_p, in_class_p, base_p = numpy.empty(n), numpy.empty(n), numpy.empty(n)
    class_hits, class_rows = numpy.zeros(n), numpy.ones(n)
    word_hits, word_rows = numpy.zeros(n), numpy.ones(n)
    has_class_row, has_word_row = numpy.zeros(n, dtype=bool), numpy.zeros(n, dtype=bool)
    for e, (previous, w) in enumerate(events):
        k = cls(w)
        members = in_class.get(k, {})
        unigram_p[e] = (words[w] + 0.5) / (total + 0.5 * vocabulary)
        in_class_p[e] = (members.get(w, 0) + 0.5) / (class_count.get(k, 0) + 0.5 * (len(members) + 1))
        base_p[e] = (classes[k] + 0.5) / (class_total + 0.5 * (len(classes) + 1))
        if not previous:
            continue

        row = transitions.get(cls(previous))
        if row:
            has_class_row[e], class_hits[e], class_rows[e] = True, row[k], transition_totals[cls(previous)]
        row = successors.get(context(previous))
        if row:
            has_word_row[e], word_hits[e], word_rows[e] = True, row[w], successor_totals[context(previous)]

    grid = numpy.array(GRID)[:, None]
    bits = lambda p: -numpy.log2(p).sum(axis=-1) / n
    class_p = numpy.where(has_class_row, grid * class_hits / class_rows + (1 - grid) * base_p, base_p)
    by_mu = bits(class_p * in_class_p)
    best = int(numpy.argmin(by_mu))
    backoff = class_p[best] * in_class_p
    word_p = numpy.where(has_word_row & (grid != 0), grid * word_hits / word_rows + (1 - grid) * backoff, backoff)
    return float(bits(unigram_p)), float(by_mu[best]), float(bits(word_p).min())


if __name__ == "__main__":
    main()
