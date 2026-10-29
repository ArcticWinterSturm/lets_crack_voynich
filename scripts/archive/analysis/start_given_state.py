"""
Is the start of a word fully given by the end of the word before and the rest of the word?

Point 5 of "Co by teorii kola rozhodlo" in remotefox_analyza_kola.md. Step 2 of the wheel theory: the unit of the text gives the rest of
the word, and the start is put on by the state, which is read from the end of the word just written. Then the
start carries nothing of its own: knowing the rest and the last glyph of the word before, one can tell it.
The seam is known (FAKTA D6); what is not known is how much of the start it settles.

Measure   Neighbouring words inside a line. Every word is its start (word_parts: qo, o, q, d, y, s, or none)
          and its rest. The start is guessed on the lines not learned from (every other line; both ways, the
          mean) as the commonest start seen in the learned lines: (a) at all, (b) after that last glyph of
          the word before, (c) with that rest, (d) with that rest after that last glyph; where (d) was not
          seen, the guess of (c), and where the rest was not seen, the guess of (b). The share guessed right.
          If the start is the state put on the unit, (d) is near what a rule gives; if it is a part of the
          word, (d) adds little to (c).
Planted   What the guess reaches with this much text when the answer is known. The starts of every rest dealt
          anew among its words (nothing of the word before is left): (d) must equal (c). And a rule put in:
          for every rest and last glyph before, one start, drawn from the starts of that rest; kept in all
          words, and in half of them (the other half as dealt). The first shows the ceiling of the guess.
Text      Six forms; hands 2 and 3 together, and hand 1. Free variants merged. The last glyph before is taken
          as it is when it is one of the ENDS commonest, else as "other".

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/start_given_state.py > start_given_state_run.txt
"""

from __future__ import annotations

import random
import corpus
import metrics
import doubled_start
from collections import Counter
from collections import defaultdict

ENDS = 6
HANDS = ("23", "1")
PLANTED_IN = ("written", "standing")

Word = tuple[str, ...]
Pair = tuple[str, str, Word]


def main() -> None:
    rng = random.Random(1)
    print("the start of a word guessed on lines not learned from: share right | (a) the commonest start, (b) by the last glyph before, (c) by the rest, (d) by the rest and the last glyph before | the share of words whose rest with that last glyph was seen in the learned lines")
    for stack in metrics.STACKS:
        for hands in HANDS:
            lines = [line for paragraph in corpus.paragraphs(metrics.LAYERS[stack] + ("merged",), hands=hands) for line in paragraph]
            pairs = [classed(doubled_start.pairs_of(line)) for line in lines]
            pairs = commonest_ends(pairs)
            print(f"\n##### {stack}, hands {hands}: {sum(len(line) for line in pairs)} pairs of neighbouring words, with a start {sum(1 for line in pairs for _, start, _ in line if start) / sum(len(line) for line in pairs):.1%}")
            report("manuscript", pairs)
            if stack in PLANTED_IN:
                dealt = doubled_start.dealt(pairs, rng, rule=False)
                report("planted: starts dealt anew (nothing to find)", dealt)
                report("planted: the start set by the rest and the last glyph before, in all words", ruled(pairs, dealt, 1.0, rng))
                report("planted: the same rule in half of the words", ruled(pairs, dealt, 0.5, rng))


def classed(line: list[Pair]) -> list[Pair]:
    return [(end, start, rest) for end, start, rest in line]


def commonest_ends(lines: list[list[Pair]]) -> list[list[Pair]]:
    seen = Counter(end for line in lines for end, _, _ in line)
    kept = {end for end, _ in seen.most_common(ENDS)}
    return [[(end if end in kept else "other", start, rest) for end, start, rest in line] for line in lines]


def ruled(lines: list[list[Pair]], dealt: list[list[Pair]], share: float, rng: random.Random) -> list[list[Pair]]:
    """
    One start for every rest and last glyph before, drawn from the starts of that rest; the other words keep
    the start they were dealt.
    """
    starts: dict[Word, list[str]] = defaultdict(list)
    for line in lines:
        for _, start, rest in line:
            starts[rest].append(start)

    rule: dict[tuple[Word, str], str] = {}
    out = []
    for line in dealt:
        made = []
        for end, start, rest in line:
            if rng.random() < share:
                if (rest, end) not in rule:
                    rule[(rest, end)] = rng.choice(starts[rest])
                start = rule[(rest, end)]
            made.append((end, start, rest))
        out.append(made)
    return out


def report(name: str, lines: list[list[Pair]]) -> None:
    halves = (lines[0::2], lines[1::2])
    found = [guessed(halves[0], halves[1]), guessed(halves[1], halves[0])]
    mean = [sum(part[k] for part in found) / 2 for k in range(5)]
    print(f"  {name:76} (a) {mean[0]:5.1%}  (b) {mean[1]:5.1%}  (c) {mean[2]:5.1%}  (d) {mean[3]:5.1%} | seen {mean[4]:5.1%}")


def guessed(learned: list[list[Pair]], tried: list[list[Pair]]) -> tuple[float, float, float, float, float]:
    overall: Counter = Counter()
    by_end: dict[str, Counter] = defaultdict(Counter)
    by_rest: dict[Word, Counter] = defaultdict(Counter)
    by_both: dict[tuple[Word, str], Counter] = defaultdict(Counter)
    for line in learned:
        for end, start, rest in line:
            overall[start] += 1
            by_end[end][start] += 1
            by_rest[rest][start] += 1
            by_both[(rest, end)][start] += 1

    top = overall.most_common(1)[0][0]
    right = [0, 0, 0, 0]
    seen = total = 0
    for line in tried:
        for end, start, rest in line:
            after = by_end[end].most_common(1)[0][0] if by_end[end] else top
            with_rest = by_rest[rest].most_common(1)[0][0] if rest in by_rest else after
            with_both = by_both[(rest, end)].most_common(1)[0][0] if (rest, end) in by_both else with_rest
            for k, guess in enumerate((top, after, with_rest, with_both)):
                right[k] += guess == start
            seen += (rest, end) in by_both
            total += 1
    return (*(count / total for count in right), seen / total)


if __name__ == "__main__":
    main()
