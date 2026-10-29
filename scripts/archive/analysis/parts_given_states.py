"""
Which state tells of the start and of the ending of a word, beyond the word itself?

Follows start_given_state.py and ending_given_state.py (FAKTA I55, I56): the last glyph of the word before
settles the start of the next word only in part and its ending not at all. The wheel theory has more states
than that one (the glyph made up at the start of the line, the page, the sheet). Here the same plain guess
for every state that can be read off the text, so that they stand side by side.

Measure   A part of the word (its start, or its ending; word_parts) is guessed on lines not learned from
          (every other line, both ways) as the commonest one seen in the learned lines with that rest of the
          word in that state; where that was not seen, with that rest; where the rest was not seen, the
          commonest at all. The share guessed right, next to the same share when the parts are dealt anew
          among the words with the same rest (DEALS times): what the state seems to add by the thinness of
          the counts alone. The difference is what the state tells. It is not a gain of the guess: with a
          state of many values (the page) the guess is no better than by the rest alone, and the number says
          that the state carries what makes up for the thin counts. And that null breaks every tie but the
          one of the rest to the part, so a state gets the credit for what it shares with the page; hence a
          second null, the parts dealt anew only inside the page (review of 7 Oct 2026).
Planted   What the difference is when the answer is known: the parts dealt anew, and in a tenth, a quarter
          and a half of the words the part set by a rule (one part for every rest and state, drawn from the
          parts of that rest). In the text as written, for four of the states.
States    Of the word before: its last glyph, its ending, its start. Of the place: the place of the word in
          the line, the first glyph of the line, the side of the leaf, the page, the sheet, the quire, the hand.
Text      Five forms (state_kinds.FORMS); hands 2 and 3 together, and hand 1; lines that open a paragraph
          left out; the first word of a line not guessed. Free variants merged.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/parts_given_states.py > parts_given_states_run.txt
"""

from __future__ import annotations

import random
import word_parts
import state_kinds
import state_groups
from collections import Counter
from collections import defaultdict
from dataclasses import dataclass

DEALS = 5
PLACES = 4
HANDS = ("23", "1")
STATES = ("last glyph before", "ending before", "start before", "place in the line", "first glyph of the line", "side", "page", "sheet", "quire", "hand")
PARTS = ("start", "ending")
PLANTED = ("first glyph of the line", "place in the line", "last glyph before", "page")
SHARES = (0.1, 0.25, 0.5)

Word = tuple[str, ...]


@dataclass
class Seen:
    """
    One word to guess: its part, the rest of it, and the states it stands in.
    """

    part: str
    rest: Word
    states: dict[str, str]


def main() -> None:
    rng = random.Random(1)
    inside = random.Random(3)
    print(f"a part of the word guessed on lines not learned from: share right by the rest alone | by the rest and the state | the same with the parts dealt anew among the words with the same rest (mean of {DEALS}) | the difference, in points | the same with the parts dealt anew only inside the page | the difference")
    for form, layers in state_kinds.FORMS:
        for hands in HANDS:
            lines = state_groups.text(layers, hands)
            for part in PARTS:
                words = [seen(line, part) for line in lines]
                print(f"\n##### {form}, hands {hands}, the {part}: {sum(len(line) for line in words)} words")
                dealt = [anew(words, rng) for _ in range(DEALS)]
                kept = [anew(words, inside, "page") for _ in range(DEALS)]
                for state in STATES:
                    alone, both = guessed(words, state)
                    null = sum(guessed(other, state)[1] for other in dealt) / DEALS
                    page = sum(guessed(other, state)[1] for other in kept) / DEALS
                    print(f"  {state:26} by the rest {alone:5.1%} | with the state {both:5.1%} | dealt anew {null:5.1%} | {100 * (both - null):+5.1f} | inside the page {page:5.1%} | {100 * (both - page):+5.1f}", flush=True)

    planted = random.Random(2)
    for hands in HANDS:
        lines = state_groups.text(state_kinds.FORMS[0][1], hands)
        for part in PARTS:
            words = [seen(line, part) for line in lines]
            print(f"\n##### planted in the text as written, hands {hands}, the {part}: one {part} for every rest and state, in a share of the words; the rest of the words dealt anew")
            for state in PLANTED:
                for share in SHARES:
                    made = ruled(words, state, share, planted)
                    null = sum(guessed(anew(made, planted), state)[1] for _ in range(DEALS)) / DEALS
                    print(f"  {state:26} rule in {share:4.0%} of the words: with the state {guessed(made, state)[1]:5.1%} | dealt anew {null:5.1%} | {100 * (guessed(made, state)[1] - null):+5.1f}", flush=True)


