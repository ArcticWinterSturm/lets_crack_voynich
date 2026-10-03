"""
Is there any hidden sequence behind the words? Search for the word partition with the best class bigram.

If each word carried a plaintext letter (or any discrete state) plus random filler, the word bigram would
be diluted to nothing, but the right partition of the vocabulary into classes would restore the letter
bigram. The exchange algorithm (Kneser & Ney 1993 / Brown clustering objective: mutual information of
adjacent classes) finds a K-class partition of the words seen at least MIN_COUNT times on the training
half; rare words keep a class of their own by first and last sign. The gain is then measured held out:
class bigram P(class | previous class) * P(word | class) over the unigram.

Calibration: single real texts, and a simulated letter cipher: every Voynich B word type is assigned to a
random letter of the Italian alphabet and each plaintext letter is written by drawing a word of its set by
frequency (open vocabulary, Voynich-like words, the letter sequence of real Italian underneath).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/class_search.py
"""

from __future__ import annotations

import math
import random
import numpy as np
from lm_gain import chunked
from lm_gain import read_text
from collections import Counter
from collections import defaultdict
from lines import voynich_paragraphs

K = 20
MIN_COUNT = 3
SWEEPS = 8
TEXTS = (
    "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento",
    "latin_platearius_practica",
    "enhg_meisterlieder_hans_folz",
    "latin_de_bury_philobiblon",
    "hebrew_rashi_torah",
)

Line = list[str]


def main() -> None:
    rng = random.Random(21)
    print(f"  {'':<34}{'train MI':>10}{'held-out gain':>15}   (bits/word; K={K})")
    voynich = {}
    for language in ("B", "A"):
        lines = [["".join(w) for w in line] for p in voynich_paragraphs(language) for line in p]
        voynich[language] = lines
        report(f"Voynich {language}", lines, rng)
        report(f"Voynich {language} interior", [l[1:-1] for l in lines if len(l) > 4], rng)
    for name in TEXTS:
        report(name[:34], chunked(read_text(name)[:24_000], 10), rng)
    report("letter cipher (Italian, B words)", letter_cipher(voynich["B"], rng), rng)
    report("letter cipher, shuffled letters", letter_cipher(voynich["B"], rng, shuffle=True), rng)


def letter_cipher(template: list[Line], rng: random.Random, shuffle: bool = False) -> list[Line]:
    letters = [c for c in "".join(read_text("italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento")[:30_000]) if c.isalpha()]
    if shuffle:
        rng.shuffle(letters)
    alphabet = sorted(set(letters))
    frequency = Counter(w for line in template for w in line)
    sets = defaultdict(list)
    for w in frequency:
        sets[rng.choice(alphabet)].append(w)
    feed = iter(letters)
    lines = []
    for line in template:
        out = []
        for _ in line:
            options = sets[next(feed)] or list(frequency)
            out.append(rng.choices(options, weights=[frequency[w] for w in options])[0])
        lines.append(out)
    return lines


def report(name: str, lines: list[Line], rng: random.Random) -> None:
    blocks = [lines[i : i + 20] for i in range(0, len(lines), 20)]
    train = [line for i, b in enumerate(blocks) if i % 2 == 0 for line in b]
    test = [line for i, b in enumerate(blocks) if i % 2 == 1 for line in b]
    partition, mi = exchange(train, rng)
    print(f"  {name:<34}{mi:10.3f}{held_out_gain(train, test, partition):15.3f}", flush=True)


def fallback(word: str) -> str:
    return f"~{word[0]}{word[-1]}"


