"""
Three loose ends of the opponent's reading of the finder's report on the wheel of f57v.

Question  (1) Neighbouring words of rings 1 and 3 are more alike than the same words dealt anew (pairs_check:
              11.34 against 8.73, 2.0 %). The book as a whole shows almost no such echo by this measure
              (ratio 1.04). Is the wheel then unlike the other circles of the book, or do single circles
              of the book reach the same?
          (2) The finder took back her reading "a run of words between two groups of marks is a line of
              the book" because the edge of the wheel is stronger than the edge of a line (0.2 % and 1.1 %
              of the samples of the book) and the endings differ. Does that stand when vs, ar, yf, vo are
              words, and are the counts of endings on 21 words different from what the last words of lines
              of hand 1 give?
          (3) The finder: the careful cut of the corpus loses the piece "d at the end" when f57v is left
              out. Is it the single signs of the wheel that teach it?
Measure   (1) the summed likeness (pairs.likeness) of the units of two glyphs and more that stand next to
              each other in a locus, against the same units dealt anew inside the locus (DEALS times): the
              share of the deals with as much or more, for every locus of circles and rays of the book with
              MIN_UNITS units and more, and for rings 1 and 3 of the wheel (their words, marks left out).
          (2) the finder's edge (line_edges.edge): the share of odd words among the words right before marks
              minus their share among the other words; odd is "not one word of the pattern" and "the book
              does not have it". Samples of the book as the finder draws them. Endings: the chance of as
              many words (or as few) among the words before marks, given the share the last words of pieces
              of writing of hand 1 have (endings_at_edges_run.txt of the finder).
          (3) unglued.Cutter built on the transliteration without some loci: whether (tail, d) is a piece,
              how often d could be cut off the end of a written word and how often it stands apart behind
              the same rest.
Null      (1) the deal inside the locus; the loci of the book are the known answer for "what a circle of
              the book does". (2) the finder's samples of the book. (3) none, a count.

Prediction (written before the run): a few of the circles of the book (under one in ten) reach a tail share
as small as the wheel's rings; with RED as words the edge of the wheel falls inside the samples of the book
(over 5 %); the ending m once in 21 is what hand 1 gives (over 30 %); the piece d comes from the rings of
single signs (loci 3 and 5), not from the text rings.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<the finder's folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/rest_check.py > <this folder>/rest_check_run.txt
"""

from __future__ import annotations

import math
import pairs
import bisect
import corpus
import places
import random
import unglued
import material
import line_edges
import statistics
from places_check import RED
from places_check import Ring
from collections import defaultdict

DEALS = 1000
DRAWS = 5000
MIN_UNITS = 18
LEVELS = (0.02, 0.05, 0.10)
HAND_ONE_LAST = {"m": 0.085, "s": 0.064, "o": 0.016}
TEXT_RINGS = ("1", "3")

Glyphs = tuple[str, ...]


def main() -> None:
    dealer = random.Random("rest check")
    neighbours_in_circles(dealer)
    edge_with_other_marks(dealer)
    piece_of_the_cutter()


def neighbours_in_circles(dealer: random.Random) -> None:
    print(f"# 1. Neighbours more alike than dealt units: every locus of circles and rays with {MIN_UNITS} units and more, and the rings of the wheel\n")
    lines: dict[tuple[str, str], list[Glyphs]] = defaultdict(list)
    for token in corpus.tokens():
        unit = corpus.glyphs_of(token.written, False)
        if token.page != material.WHEEL and token.kind in "CR" and token.noise == "-" and len(unit) > 1:
            lines[token.page, token.locus].append(unit)
    found = {key: surplus(line, dealer) for key, line in lines.items() if len(line) >= MIN_UNITS}
    tails = sorted(tail for tail, _ in found.values())
    ratios = sorted(ratio for _, ratio in found.values())
    print(f"  loci of the book: {len(found)}; ratio of the likeness of neighbours to that of the deal: median {statistics.median(ratios):.2f}, 2.5 % {ratios[len(ratios) // 40]:.2f}, 97.5 % {ratios[-max(len(ratios) // 40, 1)]:.2f}")
    print("  loci with a tail share as small or smaller: " + ", ".join(f"{level:.0%}: {sum(tail <= level for tail in tails)} of {len(tails)} ({sum(tail <= level for tail in tails) / len(tails):.1%})" for level in LEVELS))
    layout = places.Layout()
    for ring in TEXT_RINGS:
        words = [corpus.glyphs_of(item.text, False) for item in layout.words[ring]]
        tail, ratio = surplus(words, dealer)
        print(f"  ring {ring} of the wheel ({len(words)} words, marks left out, the ring not closed): ratio {ratio:.2f}, deals with as much or more {tail:.1%}; loci of the book with a tail share as small or smaller {sum(other <= tail for other in tails)} of {len(tails)}")
    print()


def surplus(line: list[Glyphs], dealer: random.Random) -> tuple[float, float]:
    alike = lambda found: sum(pairs.likeness(first, second) for first, second in zip(found, found[1:]))
    seen = alike(line)
    null = sorted(alike(dealer.sample(line, len(line))) for _ in range(DEALS))
    return (len(null) - bisect.bisect_left(null, seen)) / len(null), seen / (sum(null) / len(null))


