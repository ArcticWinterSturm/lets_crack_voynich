"""
Is the end of a word a letter in a writing that does not tell the vowels apart?

In the sample of u8_look_counts every third word ends in dy; no letter of a language is that common, but all
its vowels together are (in Latin nearly half the letters). So the streams of ends are held against languages
in which every vowel (a e i o u y) is written as one sign V and the consonants as themselves. The strict
solver of the project; first the check on Latin (the held-out half written that way, under a random
substitution), then the book: hands 2 and 3, the form stem, each stream as written and in a shuffled order.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/u11_vowels_merged.py NAME [NAME ...]
"""

from __future__ import annotations

import sys
import random
import cit2
import breaker

LANGUAGES = (
    "latin_herbarium_egerton747",
    "italianmed_aldobrandino_libro_cura_malattie",
    "oldczech_bible_kladrubska_pentateuch",
    "enhg_rationale_divinorum_officiorum",
    "castilian_barrientos_suenos_adivinanza",
    "occitan_flamenca",
)
VOWELS = set("aeiouy")
KEPT = 30
TRAINED = 300000
SHOWN = 120


def main() -> None:
    rng = random.Random(11)
    models = {}
    for name in LANGUAGES:
        stream = ["V" if letter in VOWELS else letter for letter in breaker.language_stream(name, False)]
        half = min(len(stream) // 2, TRAINED)
        model = breaker.model_of(stream[:half])
        held = [letter for letter in stream[half : half + 21000] if letter in model.index]
        models[name] = (model, breaker.plain_score(model, held), held)

    model, plain, held = models[LANGUAGES[0]]
    cipher, truth = breaker.enciphered(held, rng)
    score, key = breaker.solve_strict(model, cipher, rng)
    right = sum(key.get(unit) == truth[unit] for unit in cipher) / len(cipher)
    print(f"# check: Latin with its vowels as one sign, {len(held)} letters, {len(set(held))} signs; itself {plain:.2f} bits")
    print(f"  strict solver: {score:.2f} bits, {right:.0%} of letters right")
    print(f"  reads: {breaker.read_with(key, cipher[:SHOWN])}")
    longest = run = 1
    for before, after in zip(held, held[1:]):
        run = run + 1 if before == after == "V" else 1
        longest = max(longest, run)
    print(f"  the longest run of vowels in those {len(held)} letters: {longest}")

    lines = cit2.text_lines("stem", cit2.HANDS["B"])
    unwrappings = cit2.unwrappings()
    print("\n# the book, form stem, hands 2 and 3: bits a unit, as written / in a shuffled order (the language itself)")
    for name in sys.argv[1:]:
        stream = cit2.capped(cit2.stream_of(lines, unwrappings[name]), KEPT)
        mixed = list(stream)
        rng.shuffle(mixed)
        print(f"\n## {name}: {len(stream)} units, {len(set(stream))} different")
        for position, (language, (model, plain, _)) in enumerate(models.items()):
            score, key = breaker.solve_strict(model, stream, rng)
            shuffled, _ = breaker.solve_strict(model, mixed, rng)
            print(f"  {language[:40]:<42} {score:.2f} / {shuffled:.2f}   ({plain:.2f})")
            if position == 0:
                print(f"    reads: {breaker.read_with(key, stream[:SHOWN])}")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
