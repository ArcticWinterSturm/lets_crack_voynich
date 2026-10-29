"""
Is a symbol secretly two letters that happen to look alike?

Every occurrence of a symbol has a context: the unit before it and the unit after it
(word boundary included). A model with one "personality" per symbol is compared with a
model with two hidden personalities (latent classes, fitted by EM; within a class the left
and right neighbour are independent). Fitted on even pages, scored on odd pages, so the
extra parameters cannot win by memorising. Score: gain in bits per occurrence.

Calibration: real single letters of Italian and Latin (what one letter scores, positional
behaviour included) against artificially merged letter pairs (what two letters in one
symbol score), with the purity of the split: how well the two classes recover the
original letters.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/split_test.py
"""

from __future__ import annotations

import re
import math
import random
import numpy as np
from pathlib import Path
from q_marker import read_lines
from collections import Counter
from markov_match import plain_words

EVA_UNITS = re.compile(r"c[ktpf]h|[cs]h|.")
OCCURRENCES = 1500
RESTARTS = 8
ITERATIONS = 150
BOUNDARY = "#"
MERGED_PAIRS = {
    "Italian": [("n", "r"), ("e", "o"), ("c", "t"), ("a", "i"), ("l", "s"), ("m", "n"), ("b", "p"), ("d", "t"), ("u", "o")],
    "Latin": [("n", "r"), ("e", "o"), ("c", "t"), ("a", "i"), ("l", "s"), ("m", "n"), ("b", "p"), ("d", "t"), ("u", "i")],
}

Unit = str
Word = list[Unit]
Occurrence = tuple[tuple[Unit, ...], Unit, int]


def main() -> None:
    rng = random.Random(17)
    texts = {
        "Italian": [list(w) for w in plain_words(Path("italian_boccaccio.txt").read_text())[:120_000]],
        "Latin": [list(w) for w in plain_words(Path("latin_caesar.txt").read_text())],
    }

    single_gains = {}
    for language, words in texts.items():
        pages = paginate(words)
        gains = {s: split_gain(occurrences(pages, s), rng)[0] for s in common_symbols(words, 20)}
        single_gains[language] = gains
        print(f"\n== {language}, real single letters: gain in millibits per occurrence")
        print("  " + ", ".join(f"{s} {g * 1000:.0f}" for s, g in sorted(gains.items(), key=lambda kv: -kv[1])))

        print(f"== {language}, artificially merged pairs: gain, purity of the split (0.5 = random, 1 = perfect)")
        for a, b in MERGED_PAIRS[language]:
            merged = [[("X" if u in (a, b) else u) for u in w] for w in words]
            origin = [[u for u in w if u in (a, b)] for w in words]
            gain, purity = split_gain(occurrences(paginate(merged), "X", paginate(origin)), rng)
            print(f"  {a}+{b}: gain {gain * 1000:5.0f}   purity {purity:.2f}")

    report_voynich(rng, single_gains)


def report_voynich(rng: random.Random, single_gains: dict[str, dict[str, float]]) -> None:
    lines = [line for line in read_lines(Path("ZL3b-n.txt")) if line.locus_type == "P"]
    for language in ("A", "B"):
        words = [EVA_UNITS.findall(w) for line in lines if line.language == language for w in line.words if "?" not in w]
        pages = paginate(words)
        gains = {s: split_gain(occurrences(pages, s), rng)[0] for s in common_symbols(words, 22)}
        print(f"\n== Voynich {language} (raw EVA units): gain in millibits per occurrence")
        print("  " + ", ".join(f"{s} {g * 1000:.0f}" for s, g in sorted(gains.items(), key=lambda kv: -kv[1])))

        variants = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh"}
        for pair, target in (("k+t", "k"), ("p+f", "p"), ("ch+sh", "ch")):
            merged = [[variants.get(u, u) for u in w] for w in words]
            original = [[u for u in w if variants.get(u, u) == target] for w in words]
            gain, purity = split_gain(occurrences(paginate(merged), target, paginate(original)), rng)
            print(f"  merged {pair} (known free variants): gain {gain * 1000:5.0f}   purity {purity:.2f}")

    reference = sorted(g for gains in single_gains.values() for g in gains.values())
    print(f"\n  real single letters (Italian + Latin): median {np.median(reference) * 1000:.0f}, 90th percentile {np.percentile(reference, 90) * 1000:.0f}, max {max(reference) * 1000:.0f}")


