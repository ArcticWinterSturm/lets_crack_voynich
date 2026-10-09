"""
Three more doubts about "the wheel has its own words as the labels have, not as the circles": the hand, the
long words of the centre inside the whole wheel, and what a sample of this size can tell apart. (Opponent's
check of the finder's claim 3, after context_check.py.)

Question  (1) The wheel is of hand 1; every other circle of the book is of hands 4 and 2. Does the hand move
              the share of own words as much as the kind of text does?
          (2) The whole wheel is 55 words of rings and 10 words of the centre and outside, and those ten are
              long. Is 24 of 60 still above the circles when a window of circles gets ten units of its own
              kind with the same lengths?
          (3) Can 55 or 65 units tell a stretch of labels from a stretch of circles at all?
Measure   own share as in context_check.py: of the different units of a sample, the share the book (f57v
          left out) does not have outside the page (or outside the stretch).
Null      (1) stretches of as many units as the rings give, inside one kind and one hand, in the order of
              the book;
          (2) every window of circles of 55 units on one page, with ten units drawn from circles (or from
              labels) with the lengths of the centre's words, DRAWS times; own counted outside the page of
              each unit;
          (3) the stretches of labels against the top twentieth of the stretches of circles and the other
              way round, and fresh halves of one kind against the other half (must be near one in twenty).
Forms     as written, cut into standing words, cut into buckets (the three the task names as the least).

Prediction (written before the run): hand 1 has more own words than hands 2 and 3 in paragraphs by a fifth at
most, so the hand alone does not carry the rings above the circles; with ten long units added a window of
circles reaches the whole wheel in 3 to 10 % of the cases; labels are told from circles in about half of the
stretches.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<the finder's folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/own_share_check.py > <this folder>/own_share_check_run.txt
"""

from __future__ import annotations

import corpus
import random
import material
import statistics
from context_check import Book
from context_check import Unit
from collections import Counter
from collections import defaultdict

FORMS = ("written", "standing", "bucket")
DRAWS = 300
TOP = 0.05
RINGS = ("1", "3", "4")
BEYOND = (material.CENTRE, material.OUTSIDE)
HALVES = 400


def main() -> None:
    words = material.wheel_words()
    for form in FORMS:
        book = Book(form, False)
        rings = [unit for word in words if word.ring in RINGS for unit in material.cut_in(form, word.text)]
        beyond = [unit for word in words if word.ring in BEYOND for unit in material.cut_in(form, word.text)]
        print(f"# Form {form}\n")
        by_hand(book, rings)
        whole_wheel(book, rings, beyond)
        told_apart(book, len(rings))


def by_hand(book: Book, rings: list[str]) -> None:
    """
    The share of own units by the kind of text and the hand, stretches inside one kind and one hand.
    """
    share = sum(book.total[unit] == 0 for unit in set(rings)) / len(set(rings))
    print(f"  1. by kind and hand; stretches of {len(rings)} units, own counted outside the stretch; the rings of the wheel (hand 1): {share:.1%}")
    texts: dict[tuple[str, str], list[str]] = defaultdict(list)
    for unit in book.units:
        texts[unit.kind, unit.hand].append(unit.text)
    print(f"     {'kind':<6}{'hand':<6}{'units':>7}{'stretches':>11}{'median':>9}{'lowest':>9}{'highest':>9}   as high as the rings or higher")
    for (kind, hand), found in sorted(texts.items()):
        values = sorted(own_outside_stretch(book, found[start : start + len(rings)]) for start in range(0, len(found) - len(rings) + 1, len(rings)))
        if not values:
            print(f"     {kind:<6}{hand:<6}{len(found):>7}{0:>11}")
            continue

        print(f"     {kind:<6}{hand:<6}{len(found):>7}{len(values):>11}{statistics.median(values):>9.1%}{values[0]:>9.1%}{values[-1]:>9.1%}   {sum(value >= share for value in values)} of {len(values)}")
    print()


def own_outside_stretch(book: Book, stretch: list[str]) -> float:
    seen = Counter(stretch)
    return sum(book.total[unit] == count for unit, count in seen.items()) / len(seen)


