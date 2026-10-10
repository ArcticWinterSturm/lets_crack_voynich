"""
What dress do the words of the wheel wear: the dress of a word inside a line, of the first word of a line, of
a ring text, of a label?

For every list of words (ring 1, ring 3, ring 4, the word column of f66r, the centre) the share of each start
(nothing, o, qo, d, y, s, q), of each first glyph of the rest and of each last glyph; and for reference the
same shares in the book: words inside lines (not first in the line) and first words of lines for hand 1 and
hands 2 and 3, words of ring texts (C), of ray texts (R) and of labels (L). Free forms merged (t as k, f as
p, sh as ch). Then for every list the mean log likelihood (bits a word) of its starts under each reference
profile: the reference with the highest value is the dress the list wears. With START | FIRST the profile is
taken per first glyph of the rest, so a list of k-words is not called a line opener for its k alone.

A check of the measure itself: 2000 draws of as many words from each reference are judged the same way, and
the share of draws called by their own reference is printed.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > profiles_run.txt
"""

from __future__ import annotations

import math
import corpus
import common
import random
from collections import Counter

SEED = 20261010
DRAWS = 2000
STARTS = ("nic", "o", "qo", "d", "y", "s", "q")


def main() -> None:
    references = book_references()
    lists = {
        "ring 1, all words": words_of(common.RING1),
        "ring 1, right after a mark": [words[0] for marks, words in common.entries(common.RING1) if marks and words],
        "ring 1, after a word": [word for marks, words in common.entries(common.RING1) for word in words[1:]],
        "ring 3, all words": words_of(common.RING3),
        "ring 3, right after a mark": [words[0] for marks, words in common.entries(common.RING3) if marks and words],
        "ring 3, after a word": [word for marks, words in common.entries(common.RING3) for word in (words[1:] if marks else words)],
        "ring 4, words": "aiin dar teodar otodal sheky oteeody".split(),
        "f66r, word column": common.COLUMN_WORDS,
        "f57v, centre": common.CENTRE,
    }
    print("share of each start")
    print(f"   {'':34}" + "".join(f"{name:>6}" for name in STARTS) + "     n")
    for name, words in references.items():
        shown(name, [common.shape(word)[0] for word in words])
    for name, words in lists.items():
        shown(name, [common.shape(common.glyphs(word))[0] for word in words])

    print("\nfirst glyph of the rest (share)")
    firsts = ("k", "ch", "a", "o", "l", "r", "p", "e", "d", "y")
    print(f"   {'':34}" + "".join(f"{name:>6}" for name in firsts) + " other     n")
    for name, words in references.items():
        shown(name, [common.shape(word)[1] for word in words], firsts)
    for name, words in lists.items():
        shown(name, [common.shape(common.glyphs(word))[1] for word in words], firsts)

    print("\nlast glyph (share)")
    lasts = ("y", "n", "r", "l", "o", "s", "d", "m")
    print(f"   {'':34}" + "".join(f"{name:>6}" for name in lasts) + " other     n")
    for name, words in references.items():
        shown(name, [word[-1] for word in words], lasts)
    for name, words in lists.items():
        shown(name, [common.glyphs(word)[-1] for word in words], lasts)

    print("\nmean log likelihood of the starts given the first glyph of the rest, bits a word; * marks the best reference")
    models = {name: conditional(words) for name, words in references.items()}
    print(f"   {'':34}" + "".join(f"{name[:17]:>19}" for name in models))
    for name, words in lists.items():
        scores = {reference: score(model, [common.glyphs(word) for word in words]) for reference, model in models.items()}
        best = max(scores, key=scores.get)
        print(f"   {name:34}" + "".join(f"{value:>18.2f}{'*' if reference == best else ' '}" for reference, value in scores.items()))

    print("\ncheck of the measure: draws of 19 and of 29 words from each reference, share called by their own reference")
    rng = random.Random(SEED)
    for size in (11, 19, 29):
        row = []
        for name, words in references.items():
            own = 0
            for _ in range(DRAWS // 4):
                drawn = rng.sample(words, size)
                scores = {reference: score(model, drawn) for reference, model in models.items()}
                own += max(scores, key=scores.get) == name
            row.append(f"{name[:17]} {own / (DRAWS // 4):.0%}")
        print(f"   {size} words: " + "; ".join(row))

    print("\ntwo-way: 'first word of a line, hand 1' against 'inside a line, hand 1', difference in bits a word (positive = line opener)")
    opener, inner = models["hand 1, first in line"], models["hand 1, inside a line"]
    for name, words in lists.items():
        cut = [common.glyphs(word) for word in words]
        print(f"   {name:34} {score(opener, cut) - score(inner, cut):+.2f}   " + " ".join(f"{''.join(word)}{score(opener, [word]) - score(inner, [word]):+.1f}" for word in cut))
    for name in ("hand 1, inside a line", "hand 1, first in line", "ring texts (C)", "labels (L)"):
        values = []
        for _ in range(DRAWS):
            drawn = rng.sample(references[name], 19)
            values.append(score(opener, drawn) - score(inner, drawn))
        values.sort()
        print(f"   19 words drawn from {name:24}: median {values[len(values) // 2]:+.2f}, 5 % {values[len(values) // 20]:+.2f}, 95 % {values[-len(values) // 20]:+.2f}")


def words_of(written: str) -> list[str]:
    return [word for word, is_mark in common.items(written) if not is_mark]


def book_references() -> dict[str, list[tuple[str, ...]]]:
    found: dict[str, list[tuple[str, ...]]] = {}
    for hands, label in (("1", "hand 1"), ("23", "hands 2, 3")):
        inner, first = [], []
        for paragraph in corpus.paragraph_tokens(hands=hands):
            for number, line in enumerate(paragraph):
                for place, token in enumerate(line):
                    if token.noise != "-" or " " in token.written:
                        continue
                    word = common.glyphs(token.written)
                    if len(word) < 2:
                        continue
                    if place == 0 and number > 0:
                        first.append(word)
                    elif place > 0:
                        inner.append(word)
        found[f"{label}, inside a line"] = inner
        found[f"{label}, first in line"] = first
    for kind, label in (("C", "ring texts (C)"), ("R", "ray texts (R)"), ("L", "labels (L)")):
        words = []
        for token in corpus.tokens():
            if token.kind == kind and token.noise == "-" and " " not in token.written and token.page != "f57v":
                word = common.glyphs(token.written)
                if len(word) > 1:
                    words.append(word)
        found[label] = words
    return found


def shown(name: str, values: list[str], kept: tuple[str, ...] = STARTS) -> None:
    counts = Counter(values)
    total = len(values)
    other = total - sum(counts[key] for key in kept)
    tail = f"{other / total:>6.0%}" if kept is not STARTS else ""
    print(f"   {name:34}" + "".join(f"{counts[key] / total:>6.0%}" for key in kept) + tail + f"{total:>6}")


def conditional(words: list[tuple[str, ...]]) -> dict[str, Counter]:
    model: dict[str, Counter] = {"*": Counter()}
    for word in words:
        start, first = common.shape(word)
        model.setdefault(first, Counter())[start] += 1
        model["*"][start] += 1
    return model


def score(model: dict[str, Counter], words: list[tuple[str, ...]]) -> float:
    total = 0.0
    for word in words:
        start, first = common.shape(word)
        found = model.get(first)
        if found is None or sum(found.values()) < 20:
            found = model["*"]
        total += math.log2((found[start] + 0.5) / (sum(found.values()) + 0.5 * len(STARTS)))
    return total / len(words)


if __name__ == "__main__":
    main()
