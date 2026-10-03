from __future__ import annotations

import re
import math
import random
from pathlib import Path
from variants import merge
from collections import Counter
from q_marker import read_lines
from real_scripts import arabic_forms
from variants import FREE_VARIANTS
from markov_match import load_corpora
from real_scripts import words_from_leipzig

WORDS = 20_000
MIN_COUNT = 50
MAX_OVERLAP = 0.25
ALJAMIADO = dict(
    zip("aáàeéèiíìoóòuúùbpvcqkdfgjhlmnñrstxyzçw", "اااييييييوووووووبببكككدفججهلمننرستشيزسو")
)
VOYNICH_UNITS = re.compile(r"c[ktpf]h|ch|i+|.")


def main() -> None:
    arabic = words_from_leipzig("ara_wikipedia_2021_10K", Path("arabic.txt"), r"[ء-ي]+", r"[ً-ٰٟـ]")
    italian = load_corpora()["Italian"][:WORDS]
    variants = dict(FREE_VARIANTS, sh="ch")
    voynich = [
        VOYNICH_UNITS.findall(merge(w, variants))
        for line in read_lines(Path("ZL3b-n.txt"))
        if line.locus_type == "P" and line.language == "B"
        for w in line.words
        if "?" not in w
    ]

    report("real Arabic (truth known)", [arabic_forms(w) for w in arabic[:WORDS]], truth=lambda u: u.split(":")[0])
    aljamiado = [arabic_forms("".join(ALJAMIADO[c] for c in w if c in ALJAMIADO)) for w in italian]
    report("Italian in Arabic script (truth known)", [w for w in aljamiado if w], truth=lambda u: u.split(":")[0])
    report("plain Italian, no positional forms (every pair found is false)", [list(w) for w in italian], truth=lambda u: f"{u}-unique")
    report("Voynich B (variants merged)", voynich, truth=None)


def report(name: str, words: list[list[str]], truth) -> None:
    profile, left, right, counts = positional_statistics(words)
    units = [u for u, c in counts.items() if c >= MIN_COUNT]
    dominant = {u: max(profile[u], key=profile[u].get) for u in units}

    print(f"\n== {name}: {len(units)} units with >= {MIN_COUNT} occurrences")
    for first, second, contexts in (("initial", "medial", right), ("medial", "final", left)):
        a_side = [u for u in units if dominant[u] == first]
        b_side = [u for u in units if dominant[u] == second]
        pairs = confident_pairs(a_side, b_side, profile, contexts)
        label = f"{first} <-> {second}"
        if truth is None:
            print(f"  {label}: " + (", ".join(f"{a}~{b} ({s:.2f})" for a, b, s in pairs) or "none"))
            continue

        correct = [(a, b) for a, b, _ in pairs if truth(a) == truth(b)]
        possible = {truth(a) for a in a_side} & {truth(b) for b in b_side}
        print(
            f"  {label}: {len(pairs)} pairs, {len(correct)} correct"
            f" ({len(correct) / max(1, len(pairs)):.0%} precision); {len(possible)} letters actually have both forms"
        )


def positional_statistics(words: list[list[str]]):
    profile: dict[str, Counter] = {}
    left: dict[str, Counter] = {}
    right: dict[str, Counter] = {}
    counts = Counter()
    for word in words:
        for i, unit in enumerate(word):
            slot = "isolated" if len(word) == 1 else "initial" if i == 0 else "final" if i == len(word) - 1 else "medial"
            profile.setdefault(unit, Counter())[slot] += 1
            left.setdefault(unit, Counter())[word[i - 1] if i > 0 else "#"] += 1
            right.setdefault(unit, Counter())[word[i + 1] if i + 1 < len(word) else "#"] += 1
            counts[unit] += 1

    shares = {u: {s: c / sum(p.values()) for s, c in p.items()} for u, p in profile.items()}
    return shares, left, right, counts


def confident_pairs(a_side, b_side, profile, contexts) -> list[tuple[str, str, float]]:
    """
    Mutually best-matching pairs of complementary units whose contexts are more alike than 95 % of random pairs.
    """
    def overlap(a, b):
        return sum(min(profile[a].get(s, 0), profile[b].get(s, 0)) for s in ("initial", "medial", "final", "isolated"))

    candidates = {(a, b): cosine(contexts[a], contexts[b]) for a in a_side for b in b_side if overlap(a, b) <= MAX_OVERLAP}
    if not candidates:
        return []

    rng = random.Random(408)
    pool = [cosine(contexts[a], contexts[b]) for a, b in (rng.sample(a_side + b_side, 2) for _ in range(2000)) if a != b]
    threshold = sorted(pool)[int(0.95 * len(pool))] if pool else 0.0

    best_for_a = {a: max((s, b) for (x, b), s in candidates.items() if x == a) for a in {a for a, _ in candidates}}
    best_for_b = {b: max((s, a) for (a, y), s in candidates.items() if y == b) for b in {b for _, b in candidates}}
    pairs = [(a, b, s) for a, (s, b) in best_for_a.items() if best_for_b[b][1] == a and s >= threshold]
    return sorted(pairs, key=lambda p: -p[2])


def cosine(a: Counter, b: Counter) -> float:
    dot = sum(v * b[k] for k, v in a.items())
    norm = math.sqrt(sum(v * v for v in a.values()) * sum(v * v for v in b.values()))
    return dot / norm if norm else 0.0


if __name__ == "__main__":
    main()
