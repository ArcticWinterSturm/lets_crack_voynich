"""
The substitution solver of the project (scripts/substitution_solver.py) over a stream of units with no word
spaces, and a second solver beside it that lets several units mean one letter.

A stream is a list of units (strings). The model of a language is the trigram model of the project built from
the first half of a period text written as one long word, so it knows nothing of spaces; with spaced=True the
space between words is a letter of its own ("_"), for a stream in which some unit may be the space. For a stream
of two alphabets that take turns (two units a word) the letters of the language are marked by their place in a
pair (in_pairs) and the model is built of those.

solve_strict: one unit, one letter (the hill climbing of the project, unchanged).
solve_loose: any unit may be any letter, several units the same one (hill climbing by reassigning one unit at
a time, restarts from random keys). A key is also charged for letters that come more or less often than in the
language (BALANCE times the divergence of the letter shares, in bits a unit): without the charge the search
puts every unit on one letter the model likes in a run (the x of Roman numerals) and the score says nothing.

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
BALANCE = 3.0
SPACE = "_"

Stream = list[str]


def language_stream(name: str, spaced: bool) -> Stream:
    """
    A period text as a stream of letters, the space between words kept as a letter or dropped.
    """
    words = read_text(name)
    return list(SPACE.join(words)) if spaced else list("".join(words))


def model_of(stream: Stream, letters: int = LETTERS) -> strict.Model:
    alphabet = [letter for letter, _ in Counter(stream).most_common(letters)]
    return strict.Model([tuple(letter for letter in stream if letter in set(alphabet))], alphabet)


def in_pairs(stream: Stream) -> Stream:
    """
    A stream of letters with every letter marked by its place in a pair (a0 b1 c0 d1 ...). A text written in two
    alphabets that take turns is a plain one-to-one substitution of this, so the strict solver reads it.
    """
    return [f"{letter}{place % 2}" for place, letter in enumerate(stream)]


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

    written = numpy.bincount(coded[1:-1], minlength=count).astype(float)
    share = numpy.maximum(model.share, 1e-6)

    def read(mapping: numpy.ndarray) -> float:
        full = numpy.append(mapping, space)
        return float((counts * log[numpy.ix_(full, full, full)]).sum())

    def evaluate(mapping: numpy.ndarray) -> float:
        got = numpy.bincount(mapping, weights=written, minlength=space) / written.sum()
        there = got > 0
        uneven = float((got[there] * numpy.log2(got[there] / share[there])).sum())
        return read(mapping) - BALANCE * total * uneven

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
    return -read(best_map) / total, key


def with_doubles(stream: Stream, rng: random.Random) -> tuple[Stream, dict[str, str]]:
    """
    A stream under a substitution in which a letter has one to four units to choose from (the more written the
    letter, the more units), the unit drawn at random each time; and the key unit -> letter.
    """
    shares = Counter(stream)
    truth = {}
    choices = {}
    for letter, written in shares.items():
        share = written / len(stream)
        doubles = 4 if share > 0.09 else 3 if share > 0.06 else 2 if share > 0.03 else 1
        choices[letter] = [f"#{len(truth) + number}" for number in range(doubles)]
        truth.update({unit: letter for unit in choices[letter]})
    return [rng.choice(choices[letter]) for letter in stream], truth


def scored(model: strict.Model, key: dict[str, str], stream: Stream) -> float:
    """
    Bits a unit of a stream read with a key that is given, no search; a unit the key does not know, or reads as
    a letter the model does not have, costs the worst the model knows.
    """
    worst = float(model.log.min())
    codes = [model.space] + [model.index.get(key.get(unit, "?"), -1) for unit in stream] + [model.space]
    total = 0.0
    for one, two, three in zip(codes, codes[1:], codes[2:]):
        total += worst if -1 in (one, two, three) else float(model.log[one, two, three])
    return -total / (len(codes) - 2)


def read_with(key: dict[str, str], stream: Stream) -> str:
    return "".join(key.get(symbol, "?") for symbol in stream)
