from __future__ import annotations

import re
import numpy as np
from scipy.optimize import nnls
from glyphs.words import WordCandidate
from glyphs.build_words import load_words

BOOTSTRAPS = 300
I_RUN = re.compile(r"i+")


def main() -> None:
    _, kept = load_words()
    for scribe in ("3", "2", "1"):
        words = [word for word in kept if word.scribe == scribe]
        if len(words) < 100:
            print("scribe", scribe, "only", len(words), "words, skipped")
            continue

        report_widths(scribe, words)


def tokenize_word(eva: str) -> list[str]:
    """
    EVA glyphs, with each run of i's as one token I1, I2, I3 (a run is *not* assumed to be a count).
    """
    tokens, position = [], 0
    for match in I_RUN.finditer(eva):
        tokens += list(eva[position : match.start()])
        tokens.append(f"I{min(len(match.group()), 3)}")
        position = match.end()

    tokens += list(eva[position:])
    return tokens


def fit_widths(words: list[WordCandidate], vocabulary: list[str]) -> np.ndarray:
    index = {token: i for i, token in enumerate(vocabulary)}
    matrix = np.zeros((len(words), len(vocabulary)))
    for row, word in enumerate(words):
        for token in tokenize_word(word.eva):
            matrix[row, index[token]] += 1

    widths = np.array([word.x_end - word.x_start for word in words], dtype=float)
    solution, _ = nnls(matrix, widths)
    return solution


def report_widths(scribe: str, words: list[WordCandidate]) -> None:
    vocabulary = sorted({token for word in words for token in tokenize_word(word.eva)})
    counts = {token: sum(tokenize_word(w.eva).count(token) for w in words) for token in vocabulary}
    vocabulary = [token for token in vocabulary if counts[token] >= 15]
    words = [w for w in words if all(token in vocabulary for token in tokenize_word(w.eva))]
    rng = np.random.RandomState(0)
    samples = []
    for _ in range(BOOTSTRAPS):
        chosen = [words[i] for i in rng.randint(0, len(words), len(words))]
        samples.append(fit_widths(chosen, vocabulary))

    samples = np.array(samples)
    print(f"\nscribe {scribe}: {len(words)} words, NNLS width per token in px (bootstrap 90% interval)")
    for i, token in enumerate(vocabulary):
        low, high = np.percentile(samples[:, i], [5, 95])
        print(f"  {token:>3}: {np.median(samples[:, i]):6.1f}  [{low:5.1f}, {high:5.1f}]  n={counts[token]}")

    for numerator in ("I2", "I3"):
        if numerator in vocabulary and "I1" in vocabulary:
            ratio = samples[:, vocabulary.index(numerator)] / np.maximum(samples[:, vocabulary.index("I1")], 1e-6)
            print(f"  ratio {numerator}/I1: {np.median(ratio):.2f}  [{np.percentile(ratio, 5):.2f}, {np.percentile(ratio, 95):.2f}]  (2 or 3 = stroke count)")


if __name__ == "__main__":
    main()
