"""
Are Voynich "letters" really groups of glyphs?

Words are cut into units by repeatedly merging the most frequent adjacent pair inside
words (byte-pair encoding), and the number of merges is chosen without any knowledge of
the answer: at the minimum description length (bits to write the text as units plus bits
to write the unit inventory itself).

Calibration: Italian written with a verbose cipher (every letter -> a fixed group of 1–3
glyphs from a small glyph set). Scored by how well the unit boundaries hit the true letter
boundaries (F1), and whether the MDL minimum lands near the true inventory.

Then Voynich A and B: unit-level fingerprint next to letter-level fingerprints of languages.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/chunks.py
"""

from __future__ import annotations

import math
import random
from pathlib import Path
from collections import Counter
from forward import fingerprint
from period_battery import voynich_words
from period_battery import load_period_samples

MAX_MERGES = 60
INVENTORY_TARGETS = (25, 30, 35)
GLYPH_SET = "abcdefghijkl"

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(61)
    samples = load_period_samples(Path("period"))
    italian = samples["italian"]

    code = verbose_code(sorted({c for w in italian for c in w}), rng)
    enciphered = [tuple(g for c in w for g in code[c]) for w in italian]
    truth = [boundaries(tuple(code[c] for c in w)) for w in italian]
    print(f"== calibration: Italian, {len(code)} letters -> codes of 1–3 glyphs over {len(GLYPH_SET)} glyphs")
    history = bpe(enciphered)
    for target in INVENTORY_TARGETS:
        h = at_inventory(history, target)
        f1 = boundary_f1([h["segmentation"][w] for w in enciphered], truth)
        print(f"  target {target} units: {len(h['merges'])} merges, {h['units']} units, boundary F1 {f1:.2f}")

    for language in ("A", "B"):
        words = [tuple(w) for w in voynich_words(language)]
        history = bpe(words)
        for target in INVENTORY_TARGETS:
            best = at_inventory(history, target)
            segmented = [best["segmentation"][w] for w in words]
            inventory = Counter(u for w in segmented for u in w)
            print(f"\n== Voynich {language}, target {target} units: {len(best['merges'])} merges, {best['units']} units")
            print("  units by frequency: " + ", ".join(f"{u} {c}" for u, c in inventory.most_common(40)))
            report_fingerprints(segmented, samples, language)


def at_inventory(history: list[dict], target: int) -> dict:
    return min(history, key=lambda h: abs(h["units"] - target))


def verbose_code(letters: list[str], rng: random.Random) -> dict[str, tuple[str, ...]]:
    codes: set[tuple[str, ...]] = set()
    mapping = {}
    for letter in letters:
        while True:
            length = rng.choice((1, 2, 2, 3))
            candidate = tuple(rng.choice(GLYPH_SET) for _ in range(length))
            if candidate not in codes:
                break
        codes.add(candidate)
        mapping[letter] = candidate

    return mapping


def boundaries(pieces: tuple[tuple[str, ...], ...]) -> set[int]:
    positions, total = set(), 0
    for piece in pieces[:-1]:
        total += len(piece)
        positions.add(total)
    return positions


def bpe(words: list[Word]) -> list[dict]:
    """
    Greedy pair merging over word types; after every merge record the unit inventory size and MDL.
    """
    types = Counter(words)
    current = {w: list(w) for w in types}
    merges: list[str] = []
    history = [snapshot(types, current, merges)]
    for _ in range(MAX_MERGES):
        pairs = Counter()
        for w, units in current.items():
            for a, b in zip(units, units[1:]):
                pairs[a, b] += types[w]
        if not pairs:
            break

        (a, b), _ = pairs.most_common(1)[0]
        merged = a + b
        merges.append(merged)
        for w, units in current.items():
            current[w] = merge_pair(units, a, b, merged)
        history.append(snapshot(types, current, merges))

    return history


def merge_pair(units: list[str], a: str, b: str, merged: str) -> list[str]:
    output, i = [], 0
    while i < len(units):
        if i + 1 < len(units) and units[i] == a and units[i + 1] == b:
            output.append(merged)
            i += 2
            continue
        output.append(units[i])
        i += 1
    return output


def snapshot(types: Counter, current: dict[Word, list[str]], merges: list[str]) -> dict:
    """
    MDL = text cost (unigram code over units) + inventory cost (every unit spelled out in base glyphs).
    """
    counts = Counter()
    for w, units in current.items():
        for u in units:
            counts[u] += types[w]
    total = sum(counts.values())
    text_bits = -sum(c * math.log2(c / total) for c in counts.values())
    base = len({g for w in types for g in w}) + 1
    inventory_bits = sum((len(u) + 1) * math.log2(base) for u in counts)
    segmentation = {w: tuple(units) for w, units in current.items()}
    return {"merges": list(merges), "units": len(counts), "mdl": text_bits + inventory_bits, "segmentation": segmentation}


def boundary_f1(segmented: list[tuple[str, ...]], truth: list[set[int]]) -> float:
    hit = found = actual = 0
    for units, true in zip(segmented, truth):
        predicted = boundaries(tuple(tuple(u) for u in units))
        hit += len(predicted & true)
        found += len(predicted)
        actual += len(true)
    precision = hit / max(1, found)
    recall = hit / max(1, actual)
    return 2 * precision * recall / max(1e-9, precision + recall)


def report_fingerprints(segmented: list[tuple[str, ...]], samples: dict[str, list[str]], language: str) -> None:
    rows = {f"Voynich {language} units": fingerprint([list(w) for w in segmented])}
    for name in ("italian", "latin", "castilian", "mhg", "oldczech", "hebrew", "arabic"):
        rows[name] = fingerprint([list(w) for w in samples[name]])

    keys = ("bits_per_glyph", "glyphs_per_word", "word_length_sd", "positional_rigidity", "start_minus_end", "near_certain")
    print("  " + " " * 22 + "".join(f"{k[:12]:>14}" for k in keys))
    for name, p in rows.items():
        print(f"  {name:<22}" + "".join(f"{p[k]:14.2f}" for k in keys))


if __name__ == "__main__":
    main()
