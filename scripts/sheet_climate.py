"""
How many independent "knobs" does the sheet climate have?

Every sheet (bifolio) gets a profile: square roots of the shares of its endings, prefixes and most frequent
cores (the square root makes coin-toss noise the same size for every share). Principal axes of the profiles
are compared with the same words dealt to the sheets at random: axes that stand above that noise are real
knobs. One knob = a single gradual change (time, practice, the A-to-B slide); many = every sheet its own mood.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/sheet_climate.py
"""

from __future__ import annotations

import random
import numpy as np
from pages import voynich_pages
from collections import Counter
from collections import defaultdict
from word_parts import parts

GROUPS = {
    "herbal A, hand 1": (("H", "A", "1"),),
    "stars B, hand 3": (("S", "B", "3"),),
    "balneo B, hand 2": (("B", "B", "2"),),
    "all B": (("S", "B", "3"), ("B", "B", "2"), ("H", "B", "2"), ("T", "B", "2"), ("C", "B", "2"), ("H", "B", "3"), ("H", "B", "5")),
    "whole manuscript": None,
}
CORES = 12
SHUFFLES = 200
MINIMUM_WORDS = 80
AXES = 6

Parts = tuple[str, str, str]


def main() -> None:
    rng = random.Random(23)
    pages = voynich_pages()
    for name, members in GROUPS.items():
        sheets = defaultdict(list)
        for p in pages:
            if members is None or (p.section, p.language, p.hand) in members:
                sheets[p.quire, p.sheet].extend(parts(w) for w in p.words)
        sheets = {key: words for key, words in sheets.items() if len(words) >= MINIMUM_WORDS}
        report(name, sheets, rng)


def report(name: str, sheets: dict[tuple[str, str], list[Parts]], rng: random.Random) -> None:
    keys = sorted(sheets)
    features = feature_names([t for words in sheets.values() for t in words])
    observed, axes, scores = spectrum(profiles([sheets[k] for k in keys], features))

    flat = [t for k in keys for t in sheets[k]]
    nulls = []
    for _ in range(SHUFFLES):
        rng.shuffle(flat)
        feed = iter(flat)
        nulls.append(spectrum(profiles([[next(feed) for _ in sheets[k]] for k in keys], features))[0])
    nulls = np.array(nulls)

    print(f"\n=== {name}: {len(keys)} sheets, {len(flat)} words, {len(features)} features")
    print("  axis  variance   shuffled (mean, max)   ratio")
    for i in range(min(AXES, len(observed))):
        print(f"  {i + 1:>4}{observed[i]:10.5f}{nulls[:, i].mean():12.5f}{nulls[:, i].max():9.5f}{observed[i] / nulls[:, i].mean():8.1f}")
    real = int(sum(observed[i] > nulls[:, i].max() for i in range(len(observed))))
    excess = observed.sum() - nulls.sum(1).mean()
    print(f"  axes above every shuffle: {real}; first axis carries {max(observed[0] - nulls[:, 0].mean(), 0) / excess:.0%} of the variance above noise, first two {max(observed[:2].sum() - nulls[:, :2].sum(1).mean(), 0) / excess:.0%}")
    for i in range(min(2, len(axes))):
        order = np.argsort(axes[i])
        low = ", ".join(f"{features[j][0][0]}:{features[j][1]} {axes[i][j]:+.2f}" for j in order[:5])
        high = ", ".join(f"{features[j][0][0]}:{features[j][1]} {axes[i][j]:+.2f}" for j in order[::-1][:5])
        print(f"  axis {i + 1} one end: {high}\n         other end: {low}")
    order = np.argsort(scores[:, 0])
    print("  sheets along axis 1: " + " ".join(f"{keys[j][0]}{keys[j][1]}" for j in order))


def feature_names(tokens: list[Parts]) -> list[tuple[str, str]]:
    names = []
    for index, kind in enumerate(("prefix", "core", "ending")):
        values = Counter(t[index] for t in tokens)
        keep = [v for v, _ in values.most_common(CORES)] if kind == "core" else sorted(values)
        names.extend((kind, v) for v in keep)
    return names


def profiles(sheets: list[list[Parts]], features: list[tuple[str, str]]) -> np.ndarray:
    index = {"prefix": 0, "core": 1, "ending": 2}
    rows = []
    for words in sheets:
        counts = [Counter(t[i] for t in words) for i in range(3)]
        rows.append([np.sqrt(counts[index[kind]][value] / len(words)) for kind, value in features])
    return np.array(rows)


def spectrum(matrix: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    centered = matrix - matrix.mean(0)
    u, s, vt = np.linalg.svd(centered, full_matrices=False)
    return s**2 / (len(matrix) - 1), vt, u * s


if __name__ == "__main__":
    main()
