"""
Do the rests of one line belong together although their order says nothing? A line as a bag.

If the words of a sentence are written in an order that is not the order of speech, neighbours are free, but
two words of one line still go together more than two words of different lines of the same page. Measured:
the frame of a unit against the frame of another unit of the same line that is at least GAP places away
(so the junction of neighbours does not count), plug-in mutual information over all such pairs, minus the mean
of SHUFFLES runs with the units of every page dealt anew among its lines (lines keep their lengths).

Units   manuscript   rests (start off, free variants merged), frame = first and last glyph of the rest;
                     page = page of the book
        languages    one text of every group of data/period, first SIZE words, lines of LINE words, frame =
                     first and last letter; page = PAGE lines
Text    Every hand in the three forms that keep words whole (written, clean, bucket), the first SIZE rests.
Not done No planted control; the languages in true order are the control for a bag, and the same languages
        show what a bag of a sentence gives when the order inside the line is thrown away (the measure does
        not look at order, so shuffling inside lines changes nothing).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > bag_run.txt
"""

from __future__ import annotations

import glue
import corpus
import random
import lm_gain
import metrics
from seam_left import mutual
from order import largest_of_groups
from collections import Counter

HANDS = ("1", "2", "3")
FORMS = ("written", "clean", "bucket")
SIZE = 10000
LINE = 10
PAGE = 20
GAP = 2
SHUFFLES = 10
SEED = 20261015


def main() -> None:
    rng = random.Random(SEED)
    print(f"########## two units of one line at least {GAP} places apart: bits over units dealt anew among the lines of the page")
    ours = []
    for stack in FORMS:
        for hand in HANDS:
            pages, taken = {}, 0
            for paragraph in corpus.paragraph_tokens(hands=hand):
                for line in paragraph:
                    words = [word for token in line for word in corpus.words_of(token, metrics.STACKS[stack] + ("merged",))]
                    rests = [glue.raw(glue.start_and_rest("".join(word))[1]) for word in words]
                    frames = [(rest[0], rest[-1]) for rest in rests if rest]
                    if frames and taken + len(frames) <= SIZE:
                        pages.setdefault(line[0].page, []).append(frames)
                        taken += len(frames)
            value = over_pages(list(pages.values()), rng)
            ours.append(value)
            print(f"   manuscript {stack:8} hand {hand}: {value:+.3f}  ({taken} rests, {len(pages)} pages)")

    theirs = []
    for group, name in sorted(largest_of_groups().items()):
        words = [word for word in lm_gain.read_text(name)[:SIZE] if word]
        if len(words) < SIZE:
            continue

        lines = [[(word[0], word[-1]) for word in words[place : place + LINE]] for place in range(0, len(words), LINE)]
        pages = [lines[place : place + PAGE] for place in range(0, len(lines), PAGE)]
        theirs.append((group, over_pages(pages, rng)))
    values = sorted(value for _, value in theirs)
    print(f"\n   languages ({len(theirs)} groups): lowest {values[0]:+.3f}, tenth {values[len(values) // 10]:+.3f}, median {values[len(values) // 2]:+.3f}, nine tenths {values[len(values) * 9 // 10]:+.3f}, highest {values[-1]:+.3f}")
    print(f"   manuscript {min(ours):+.3f} to {max(ours):+.3f}; groups below the manuscript's lowest {sum(value < min(ours) for value in values)}, below its highest {sum(value < max(ours) for value in values)}")
    print("   latin, italian, enhg, mhg, oldczech: " + "  ".join(f"{group} {value:+.3f}" for group, value in theirs if group in ("latin", "italian", "enhg", "mhg", "oldczech")))


def over_pages(pages: list[list[list[tuple]]], rng: random.Random) -> float:
    real = apart(pages)
    dealt = []
    for _ in range(SHUFFLES):
        mixed = []
        for lines in pages:
            units = [unit for line in lines for unit in line]
            rng.shuffle(units)
            cut, place = [], 0
            for line in lines:
                cut.append(units[place : place + len(line)])
                place += len(line)
            mixed.append(cut)
        dealt.append(apart(mixed))
    return real - sum(dealt) / SHUFFLES


def apart(pages: list[list[list[tuple]]]) -> float:
    pairs = Counter()
    for lines in pages:
        for line in lines:
            for place, one in enumerate(line):
                for other in line[place + GAP :]:
                    pairs[one, other] += 1
    return mutual(pairs)


if __name__ == "__main__":
    main()
