"""
Is the ending of a word given by the rest of the word, and does the word before add to it?

The second half of point 5 of "Co by teorii kola rozhodlo" in remotefox_analyza_kola.md, next to start_given_state.py (FAKTA I55). In the
wheel theory the ending is made from the root by a rule, the example of which is read off ring 3 of f57v
(`o d okeeod`, `l o lkeeol`); the state of the word before sets the start, not the ending. Known: the core
tells 0.83 to 0.87 bit of the 2.2 bits of the ending (FAKTA G10) and the word before does not govern it (G2).
Here the same in the plain measure of start_given_state.py, so that start and ending stand side by side.

Measure   As start_given_state.py, with the ending (word_parts, one of 16 or none) in the place of the start
          and the word without its ending (start and core) in the place of the rest: the share of endings
          guessed right on lines not learned from, (a) as the commonest ending, (b) by the last glyph of the
          word before, (c) by the word without its ending, (d) by both.
Planted   The same two as there: endings dealt anew among the words with the same rest, and a rule that gives
          every rest after every last glyph one ending, in all words and in half of them.
Text      Six forms; hands 2 and 3 together, and hand 1. Free variants merged.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/ending_given_state.py > ending_given_state_run.txt
"""

from __future__ import annotations

import random
import corpus
import metrics
import word_parts
import doubled_start
import start_given_state

Word = tuple[str, ...]
Pair = tuple[str, str, Word]


def main() -> None:
    rng = random.Random(1)
    print("the ending of a word guessed on lines not learned from: share right | (a) the commonest ending, (b) by the last glyph before, (c) by the word without its ending, (d) by both | the share of words whose rest with that last glyph was seen in the learned lines")
    for stack in metrics.STACKS:
        for hands in start_given_state.HANDS:
            lines = [line for paragraph in corpus.paragraphs(metrics.LAYERS[stack] + ("merged",), hands=hands) for line in paragraph]
            pairs = start_given_state.commonest_ends([pairs_of(line) for line in lines])
            total = sum(len(line) for line in pairs)
            print(f"\n##### {stack}, hands {hands}: {total} pairs of neighbouring words, with an ending {sum(1 for line in pairs for _, ending, _ in line if ending) / total:.1%}")
            start_given_state.report("manuscript", pairs)
            if stack in start_given_state.PLANTED_IN:
                dealt = doubled_start.dealt(pairs, rng, rule=False)
                start_given_state.report("planted: endings dealt anew (nothing to find)", dealt)
                start_given_state.report("planted: the ending set by the rest and the last glyph before, in all words", start_given_state.ruled(pairs, dealt, 1.0, rng))
                start_given_state.report("planted: the same rule in half of the words", start_given_state.ruled(pairs, dealt, 0.5, rng))


def pairs_of(line: list[Word]) -> list[Pair]:
    """
    For every word of a line but the first: the last glyph of the word before, its ending and what is left of
    it without the ending.
    """
    out = []
    for before, word in zip(line, line[1:]):
        start, middle, ending = word_parts.split(word)
        rest = (*start, *middle)
        if rest and len(before) > 1:
            out.append((before[-1], "".join(ending), rest))
    return out


if __name__ == "__main__":
    main()
