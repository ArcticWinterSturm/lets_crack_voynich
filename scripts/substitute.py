from __future__ import annotations

import math
import random
from markov_match import TOP
from markov_match import BLOCK
from markov_match import Block
from markov_match import match
from collections import Counter
from markov_match import UNKNOWN
from merge_test import interleave
from markov_match import load_corpora
from merge_test import interleaved_voynich_b

SMOOTHING = 0.1


def main() -> None:
    corpora = load_corpora()
    halves = {name: interleave(corpora[name]) for name in ("Latin", "Czech", "Italian", "Spanish")}
    voynich_even, voynich_odd = interleaved_voynich_b()
    rng = random.Random(408)
    halves["Voynich B"] = (voynich_even, voynich_odd)
    halves["Voynich B shuffled"] = (rng.sample(voynich_even, len(voynich_even)), rng.sample(voynich_odd, len(voynich_odd)))

    for target in ("Latin", "Italian", "Spanish"):
        target_even, target_odd = halves[target]
        target_block = Block.from_words(target, target_even[:BLOCK])
        model = BigramModel(target_block, target_even[:BLOCK])

        print(f"\n== target {target}: bigram gain over unigram, bits per known word pair")
        print(f"  {'real ' + target + ' (ceiling)':<32} {model.gain(target_odd[:BLOCK]):+.3f}")
        sources = ["Voynich B", "Voynich B shuffled", "Czech", "Italian" if target != "Italian" else "Latin"]
        for source in sources:
            source_even, source_odd = halves[source]
            source_block = Block.from_words(source, source_even[:BLOCK])
            mapping, _ = match(source_block, target_block)
            translated = translate(source_odd[:BLOCK], source_block, target_block, mapping)
            print(f"  {source + ' → ' + target:<32} {model.gain(translated):+.3f}")
            if source == "Voynich B":
                sample = translated[200:240]

        print(f"  sample Voynich B → {target}: {' '.join(w or '·' for w in sample)}")

    print(f"\n  sample original Voynich B:  {' '.join(voynich_odd[200:240])}")


def translate(words: list[str], source: Block, target: Block, mapping) -> list[str | None]:
    """
    Replace each source word by its paired target word; words outside the top list become None.
    """
    translated = []
    for word in words:
        index = source.index.get(word)
        translated.append(None if index is None else target.vocabulary[mapping[index]])
    return translated


class BigramModel:
    """
    Add-k bigram and unigram model over a block's top words, trained on that block's text.

    The gain is the mean of log2 P(w | previous) - log2 P(w) over pairs where both
    words are known: how much the word order looks like the target language beyond
    what word frequencies alone explain.
    """

    def __init__(self, block: Block, words: list[str]) -> None:
        known = [word if word in block.index else None for word in words]
        self.vocabulary = block.vocabulary
        self.unigrams = Counter(word for word in known if word)
        self.bigrams = Counter((a, b) for a, b in zip(known, known[1:]) if a and b)
        self.previous = Counter(a for a, b in zip(known, known[1:]) if a and b)
        self.total = sum(self.unigrams.values())

    def gain(self, words: list[str | None]) -> float:
        known = [word if word in self.unigrams else None for word in words]
        gains = [self.log_bigram(a, b) - self.log_unigram(b) for a, b in zip(known, known[1:]) if a and b]
        return sum(gains) / len(gains)

    def log_bigram(self, previous: str, word: str) -> float:
        numerator = self.bigrams[previous, word] + SMOOTHING
        denominator = self.previous[previous] + SMOOTHING * len(self.vocabulary)
        return math.log2(numerator / denominator)

    def log_unigram(self, word: str) -> float:
        return math.log2((self.unigrams[word] + SMOOTHING) / (self.total + SMOOTHING * len(self.vocabulary)))


if __name__ == "__main__":
    main()