def seen(line: state_groups.Placed, part: str) -> list[Seen]:
    out = []
    for place, (before, word) in enumerate(zip(line.words, line.words[1:]), 1):
        start, middle, ending = word_parts.split(word)
        start_before, _, ending_before = word_parts.split(before)
        rest = (*middle, *ending) if part == "start" else (*start, *middle)
        if not rest:
            continue

        states = {
            "last glyph before": before[-1],
            "ending before": "".join(ending_before),
            "start before": "".join(start_before),
            "place in the line": str(min(place, PLACES)),
            "first glyph of the line": line.start,
            "side": line.side,
            "page": str(line.page),
            "sheet": line.sheet,
            "quire": line.quire,
            "hand": line.hand,
        }
        out.append(Seen("".join(start if part == "start" else ending), rest, states))
    return out


def ruled(lines: list[list[Seen]], state: str, share: float, rng: random.Random) -> list[list[Seen]]:
    """
    The parts dealt anew, and then in a share of the words the part set by a rule: one part for every rest
    and state, drawn from the parts of that rest.
    """
    parts: dict[Word, list[str]] = defaultdict(list)
    for line in lines:
        for word in line:
            parts[word.rest].append(word.part)

    rule: dict[tuple[Word, str], str] = {}
    out = []
    for line in anew(lines, rng):
        made = []
        for word in line:
            part = word.part
            if rng.random() < share:
                key = (word.rest, word.states[state])
                if key not in rule:
                    rule[key] = rng.choice(parts[word.rest])
                part = rule[key]
            made.append(Seen(part, word.rest, word.states))
        out.append(made)
    return out


def anew(lines: list[list[Seen]], rng: random.Random, inside: str | None = None) -> list[list[Seen]]:
    by_rest: dict[tuple[Word, str], list[str]] = defaultdict(list)
    for line in lines:
        for word in line:
            by_rest[(word.rest, word.states[inside] if inside else "")].append(word.part)
    for parts in by_rest.values():
        rng.shuffle(parts)
    return [[Seen(by_rest[(word.rest, word.states[inside] if inside else "")].pop(), word.rest, word.states) for word in line] for line in lines]


def guessed(lines: list[list[Seen]], state: str) -> tuple[float, float]:
    halves = (lines[0::2], lines[1::2])
    found = [guessed_in(halves[0], halves[1], state), guessed_in(halves[1], halves[0], state)]
    return (found[0][0] + found[1][0]) / 2, (found[0][1] + found[1][1]) / 2


def guessed_in(learned: list[list[Seen]], tried: list[list[Seen]], state: str) -> tuple[float, float]:
    overall: Counter = Counter()
    by_rest: dict[Word, Counter] = defaultdict(Counter)
    by_both: dict[tuple[Word, str], Counter] = defaultdict(Counter)
    for line in learned:
        for word in line:
            overall[word.part] += 1
            by_rest[word.rest][word.part] += 1
            by_both[(word.rest, word.states[state])][word.part] += 1

    top = overall.most_common(1)[0][0]
    alone = both = total = 0
    for line in tried:
        for word in line:
            with_rest = by_rest[word.rest].most_common(1)[0][0] if word.rest in by_rest else top
            key = (word.rest, word.states[state])
            with_both = by_both[key].most_common(1)[0][0] if key in by_both else with_rest
            alone += with_rest == word.part
            both += with_both == word.part
            total += 1
    return alone / total, both / total


if __name__ == "__main__":
    main()
