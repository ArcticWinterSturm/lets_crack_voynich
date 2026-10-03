from __future__ import annotations

import random
from pathlib import Path
from variants import merge
from markov_match import Block
from markov_match import match
from syllable_id import SAMPLE
from syllable_id import VOWELS
from collections import Counter
from syllable_id import relabel
from syllable_id import syllabify
from variants import FREE_VARIANTS
from markov_match import plain_words
from markov_match import load_corpora
from merge_test import interleaved_voynich_b

TARGETS = ("Italian", "Occitan", "Spanish")


def main() -> None:
    corpora = load_corpora()
    words = {name: corpora[name] for name in ("Italian", "Spanish", "Czech")}
    words["Occitan"] = plain_words(Path("occitan.txt").read_text())
    syllables = {name: [s for w in words[name] for s in syllabify(w, VOWELS[name])] for name in words}
    references = {name: Block.from_words(name, syllables[name][:SAMPLE]) for name in TARGETS}
    lexicon = {name: {w for w, c in Counter(words[name]).items() if c >= 3 and len(w) >= 3} for name in TARGETS}

    print("== a) calibration: encrypted sample vs its own language, syllables paired correctly")
    rng = random.Random(408)
    for name in TARGETS:
        sample = syllables[name][SAMPLE : 2 * SAMPLE]
        encrypted = relabel(sample, rng)
        truth = dict(zip(encrypted, sample))
        block = Block.from_words("enc", encrypted)
        mapping, _ = match(block, references[name])
        paired = [(truth[code], references[name].vocabulary[mapping[i]]) for i, code in enumerate(block.vocabulary)]
        top50 = sum(1 for real, guess in paired[:50] if real == guess)
        top200 = sum(1 for real, guess in paired if real == guess)
        print(f"  {name:<8} top 50: {top50}/50   top 200: {top200}/200")

    variants = dict(FREE_VARIANTS, sh="ch")
    even, odd = interleaved_voynich_b()
    voynich_even = [merge(w, variants) for w in even][:SAMPLE]
    voynich_odd = [merge(w, variants) for w in odd][:SAMPLE]
    voynich = Block.from_words("voynich", voynich_even)
    mappings = {name: match(voynich, references[name])[0] for name in TARGETS}

    print("\n== b) Voynich word -> syllable, by target language (top 20)")
    print(f"  {'Voynich':<10}" + "".join(f"{name:>10}" for name in TARGETS))
    for i in range(20):
        print(f"  {voynich.vocabulary[i]:<10}" + "".join(f"{references[n].vocabulary[mappings[n][i]]:>10}" for n in TARGETS))

    print("\n== c) fill in syllables; how often do 2 adjacent filled syllables spell a real word (>= 3 letters)?")
    shuffled = random.Random(7).sample(voynich_odd, len(voynich_odd))
    czech_block = Block.from_words("czech", syllables["Czech"][:SAMPLE])
    for name in TARGETS:
        print(f"  target {name}:")
        rows = [
            ("real text (ceiling)", references[name], syllables[name][SAMPLE : 2 * SAMPLE], None),
            ("Voynich B", voynich, voynich_odd, mappings[name]),
            ("Voynich B shuffled", voynich, shuffled, mappings[name]),
            ("Czech syllables", czech_block, syllables["Czech"][SAMPLE : 2 * SAMPLE], match(czech_block, references[name])[0]),
        ]
        for label, source, units, mapping in rows:
            filled = fill(units, source, references[name], mapping)
            rate, examples = word_rate(filled, lexicon[name])
            print(f"    {label:<22} {rate:5.1%}   e.g. {', '.join(examples[:8])}")
        sample = fill(voynich_odd[1000:1030], voynich, references[name], mappings[name])
        print("    Voynich sample: " + " ".join(s or "·" for s in sample))


def fill(units: list[str], source: Block, target: Block, mapping) -> list[str | None]:
    if mapping is None:
        return [u if u in target.index else None for u in units]
    return [target.vocabulary[mapping[source.index[u]]] if u in source.index else None for u in units]


def word_rate(filled: list[str | None], lexicon: set[str]) -> tuple[float, list[str]]:
    pairs = [(a, b) for a, b in zip(filled, filled[1:]) if a and b]
    hits = [a + b for a, b in pairs if a + b in lexicon]
    common = [word for word, _ in Counter(hits).most_common(8)]
    return len(hits) / len(pairs), common


if __name__ == "__main__":
    main()
