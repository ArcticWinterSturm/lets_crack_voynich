"""
Do the words depend on each other once the text is deciphered by the last sign of the word before?

Hypothesis of RemoteFox (10 Oct 2026): the wheel turns while it enciphers, and the key of a word is the last
sign of the word written before it (at the start of a line a sign set by hand). The state is then written in
the cipher text itself, so whatever the wheel does, the open word is a function of (state, written word). A
written word tagged with its state is the deciphered word up to renaming, for every cipher of this kind at
once, and no wheel has to be known.

Measure: held-out bits per word under a chain of interpolated models, each backing off to the one before:
unigram; seam, P(word | last sign of the word before); two back, P(word | last signs of the two words before),
backing off to the seam; word, P(word | word before), backing off to the seam; tagged, P(word | word before
and the state it was written in, the last sign of the word two back), backing off to the word. Trained on
even blocks of 20 lines, tested on odd ones, one weight per model, best on a grid. "word" is what the written
neighbour says beyond the seam, "tagged" what the deciphered neighbour adds to it, "two back" whether the
state remembers more than one word.

Null: the words of the sample dealt again among the places with the same first and last sign (keeps the seam
and the frequencies, removes every other tie).

Planted control: texts of data/period (the first text of a group with enough words, cut to WORDS words, lines
of LINE words) enciphered with the key taken from the last letter of the cipher word before, in STATES + 1
classes, with ERRORS of the words written under a wrong key: "beginnings" shifts only the first letter of the
word along the alphabet, "whole words" swaps the word for another of the same block of BLOCK words by
frequency, a different swap in every state. The open text is measured the same way.

Merged: the free variants of the manuscript (layer merged), in all six forms of the corpus; the control texts
are lowercased and stripped of accents.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/state_tagged_words.py > state_tagged_words_run.txt
"""

from __future__ import annotations

import math
import random
from typing import Callable
from typing import Sequence
from pathlib import Path
from collections import Counter
from collections import defaultdict
from corpus import lines
from metrics import STACKS
from lm_gain import read_text

START = "^"
OTHER = "*"
GRID = (0, 0.005, 0.01, 0.02, 0.03, *[i / 20 for i in range(1, 20)])
HANDS = ("1", "2", "3", "23")
BLOCK_OF_LINES = 20
WORDS = 25_000
LINE = 10
STATES = 7
ERRORS = 0.1
BLOCK = 8
GROUPS = ("latin", "italian", "oldczech", "mhg", "enhg", "castilian", "me", "occitan", "arabic", "hebrew", "portuguese", "mdu")
MODELS = ("seam", "two back", "word", "tagged")
BACKS = {"seam": "unigram", "two back": "seam", "word": "seam", "tagged": "word"}

Word = Sequence[str]
Text = list[list[Word]]
State = Callable[[Word], str]


def main() -> None:
    print("Held-out bits per word; gains are differences of bits between a model and the one it backs off to.")
    print(f"{'':<34}{'words':>7}{'unigram':>9}{'seam':>8}{'word':>8}{'tagged':>8} |{'seam':>7}{'2 back':>8}{'word':>7}{'tagged':>8}")
    print("\nManuscript: hands 1, 2, 3 and 2+3, six forms of the corpus, free variants merged")
    for form, layers in STACKS.items():
        for hand in HANDS:
            text = lines((*layers, "merged"), hands=hand)
            report(f"{form}, hand {hand}", text, last_sign)
            report(f"{form}, hand {hand}, dealt again", dealt_again(text, random.Random(1)), last_sign)

    print("\nControl: texts enciphered by the last letter of the cipher word before")
    for name, words in control_texts().items():
        state = state_of_last_letter(words)
        text = [words[i : i + LINE] for i in range(0, len(words), LINE)]
        report(f"{name[:22]}, open", text, state)
        report(f"{name[:22]}, beginnings", beginnings_enciphered(text, state, random.Random(2)), state)
        whole = words_enciphered(text, state, random.Random(3))
        report(f"{name[:22]}, whole words", whole, state)
        report(f"{name[:22]}, whole, dealt", dealt_again(whole, random.Random(4)), state)


def report(name: str, text: Text, state: State) -> None:
    bits = measured(text, state)
    gains = [bits[BACKS[model]] - bits[model] for model in MODELS]
    count = sum(len(line) for line in text)
    print(f"{name:<34}{count:7d}{bits['unigram']:9.3f}{bits['seam']:8.3f}{bits['word']:8.3f}{bits['tagged']:8.3f} |" + "".join(f"{g:{w}.3f}" for g, w in zip(gains, (7, 8, 7, 8))))


