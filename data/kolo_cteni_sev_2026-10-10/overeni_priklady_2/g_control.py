"""
Control, the whole reading at once on a text that cannot hold a formula: the first lines of the paragraphs with
their words in shuffled order.

For every shuffle: the three-rest openings (paragraph letter off, starts off, spelling L2) held by two
paragraphs are taken as 'formulas', the way the proposal takes 'N key pchey'. Each such pair of lines is then
read with the proposal's freedom:
   LONG    two places among 4 to 9 alike (0.5 and 0.75; any two, and two neighbouring ones)
   KINDS   the first four words of one of the two lines begin, after the start, with four different kinds of
           sign; and with a, k, p, ch each once
   SEAM    the first three joins of one of the two lines all carry the commonest start (3 of 3)
   ALL     LONG (any two) and KINDS (four different) and SEAM together
   SOME    one of six properties of the same kind holds for the first four words of one of the two lines (all
           four differ in: first sign of the rest, start, first sign of the word, ending, last sign, number of
           e); the reader named the one that held
   ALL FREE  LONG (any two) and SOME and SEAM together: the reading with the freedom it had
Two ways of shuffling: (a) the words after the first dealt anew among the first lines of the same hand, (b)
every first line with its own words after the first in shuffled order. 300 shuffles each.
For comparison the real pair f66r.50 and f86v5.7 by the same counts, and the 194 pairs of lines of the book
that share a three-rest opening without being held to be one text.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > g_control_run.txt
"""

from __future__ import annotations

import base
import random
import itertools
import word_parts
from collections import Counter
from collections import defaultdict

SEED = 20261010
SHUFFLES = 300
FOUR = ["a", "ch", "k", "p"]
FEATURES = (
    lambda word: base.shape(base.merged_glyphs(word))[1],
    lambda word: base.cut(word)[0],
    lambda word: base.merged_glyphs(word)[0],
    lambda word: "".join(word_parts.split(base.merged_glyphs(word))[2]),
    lambda word: base.merged_glyphs(word)[-1],
    lambda word: word.count("e"),
)


def main() -> None:
    rng = random.Random(SEED)
    lines, meta = base.read()
    text = {locus: words for locus, words in lines.items() if meta[locus]["kind"] == "P" and not locus.startswith("f57v.")}
    first = {locus: words for locus, words in text.items() if meta[locus]["opens"] and len(words) >= 3}
    by_hand = defaultdict(list)
    for locus in first:
        by_hand[meta[locus]["hand"]].append(locus)
    starts = base.seam_table("123")

    real = read_pair(first["f66r.50"], first["f86v5.7"], starts)
    print("the real pair f66r.50, f86v5.7: " + ", ".join(f"{name} {'yes' if value else 'no'}" for name, value in real.items()))

    for label, make in (("a  words after the first dealt among first lines of the hand", lambda: deal(first, by_hand, rng)), ("b  every first line with its own words after the first shuffled", lambda: shuffled(first, rng))):
        totals = Counter()
        formulas = 0
        with_formula = 0
        shown = []
        for _ in range(SHUFFLES):
            mixed = make()
            seen = defaultdict(list)
            for locus, words in mixed.items():
                seen[tuple(base.rests(words, "L2")[:3])].append(locus)
            pairs = [(a, b) for loci in seen.values() if len(loci) > 1 for a, b in itertools.combinations(loci, 2)]
            with_formula += bool(pairs)
            for a, b in pairs:
                formulas += 1
                got = read_pair(mixed[a], mixed[b], starts)
                for name, value in got.items():
                    totals[name] += bool(value)
                if got["ALL"] and len(shown) < 4:
                    shown.append((a, mixed[a], b, mixed[b]))
        print(f"\n{label}: {SHUFFLES} shuffles; a 'formula' in {with_formula} = {with_formula / SHUFFLES:.0%} of them; {formulas} pairs in all")
        print("   of these pairs: " + "; ".join(f"{name} {totals[name]} = {totals[name] / formulas:.0%}" for name in real))
        for a, one, b, two in shown:
            print(f"   one that reads whole: {a}: {' '.join(one[:9])}")
            print(f"                         {b}: {' '.join(two[:9])}")
            print("                         rests: " + " | ".join(f"{x}~{y}" for x, y in list(zip(base.rests(one, 'L2'), base.rests(two, 'L2')))[:9]))

    long_lines = {locus: words for locus, words in text.items() if len(words) >= 9}
    by_opening = defaultdict(list)
    for locus, words in long_lines.items():
        by_opening[tuple(base.rests(words, "L2")[:3])].append(locus)
    twins = [(a, b) for loci in by_opening.values() for a, b in itertools.combinations(loci, 2) if {a, b} != {"f66r.50", "f86v5.7"}]
    totals = Counter()
    for a, b in twins:
        for name, value in read_pair(long_lines[a], long_lines[b], starts).items():
            totals[name] += bool(value)
    print(f"\nthe book, pairs of lines of nine words or more that share a three-rest opening (not the two paragraph lines): {len(twins)}")
    print("   of these pairs: " + "; ".join(f"{name} {totals[name]} = {totals[name] / len(twins):.0%}" for name in real))


def read_pair(one: list[str], two: list[str], starts: dict) -> dict[str, bool]:
    a, b = base.rests(one, "L2"), base.rests(two, "L2")
    span = min(len(a), len(b), 9)
    values = [base.likeness(a[at], b[at]) for at in range(3, span)]
    fair = [value >= 0.5 for value in values]
    strong = [value >= 0.75 for value in values]
    any_two = sum(fair) >= 2 and any(strong)
    nxt = any(fair[at] and fair[at + 1] and (strong[at] or strong[at + 1]) for at in range(len(values) - 1))
    kinds = [[base.shape(base.merged_glyphs(word))[1] for word in base.letter_off(row)[:4]] for row in (one, two)]
    different = any(len(row) == 4 and len(set(row)) == 4 for row in kinds)
    each = any(sorted(row) == FOUR for row in kinds)
    seam = False
    for row in (one, two):
        words = base.letter_off(row)[:4]
        if len(words) == 4 and all(base.fits(starts, x, y) is True for x, y in zip(words, words[1:])):
            seam = True
    some = any(len(base.letter_off(row)[:4]) == 4 and len({feature(word) for word in base.letter_off(row)[:4]}) == 4 for row in (one, two) for feature in FEATURES)
    return {"LONG any two": any_two, "LONG neighbouring": nxt, "KINDS four different": different, "KINDS a k p ch": each, "SEAM 3 of 3": seam, "ALL": any_two and different and seam, "SOME of six": some, "ALL FREE": any_two and some and seam}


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


if __name__ == "__main__":
    main()
