from __future__ import annotations

import math
import random
from variants import merge
from collections import Counter
from agglutinative import cosine
from agglutinative import encrypt
from agglutinative import self_match
from merge_test import interleave
from agglutinative import edit_distance
from variants import FREE_VARIANTS
from markov_match import load_corpora
from agglutinative import context_vectors
from merge_test import interleaved_voynich_b

MIN_COUNT = 10
PERCENTILE = 0.995


def main() -> None:
    rng = random.Random(408)
    czech = load_corpora()["Czech"][:40_000]
    cipher, truth = encrypt(czech, rng)

    print("== validation on plain Czech (merges here are false: different words)")
    classes = strict_classes(czech, rng)
    print(f"  merged {sum(1 for w, r in classes.items() if w != r)} types; examples: {examples(classes)}")

    print("\n== validation on J.'s cipher (Czech, 2 codes per letter)")
    classes = strict_classes(cipher, rng)
    merged = [(w, r) for w, r in classes.items() if w != r]
    precision = sum(1 for w, r in merged if truth[w] == truth[r]) / max(1, len(merged))
    before = self_match(*interleave(cipher))
    after = self_match(*interleave([classes.get(w, w) for w in cipher]))
    print(f"  merged {len(merged)} types, {precision:.0%} truly the same word; top 50 self-match {before[0]:.0%} -> {after[0]:.0%}")

    print("\n== Voynich B (variants already merged)")
    variants = dict(FREE_VARIANTS, sh="ch")
    even, odd = interleaved_voynich_b()
    even = [merge(w, variants) for w in even]
    odd = [merge(w, variants) for w in odd]
    classes = strict_classes(even + odd, rng)
    merged = sum(1 for w, r in classes.items() if w != r)
    before = self_match(even, odd)
    after = self_match([classes.get(w, w) for w in even], [classes.get(w, w) for w in odd])
    print(f"  merged {merged} types; top 50 self-match {before[0]:.0%} -> {after[0]:.0%}")
    print(f"  examples: {examples(classes, 20)}")


def strict_classes(words: list[str], rng: random.Random) -> dict[str, str]:
    """
    Merge a word into a more frequent word that differs by exactly one edit and shares its contexts.

    The threshold is the 99.5th percentile of context cosine among random pairs of
    similar frequency. No chaining: a word joins at most one partner, and a
    partner that itself joined someone keeps its own name.
    """
    counts = Counter(words)
    types = sorted((w for w, c in counts.items() if c >= MIN_COUNT), key=lambda w: -counts[w])
    contexts = context_vectors(words, set(types))
    threshold = frequency_matched_threshold(types, counts, contexts, rng)

    partner = {}
    for index, word in enumerate(types):
        best, best_similarity = None, threshold
        for candidate in types[:index]:
            if abs(len(candidate) - len(word)) > 1 or edit_distance(candidate, word) != 1:
                continue

            similarity = cosine(contexts[word], contexts[candidate])
            if similarity > best_similarity:
                best, best_similarity = candidate, similarity

        if best is not None and best not in partner:
            partner[word] = best

    return {w: partner.get(w, w) for w in types}


def frequency_matched_threshold(types: list[str], counts: Counter, contexts: dict, rng: random.Random) -> float:
    bins: dict[int, list[str]] = {}
    for word in types:
        bins.setdefault(int(math.log2(counts[word])), []).append(word)

    similarities = []
    for _ in range(5000):
        members = rng.choice([b for b in bins.values() if len(b) >= 2])
        a, b = rng.sample(members, 2)
        similarities.append(cosine(contexts[a], contexts[b]))
    similarities.sort()
    return similarities[int(PERCENTILE * len(similarities))]


def examples(classes: dict[str, str], limit: int = 10) -> str:
    return ", ".join(f"{w}→{r}" for w, r in list(classes.items()) if w != r)[:400] if limit else ""


if __name__ == "__main__":
    main()
