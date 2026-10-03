from __future__ import annotations

import re
import math
import random
import itertools
from pathlib import Path
from markov_match import BLOCK
from markov_match import Block
from markov_match import match
from collections import Counter
from merge_test import interleave
from markov_match import plain_words
from markov_match import load_corpora
from merge_test import interleaved_voynich_b

CODE_ALPHABET = "abcdefghiklmnopr"
MIN_COUNT = 5
MAX_EDIT = 2


def main() -> None:
    corpora = load_corpora()
    texts = {
        "Spanish": corpora["Spanish"],
        "Czech": corpora["Czech"],
        "Hungarian": plain_words(Path("hungarian.txt").read_text()),
        "Finnish": plain_words(Path("finnish.txt").read_text()),
        "Basque": plain_words(Path("basque_gero.txt").read_text()),
    }

    print("== self match (even vs odd pages): top 50 / all shared, start-end entropy")
    for name, words in texts.items():
        top50, shared = self_match(*interleave(words))
        print(f"  {name:<34} {top50:4.0%} {shared:4.0%}   {start_end_difference(words):+.2f}")
    voynich_even, voynich_odd = interleaved_voynich_b()
    top50, shared = self_match(voynich_even, voynich_odd)
    print(f"  {'Voynich B':<34} {top50:4.0%} {shared:4.0%}   {start_end_difference(voynich_even + voynich_odd):+.2f}")

    rng = random.Random(408)
    print("\n== J.'s cipher (each letter -> one of two 2-char codes, chosen at random), then variant merging")
    for name in ("Czech", "Spanish"):
        plain = texts[name][: 4 * BLOCK]
        cipher, truth = encrypt(plain, rng)
        classes = find_variant_classes(cipher, rng)
        precision, merged_types = merge_precision(classes, truth)
        merged = [classes.get(word, word) for word in cipher]
        before = self_match(*interleave(cipher))
        after = self_match(*interleave(merged))
        print(
            f"  {name + ' + cipher':<34} {before[0]:4.0%} {before[1]:4.0%}   -> merged {after[0]:4.0%} {after[1]:4.0%}"
            f"   ({merged_types} types merged, {precision:.0%} truly the same word)"
        )

    print("\n== Voynich B variant merging")
    voynich = voynich_even + voynich_odd
    classes = find_variant_classes(voynich, rng)
    merged_even = [classes.get(word, word) for word in voynich_even]
    merged_odd = [classes.get(word, word) for word in voynich_odd]
    after = self_match(merged_even, merged_odd)
    merged_types = sum(1 for word, root in classes.items() if word != root)
    print(f"  {'Voynich B merged':<34} {after[0]:4.0%} {after[1]:4.0%}   ({merged_types} types merged)")
    families: dict[str, list[str]] = {}
    for word, root in classes.items():
        families.setdefault(root, []).append(word)
    counts = Counter(voynich)
    largest = sorted((f for f in families.values() if len(f) > 1), key=lambda f: -sum(counts[w] for w in f))[:8]
    for family in largest:
        print("    " + ", ".join(sorted(family, key=lambda w: -counts[w])[:10]))


def self_match(even: list[str], odd: list[str]) -> tuple[float, float]:
    a = Block.from_words("even", even[:BLOCK])
    b = Block.from_words("odd", odd[:BLOCK])
    mapping, _ = match(a, b)
    shared = [i for i, word in enumerate(a.vocabulary) if word in b.index]
    correct = {i for i in shared if b.vocabulary[mapping[i]] == a.vocabulary[i]}
    top50 = [i for i in shared if i < 50]
    return sum(1 for i in top50 if i in correct) / len(top50), len(correct) / len(shared)


def start_end_difference(words: list[str]) -> float:
    split = [re.findall(r"c[ktpf]h|[cs]h|ch|.", w) for w in words if "?" not in w]
    return entropy(Counter(w[0] for w in split if w)) - entropy(Counter(w[-1] for w in split if w))


def entropy(counts: Counter) -> float:
    total = sum(counts.values())
    return -sum(c / total * math.log2(c / total) for c in counts.values())


def encrypt(words: list[str], rng: random.Random) -> tuple[list[str], dict[str, str]]:
    """
    Encrypt with two random 2-character codes per letter, picked independently per occurrence.

    Returns:
        The cipher words and, for each cipher word type, the plaintext word it spells.
    """
    letters = sorted({letter for word in words for letter in word})
    codes = ["".join(pair) for pair in itertools.product(CODE_ALPHABET, repeat=2)]
    rng.shuffle(codes)
    table = {letter: (codes[2 * i], codes[2 * i + 1]) for i, letter in enumerate(letters)}

    cipher, truth = [], {}
    for word in words:
        encrypted = "".join(rng.choice(table[letter]) for letter in word)
        cipher.append(encrypted)
        truth[encrypted] = word

    return cipher, truth


def find_variant_classes(words: list[str], rng: random.Random) -> dict[str, str]:
    """
    Group word types that differ by a small edit and occur in the same contexts.

    Context = counts of left and right neighbours. The similarity threshold is the
    99th percentile of context cosine between random type pairs, so a merge means
    "far more alike than two arbitrary words". Each class is named after its most
    frequent member.
    """
    counts = Counter(words)
    types = [word for word, count in counts.items() if count >= MIN_COUNT]
    contexts = context_vectors(words, set(types))

    random_pairs = [rng.sample(types, 2) for _ in range(5000)]
    similarities = sorted(cosine(contexts[a], contexts[b]) for a, b in random_pairs)
    threshold = similarities[int(0.99 * len(similarities))]

    parent = {word: word for word in types}
    for a, b in itertools.combinations(types, 2):
        if abs(len(a) - len(b)) > MAX_EDIT or edit_distance(a, b) > MAX_EDIT:
            continue

        if cosine(contexts[a], contexts[b]) >= threshold:
            parent[find_root(parent, a)] = find_root(parent, b)

    members: dict[str, list[str]] = {}
    for word in types:
        members.setdefault(find_root(parent, word), []).append(word)

    classes = {}
    for group in members.values():
        name = max(group, key=lambda word: counts[word])
        for word in group:
            classes[word] = name
    return classes


def context_vectors(words: list[str], types: set[str]) -> dict[str, Counter]:
    contexts = {word: Counter() for word in types}
    for left, word, right in zip(words, words[1:], words[2:]):
        if word in types:
            contexts[word]["L " + left] += 1
            contexts[word]["R " + right] += 1
    return contexts


def cosine(a: Counter, b: Counter) -> float:
    dot = sum(value * b[key] for key, value in a.items() if key in b)
    norm = math.sqrt(sum(v * v for v in a.values()) * sum(v * v for v in b.values()))
    return dot / norm if norm else 0.0


def edit_distance(a: str, b: str) -> int:
    previous = list(range(len(b) + 1))
    for i, char_a in enumerate(a, 1):
        current = [i]
        for j, char_b in enumerate(b, 1):
            current.append(min(previous[j] + 1, current[j - 1] + 1, previous[j - 1] + (char_a != char_b)))
        previous = current
    return previous[-1]


def find_root(parent: dict[str, str], word: str) -> str:
    while parent[word] != word:
        parent[word] = parent[parent[word]]
        word = parent[word]
    return word


def merge_precision(classes: dict[str, str], truth: dict[str, str]) -> tuple[float, int]:
    merged = [(word, root) for word, root in classes.items() if word != root]
    if not merged:
        return 0.0, 0
    same = sum(1 for word, root in merged if truth[word] == truth[root])
    return same / len(merged), len(merged)


if __name__ == "__main__":
    main()
