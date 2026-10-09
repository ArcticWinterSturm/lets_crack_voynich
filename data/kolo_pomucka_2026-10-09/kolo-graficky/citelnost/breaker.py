"""
The substitution solver of the project (scripts/substitution_solver.py) over a stream of units with no word
spaces, and a second solver beside it that lets several units mean one letter.

A stream is a list of units (strings). The model of a language is the trigram model of the project built from
the first half of a period text written as one long word, so it knows nothing of spaces; with spaced=True the
space between words is a letter of its own ("_"), for a stream in which some unit may be the space.

solve_strict: one unit, one letter (the hill climbing of the project, unchanged).
solve_loose: any unit may be any letter, several units the same one (hill climbing by reassigning one unit at
a time, restarts from random keys).

Both return bits per unit of the solved stream under the model (lower reads more like the language) and the
key. Nothing here decides anything by itself: the scripts print the solved text to be read.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import numpy
import random
import substitution_solver as strict
from lm_gain import read_text
from collections import Counter

LETTERS = 30
LOOSE_RESTARTS = 6
LOOSE_SWEEPS = 12
SPACE = "_"

Stream = list[str]


def language_stream(name: str, spaced: bool) -> Stream:
    """
    A period text as a stream of letters, the space between words kept as a letter or dropped.
    """
    words = read_text(name)
    return list(SPACE.join(words)) if spaced else list("".join(words))


def model_of(stream: Stream) -> strict.Model:
    alphabet = [letter for letter, _ in Counter(stream).most_common(LETTERS)]
    return strict.Model([tuple(letter for letter in stream if letter in set(alphabet))], alphabet)


def plain_score(model: strict.Model, stream: Stream) -> float:
    return model.score_plain([tuple(letter for letter in stream if letter in model.index)])


def enciphered(stream: Stream, rng: random.Random) -> tuple[Stream, dict[str, str]]:
    """
    A stream under a random one-to-one substitution, and the key cipher -> letter.
    """
    letters = sorted(set(stream))
    names = rng.sample([f"#{number}" for number in range(len(letters))], len(letters))
    key = dict(zip(letters, names))
    return [key[letter] for letter in stream], {cipher: letter for letter, cipher in key.items()}


def solve_strict(model: strict.Model, stream: Stream, rng: random.Random) -> tuple[float, dict[str, str]]:
    return strict.solve(model, [tuple(stream)], rng)


def solve_loose(model: strict.Model, stream: Stream, rng: random.Random) -> tuple[float, dict[str, str]]:
    """
    The key is any function unit -> letter. Every sweep goes through the units from the most written and gives
    each the letter that reads best with the others held; restarts begin from random keys.
    """
    symbols = [symbol for symbol, _ in Counter(stream).most_common()]
    position = {symbol: place for place, symbol in enumerate(symbols)}
    count = len(symbols)
    coded = numpy.array([count] + [position[symbol] for symbol in stream] + [count])
    counts = numpy.zeros((count + 1, count + 1, count + 1))
    numpy.add.at(counts, (coded[:-2], coded[1:-1], coded[2:]), 1)
    total = counts.sum()
    log = model.log
    space = model.space

    def evaluate(mapping: numpy.ndarray) -> float:
        full = numpy.append(mapping, space)
        return float((counts * log[numpy.ix_(full, full, full)]).sum())

    best_score, best_map = -numpy.inf, None
    for restart in range(LOOSE_RESTARTS):
        mapping = numpy.array([rng.randrange(space) for _ in range(count)])
        if restart == 0:
            mapping = numpy.array([place % space for place in range(count)])

        current = evaluate(mapping)
        for _ in range(LOOSE_SWEEPS):
            improved = False
            for symbol in range(count):
                held = mapping[symbol]
                scores = []
                for letter in range(space):
                    mapping[symbol] = letter
                    scores.append(evaluate(mapping))
                chosen = int(numpy.argmax(scores))
                mapping[symbol] = chosen if scores[chosen] > current else held
                if scores[chosen] > current:
                    current = scores[chosen]
                    improved = improved or chosen != held
            if not improved:
                break

        if current > best_score:
            best_score, best_map = current, mapping.copy()

    key = {symbol: model.alphabet[letter] for symbol, letter in zip(symbols, best_map)}
    return -best_score / total, key


def read_with(key: dict[str, str], stream: Stream) -> str:
    return "".join(key.get(symbol, "?") for symbol in stream)
