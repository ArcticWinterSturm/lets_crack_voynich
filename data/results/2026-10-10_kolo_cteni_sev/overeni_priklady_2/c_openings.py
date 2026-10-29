"""
The proposal's own steps (paragraph letter off, starts off, one spelling) applied to every paragraph opening:
is 'N key pchey' still the only opening that repeats, and what do the same steps give on a text that cannot
carry a formula?

The first run counted repeats under 2048 merges of forms, but none of them took the start off (only q). The
proposal says the start is glue, so the start comes off here.

1 REPEATS  three-rest paragraph openings (734) that are held by two or more paragraphs, at L0 to L3; each
           listed. And the same with the first TWO rests and the first FOUR.
2 CONTROL  the same count on
           a  the first lines with the words after the first dealt anew among first lines of the same hand
              (first word kept; the first run's null), 500 deals
           b  every first line with its own words after the first in shuffled order, 500 shuffles
           Printed: how many three-rest openings repeat, and how often at least one does.
3 WHEEL    for every opening that repeats in a control deal: does the wheel hold it? Not asked: the wheel is
           one page. Asked instead: every run of three neighbouring words of rings 3, 1 and 4 (marks stepped
           over) and the paragraphs that open with the same three rests, in the book and in the deals of 2a.
4 NO THRESHOLD  the tail of the two lines without thresholds picked after the fact: the sum of the two highest
           likenesses among places 4 to 9, and of the two highest at neighbouring places; rank of f86v5.7
           among the 513 first lines against f66r.50, and of f66r.50 against f86v5.7.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > c_openings_run.txt
"""

from __future__ import annotations

import base
import random
from collections import Counter
from collections import defaultdict

SEED = 20261010
DEALS = 500


def main() -> None:
    rng = random.Random(SEED)
    lines, meta = base.read()
    first = {locus: words for locus, words in lines.items() if meta[locus]["kind"] == "P" and meta[locus]["opens"] and len(words) >= 3 and not locus.startswith("f57v.")}
    print(f"paragraph openings of three words or more: {len(first)}")

    print("\n1 REPEATS: openings held by two or more paragraphs, starts off")
    for size in (3, 2, 4):
        for level in base.LEVELS:
            again = repeated(first, level, size)
            shown = "; ".join(f"{' '.join(gram)}: {', '.join(f'{locus} ({chr(32).join(first[locus][:size])})' for locus in loci)}" for gram, loci in sorted(again.items(), key=lambda item: -len(item[1]))[: 12 if size == 3 else 4])
            print(f"   first {size} rests, {level}: {len(again)} repeat (paragraphs in them {sum(len(loci) for loci in again.values())}){': ' + shown if again else ''}")

    print("\n2 CONTROL: the same count on dealt and shuffled first lines")
    by_hand = defaultdict(list)
    for locus in first:
        by_hand[meta[locus]["hand"]].append(locus)
    for level in ("L2", "L3"):
        real = len(repeated(first, level, 3))
        for label, make in (("a  words after the first dealt among first lines of the hand", lambda: deal(first, by_hand, rng)), ("b  every first line with its own words after the first shuffled", lambda: shuffled(first, rng))):
            counts = Counter()
            for _ in range(DEALS):
                counts[len(repeated(make(), level, 3))] += 1
            mean = sum(value * times for value, times in counts.items()) / DEALS
            print(f"   {level} {label}: mean {mean:.2f} repeated openings; at least {real} (the book) in {sum(times for value, times in counts.items() if value >= real) / DEALS:.1%}; distribution {dict(sorted(counts.items()))}")

    print("\n3 WHEEL: runs of three neighbouring ring words and paragraphs that open with the same three rests")
    runs = []
    for ring, written in (("ring 3", base.RING3), ("ring 1", base.RING1), ("ring 4", base.RING4)):
        words = base.ring_words(written)
        runs.extend((ring, words[at : at + 3]) for at in range(len(words) - 2))
    for level in ("L2", "L3"):
        openings = defaultdict(list)
        for locus, words in first.items():
            openings[tuple(base.rests(words, level)[:3])].append(locus)
        hits = [(ring, run, openings[tuple(base.bare(word, level) for word in run)]) for ring, run in runs if tuple(base.bare(word, level) for word in run) in openings]
        print(f"   {level}: {len(runs)} runs; runs that open a paragraph: {len(hits)}: " + "; ".join(f"{ring} {' '.join(run)} at {', '.join(loci)}" for ring, run, loci in hits))
        dealt_hits = Counter()
        twice = 0
        for _ in range(DEALS):
            dealt = deal(first, by_hand, rng)
            openings = defaultdict(list)
            for locus, words in dealt.items():
                openings[tuple(base.rests(words, level)[:3])].append(locus)
            found = [openings[tuple(base.bare(word, level) for word in run)] for ring, run in runs if tuple(base.bare(word, level) for word in run) in openings]
            dealt_hits[len(found)] += 1
            twice += any(len(loci) >= 2 for loci in found)
        print(f"      first lines dealt inside the hand, {DEALS} deals: runs that open a paragraph {dict(sorted(dealt_hits.items()))}; a run that opens two paragraphs in {twice / DEALS:.1%}")

    print("\n4 NO THRESHOLD: the two highest likenesses among places 4 to 9")
    nine = {locus: base.rests(words, "L2") for locus, words in first.items() if len(words) >= 9}
    for name, partner in (("f66r.50", "f86v5.7"), ("f86v5.7", "f66r.50")):
        mine = nine[name]
        for label, measure in (("any two places", top_two), ("two neighbouring places", top_next), ("mean of the six", mean_six)):
            scores = sorted(((measure(mine, rests), locus) for locus, rests in nine.items() if locus != name), reverse=True)
            value = next(score for score, locus in scores if locus == partner)
            print(f"   {name} against the other {len(scores)} first lines, {label}: {partner} {value:.2f}; rank {1 + sum(score > value for score, _ in scores)}; as high or higher {sum(score >= value for score, _ in scores)} = {sum(score >= value for score, _ in scores) / len(scores):.1%}")


def repeated(first: dict[str, list[str]], level: str, size: int) -> dict[tuple, list[str]]:
    seen = defaultdict(list)
    for locus, words in first.items():
        if len(words) >= size:
            seen[tuple(base.rests(words, level)[:size])].append(locus)
    return {gram: loci for gram, loci in seen.items() if len(loci) > 1}


def deal(first: dict[str, list[str]], by_hand: dict[str, list[str]], rng: random.Random) -> dict[str, list[str]]:
    dealt = {}
    for loci in by_hand.values():
        pool = [word for locus in loci for word in first[locus][1:]]
        rng.shuffle(pool)
        used = 0
        for locus in loci:
            size = len(first[locus]) - 1
            dealt[locus] = [first[locus][0]] + pool[used : used + size]
            used += size
    return dealt


def shuffled(first: dict[str, list[str]], rng: random.Random) -> dict[str, list[str]]:
    return {locus: [words[0]] + rng.sample(words[1:], len(words) - 1) for locus, words in first.items()}


def six(one: list[str], two: list[str]) -> list[float]:
    return [base.likeness(one[at], two[at]) for at in range(3, 9)]


def top_two(one: list[str], two: list[str]) -> float:
    return sum(sorted(six(one, two))[-2:])


def top_next(one: list[str], two: list[str]) -> float:
    values = six(one, two)
    return max(a + b for a, b in zip(values, values[1:]))


def mean_six(one: list[str], two: list[str]) -> float:
    return sum(six(one, two)) / 6


if __name__ == "__main__":
    main()
