"""
Solve the Voynich cores as a substitution of consonant skeletons.

Assumption (from h20.py): a core is a short consonant skeleton; every core glyph stands for
one consonant symbol, different glyphs for different symbols (one-to-one; a many-to-one key
lets the climber collapse everything onto one predictable symbol). The key maps core glyphs to the
skeleton symbols of a language and is found by hill climbing with restarts, scored by a
bigram model of that language's skeleton cores (word boundaries included).

Calibration: H20 cores of Italian (first half of Boccaccio) with their glyphs renamed by a
random substitution, solved with a model from the other half; the share of core glyph
occurrences mapped back correctly is reported. For Voynich, the fit (bits per symbol under the
model) is compared with the same cores with glyphs shuffled inside words, per language.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/core_cipher.py
"""

from __future__ import annotations

import re
import math
import random
import numpy as np
from pathlib import Path
from h20 import encode
from h20 import generate
from collections import Counter
from core_matching import core
from lines import voynich_paragraphs
from markov_match import plain_words
from period_battery import load_period_samples

BOUNDARY = "#"
RARE = "<rare>"
RESTARTS = 30
STEPS = 3000
LANGUAGES = ("italian", "occitan", "frm", "castilian", "catalan", "latin", "mhg", "mnd", "me", "oldczech")

Core = tuple[str, ...]


def main() -> None:
    rng = random.Random(11)
    calibrate(rng)
    samples = load_period_samples(Path("period"))
    models = {name: skeleton_model([skeleton(w, rng) for w in samples[name]]) for name in LANGUAGES}
    for language in ("B", "A"):
        cores = [c for c in (core(w) for p in voynich_paragraphs(language) for line in p for w in line) if c != ("∅",)]
        shuffled = [tuple(rng.sample(c, len(c))) for c in cores]
        print(f"\n== Voynich {language}: {len(cores)} cores, glyphs {dict(Counter(g for c in cores for g in c).most_common(14))}")
        rows = []
        for name, model in models.items():
            key, bits = solve(cores, model, rng)
            _, bits_null = solve(shuffled, model, rng)
            rows.append((bits_null - bits, name, bits, bits_null, key))
        for gain, name, bits, bits_null, key in sorted(rows, reverse=True):
            shown = ", ".join(f"{g}→{s}" for g, s in sorted(key.items(), key=lambda kv: -sum(c.count(kv[0]) for c in cores[:5000]))[:10])
            print(f"  {name:<10} {bits:6.3f} bits/symbol  shuffled {bits_null:6.3f}  gain {gain:+.3f}   key: {shown}")


def calibrate(rng: random.Random) -> None:
    clauses = [c for c in (plain_words(x) for x in re.split(r"[.;:?!,]", Path("italian_boccaccio.txt").read_text())) if c]
    half = len(clauses) // 2
    generated = generate(clauses[:half], random.Random(7), core_cap=23, ending_mode="coarse", sandhi_strength=0.6)
    cores = [c for c in (core(w) for p in generated for line in p for w in line) if c != ("∅",)][:40_000]
    glyphs = sorted({g for c in cores for g in c})
    renamed = dict(zip(glyphs, [f"G{i}" for i in rng.sample(range(len(glyphs)), len(glyphs))]))
    cipher = [tuple(renamed[g] for g in c) for c in cores]
    model = skeleton_model([skeleton(w, rng) for c in clauses[half:] for w in c])
    key, bits = solve(cipher, model, rng)
    inverse = {v: k for k, v in renamed.items()}
    occurrences = Counter(g for c in cipher for g in c)
    correct = sum(n for g, n in occurrences.items() if key.get(g) == inverse[g])
    _, bits_null = solve([tuple(rng.sample(c, len(c))) for c in cipher], model, rng)
    print(f"== calibration (H20 Italian, glyphs renamed): {correct / sum(occurrences.values()):.0%} of glyph occurrences mapped back correctly; fit {bits:.3f} vs shuffled {bits_null:.3f} bits/symbol")


def skeleton(word: str, rng: random.Random) -> Core:
    return encode(word, True, 23, "coarse", rng)[0]


def skeleton_model(cores: list[Core]) -> dict:
    symbols = sorted({s for c in cores for s in c} | {BOUNDARY})
    index = {s: i for i, s in enumerate(symbols)}
    counts = np.full((len(symbols), len(symbols)), 0.1)
    for c in cores:
        path = [BOUNDARY, *c, BOUNDARY]
        for a, b in zip(path, path[1:]):
            counts[index[a], index[b]] += 1
    logp = np.log2(counts / counts.sum(axis=1, keepdims=True))
    return {"symbols": symbols, "index": index, "logp": logp}


def solve(cipher: list[Core], model: dict, rng: random.Random) -> tuple[dict[str, str], float]:
    """
    Hill climbing over the key; returns the best key and its fit in bits per symbol (lower is better).
    """
    plain_count = len(model["symbols"]) - 1
    frequency = Counter(g for c in cipher for g in c)
    kept = {g for g, _ in frequency.most_common(plain_count - 1)}
    cipher = [tuple(g if g in kept else RARE for g in c) for c in cipher]
    glyphs = sorted({g for c in cipher for g in c})
    g_index = {g: i + 1 for i, g in enumerate(glyphs)}
    size = len(glyphs) + 1
    pairs = np.zeros((size, size))
    for c in cipher:
        path = [0, *(g_index[g] for g in c), 0]
        for a, b in zip(path, path[1:]):
            pairs[a, b] += 1
    total = pairs.sum()
    boundary = model["index"][BOUNDARY]
    plain_symbols = [i for i, s in enumerate(model["symbols"]) if s != BOUNDARY]
    logp = model["logp"]

    def fit(assignment: np.ndarray) -> float:
        return float((pairs * logp[np.ix_(assignment, assignment)]).sum())

    best_assignment, best_score = None, -math.inf
    for _ in range(RESTARTS):
        assignment = np.array([boundary] + rng.sample(plain_symbols, len(glyphs)))
        score = fit(assignment)
        for _ in range(STEPS):
            candidate = assignment.copy()
            first = rng.randrange(1, size)
            unused = sorted(set(plain_symbols) - set(candidate[1:].tolist()))
            if unused and rng.random() < 0.3:
                candidate[first] = rng.choice(unused)
            else:
                second = rng.randrange(1, size)
                candidate[first], candidate[second] = candidate[second], candidate[first]
            new_score = fit(candidate)
            if new_score >= score:
                assignment, score = candidate, new_score
        if score > best_score:
            best_assignment, best_score = assignment.copy(), score

    key = {g: model["symbols"][best_assignment[g_index[g]]] for g in glyphs}
    return key, -best_score / total


if __name__ == "__main__":
    main()