def edge_with_other_marks(dealer: random.Random) -> None:
    print("# 2. The edge of a run between marks, with the four items of RED as marks and as words\n")
    book = material.counts("written", False)
    as_read = {ring: [(item.text, item.word, item.quarter) for item in items] for ring, items in material.ring_items().items() if ring in TEXT_RINGS}
    odd_ways = {
        "not of the pattern": (lambda text: not unglued.fits(corpus.glyphs_of(text, True)), lambda text: not unglued.fits(corpus.glyphs_of(text, True))),
        "the book does not have it": (lambda text: book[text] == 0, lambda text: book[text] == 1),
    }
    readings = {"RED as marks (ours)": lambda text, word: word, "RED as words": lambda text, word: word or text in RED}
    for said, is_word in readings.items():
        rings = [Ring([(text, is_word(text, word), quarter) for text, word, quarter in items], True) for items in as_read.values()]
        for odd_said, (odd_on_wheel, odd_in_book) in odd_ways.items():
            sample = {place: [] for place in line_edges.PLACES}
            for ring in rings:
                for text, before, after in zip(ring.words, ring.before, ring.after):
                    sample["last" if after else "first" if before else "inside"].append(odd_on_wheel(text))
            seen = line_edges.edge(sample)
            sizes = {place: len(found) for place, found in sample.items()}
            cells = []
            for hands, wanted in line_edges.HANDS.items():
                found = line_edges.book_by_place(lambda token: token.written, odd_in_book, wanted)
                with_edge = sorted(line_edges.edge(line_edges.drawn(found, sizes, dealer)) for _ in range(DRAWS))
                cells.append(f"{hands}: median {statistics.median(with_edge):+.3f}, 97.5 % {with_edge[-len(with_edge) // 40]:+.3f}, as high as the wheel's or higher {line_edges.as_much(seen, with_edge):.1%}")
            print(f"  {said}; odd: {odd_said}: last {sum(sample['last'])} of {len(sample['last'])}, others {sum(sample['first']) + sum(sample['inside'])} of {len(sample['first']) + len(sample['inside'])}; edge {seen:+.3f}; samples of the book, " + "; ".join(cells))

    layout = places.Layout()
    words = [item.text for ring in TEXT_RINGS for item in layout.words[ring]]
    last = [bool(after) for ring in TEXT_RINGS for after in layout.marks_after[ring]]
    before = [corpus.glyphs_of(text, False)[-1] for text, edge in zip(words, last) if edge]
    print(f"\n  endings of the {len(before)} words right before marks against the share the last words of pieces of writing of hand 1 have")
    for glyph, rate in HAND_ONE_LAST.items():
        count = before.count(glyph)
        print(f"    -{glyph}: {count} of {len(before)}; hand 1 at the end of a piece of writing {rate:.1%}, so {rate * len(before):.1f} expected; chance of as many or more {upper(count, len(before), rate):.1%}, of as few or fewer {1 - upper(count + 1, len(before), rate):.1%}")
    print()


def upper(count: int, size: int, rate: float) -> float:
    """
    The chance of count hits and more in size tries with the rate.
    """
    return sum(math.comb(size, hits) * rate**hits * (1 - rate) ** (size - hits) for hits in range(count, size + 1))


def piece_of_the_cutter() -> None:
    print("# 3. What teaches the careful cut the piece d at the end of a word\n")
    source = unglued.read_source()
    piece = ("tail", ("d",))
    wheel = lambda locus, loci: locus.tag.startswith(f"<{material.WHEEL}.") and (not loci or locus.tag.split(",")[0].split(".")[1] in loci)
    kept = {
        "every locus of the transliteration": (),
        "without f57v": None,
        "without the rings of single signs of f57v (loci 3 and 5)": ("3", "5"),
        "without the text rings of f57v (loci 2 and 4)": ("2", "4"),
        "without the row of seventeen alone (locus 3)": ("3",),
    }
    for said, loci in kept.items():
        chosen = [locus for locus in source if not isinstance(locus, unglued.Locus) or loci == () or not wheel(locus, loci)]
        cutter = unglued.Cutter(unglued.standing_lines(chosen))
        glued, alone = cutter.met.get(piece, (0, 0))
        print(f"  {said:<58} pieces {len(cutter.pieces)}; d at the end is a piece: {'yes' if piece in cutter.pieces else 'no'}; could be cut off {glued} written words, stands apart behind the same rest {alone} times; share apart {alone / max(alone + glued, 1):.1%} (the bar is {unglued.APART:.0%})")
    lines = unglued.standing_lines([locus for locus in source if isinstance(locus, unglued.Locus) and locus.tag.startswith(f"<{material.WHEEL}.")])
    single = sum(word == ("d",) for line in lines for word in line)
    print(f"  d as a unit of its own on f57v: {single} times\n")


if __name__ == "__main__":
    main()
