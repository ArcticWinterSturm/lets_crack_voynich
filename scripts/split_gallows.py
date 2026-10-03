from __future__ import annotations

import re
import random
from pathlib import Path
from variants import merge
from markov_match import Block
from markov_match import match
from syllable_id import SAMPLE
from syllable_id import VOWELS
from collections import Counter
from syllable_fill import fill
from syllable_id import syllabify
from variants import FREE_VARIANTS
from syllable_fill import word_rate
from markov_match import plain_words
from markov_match import load_corpora
from merge_test import interleaved_voynich_b

GALLOWS_START = re.compile(r"(?<=.)(?=ckh|cph|k|p)")
TARGETS = ("Latin", "Italian", "Occitan", "Catalan", "Spanish", "German", "Old Czech", "Czech")


def main() -> None:
    corpora = load_corpora()
    words = {name: corpora[name] for name in ("Latin", "Italian", "Spanish", "German", "Old Czech", "Czech")}
    words["Occitan"] = plain_words(Path("occitan.txt").read_text())
    words["Catalan"] = plain_words(Path("catalan.txt").read_text())
    syllables = {name: [s for w in words[name] for s in syllabify(w, VOWELS[name])] for name in TARGETS}
    references = {name: Block.from_words(name, syllables[name][:SAMPLE]) for name in TARGETS}

    variants = dict(FREE_VARIANTS, sh="ch")
    even, odd = interleaved_voynich_b()
    pieces_even = [p for w in even for p in split(merge(w, variants))]
    pieces_odd = [p for w in odd for p in split(merge(w, variants))]
    print(f"pieces per Voynich word: {len(pieces_even) / len(even):.2f}; examples: {' '.join(pieces_even[:24])}")

    voynich = Block.from_words("pieces", pieces_even[:SAMPLE])
    scores = {name: match(voynich, reference) for name, reference in references.items()}
    ranking = sorted(scores, key=lambda n: scores[n][1], reverse=True)
    print("\n== language ranking for pieces (even pages): " + "  ".join(f"{n[:3]} {scores[n][1]:.3f}" for n in ranking))
    odd_block = Block.from_words("pieces odd", pieces_odd[:SAMPLE])
    odd_scores = {name: match(odd_block, reference)[1] for name, reference in references.items()}
    print("== language ranking for pieces (odd pages):  " + "  ".join(f"{n[:3]} {odd_scores[n]:.3f}" for n in sorted(odd_scores, key=odd_scores.get, reverse=True)))

    print("\n== fill-in: adjacent filled pieces forming a real word (>= 3 letters)")
    shuffled = random.Random(7).sample(pieces_odd, len(pieces_odd))
    for name in ("Italian", "Occitan", "Spanish", "Latin"):
        lexicon = {w for w, c in Counter(words[name]).items() if c >= 3 and len(w) >= 3}
        mapping = scores[name][0]
        real, _ = word_rate(fill(syllables[name][SAMPLE : 2 * SAMPLE], references[name], references[name], None), lexicon)
        voy, examples = word_rate(fill(pieces_odd[:SAMPLE], voynich, references[name], mapping), lexicon)
        shuf, _ = word_rate(fill(shuffled[:SAMPLE], voynich, references[name], mapping), lexicon)
        print(f"  {name:<8} real {real:5.1%}   Voynich pieces {voy:5.1%}   shuffled {shuf:5.1%}   e.g. {', '.join(examples[:6])}")


def split(word: str) -> list[str]:
    return [piece for piece in GALLOWS_START.split(word) if piece]


if __name__ == "__main__":
    main()
