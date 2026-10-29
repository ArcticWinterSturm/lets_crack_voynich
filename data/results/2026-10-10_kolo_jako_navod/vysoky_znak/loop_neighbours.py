"""
The company of the loop at the finest grain: for every one-legged tall sign (f one loop, p two loops) the
nearest free two-legged sign written before it and the nearest written after it in the same line or circle
(k one loop, t two loops).

Counted apart: circles of the book other than f57v (kind C), first lines of paragraphs, other lines of
paragraphs; hands as they come. The share of t among all free two-legged signs of the same material is
printed beside.

Free as in other_rings.py. Raw EVA (label_pages.read()).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import corpus
import metrics
import label_pages
import other_rings
from collections import Counter


def main() -> None:
    pages = label_pages.read()
    circles = [other_rings.free(line.words) for page in pages.values() if page.name != "f57v" for line in page.lines if line.kind.startswith("C")]
    report("circles of the book, f57v left out", circles)
    for hand in ("1", "2", "3"):
        first, others = [], []
        for paragraph in corpus.paragraph_tokens(hands=hand):
            for number, line in enumerate(paragraph):
                words = [word for token in line for word in corpus.words_of(token, metrics.LAYERS["written"])]
                (others if number else first).append(other_rings.free(words))
        report(f"hand {hand}, first lines of paragraphs", first)
        report(f"hand {hand}, other lines of paragraphs", others)
    report("f57v, rings 1, 3, 4 as we read them", ["kfkffftttppkkkk", "tfkfktttt", "ftttt"])


def report(name: str, lines: list) -> None:
    beside = Counter()
    two_legged = Counter()
    for signs in lines:
        signs = list(signs)
        two_legged.update(sign for sign in signs if sign in ("k", "t"))
        for place, sign in enumerate(signs):
            if sign not in ("f", "p"):
                continue

            before = next((other for other in reversed(signs[:place]) if other in ("k", "t")), None)
            after = next((other for other in signs[place + 1 :] if other in ("k", "t")), None)
            for other in (before, after):
                if other:
                    beside[sign, other] += 1
    all_two = two_legged["k"] + two_legged["t"]
    print(f"{name}: free two-legged signs {all_two}, t {two_legged['t'] / all_two if all_two else 0:.3f}")
    for sign in ("f", "p"):
        both = beside[sign, "k"] + beside[sign, "t"]
        print(f"    next to {sign}: t {beside[sign, 't']} of {both} ({beside[sign, 't'] / both if both else 0:.3f})")


if __name__ == "__main__":
    main()
