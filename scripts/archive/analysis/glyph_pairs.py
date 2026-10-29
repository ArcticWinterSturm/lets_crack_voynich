from __future__ import annotations

import re
import math
import random
import itertools
from collections import Counter
from agglutinative import encrypt
from markov_match import load_corpora
from merge_test import interleaved_voynich_b

WORDS = 23_000
MIN_COUNT = 100
MIN_CONTEXT = 20
BOUNDARY = "#"


def main() -> None:
    corpora = load_corpora()
    czech = corpora["Czech"][:WORDS]
    latin = corpora["Latin"][:WORDS]
    even, odd = interleaved_voynich_b()
    voynich = (even + odd)[:WORDS]

    report("Czech (plain)", [re.findall(r"ch|.", w) for w in czech])
    report("Latin (plain)", [list(w) for w in latin])

    cipher, truth = encrypt(czech, random.Random(408))
    code_letter = {}
    for encrypted, plain in truth.items():
        for index, letter in enumerate(plain):
            code_letter[encrypted[2 * index : 2 * index + 2]] = letter
    report("Czech + J.'s cipher (2-char codes)", [re.findall(r"..", w) for w in cipher], code_letter)

    report("Voynich B (ch/sh/cth... as one glyph)", [re.findall(r"c[ktpf]h|[cs]h|.", w) for w in voynich if "?" not in w])
    report("Voynich B (+ e/ee/ii as own glyphs)", [re.findall(r"c[ktpf]h|[cs]h|e+|i+|.", w) for w in voynich if "?" not in w])


def report(name: str, words: list[list[str]], truth: dict[str, str] | None = None) -> None:
    """
    Rank unit pairs by context similarity and show how stable their mixing ratio is.

    Args:
        name: Label of the text.
        words: Text as a list of words, each already split into units.
        truth: For a cipher, unit -> plaintext letter; marks true homophone pairs.
    """
    stream = [BOUNDARY]
    for word in words:
        stream.extend(word)
        stream.append(BOUNDARY)

    counts = Counter(unit for unit in stream if unit != BOUNDARY)
    units = [unit for unit, count in counts.items() if count >= MIN_COUNT]
    left, right = contexts(stream, set(units))

    pairs = []
    for a, b in itertools.combinations(units, 2):
        similarity = (cosine(left[a], left[b]) + cosine(right[a], right[b])) / 2
        dispersion = (ratio_dispersion(left[a], left[b]) + ratio_dispersion(right[a], right[b])) / 2
        pairs.append((similarity, dispersion, a, b))
    pairs.sort(reverse=True)

    print(f"\n== {name}: {len(stream)} units, {len(units)} with >= {MIN_COUNT} occurrences")
    for similarity, dispersion, a, b in pairs[:8]:
        mark = ""
        if truth is not None:
            mark = "  ✓ same letter " + truth[a] if truth[a] == truth[b] else "  ✗"
        print(f"  {a:>4} / {b:<4} similarity {similarity:.3f}  ratio dispersion {dispersion:6.1f}{mark}")

    if truth is not None:
        homophones = [p for p in pairs if truth[p[2]] == truth[p[3]]]
        found = sum(1 for p in pairs[: len(homophones)] if truth[p[2]] == truth[p[3]])
        print(f"  true homophone pairs among top {len(homophones)}: {found}/{len(homophones)}")


def contexts(stream: list[str], units: set[str]) -> tuple[dict[str, Counter], dict[str, Counter]]:
    left = {unit: Counter() for unit in units}
    right = {unit: Counter() for unit in units}
    for previous, unit, following in zip(stream, stream[1:], stream[2:]):
        if unit in units:
            left[unit][previous] += 1
            right[unit][following] += 1
    return left, right


def cosine(a: Counter, b: Counter) -> float:
    dot = sum(value * b[key] for key, value in a.items())
    return dot / math.sqrt(sum(v * v for v in a.values()) * sum(v * v for v in b.values()))


def ratio_dispersion(a: Counter, b: Counter) -> float:
    """
    Chi-square per degree of freedom of the a:b share across contexts.

    Around 1 when the choice between a and b ignores the context (random
    homophones); much larger when a and b are different letters.
    """
    share = sum(a.values()) / (sum(a.values()) + sum(b.values()))
    chi2, contexts_used = 0.0, 0
    for context in set(a) | set(b):
        total = a[context] + b[context]
        if total < MIN_CONTEXT:
            continue

        expected = share * total
        chi2 += (a[context] - expected) ** 2 / (total * share * (1 - share))
        contexts_used += 1

    return chi2 / (contexts_used - 1) if contexts_used > 1 else math.nan


if __name__ == "__main__":
    main()