def exchange(train: list[Line], rng: random.Random) -> tuple[dict[str, str], float]:
    counts = Counter(w for line in train for w in line)
    frequent = [w for w, c in counts.items() if c >= MIN_COUNT]
    rare_classes = sorted({fallback(w) for w, c in counts.items() if c < MIN_COUNT})
    index = {w: i for i, w in enumerate(frequent)}
    total_classes = K + len(rare_classes)
    rare_index = {r: K + i for i, r in enumerate(rare_classes)}
    assign = np.array([rng.randrange(K) for _ in frequent])
    token = lambda w: ("f", index[w]) if w in index else ("r", rare_index[fallback(w)])
    pairs = [(token(a), token(b)) for line in train for a, b in zip(line, line[1:])]

    left_of = defaultdict(Counter)
    right_of = defaultdict(Counter)
    for a, b in pairs:
        if a[0] == "f":
            right_of[a[1]][b] += 1
        if b[0] == "f":
            left_of[b[1]][a] += 1

    cls = lambda t: assign[t[1]] if t[0] == "f" else t[1]
    bigram = np.zeros((total_classes, total_classes))
    for a, b in pairs:
        bigram[cls(a), cls(b)] += 1

    def objective() -> float:
        n = bigram.sum()
        nz = bigram[bigram > 0]
        rows, cols = bigram.sum(1), bigram.sum(0)
        return (np.sum(nz * np.log2(nz)) - np.sum(rows[rows > 0] * np.log2(rows[rows > 0])) - np.sum(cols[cols > 0] * np.log2(cols[cols > 0]))) / n + math.log2(n)

    def move(i: int, target: int) -> None:
        source = assign[i]
        for t, c in right_of[i].items():
            other = cls(t) if t != ("f", i) else None
            if other is None:
                bigram[source, source] -= c
                bigram[target, target] += c
            else:
                bigram[source, other] -= c
                bigram[target, other] += c
        for t, c in left_of[i].items():
            if t == ("f", i):
                continue
            other = cls(t)
            bigram[other, source] -= c
            bigram[other, target] += c
        assign[i] = target

    for _ in range(SWEEPS):
        changed = 0
        for i in rng.sample(range(len(frequent)), len(frequent)):
            start = assign[i]
            best_score = objective()
            for target in range(K):
                previous = assign[i]
                if target == previous:
                    continue
                move(i, target)
                score = objective()
                if score > best_score + 1e-12:
                    best_score = score
                else:
                    move(i, previous)
            changed += assign[i] != start
        if not changed:
            break

    partition = {w: f"c{assign[i]}" for w, i in index.items()}
    return partition, objective()


def held_out_gain(train: list[Line], test: list[Line], partition: dict[str, str]) -> float:
    cls = lambda w: partition.get(w) or fallback(w)
    words = Counter(w for line in train for w in line)
    total = sum(words.values())
    vocabulary = len(words) + 1
    in_class = defaultdict(Counter)
    for w, c in words.items():
        in_class[cls(w)][w] += c
    classes = Counter({k: sum(v.values()) for k, v in in_class.items()})
    class_total = sum(classes.values())
    transitions = defaultdict(Counter)
    for line in train:
        for a, b in zip(line, line[1:]):
            transitions[cls(a)][cls(b)] += 1

    p_unigram = lambda w: (words[w] + 0.5) / (total + 0.5 * vocabulary)
    p_in_class = lambda w: (in_class[cls(w)][w] + 0.5) / (classes[cls(w)] + 0.5 * (len(in_class[cls(w)]) + 1))
    p_base = lambda k: (classes[k] + 0.5) / (class_total + 0.5 * (len(classes) + 1))

    def p_model(w: str, previous: str | None, mu: float) -> float:
        row = transitions.get(cls(previous)) if previous else None
        k = cls(w)
        p = mu * row[k] / sum(row.values()) + (1 - mu) * p_base(k) if row else p_base(k)
        return p * p_in_class(w)

    events = [(previous, w) for line in test for previous, w in zip([None] + line[:-1], line)]
    bits = lambda f: -sum(math.log2(f(prev, w)) for prev, w in events) / len(events)
    unigram = bits(lambda prev, w: p_unigram(w))
    return unigram - min(bits(lambda prev, w: p_model(w, prev, mu)) for mu in (0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9))


if __name__ == "__main__":
    main()
