"""
Graph matching of Voynich CORES (sandhi prefix and ending class removed) against the words
of real languages.

If the core carries the word, the core sequence should have the same word-transition graph
as the language, whatever the spelling. Calibration: H20 (Italian written with the word
template) from one half of the text, its cores matched against the plain words of the other
half; ground truth is known, so the share of correctly paired frequent words is measured,
next to the same matching with the generated text shuffled.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/core_matching.py
"""

from __future__ import annotations

import re
import random
from pathlib import Path
from h20 import encode
from word_parts import core
from h20 import generate
from markov_match import Block
from markov_match import match
from lines import voynich_paragraphs
from markov_match import plain_words
from period_battery import load_period_samples

BLOCK = 10_000
LANGUAGES = ("italian", "occitan", "frm", "castilian", "catalan", "latin", "mhg", "mnd", "me", "oldczech")


def main() -> None:
    rng = random.Random(5)
    text = Path("italian_boccaccio.txt").read_text()
    clauses = [plain_words(c) for c in re.split(r"[.;:?!,]", text)]
    clauses = [c for c in clauses if c]
    half = len(clauses) // 2
    generated = generate(clauses[:half], random.Random(7), core_cap=23, ending_mode="coarse", sandhi_strength=0.6)
    generated_cores = [core(w) for p in generated for line in p for w in line][:BLOCK]
    truth_words = [w for c in clauses[:half] for w in c][:BLOCK]
    plain_other_half = [w for c in clauses[half:] for w in c][:BLOCK]

    target = Block.from_words("italian other half", plain_other_half)
    cores_block = Block.from_words("H20 cores", generated_cores)
    shuffled_block = Block.from_words("H20 cores shuffled", rng.sample(generated_cores, len(generated_cores)))
    true_core = {w: "".join(encode(w, True, 23, "coarse", rng)[0]) for w in set(truth_words) | set(plain_other_half)}
    for name, block in (("H20 cores", cores_block), ("H20 cores shuffled", shuffled_block)):
        mapping, similarity = match(target, block)
        correct = sum(1 for i in range(50) if block.vocabulary[mapping[i]] == true_core.get(target.vocabulary[i]))
        print(f"== calibration: {name} vs Italian words (other half): similarity {similarity:.3f}, top-50 words paired with their true core {correct}/50")

    samples = load_period_samples(Path("period"))
    for language in ("B", "A"):
        cores = ["".join(core(w)) for p in voynich_paragraphs(language) for line in p for w in line]
        voynich = Block.from_words(f"Voynich {language} cores", cores[:BLOCK])
        shuffled = Block.from_words("shuffled", rng.sample(cores[:BLOCK], min(BLOCK, len(cores))))
        print(f"\n== Voynich {language} cores vs words of each language: similarity | shuffled cores | language vs itself")
        rows = []
        for name in LANGUAGES:
            words = samples[name]
            even = [w for i in range(0, len(words), 560) for w in words[i : i + 280]][:BLOCK]
            odd = [w for i in range(280, len(words), 560) for w in words[i : i + 280]][:BLOCK]
            language_block = Block.from_words(name, even)
            _, real = match(language_block, voynich)
            _, null = match(language_block, shuffled)
            _, itself = match(language_block, Block.from_words(name, odd))
            rows.append((real - null, name, real, null, itself))
        for gain, name, real, null, itself in sorted(rows, reverse=True):
            print(f"  {name:<12}{real:8.3f}{null:8.3f}{itself:8.3f}   real − shuffled {gain:+.3f}")


if __name__ == "__main__":
    main()
