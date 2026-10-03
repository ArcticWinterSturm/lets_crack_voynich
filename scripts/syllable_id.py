from __future__ import annotations

import re
import random
from pathlib import Path
from variants import merge
from markov_match import Block
from markov_match import match
from variants import FREE_VARIANTS
from markov_match import plain_words
from markov_match import load_corpora
from merge_test import interleaved_voynich_b

SAMPLE = 9_000
VOWELS = {
    "Latin": "aeiouy",
    "Italian": "aeiouàèéìíòóù",
    "Occitan": "aeiouàèéíòóúï",
    "Catalan": "aeiouàèéíòóúïü",
    "Spanish": "aeiouáéíóúü",
    "German": "aeiouäöüy",
    "Old Czech": "aeiouyáéíóúůýě",
    "Czech": "aeiouyáéíóúůýě",
}
HOMOPHONE_SHARE = 0.65


def main() -> None:
    corpora = load_corpora()
    words = {name: corpora[name] for name in ("Latin", "Italian", "Spanish", "German", "Old Czech", "Czech")}
    words["Occitan"] = plain_words(Path("occitan.txt").read_text())
    words["Catalan"] = plain_words(Path("catalan.txt").read_text())

    references, samples = {}, {}
    for name in VOWELS:
        syllables = [s for word in words[name] for s in syllabify(word, VOWELS[name])]
        references[name] = Block.from_words(name, syllables[:SAMPLE])
        samples[name] = syllables[SAMPLE : 2 * SAMPLE]
        print(f"{name:<10} {len(syllables):7} syllables, e.g. {' '.join(syllables[500:512])}")

    rng = random.Random(408)
    for condition, encrypt in (("one code per syllable", relabel), ("two codes per syllable, 65:35", homophones)):
        print(f"\n== calibration: {condition}")
        correct = 0
        for name, sample in samples.items():
            encrypted = Block.from_words("encrypted", encrypt(sample, rng))
            scores = {ref: match(encrypted, block)[1] for ref, block in references.items()}
            ranking = sorted(scores, key=scores.get, reverse=True)
            correct += ranking[0] == name
            margin = scores[ranking[0]] - scores[ranking[1]]
            print(f"  {name:<10} -> {ranking[0]:<10} margin {margin:.3f}   " + "  ".join(f"{r[:3]} {scores[r]:.3f}" for r in ranking))
        print(f"  correct: {correct}/{len(samples)}")

    print("\n== Voynich B (variants merged), each half")
    variants = dict(FREE_VARIANTS, sh="ch")
    for label, half in zip(("even pages", "odd pages"), interleaved_voynich_b()):
        block = Block.from_words("voynich", [merge(w, variants) for w in half][:SAMPLE])
        scores = {ref: match(block, reference)[1] for ref, reference in references.items()}
        ranking = sorted(scores, key=scores.get, reverse=True)
        margin = scores[ranking[0]] - scores[ranking[1]]
        print(f"  {label:<10} -> {ranking[0]:<10} margin {margin:.3f}   " + "  ".join(f"{r[:3]} {scores[r]:.3f}" for r in ranking))


def syllabify(word: str, vowels: str) -> list[str]:
    """
    Split a word at vowel nuclei: a single consonant between vowels opens the next
    syllable, of a longer cluster the first consonant closes the previous one.
    Words without any vowel stay whole.
    """
    nuclei = [m.span() for m in re.finditer(f"[{vowels}]+", word)]
    if not nuclei:
        return [word]

    cuts = []
    for (_, end), (start, _) in zip(nuclei, nuclei[1:]):
        cluster = start - end
        cuts.append(end if cluster <= 1 else end + 1)

    bounds = [0, *cuts, len(word)]
    return [word[a:b] for a, b in zip(bounds, bounds[1:])]


def relabel(units: list[str], rng: random.Random) -> list[str]:
    codes = {}
    for unit in units:
        codes.setdefault(unit, f"c{len(codes)}")
    return [codes[unit] for unit in units]


def homophones(units: list[str], rng: random.Random) -> list[str]:
    codes = {}
    for unit in units:
        codes.setdefault(unit, (f"a{len(codes)}", f"b{len(codes)}"))
    return [codes[unit][0] if rng.random() < HOMOPHONE_SHARE else codes[unit][1] for unit in units]


if __name__ == "__main__":
    main()