def paginate(words: list[Word], size: int = 280) -> list[list[Word]]:
    return [words[i : i + size] for i in range(0, len(words), size)]


def common_symbols(words: list[Word], count: int) -> list[Unit]:
    return [s for s, _ in Counter(u for w in words for u in w).most_common(count)]


def occurrences(pages: list[list[Word]], symbol: Unit, origin_pages: list[list[Word]] | None = None) -> list[Occurrence]:
    """
    Word-internal occurrences of `symbol` with two units of context on each side
    (word boundary counts as a unit), the original symbol if known, and page parity.
    """
    output = []
    for page_index, page in enumerate(pages):
        origins = iter(u for w in origin_pages[page_index] for u in w) if origin_pages else None
        for word in page:
            padded = [BOUNDARY, BOUNDARY, *word, BOUNDARY, BOUNDARY]
            for i in range(2, len(padded) - 2):
                if padded[i] != symbol:
                    continue

                original = next(origins) if origins else symbol
                if padded[i - 1] == BOUNDARY or padded[i + 1] == BOUNDARY:
                    continue

                context = (padded[i - 2], padded[i - 1], padded[i + 1], padded[i + 2])
                output.append((context, original, page_index % 2))

    return output


def split_gain(samples: list[Occurrence], rng: random.Random) -> tuple[float, float]:
    """
    Held-out gain (bits per occurrence) of two latent classes over one, and purity of the split.
    """
    train = [s for s in samples if s[2] == 0]
    test = [s for s in samples if s[2] == 1]
    train = rng.sample(train, min(OCCURRENCES, len(train)))
    test = rng.sample(test, min(OCCURRENCES, len(test)))
    width = len(samples[0][0])
    vocabularies = [{v: i for i, v in enumerate(sorted({s[0][f] for s in samples}))} for f in range(width)]
    encode = lambda rows: np.array([[vocabularies[f][r[0][f]] for f in range(width)] for r in rows])
    sizes = [len(v) for v in vocabularies]

    train_x, test_x = encode(train), encode(test)
    one = fit_classes(train_x, sizes, 1, rng)
    two = max((fit_classes(train_x, sizes, 2, rng) for _ in range(RESTARTS)), key=lambda m: m[2])

    gain = (log_likelihood(two, test_x) - log_likelihood(one, test_x)) / len(test)
    return gain, split_purity(two, test_x, [r[1] for r in test])


def fit_classes(x: np.ndarray, sizes: list[int], k: int, rng: random.Random) -> tuple:
    """
    Latent class model: P(context) = sum_z P(z) prod_f P(feature_f | z), fitted by EM with add-0.5 smoothing.
    """
    seed = np.random.default_rng(rng.randrange(2**32))
    responsibility = seed.dirichlet(np.ones(k), size=len(x))
    for _ in range(ITERATIONS):
        weights = responsibility.sum(axis=0) / len(x)
        tables = []
        for f, size in enumerate(sizes):
            table = np.full((k, size), 0.5)
            np.add.at(table.T, x[:, f], responsibility)
            tables.append(table / table.sum(axis=1, keepdims=True))

        joint = class_joint((weights, tables, 0.0), x)
        responsibility = joint / joint.sum(axis=1, keepdims=True)

    return weights, tables, float(np.log2(joint.sum(axis=1)).sum())


def class_joint(model: tuple, x: np.ndarray) -> np.ndarray:
    weights, tables, _ = model
    joint = np.tile(weights, (len(x), 1))
    for f, table in enumerate(tables):
        joint = joint * table[:, x[:, f]].T
    return joint


def log_likelihood(model: tuple, x: np.ndarray) -> float:
    return float(np.log2(class_joint(model, x).sum(axis=1)).sum())


def split_purity(model: tuple, x: np.ndarray, origins: list[Unit]) -> float:
    """
    Share of occurrences whose class matches their original symbol, under the better class-to-symbol assignment.
    """
    classes = class_joint(model, x).argmax(axis=1)
    labels = sorted(set(origins))
    if len(labels) < 2:
        return math.nan

    first = np.array([o == labels[0] for o in origins])
    agree = float(((classes == 0) == first).mean())
    return max(agree, 1 - agree)


if __name__ == "__main__":
    main()
