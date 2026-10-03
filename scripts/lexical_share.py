"""
How much of the information a token carries about the next token is lexical, and how much is only about how the next token begins.

I(previous; next) = I(previous; first sign of next) + I(previous; next | first sign of next). Both terms are
measured above a shuffled baseline, on the top 100 tokens (the rest lumped), for adjacent pairs. The lexical
share is the second term over the whole. Tokens are words, or for the calibration syllables of the same
texts: if a Voynich word were a syllable, it should look like the syllable rows, not the word rows.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/lexical_share.py
"""

from __future__ import annotations

import re
import math
import random
from glued import glue
from pathlib import Path
from collections import Counter
from lines import voynich_paragraphs
from period_battery import load_period_samples

TOP = 100
SHUFFLES = 5
VOWEL = "aeiouyàèéìíòóùáâêîôûäëïöü"
SYLLABLE = re.compile(rf"[^{VOWEL}]*[{VOWEL}]+(?:[^{VOWEL}]*$|([^{VOWEL}])(?=\1)|[^{VOWEL}](?=[^{VOWEL}])(?![lr])|)")
LANGUAGES = ("italian", "latin", "castilian", "mhg", "oldczech")


def main() -> None:
    rng = random.Random(3)
    print(f"  {'':<22}{'total':>8}{'lexical':>9}{'share':>7}{'lex lag3':>10}{'last→first':>12}   (mbit above shuffled)")
    for language in ("A", "B"):
        lines = [["".join(w) for w in line] for p in voynich_paragraphs(language) for line in p]
        report(f"Voynich {language} words", lines, rng)
    samples = load_period_samples(Path("period"))
    for name in LANGUAGES:
        words = samples[name]
        report(f"{name} words", [words], rng)
        report(f"{name} syllables", [[s for w in words for s in syllabify(w)]], rng)
        function = {w for w, _ in Counter(words).most_common(40) if len(w) <= 3}
        report(f"{name} no function", [[w for w in words if w not in function]], rng)
        report(f"{name} glued ≤2", [glue(words, 2)], rng)
        report(f"{name} glued ≤3", [glue(words, 3)], rng)


def syllabify(word: str) -> list[str]:
    parts = [m.group(0) for m in SYLLABLE.finditer(word)]
    return parts if "".join(parts) == word and parts else [word]


def report(name: str, sequences: list[list[str]], rng: random.Random) -> None:
    lag = lambda k: [(s[i], s[i + k]) for s in sequences for i in range(len(s) - k)]
    total, lexical = decomposition(lag(1), rng)
    _, far = decomposition(lag(3), rng)
    edges = [(a[-1], b[0]) for a, b in lag(1)]
    boundary = mutual_information(edges) - sum(mutual_information(list(zip([a for a, _ in edges], rng.sample([b for _, b in edges], len(edges))))) for _ in range(SHUFFLES)) / SHUFFLES
    print(f"  {name:<22}{total * 1000:8.0f}{lexical * 1000:9.0f}{lexical / total:7.0%}{far * 1000:10.0f}{boundary * 1000:12.0f}")


def decomposition(pairs: list[tuple[str, str]], rng: random.Random) -> tuple[float, float]:
    top = {t for t, _ in Counter(t for pair in pairs for t in pair).most_common(TOP)}
    lump = lambda t: t if t in top else "·"
    coded = [(lump(a), (lump(b), b[0]), b[0]) for a, b in pairs]
    total, first = measure(coded)
    for _ in range(SHUFFLES):
        nexts = [(b, f) for _, b, f in coded]
        rng.shuffle(nexts)
        t, f = measure([(a, b, fb) for (a, _, _), (b, fb) in zip(coded, nexts)])
        total -= t / SHUFFLES
        first -= f / SHUFFLES
    return total, total - first


def measure(coded: list[tuple[str, str, str]]) -> tuple[float, float]:
    return mutual_information([(a, b) for a, b, _ in coded]), mutual_information([(a, f) for a, _, f in coded])


def mutual_information(pairs: list[tuple[str, str]]) -> float:
    joint = Counter(pairs)
    left = Counter(a for a, _ in pairs)
    right = Counter(b for _, b in pairs)
    n = len(pairs)
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


if __name__ == "__main__":
    main()
