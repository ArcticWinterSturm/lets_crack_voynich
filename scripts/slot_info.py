from __future__ import annotations

import re
import math
import itertools
from pathlib import Path
from variants import merge
from collections import Counter
from q_marker import read_lines
from variants import FREE_VARIANTS
from markov_match import load_corpora

MIN_PATTERN = 20
VOYNICH_UNITS = re.compile(r"c[ktpf]h|ch|i+|.")
VOWELS = set("aeiouyáéíóúůýě")


def main() -> None:
    variants = dict(FREE_VARIANTS, sh="ch")
    voynich = [
        VOYNICH_UNITS.findall(merge(w, variants))
        for line in read_lines(Path("ZL3b-n.txt"))
        if line.locus_type == "P" and line.language == "B"
        for w in line.words
        if "?" not in w
    ]
    corpora = load_corpora()
    latin = [list(w) for w in corpora["Latin"][:23_000]]
    czech = corpora["Czech"][:23_000]
    lama, pad_flags = zip(*(la_ma(w) for w in czech))

    print("information a unit carries given the rest of its word (bits; 0 = fully predictable)")
    report_by_unit("Latin letters", latin)
    report_la_ma(list(lama), list(pad_flags))
    report_by_unit("Voynich B glyphs (variants merged)", voynich)
    report_by_position("Voynich B by position", voynich)


def la_ma(word: str) -> tuple[list[str], list[bool]]:
    units, pads = [], []
    choices = itertools.cycle(("la", "ma"))
    for letter in word:
        if letter in VOWELS:
            units.extend(next(choices))
            pads.extend((True, True))
        units.append(letter)
        pads.append(False)
    return units, pads


def masked_information(words: list[list[str]]) -> list[tuple[str, int, int, float]]:
    """
    For every unit of every word: -log2 P(unit | the word with that unit masked).

    Estimated over tokens; units whose masked pattern occurs fewer than
    MIN_PATTERN times are skipped, because a rare pattern predicts itself.

    Returns:
        (unit, position from start, word length, bits) per measured unit.
    """
    patterns = Counter()
    fillers = Counter()
    for word in words:
        for i, unit in enumerate(word):
            pattern = (tuple(word[:i]), tuple(word[i + 1 :]))
            patterns[pattern] += 1
            fillers[pattern, unit] += 1

    measured = []
    for word in words:
        for i, unit in enumerate(word):
            pattern = (tuple(word[:i]), tuple(word[i + 1 :]))
            if patterns[pattern] < MIN_PATTERN:
                continue
            measured.append((unit, i, len(word), -math.log2(fillers[pattern, unit] / patterns[pattern])))
    return measured


def report_by_unit(name: str, words: list[list[str]]) -> None:
    measured = masked_information(words)
    by_unit: dict[str, list[float]] = {}
    for unit, _, _, bits in measured:
        by_unit.setdefault(unit, []).append(bits)

    mean = sum(b for *_, b in measured) / len(measured)
    print(f"\n== {name}: mean {mean:.2f} bits over {len(measured)} measured units")
    ranked = sorted(((sum(v) / len(v), u, len(v)) for u, v in by_unit.items() if len(v) >= 200))
    print("  least informative: " + ", ".join(f"{u} {b:.2f}" for b, u, _ in ranked[:8]))
    print("  most informative:  " + ", ".join(f"{u} {b:.2f}" for b, u, _ in ranked[-8:]))


def report_la_ma(words: list[list[str]], pad_flags: list[list[bool]]) -> None:
    patterns = Counter()
    fillers = Counter()
    for word in words:
        for i, unit in enumerate(word):
            pattern = (tuple(word[:i]), tuple(word[i + 1 :]))
            patterns[pattern] += 1
            fillers[pattern, unit] += 1

    pad_bits, content_bits = [], []
    for word, flags in zip(words, pad_flags):
        for i, (unit, is_pad) in enumerate(zip(word, flags)):
            pattern = (tuple(word[:i]), tuple(word[i + 1 :]))
            if patterns[pattern] < MIN_PATTERN:
                continue
            bits = -math.log2(fillers[pattern, unit] / patterns[pattern])
            (pad_bits if is_pad else content_bits).append(bits)

    print("\n== Czech in la/ma (calibration)")
    print(f"  padding letters: mean {sum(pad_bits) / len(pad_bits):.2f} bits (n={len(pad_bits)})")
    print(f"  content letters: mean {sum(content_bits) / len(content_bits):.2f} bits (n={len(content_bits)})")


def report_by_position(name: str, words: list[list[str]]) -> None:
    measured = masked_information(words)
    by_slot: dict[str, list[float]] = {}
    for _, i, length, bits in measured:
        slot = "first" if i == 0 else "last" if i == length - 1 else f"inner {min(i, 3)}"
        by_slot.setdefault(slot, []).append(bits)

    print(f"\n== {name}")
    for slot in ("first", "inner 1", "inner 2", "inner 3", "last"):
        values = by_slot.get(slot, [])
        if values:
            print(f"  {slot:<8} {sum(values) / len(values):.2f} bits (n={len(values)})")

    for unit in ("q", "o", "k", "p", "ckh", "ch", "e", "d", "y", "a", "i", "n", "l", "r", "s"):
        values = [b for u, _, _, b in measured if u == unit]
        if len(values) >= 100:
            print(f"    {unit:<4} {sum(values) / len(values):.2f} bits (n={len(values)})")


if __name__ == "__main__":
    main()