def whole_wheel(book: Book, rings: list[str], beyond: list[str]) -> None:
    """
    A window of circles with as many units as the rings have, and to it as many units as the centre and the
    word outside give, drawn with their lengths from circles or from labels.
    """
    whole = set(rings + beyond)
    share = sum(book.total[unit] == 0 for unit in whole) / len(whole)
    lengths = [len(corpus.glyphs_of(unit, False)) for unit in beyond]
    print(f"  2. the whole wheel: {len(rings)} + {len(beyond)} units, {sum(book.total[unit] == 0 for unit in whole)} of {len(whole)} different stand nowhere else ({share:.1%}); lengths of the units of the centre and outside: {' '.join(map(str, lengths))}")
    dealer = random.Random("whole wheel")
    windows = windows_of(book, "K", len(rings))
    for kind, label in (("K", "circles and rays"), ("L", "labels")):
        by_length: dict[int, list[Unit]] = defaultdict(list)
        for unit in book.of_kind(kind):
            by_length[len(corpus.glyphs_of(unit.text, False))].append(unit)
        nearest = [min(by_length, key=lambda other: (abs(other - length), other)) for length in lengths]
        values = []
        for page, window in windows:
            for _ in range(DRAWS):
                drawn = [dealer.choice(by_length[length]) for length in nearest]
                pages = {text: page for text in window}
                pages.update({unit.text: unit.page for unit in drawn if unit.text not in pages})
                values.append(sum(book.total[text] == book.on_page[where][text] for text, where in pages.items()) / len(pages))
        values.sort()
        plain = sorted(sum(book.total[text] == book.on_page[page][text] for text in set(window)) / len(set(window)) for page, window in windows)
        print(f"     windows of circles alone ({len(plain)}): median {statistics.median(plain):.1%}, highest {plain[-1]:.1%}; with {len(beyond)} units of {label} of the centre's lengths: median {statistics.median(values):.1%}, 97.5 % {values[-len(values) // 40]:.1%}, highest {values[-1]:.1%}; as high as the whole wheel or higher {sum(value >= share for value in values) / len(values):.1%}")
    print()


def windows_of(book: Book, kind: str, size: int) -> list[tuple[str, list[str]]]:
    return [(page, texts[start : start + size]) for page, texts in book.by_page[kind].items() for start in range(0, len(texts) - size + 1, size)]


def told_apart(book: Book, size: int) -> None:
    """
    What stretches of this size tell apart: labels against circles, both ways, and one kind against itself.
    """
    print(f"  3. what {size} units can tell apart (stretches in the order of the book, own counted outside the stretch)")
    found = {kind: sorted(book.stretches(kind, size)) for kind in ("P", "P1", "L", "K")}
    for one, other in (("L", "K"), ("K", "L"), ("L", "P1"), ("K", "P1"), ("P1", "K")):
        high = found[other][min(len(found[other]) - 1, int(len(found[other]) * (1 - TOP)))]
        low = found[other][int(len(found[other]) * TOP)]
        print(f"     stretches of {one:<3} against {other:<3} ({len(found[other])} stretches, 5 % {low:.1%}, 95 % {high:.1%}): above the top twentieth {sum(value > high for value in found[one])} of {len(found[one])}, below the bottom twentieth {sum(value < low for value in found[one])} of {len(found[one])}")
    dealer = random.Random("halves")
    for kind in ("L", "K"):
        flagged, tried = 0, 0
        for _ in range(HALVES):
            mixed = dealer.sample(found[kind], len(found[kind]))
            half = sorted(mixed[: len(mixed) // 2])
            high = half[min(len(half) - 1, int(len(half) * (1 - TOP)))]
            flagged += sum(value > high for value in mixed[len(mixed) // 2 :])
            tried += len(mixed) - len(mixed) // 2
        print(f"     one half of the stretches of {kind} against the other half: above its top twentieth {flagged / tried:.1%} (the bar of a half of {len(found[kind]) // 2} stretches is coarse)")
    print()


if __name__ == "__main__":
    main()
