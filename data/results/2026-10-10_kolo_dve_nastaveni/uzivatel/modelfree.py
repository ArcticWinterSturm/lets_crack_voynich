"""
Tests that need no model of the wheel: if two lines are one text read through two settings that
each stay the same along the line (or change along both lines in step), then columns that repeat in
one line repeat in the other. Counted for several readings of 'the part of the word that carries the text'.

Score of a pair of lines: sum over pairs of columns (i < j) of same(A_i, A_j) * same(B_i, B_j);
for the graded reading: likeness(A_i, A_j) * likeness(B_i, B_j).
Null a: the columns of the second line shuffled.
Null x: the second line replaced by a line of another block (keeps what every line of the page has:
        special first and last words, neighbours that echo each other).
Also: plain column likeness of the two lines (WARNING 2 of the task), with the same two nulls.

Run: python3 modelfree.py [draws]
"""

from __future__ import annotations

import sys
import random
from common import all_blocks, glyphs, merged, stripped, pieces, GALLOWS, BENCH, DESIGN
from ways import paired, line_words
from likeness import plain


def shape(word: str) -> tuple:
    return tuple(merged(glyph) for glyph in glyphs(stripped(word)))


def front(word: str) -> tuple:
    return tuple(merged(glyph) for glyph in pieces(stripped(word))["front"])


def back(word: str) -> tuple:
    return tuple(merged(glyph) for glyph in pieces(word)["back"])


def gallows(word: str) -> str:
    found = [merged(glyph) for glyph in glyphs(word) if glyph in GALLOWS]
    return found[0] if found else "-"


FEATURES = {
    "whole word (start off, variants merged)": shape,
    "front piece": front,
    "number of e": lambda word: pieces(word)["e"],
    "back piece": back,
    "last sign": lambda word: merged(glyphs(word)[-1]),
    "first sign": lambda word: merged(glyphs(word)[0]),
    "first sign after the start": lambda word: merged(glyphs(stripped(word))[0]),
    "gallows": gallows,
    "bench or not": lambda word: any(glyph in BENCH for glyph in glyphs(word)),
    "front + back": lambda word: (front(word), back(word)),
}


def co_repeats(first: list, second: list) -> float:
    total = 0.0
    for one in range(len(first)):
        for other in range(one + 1, len(first)):
            total += (first[one] == first[other]) * (second[one] == second[other])
    return total


def graded(first: list[str], second: list[str]) -> float:
    total = 0.0
    for one in range(len(first)):
        for other in range(one + 1, len(first)):
            total += plain(first[one], first[other]) * plain(second[one], second[other])
    return total


def column_likeness(first: list[str], second: list[str]) -> float:
    return sum(plain(one, other) for one, other in zip(first, second))


def pairs_of(blocks: list[dict]) -> list[tuple[str, list[str], list[str]]]:
    out = []
    for block in blocks:
        lines = block["lines"]
        for one in range(len(lines)):
            for other in range(one + 1, len(lines)):
                words_one = [word for _, word in line_words(lines[one])]
                words_other = [word for _, word in line_words(lines[other])]
                matched = paired(lines[one], lines[other])
                out.append((block["word"], [words_one[left] for left, _ in matched], [words_other[right] for _, right in matched]))
    return out


def tested(label: str, score, pairs: list, foreign: dict[str, list[list[str]]], draws: int, rng: random.Random) -> str:
    real = sum(score(first, second) for _, first, second in pairs)
    beaten_a = beaten_x = 0
    mean_a = mean_x = 0.0
    for _ in range(draws):
        total = 0.0
        for _, first, second in pairs:
            mixed = second[:]
            rng.shuffle(mixed)
            total += score(first, mixed)
        beaten_a += total >= real - 1e-9
        mean_a += total / draws
        total = 0.0
        for block, first, second in pairs:
            other = rng.choice(foreign[block])
            size = min(len(first), len(other))
            if size < len(first):
                other = other + rng.sample(second, len(first) - size)
            total += score(first, other[:len(first)])
        beaten_x += total >= real - 1e-9
        mean_x += total / draws
    return f"{label:42s} real {real:7.2f}   null a: mean {mean_a:7.2f} share {beaten_a / draws:5.3f}   null x: mean {mean_x:7.2f} share {beaten_x / draws:5.3f}"


def main() -> None:
    draws = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    rng = random.Random(66)
    blocks = all_blocks()
    every = {block["word"]: [[word for _, word in line_words(line)] for line in block["lines"]] for block in blocks}
    foreign = {word: [line for other, lines in every.items() if other != word for line in lines] for word in every}
    groups = {
        "design (rary, qor)": [block for block in blocks if block["word"] in DESIGN],
        "held-out, transcript (sals, dary, ykeol, saly)": [block for block in blocks if block["word"] in ("sals", "dary", "ykeol", "saly")],
        "held-out, project blocks": [block for block in blocks if block["word"] not in DESIGN and block["word"] not in ("sals", "dary", "ykeol", "saly")],
        "all held-out": [block for block in blocks if block["word"] not in DESIGN],
    }
    for title, chosen in groups.items():
        pairs = pairs_of(chosen)
        print(f"\n== {title}: {len(pairs)} pairs of lines, {sum(len(first) for _, first, _ in pairs)} columns; {draws} draws")
        for label, feature in FEATURES.items():
            print(tested("co-repeats: " + label, lambda first, second: co_repeats([feature(word) for word in first], [feature(word) for word in second]), pairs, foreign, draws, rng))
        print(tested("graded co-repeats (likeness)", graded, pairs, foreign, draws, rng))
        print(tested("column likeness of the two lines", column_likeness, pairs, foreign, draws, rng))


if __name__ == "__main__":
    main()
