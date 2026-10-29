"""
The extra loop in the text, with the paragraphs of the corpus: lines that are not the first line of their
paragraph, hands 1, 2, 3; forms written and bucket.

A line that holds p (plain or in a bench) and no f, and a line that holds f and no p: the t among its k and
t, against the share of t in the other lines (no p, no f, not first) of the same page. Summed over pages:
seen and expected. The same for the k and t that stand right before a bench (ch, sh), before e, before a,
and the same with the benched signs (cth against ckh).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import corpus
import metrics
from collections import defaultdict

SLOTS = {"any": None, "before bench": ("ch", "sh"), "before e": ("e",), "before a": ("a",), "before o": ("o",), "before y": ("y",)}

Word = tuple[str, ...]


def main() -> None:
    for stack in ("written", "bucket"):
        for hand in ("1", "2", "3"):
            pages = defaultdict(list)
            for paragraph in corpus.paragraph_tokens(hands=hand):
                for line in paragraph[1:]:
                    words = [word for token in line for word in corpus.words_of(token, metrics.LAYERS[stack])]
                    if words:
                        pages[line[0].page].append(words)
            print(f"\n########## {stack}, hand {hand}: {len(pages)} pages, {sum(len(lines) for lines in pages.values())} lines that are not first lines of paragraphs")
            for name, following in SLOTS.items():
                for kind in ("p", "f"):
                    seen, both, expected, lines = surplus(pages, kind, following)
                    print(f"  {name:<13} lines with {kind} and no {'f' if kind == 'p' else 'p'} ({lines}): t {seen} of {both} ({seen / both if both else 0:.3f}); the other lines of the page give {expected:.1f} ({expected / both if both else 0:.3f})")
            benched(pages)


def kinds_of(words: list[Word]) -> str:
    glyphs = {glyph for word in words for glyph in word}
    p, f = bool(glyphs & {"p", "cph"}), bool(glyphs & {"f", "cfh"})
    return "p" if p and not f else "f" if f and not p else "both" if p else "plain"


def signs_of(words: list[Word], following: tuple[str, ...] | None) -> list[str]:
    found = []
    for word in words:
        for place, glyph in enumerate(word):
            if glyph in ("k", "t") and (following is None or (place + 1 < len(word) and word[place + 1] in following)):
                found.append(glyph)
    return found


def surplus(pages: dict[str, list[list[Word]]], kind: str, following: tuple[str, ...] | None) -> tuple[int, int, float, int]:
    seen = both = lines = 0
    expected = 0.0
    for text in pages.values():
        kinds = [kinds_of(words) for words in text]
        plain = [sign for words, own in zip(text, kinds) if own == "plain" for sign in signs_of(words, following)]
        held = [sign for words, own in zip(text, kinds) if own == kind for sign in signs_of(words, following)]
        if not plain or not held:
            continue

        seen += held.count("t")
        both += len(held)
        expected += plain.count("t") / len(plain) * len(held)
        lines += kinds.count(kind)
    return seen, both, expected, lines


def benched(pages: dict[str, list[list[Word]]]) -> None:
    for kind in ("p", "f"):
        seen = both = 0
        expected = 0.0
        for text in pages.values():
            plain = [glyph for words in text if kinds_of(words) == "plain" for word in words for glyph in word if glyph in ("ckh", "cth")]
            held = [glyph for words in text if kinds_of(words) == kind for word in words for glyph in word if glyph in ("ckh", "cth")]
            if plain and held:
                seen += held.count("cth")
                both += len(held)
                expected += plain.count("cth") / len(plain) * len(held)
        print(f"  benched       lines with {kind}: cth {seen} of {both} ({seen / both if both else 0:.3f}); the other lines of the page give {expected:.1f}")


if __name__ == "__main__":
    main()
