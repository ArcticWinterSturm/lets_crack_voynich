"""
Letter cipher with nulls: an HMM that lets the letter chain run through filler words.

Hidden state = (last real letter L, whether the current word is real or a null). From any state with last
letter L the next word is a null with probability p (state (L, null)) or a real word for letter L' with
probability (1 - p) * T[L, L'], T fixed to a language's letter bigrams. All null states share one emission
distribution; real states have their own emissions P(word | letter); emissions and p are learned by EM on the
even paragraphs. Score: held-out bits per word against the same model with independent letters, real text
minus the same text shuffled inside paragraphs. letter_hmm.py without the null states is blind to a letter
cipher with 50 % nulls.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/null_hmm.py
"""

from __future__ import annotations

import random
import numpy as np
from pathlib import Path
from letter_hmm import transitions
from lines import voynich_paragraphs
from class_search import letter_cipher
from letter_hmm import forward_backward
from period_battery import load_period_samples

ITERATIONS = 40
RESTARTS = 3
ALPHA = 0.1
LANGUAGES = ("italian", "latin", "occitan", "castilian", "mhg", "oldczech")


def main() -> None:
    rng = random.Random(81)
    np_rng = np.random.default_rng(82)
    samples = load_period_samples(Path("period"))
    models = {name: transitions(samples[name], False) for name in LANGUAGES}

    B = [[["".join(w) for w in line] for line in p] for p in voynich_paragraphs("B")]
    flat = [line for p in B for line in p]
    vocabulary_words = [w for line in flat for w in line]
    texts = {}
    for nulls in (0.0, 0.5):
        feed = iter([w for line in letter_cipher(flat, random.Random(21)) for w in line])
        texts[f"cipher sim Italian, {int(nulls * 100)} % nulls"] = [[rng.choice(vocabulary_words) if rng.random() < nulls else next(feed) for line in p for _ in line] for p in B]
    texts["Voynich B"] = [[w for line in p for w in line] for p in B]
    texts["Voynich A"] = [["".join(w) for line in p for w in line] for p in voynich_paragraphs("A")]

    for name, paragraphs in texts.items():
        shuffled = [rng.sample(s, len(s)) for s in paragraphs]
        vocabulary = {w: i for i, w in enumerate(sorted({w for s in paragraphs for w in s}))}
        cells = []
        for model_name, (transition, start) in models.items():
            real = gain(paragraphs, vocabulary, transition, start, np_rng)
            control = gain(shuffled, vocabulary, transition, start, np_rng)
            cells.append(f"{model_name} {real[0] - control[0]:+.3f} (p {real[1]:.2f})")
        print(f"  {name:<32}" + "  ".join(cells), flush=True)


def augmented(transition: np.ndarray, start: np.ndarray, p: float) -> tuple[np.ndarray, np.ndarray]:
    n = len(start)
    big = np.zeros((2 * n, 2 * n))
    for source in (0, n):
        big[source : source + n, :n] = (1 - p) * transition
        big[source : source + n, n:] = p * np.eye(n)
    first = np.concatenate([(1 - p) * start, p * start])
    return big, first


def gain(paragraphs, vocabulary, transition, start, rng) -> tuple[float, float]:
    train = [s for i, s in enumerate(paragraphs) if i % 2 == 0]
    test = [s for i, s in enumerate(paragraphs) if i % 2 == 1]
    independent = np.tile(start, (len(start), 1))
    chain = max((fit(train, vocabulary, transition, start, rng) for _ in range(RESTARTS)), key=lambda r: r[2])
    flat = max((fit(train, vocabulary, independent, start, rng) for _ in range(RESTARTS)), key=lambda r: r[2])
    tokens = sum(map(len, test))
    return (score(test, vocabulary, transition, start, *chain[:2]) - score(test, vocabulary, independent, start, *flat[:2])) / tokens, chain[1]


def fit(train, vocabulary, transition, start, rng) -> tuple[np.ndarray, float, float]:
    n = len(start)
    real = rng.dirichlet(np.ones(len(vocabulary)), size=n)
    null = rng.dirichlet(np.ones(len(vocabulary)))
    p = 0.3
    total = 0.0
    for _ in range(ITERATIONS):
        big, first = augmented(transition, start, p)
        emission = np.vstack([real, np.tile(null, (n, 1))])
        counts = np.full((2 * n, len(vocabulary)), ALPHA / len(vocabulary))
        total, null_share, tokens = 0.0, 0.0, 0
        for sequence in train:
            observed = [vocabulary[w] for w in sequence]
            posterior, ll = forward_backward(observed, big, first, emission)
            total += ll
            np.add.at(counts.T, observed, posterior)
            null_share += posterior[:, n:].sum()
            tokens += len(observed)
        real = counts[:n] / counts[:n].sum(1, keepdims=True)
        null = counts[n:].sum(0) / counts[n:].sum()
        p = min(max(null_share / tokens, 0.01), 0.95)
    return np.vstack([real, null]), p, total


def score(test, vocabulary, transition, start, emissions, p) -> float:
    n = len(start)
    big, first = augmented(transition, start, p)
    emission = np.vstack([emissions[:n], np.tile(emissions[n], (n, 1))])
    return sum(forward_backward([vocabulary[w] for w in s], big, first, emission)[1] for s in test)


if __name__ == "__main__":
    main()
