"""
Does the tall sign at the start of a line set the tall sign of the line?

A line (not the first of a paragraph) whose first word starts with t, with k, with yt, with yk, with ot, ok,
qot, qok, or carries no tall sign in its first word: the t among the k and t of the REST of the line (first
word left out) and of the NEXT line (whole), against the share of t in the lines of the same page whose
first word has no k and no t. Summed over pages.

Form written; hands 1, 2, 3.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import corpus
import metrics
from collections import defaultdict

HEADS = {"t": ("t",), "k": ("k",), "yt": ("y", "t"), "yk": ("y", "k"), "ot": ("o", "t"), "ok": ("o", "k"), "qot": ("q", "o", "t"), "qok": ("q", "o", "k")}


def main() -> None:
    totals = defaultdict(lambda: [0, 0, 0.0, 0, 0, 0.0, 0])
    for hand in ("1", "2", "3"):
        pages = defaultdict(list)
        for paragraph in corpus.paragraph_tokens(hands=hand):
            lines = [[word for token in line for word in corpus.words_of(token, metrics.LAYERS["written"])] for line in paragraph]
            for number, words in enumerate(lines):
                if number and len(words) > 1:
                    following = lines[number + 1] if number + 1 < len(lines) else []
                    pages[paragraph[0][0].page].append((words, following))
        print(f"\n########## hand {hand}")
        for name, head in HEADS.items():
            rest = [0, 0, 0.0]
            after = [0, 0, 0.0]
            lines = 0
            for text in pages.values():
                plain = [sign for words, _ in text if not any(glyph in ("k", "t") for glyph in words[0]) for sign in signs_of(words[1:])]
                if not plain:
                    continue

                share = plain.count("t") / len(plain)
                for words, following in text:
                    if words[0][: len(head)] != head:
                        continue

                    lines += 1
                    own = signs_of(words[1:])
                    rest[0] += own.count("t")
                    rest[1] += len(own)
                    rest[2] += share * len(own)
                    under = signs_of(following)
                    after[0] += under.count("t")
                    after[1] += len(under)
                    after[2] += share * len(under)
            print(f"  first word starts {name:<4} ({lines:4} lines): rest of the line t {rest[0]:4} of {rest[1]:4} ({rest[0] / rest[1] if rest[1] else 0:.3f}; page {rest[2] / rest[1] if rest[1] else 0:.3f})   next line t {after[0]:4} of {after[1]:4} ({after[0] / after[1] if after[1] else 0:.3f}; page {after[2] / after[1] if after[1] else 0:.3f})")
            for index, value in enumerate((*rest, *after, lines)):
                totals[name][index] += value
    print("\n########## hands 1, 2, 3 together")
    for name, (t, both, expected, next_t, next_both, next_expected, lines) in totals.items():
        print(f"  first word starts {name:<4} ({lines:4} lines): rest of the line t {t} of {both} ({t / both:.3f}; page {expected / both:.3f})   next line t {next_t} of {next_both} ({next_t / next_both:.3f}; page {next_expected / next_both:.3f})")


def signs_of(words: list[tuple[str, ...]]) -> list[str]:
    return [glyph for word in words for glyph in word if glyph in ("k", "t")]


if __name__ == "__main__":
    main()
