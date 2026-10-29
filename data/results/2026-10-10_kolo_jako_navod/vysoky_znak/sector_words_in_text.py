"""
A lead from the wheel tried on the text: on the wheel the words that start with s stand only in the sectors
that write k, and daiin, aiin, dar, dal, daiir stand mostly in the sectors that write t. Do the lines of the
book that hold such a word write k or t accordingly?

For a family of words (by a test on the word): the lines (not first lines of paragraphs) that hold a word of
the family at the second place or later; the t among the k and t of the line (first word left out, it may
carry an extra sign), against the share of t in the other lines of the same page. Summed over pages.

Forms written and bucket; hands 1, 2, 3.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import corpus
import metrics
from collections import defaultdict

Word = tuple[str, ...]

FAMILIES = {
    "starts with s (not sh)": lambda word: len(word) > 1 and word[0] == "s",
    "starts with sh": lambda word: len(word) > 1 and word[0] == "sh",
    "starts with ch": lambda word: len(word) > 1 and word[0] == "ch",
    "is daiin or aiin": lambda word: "".join(word) in ("daiin", "aiin", "dain", "ain"),
    "is dar, dal, daiir, dair": lambda word: "".join(word) in ("dar", "dal", "daiir", "dair"),
    "starts with d, no tall sign": lambda word: len(word) > 1 and word[0] == "d" and not any(glyph in ("k", "t", "p", "f", "ckh", "cth", "cph", "cfh") for glyph in word),
    "ends in s": lambda word: len(word) > 1 and word[-1] == "s",
    "ends in m": lambda word: len(word) > 1 and word[-1] == "m",
    "starts with qo": lambda word: word[:2] == ("q", "o"),
}


def main() -> None:
    for stack in ("written", "bucket"):
        sums = defaultdict(lambda: [0, 0, 0.0, 0])
        for hand in ("1", "2", "3"):
            pages = defaultdict(list)
            for paragraph in corpus.paragraph_tokens(hands=hand):
                for line in paragraph[1:]:
                    words = [word for token in line for word in corpus.words_of(token, metrics.LAYERS[stack])]
                    if len(words) > 1:
                        pages[line[0].page].append(words[1:])
            print(f"\n########## {stack}, hand {hand}: {sum(len(lines) for lines in pages.values())} lines")
            for name, belongs in FAMILIES.items():
                seen = both = lines = 0
                expected = 0.0
                for text in pages.values():
                    held, plain = [], []
                    for words in text:
                        signs = [glyph for word in words for glyph in word if glyph in ("k", "t")]
                        if any(belongs(word) for word in words):
                            held += signs
                            lines += 1
                        else:
                            plain += signs
                    if held and plain:
                        seen += held.count("t")
                        both += len(held)
                        expected += plain.count("t") / len(plain) * len(held)
                print(f"  {name:<28} {lines:5} lines: t {seen:5} of {both:5} ({seen / both if both else 0:.3f}); the other lines of the page give {expected:7.1f} ({expected / both if both else 0:.3f})")
                for index, value in enumerate((seen, both, expected, lines)):
                    sums[name][index] += value
        print(f"\n########## {stack}, hands 1, 2, 3 together")
        for name, (seen, both, expected, lines) in sums.items():
            spread = (both * (expected / both) * (1 - expected / both)) ** 0.5 if both else 0
            print(f"  {name:<28} {lines:5} lines: t {seen:5} of {both:5} ({seen / both:.3f}); the other lines give {expected:7.1f} ({expected / both:.3f}); apart by {(seen - expected) / spread if spread else 0:+.1f} spreads of a coin with that share")


if __name__ == "__main__":
    main()