def measured(text: Text, state: State) -> dict[str, float]:
    blocks = [text[i : i + BLOCK_OF_LINES] for i in range(0, len(text), BLOCK_OF_LINES)]
    train = [line for i, block in enumerate(blocks) if i % 2 == 0 for line in block]
    test = [line for i, block in enumerate(blocks) if i % 2 == 1 for line in block]

    words: Counter = Counter()
    rows = {model: defaultdict(Counter) for model in MODELS}
    for word, contexts in events_of(train, state):
        words[word] += 1
        for model, context in contexts.items():
            rows[model][context][word] += 1

    totals = {model: {context: sum(row.values()) for context, row in rows[model].items()} for model in MODELS}
    total = sum(words.values())
    events = list(events_of(test, state))
    chances = {"unigram": [(words[word] + 0.5) / (total + 0.5 * (len(words) + 1)) for word, _ in events]}
    for model in MODELS:
        shares = [share(rows[model], totals[model], contexts[model], word) for word, contexts in events]
        chances[model] = best_mixture(shares, chances[BACKS[model]])

    return {model: bits_of(chance) for model, chance in chances.items()}


def events_of(text: Text, state: State):
    for line in text:
        signs = [START, START] + [state(word) for word in line]
        for i, word in enumerate(line):
            before = line[i - 1] if i else None
            yield word, {"seam": signs[i + 1], "two back": (signs[i + 1], signs[i]), "word": before, "tagged": (signs[i], before)}


def share(rows: dict, totals: dict, context, word: Word) -> float | None:
    if context not in totals:
        return None

    return rows[context][word] / totals[context]


def best_mixture(shares: list[float | None], backs: list[float]) -> list[float]:
    def mixed(weight: float) -> list[float]:
        return [back if part is None else weight * part + (1 - weight) * back for part, back in zip(shares, backs)]

    return mixed(min(GRID, key=lambda weight: bits_of(mixed(weight))))


def bits_of(chances: list[float]) -> float:
    return -sum(math.log2(chance) for chance in chances) / len(chances)


def last_sign(word: Word) -> str:
    return word[-1]


def dealt_again(text: Text, rng: random.Random) -> Text:
    pools = defaultdict(list)
    for line in text:
        for word in line:
            pools[word[0], word[-1]].append(word)

    for pool in pools.values():
        rng.shuffle(pool)

    return [[pools[word[0], word[-1]].pop() for word in line] for line in text]


def control_texts() -> dict[str, list[str]]:
    out = {}
    for group in GROUPS:
        for path in sorted(Path("period").glob(f"{group}_*.txt")):
            words = read_text(path.stem)
            if len(words) >= WORDS:
                out[path.stem] = words[:WORDS]
                break

    return out


def state_of_last_letter(words: list[str]) -> State:
    kept = {letter for letter, _ in Counter(word[-1] for word in words).most_common(STATES)}
    return lambda word: word[-1] if word[-1] in kept else OTHER


def states_of(text: Text, state: State) -> list[str]:
    return sorted({state(word) for line in text for word in line} | {OTHER})


def beginnings_enciphered(text: Text, state: State, rng: random.Random) -> Text:
    alphabet = sorted({letter for line in text for word in line for letter in word})
    states = states_of(text, state)
    shifts = {START: 0, **{name: 1 + 2 * i for i, name in enumerate(states)}}

    def enciphered(word: str, key: str) -> str:
        return alphabet[(alphabet.index(word[0]) + shifts[key]) % len(alphabet)] + word[1:]

    return under_running_key(text, state, states, enciphered, rng)


def words_enciphered(text: Text, state: State, rng: random.Random) -> Text:
    ranked = [word for word, _ in Counter(word for line in text for word in line).most_common()]
    states = states_of(text, state)
    tables = {START: {word: word for word in ranked}, **{name: swapped_in_blocks(ranked, rng) for name in states}}
    return under_running_key(text, state, states, lambda word, key: tables[key][word], rng)


def swapped_in_blocks(ranked: list[str], rng: random.Random) -> dict[str, str]:
    table = {}
    for i in range(0, len(ranked), BLOCK):
        block = ranked[i : i + BLOCK]
        table.update(zip(block, rng.sample(block, len(block))))

    return table


def under_running_key(text: Text, state: State, states: list[str], enciphered: Callable[[str, str], str], rng: random.Random) -> Text:
    out = []
    for line in text:
        key = START
        row = []
        for word in line:
            used = rng.choice(states) if rng.random() < ERRORS else key
            row.append(enciphered(word, used))
            key = state(row[-1])

        out.append(row)

    return out


if __name__ == "__main__":
    main()
