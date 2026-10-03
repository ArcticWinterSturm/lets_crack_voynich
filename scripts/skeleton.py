"""
H19: consonant skeleton with one shared end mark for a final vowel, part of the consonants
written as fixed two-glyph groups.

Word -> consonants only; a word ending in a vowel gets the end glyph "Y", a word ending in a
consonant gets that consonant's final form. A share of the consonant alphabet (the most
frequent ones first, or a random choice) is written as a fixed pair of glyphs. No homophones,
no merging of consonants: the vocabulary keeps its distinctions, the words get longer and
their glyphs more predictable.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/skeleton.py
"""

from __future__ import annotations

import random
from pathlib import Path
from collections import Counter
from forward import FEATURES
from forward import fingerprint
from period_battery import voynich_words
from period_battery import load_period_samples

VOWELS = set("aeiouyàèéìòóùáíúâêîôûäëïöüæœ")
LANGUAGES = ("italian", "latin", "castilian", "occitan", "mhg", "oldczech")
SHOWN = ("bits_per_glyph", "glyphs_per_word", "word_length_sd", "positional_rigidity", "start_minus_end", "type_token", "hapax_share", "boundary_mi", "neighbour_mi")

Glyphs = list[str]


def main() -> None:
    samples = load_period_samples(Path("period"))
    prints = {"Voynich B": fingerprint(voynich_words("B")), "Voynich A": fingerprint(voynich_words("A"))}
    for language in LANGUAGES:
        words = samples[language]
        prints[f"{language} plain"] = fingerprint([list(w) for w in words])
        for share in (0.0, 0.2, 0.4, 0.6):
            for choice in ("frequent", "random"):
                if share == 0.0 and choice == "random":
                    continue
                doubled = pick_doubled(words, share, choice)
                prints[f"{language} H19 {share:.1f} {choice}"] = fingerprint([encode(w, doubled) for w in words])

    spread = {f: (max(p[f] for p in prints.values()) - min(p[f] for p in prints.values())) or 1.0 for f in FEATURES}
    target = prints["Voynich B"]
    distance = lambda p: sum(abs(p[f] - target[f]) / spread[f] for f in FEATURES) / len(FEATURES)

    short = ("bits", "len", "len_sd", "rigid", "st-end", "ttr", "hapax", "bnd_mi", "nb_mi")
    print(f"  {'':<32}" + "".join(f"{s:>8}" for s in short) + f"{'to B':>8}")
    for name in sorted(prints, key=lambda n: distance(prints[n])):
        p = prints[name]
        print(f"  {name:<32}" + "".join(f"{p[f]:8.0f}" if f == "neighbour_mi" else f"{p[f]:8.2f}" for f in SHOWN) + f"{distance(p):8.3f}")


def pick_doubled(words: list[str], share: float, choice: str) -> set[str]:
    consonants = Counter(c for w in words for c in w if c not in VOWELS)
    ranked = [c for c, _ in consonants.most_common()]
    count = round(share * len(ranked))
    if choice == "frequent":
        return set(ranked[:count])
    return set(random.Random(5).sample(ranked, count))


def encode(word: str, doubled: set[str]) -> Glyphs:
    consonants = [c for c in word if c not in VOWELS]
    glyphs = []
    for index, c in enumerate(consonants):
        final = index == len(consonants) - 1 and word[-1] not in VOWELS
        shape = f"{c}_final" if final else c
        glyphs.extend([f"{shape}1", f"{shape}2"] if c in doubled else [shape])
    if word[-1] in VOWELS:
        glyphs.append("Y")

    return glyphs or ["Y"]


if __name__ == "__main__":
    main()
