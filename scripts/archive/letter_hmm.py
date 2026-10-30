"""
Hypothesis (b): every Voynich word writes one plaintext letter, with free filler (homophones).

Attack as a homophonic cipher: an HMM whose hidden states are the letters of a candidate language, with the
transition matrix fixed to that language's letter bigrams (with or without the space as a letter), and
emissions P(word | letter) learned by EM on the even paragraphs. Score: held-out bits per word on the odd
paragraphs, relative to the same HMM with independent states (letter unigrams only). Relabelling the states
changes nothing, so the comparison that can discriminate is between languages: under (b) with plaintext L,
L's transitions should fit best. Calibration: the simulated cipher of class_search.py (Italian underneath).
Control: the same text with words shuffled inside each paragraph.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/letter_hmm.py
"""

from __future__ import annotations

import random
import unicodedata
import numpy as np
from pathlib import Path
from collections import Counter
from lines import voynich_paragraphs
from class_search import letter_cipher
from period_battery import load_period_samples

ITERATIONS = 40
RESTARTS = 3
ALPHA = 0.1
LANGUAGES = ("italian", "latin", "occitan", "castilian", "mhg", "oldczech")

Sequence = list[str]


def main() -> None:
    rng = random.Random(61)
    samples = load_period_samples(Path("period"))
    models = {}
    for name in LANGUAGES:
        for space in (False, True):
            models[f"{name}{' +space' if space else ''}"] = transitions(samples[name], space)

    B = [[["".join(w) for w in line] for line in p] for p in voynich_paragraphs("B")]
    flat = [line for p in B for line in p]
    feed = iter(letter_cipher(flat, random.Random(21)))
    cipher = [[next(feed) for _ in p] for p in B]
    texts = {
        "cipher sim (Italian, no space)": [[w for line in p for w in line] for p in cipher],
        "Voynich B": [[w for line in p for w in line] for p in B],
        "Voynich A": [[w for line in p for w in line] for p in [[["".join(w) for w in line] for line in q] for q in voynich_paragraphs("A")]],
    }
    for name in list(texts):
        texts[f"{name}, shuffled in paragraph"] = [rng.sample(s, len(s)) for s in texts[name]]

    np_rng = np.random.default_rng(62)
    for text_name, paragraphs in texts.items():
        train = [s for i, s in enumerate(paragraphs) if i % 2 == 0]
        test = [s for i, s in enumerate(paragraphs) if i % 2 == 1]
        vocabulary = {w: i for i, w in enumerate(sorted({w for s in paragraphs for w in s}))}
        rows = []
        for model_name, (transition, start) in models.items():
            gain = held_out_gain(train, test, vocabulary, transition, start, np_rng)
            rows.append((gain, model_name))
        rows.sort(reverse=True)
        print(f"\n== {text_name}: held-out gain of letter transitions (bits/word)")
        print("   " + "  ".join(f"{m} {g:+.3f}" for g, m in rows), flush=True)


def normalize(word: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", word.lower()) if "a" <= c <= "z")


def transitions(words: list[str], space: bool) -> tuple[np.ndarray, np.ndarray]:
    stream = []
    for w in words:
        stream.extend(normalize(w))
        if space:
            stream.append(" ")
    letters = sorted(set(stream))
    index = {c: i for i, c in enumerate(letters)}
    counts = np.full((len(letters), len(letters)), 0.5)
    for a, b in zip(stream, stream[1:]):
        counts[index[a], index[b]] += 1
    unigram = Counter(stream)
    start = np.array([unigram[c] for c in letters], dtype=float)
    return counts / counts.sum(1, keepdims=True), start / start.sum()


def held_out_gain(train, test, vocabulary, transition, start, rng) -> float:
    independent = np.tile(start, (len(start), 1))
    best = max((fit(train, vocabulary, transition, start, rng) for _ in range(RESTARTS)), key=lambda r: r[1])[0]
    best_independent = max((fit(train, vocabulary, independent, start, rng) for _ in range(RESTARTS)), key=lambda r: r[1])[0]
    return (log_likelihood(test, vocabulary, transition, start, best) - log_likelihood(test, vocabulary, independent, start, best_independent)) / sum(map(len, test))


def fit(train, vocabulary, transition, start, rng) -> tuple[np.ndarray, float]:
    states = len(start)
    emission = rng.dirichlet(np.ones(len(vocabulary)), size=states)
    total = 0.0
    for _ in range(ITERATIONS):
        counts = np.full((states, len(vocabulary)), ALPHA / len(vocabulary))
        total = 0.0
        for sequence in train:
            observed = [vocabulary[w] for w in sequence]
            posterior, ll = forward_backward(observed, transition, start, emission)
            total += ll
            np.add.at(counts.T, observed, posterior)
        emission = counts / counts.sum(1, keepdims=True)
    return emission, total


def forward_backward(observed, transition, start, emission) -> tuple[np.ndarray, float]:
    likelihood = emission[:, observed].T
    n, states = likelihood.shape
    alpha = np.zeros((n, states))
    scale = np.zeros(n)
    alpha[0] = start * likelihood[0]
    scale[0] = alpha[0].sum()
    alpha[0] /= scale[0]
    for t in range(1, n):
        alpha[t] = (alpha[t - 1] @ transition) * likelihood[t]
        scale[t] = alpha[t].sum()
        alpha[t] /= scale[t]
    beta = np.ones((n, states))
    for t in range(n - 2, -1, -1):
        beta[t] = transition @ (likelihood[t + 1] * beta[t + 1]) / scale[t + 1]
    posterior = alpha * beta
    posterior /= posterior.sum(1, keepdims=True)
    return posterior, float(np.log2(scale).sum())


def log_likelihood(test, vocabulary, transition, start, emission) -> float:
    return sum(forward_backward([vocabulary[w] for w in s], transition, start, emission)[1] for s in test)


if __name__ == "__main__":
    main()
