"""
Direct decipherment attempt under H-sever (hypothesis_card.md).

A Voynich word is read as core + ending class: the core glyphs map through a key to consonants
(one-to-one), the ending class comes from the final glyph (y, o -> vowel; n, l, r -> that
consonant; s -> s). A plaintext word is reduced the same way after the northern changes
(apocope of -e/-o after n/l/r, degemination): consonant skeleton without a final sonorant,
plus its final class. The key is found by hill climbing on the even pages (maximising the
log-probability of the decoded words under the plaintext word distribution) and scored on
the odd pages by the share of tokens that decode to an existing plaintext word.

Controls: the same with the Voynich core glyphs shuffled inside each core, and with
vocabularies of other languages reduced the same way.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/word_solver.py
"""

from __future__ import annotations

import re
import math
import random
from pathlib import Path
from collections import Counter
from core_matching import core
from lines import voynich_paragraphs
from period_battery import load_period_samples

VOWELS = set("aeiouyàèéìíòóùáâêîôûäëïöü")
RESTARTS = 12
STEPS = 4000
LANGUAGES = ("italian", "venetian", "lombard", "occitan", "castilian", "latin", "mhg", "oldczech")

Reduced = tuple[str, str]


def main() -> None:
    rng = random.Random(19)
    samples = load_period_samples(Path("period"))
    vocabularies = {name: reduced_vocabulary(samples[name]) for name in LANGUAGES}
    for language in ("B", "A"):
        paragraphs = voynich_paragraphs(language)
        words = [(pi, w) for pi, p in enumerate(paragraphs) for line in p for w in line]
        train = [voynich_reduced(w) for pi, w in words if pi % 2 == 0]
        test = [voynich_reduced(w) for pi, w in words if pi % 2 == 1]
        train, test = [t for t in train if t], [t for t in test if t]
        shuffle = lambda items: [(tuple(rng.sample(c, len(c))), e) for c, e in items]
        print(f"\n== Voynich {language}: {len(train)} train / {len(test)} test tokens; held-out share of tokens that decode to a real word")
        rows = []
        for name, vocabulary in vocabularies.items():
            real = held_out(train, test, vocabulary, rng)
            null = held_out(shuffle(train), shuffle(test), vocabulary, rng)
            rows.append((real[0] - null[0], name, real, null))
        for gain, name, real, null in sorted(rows, reverse=True):
            print(f"  {name:<10} real {real[0]:5.1%}  shuffled {null[0]:5.1%}  gain {gain:+6.1%}   top decoded: {real[1]}")


def reduced_vocabulary(words: list[str]) -> Counter:
    return Counter(r for r in (plain_reduced(northernize(w)) for w in words) if r)


def northernize(word: str) -> str:
    word = re.sub(r"([bcdfglmnprstvz])\1", r"\1", word)
    if len(word) > 3 and word[-1] in "eo" and word[-2] in "nlr":
        word = word[:-1]
    return word


def plain_reduced(word: str) -> Reduced | None:
    if not word:
        return None
    final = "V" if word[-1] in VOWELS else word[-1] if word[-1] in "nlrs" else "C"
    body = word[:-1] if final in ("n", "l", "r", "s", "C") and final != "C" else word
    skeleton = "".join(c for c in body if c not in VOWELS)
    return skeleton, final


def voynich_reduced(word: tuple[str, ...]) -> tuple[tuple[str, ...], str] | None:
    last = word[-1]
    final = "V" if last in ("y", "o") else last if last in ("n", "l", "r", "s") else None
    if final is None:
        return None
    glyphs = tuple(g for g in core(word) if g not in ("∅", "e", "a", "o", "i", "y"))
    return glyphs, final


def held_out(train: list, test: list, vocabulary: Counter, rng: random.Random) -> tuple[float, str]:
    key = solve(train, vocabulary, rng)
    decode = lambda item: ("".join(key.get(g, "?") for g in item[0]), item[1])
    decoded = [decode(t) for t in test]
    share = sum(1 for d in decoded if d in vocabulary) / len(decoded)
    top = ", ".join(f"{s or '∅'}|{f}" for (s, f), _ in Counter(decoded).most_common(8))
    return share, top


def solve(train: list, vocabulary: Counter, rng: random.Random) -> dict[str, str]:
    glyphs = sorted({g for c, _ in train for g in c})
    consonants = sorted({c for s, _ in vocabulary for c in s})
    total = sum(vocabulary.values())
    logp = {w: math.log(c / total) for w, c in vocabulary.items()}
    floor = math.log(0.5 / total)
    types = Counter(train)

    def score(assignment: dict[str, str]) -> float:
        return sum(n * logp.get(("".join(assignment[g] for g in c), f), floor) for (c, f), n in types.items())

    best, best_score = None, -math.inf
    for _ in range(RESTARTS):
        pool = rng.sample(consonants, len(consonants))
        assignment = {g: pool[i % len(pool)] for i, g in enumerate(glyphs)}
        current = score(assignment)
        for _ in range(STEPS):
            g = rng.choice(glyphs)
            old = assignment[g]
            assignment[g] = rng.choice(consonants)
            new = score(assignment)
            if new >= current:
                current = new
            else:
                assignment[g] = old
        if current > best_score:
            best, best_score = dict(assignment), current

    return best


if __name__ == "__main__":
    main()
