"""
Are labels ordinary words with an extra glyph or two in front? (RemoteFox, 5 Oct 2026)

The first word of a line often carries an extra glyph: taken off, a common word is left (FAKTA A21). The same
could hold for the labels at the drawings: an ordinary word with a glyph or two in front, the glyph being a
setting or a key. Then labels would be readable as "mark + word", the same thing could carry different marks,
and the same remainder would return on a page under different first glyphs.

Rule (the one the corpus uses for the first word of a line): a glyph is taken off when the rest stands inside
lines at least FLOOR times and at least TIMES as often as the whole word. Counted with one glyph taken off, and
with two (only where one does not do). Words of the labels (loci of kind L), against the first word of a line
(where the effect is known), the second word, the words inside lines, inside words of the same lengths as the
labels, and inside words written once (labels are rare words, so the rare words are the fair comparison).
Last: on one page, does the same remainder stand under different first glyphs?

Text without noise, free variants merged; lines of at least LEAST words.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/label_first_glyph.py > label_first_glyph_run.txt
"""

from __future__ import annotations

import random
import corpus
from collections import Counter

LAYERS = ("noise", "merged")
FLOOR = 5
TIMES = 10
LEAST = 4

Word = tuple[str, ...]


def main() -> None:
    lines: dict[tuple[str, str], list[Word]] = {}
    labels: list[tuple[str, Word]] = []
    for token in corpus.tokens():
        words = [tuple(word) for word in corpus.words_of(token, LAYERS)]
        if token.kind == "P":
            lines.setdefault((token.page, token.locus), []).extend(words)
        elif token.kind == "L":
            labels += [(token.page, word) for word in words]

    inside = Counter(word for words in lines.values() for word in words[1:])
    long_lines = [words for words in lines.values() if len(words) >= LEAST]
    middle = [word for words in long_lines for word in words[2:-1]]
    label_words = [word for _, word in labels]
    by_length: dict[int, list[Word]] = {}
    for word in middle:
        by_length.setdefault(len(word), []).append(word)
    rng = random.Random(1)

    told("labels", label_words, inside)
    told("labels rare in the text", [word for word in label_words if inside[word] <= 1], inside)
    told("first word of a line", [words[0] for words in long_lines], inside)
    told("second word of a line", [words[1] for words in long_lines], inside)
    told("inside the line", middle, inside)
    told("inside, lengths of the labels", [rng.choice(by_length.get(len(word), middle)) for word in label_words], inside)
    told("inside, written once", [word for word in set(middle) if inside[word] == 1], inside)

    remainders: dict[tuple[str, Word], set[str]] = {}
    for page, word in labels:
        rest = remainder(word, 1, inside)
        if rest:
            remainders.setdefault((page, rest), set()).add(word[0])
    several = [key for key, firsts in remainders.items() if len(firsts) > 1]
    repeated = Counter((page, remainder(word, 1, inside)) for page, word in labels if remainder(word, 1, inside))
    print(f"\nthe same remainder under different first glyphs on one page: {len(several)} of {len(remainders)} pairs of page and remainder")
    print(f"  pairs where the remainder stands on its page more than once at all: {sum(1 for n in repeated.values() if n > 1)} (so the check above has no power)")
    over_all: dict[Word, set[str]] = {}
    for _, word in labels:
        rest = remainder(word, 1, inside)
        if rest:
            over_all.setdefault(rest, set()).add(word[0])
    print(f"  over the whole manuscript: {sum(1 for firsts in over_all.values() if len(firsts) > 1)} of {len(over_all)} remainders stand under several first glyphs (no comparison with text words made)")


def remainder(word: Word, cut: int, inside: Counter) -> Word | None:
    rest = word[cut:]
    return rest if rest and inside[rest] >= FLOOR and inside[rest] >= TIMES * inside[word] else None


def told(label: str, words: list[Word], inside: Counter) -> None:
    words = [word for word in words if len(word) >= 2]
    one = [word for word in words if remainder(word, 1, inside)]
    two = [word for word in words if len(word) >= 3 and not remainder(word, 1, inside) and remainder(word, 2, inside)]
    glyphs = Counter(word[0] for word in one)
    print(f"{label:<30}{len(words):>7} words   one glyph off {len(one) / len(words):>6.1%}   two glyphs off {len(two) / len(words):>6.1%}   " + ", ".join(f"{glyph} {n}" for glyph, n in glyphs.most_common(6)))


if __name__ == "__main__":
    main()
