"""
Control for the reading 'pravidla': the same kind of reading, with the same freedom, on things that cannot
be a table of joins.

The reading is: there is a small set of signs such that every mark group holds exactly one of them. Its
freedom is the choice of the set after looking. Four controls:

1. The mark groups dealt anew among their places, the best set of three signs picked afresh for every deal
   (and the best set of any size). This is the share the proposal could not name.
2. The same with what is already known kept: in ring 1 the marks that share a group fall into the classes
   o d l m f k and a r s v y; signs are dealt only inside their class.
3. Ordinary text of hand 1 (which wrote the wheel) and of the whole book, paragraph lines, in all six forms
   of the corpus (metrics.STACKS): two neighbouring signs inside a word (cannot be a join across a word
   boundary), the last sign of a word with the first of the next (a real join), and two signs drawn by
   frequency alone. Signs outside the marks' own inventory (o d l m f k a r s y) are left out; t counts as
   k, p as f; nothing else is merged. Samples of 15 pairs.
4. Runs of two or three single signs in ordinary lines of the book, read with the proposal's own table and
   with a set picked after looking.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import sys
import random
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))

import corpus
from marks import HUB
from marks import deal
from marks import PACK
from marks import Group
from marks import counted
from book import read_loci
from marks import SetSearch
from marks import VOWEL_LIKE
from marks import exactly_one
from marks import mark_groups
from marks import all_distinct
from metrics import STACKS
from marks import inventory_of
from book import single_sign_runs

DEALS = 20000
SAMPLES = 3000
SAMPLE_SIZE = 15
CLASS_A = set("odlmfk")
CLASS_B = set("arsvy")
MARK_INVENTORY = set("odlmfkarsy")
FOLD = {"t": "k", "p": "f"}
FAMILIES = {"three signs": [3], "one to three signs": [1, 2, 3], "any number of signs": None}


def main() -> None:
    rng = random.Random(2)
    ring1 = counted(mark_groups(PACK["ring1"]))
    ring3 = counted(mark_groups(PACK["ring3"]))

    print("1. MARK GROUPS DEALT ANEW, THE SET PICKED AFTER LOOKING")
    after_looking("ring 1 (built on)", ring1, rng, FAMILIES)
    after_looking("rings 1 and 3", ring1 + ring3, rng, FAMILIES)
    once = [g for n, g in enumerate(ring1 + ring3) if g not in (ring1 + ring3)[:n]]
    after_looking("rings 1 and 3, each different group once", once, rng, FAMILIES)
    leaf = [g for g in ([line["sign"] for line in block["lines"]] for block in PACK["leaf_project"]) if len(g) >= 2]
    after_looking("leaf, project reading (unseen part, same freedom)", leaf, rng, {"three signs": [3]})

    print("\n2. RING 1 WITH THE TWO KNOWN CLASSES KEPT")
    classes_kept(ring1, rng)

    print("\n3. ORDINARY TEXT READ THE SAME WAY")
    print(f"   the wheel for comparison: o/r/s exactly one in {exactly_one(ring1 + ring3, HUB)} of 15, o/a/y in {exactly_one(ring1 + ring3, VOWEL_LIKE)} of 15")
    print("   columns: share of pairs with exactly one of o/r/s | of o/a/y | best set of three for the whole pool and its share | samples of 15 with 13 or more under o/r/s | under a set of three picked after looking")
    for form, layers in STACKS.items():
        for hands, name in (("1", "hand 1"), (None, "whole book")):
            text_controls(f"{form}, {name}", corpus.lines(layers, kind="P", hands=hands), rng)

    print("\n4. RUNS OF SINGLE SIGNS IN ORDINARY LINES OF THE BOOK")
    for comma_breaks in (False, True):
        loose_runs(comma_breaks, rng)


def after_looking(name: str, groups: list[Group], rng: random.Random, families: dict[str, list[int] | None]) -> None:
    inventory = inventory_of(groups)
    proposal = exactly_one(groups, HUB)
    print(f"  {name}: {len(groups)} groups, signs {' '.join(inventory)}; the proposal's set gives {proposal}")
    for family, sizes in families.items():
        search = SetSearch(inventory, sizes or range(1, len(inventory)))
        real, winners = search.best(groups)
        shown = "; ".join(" ".join(w) for w in winners[:6]) + (f"; and {len(winners) - 6} more" if len(winners) > 6 else "")
        line = f"    best set of {family}: {real} of {len(groups)} ({shown})"
        for distinct in (False, True) if all_distinct(groups) else (False,):
            best = Counter(search.best_score(deal(groups, rng, distinct)) for _ in range(DEALS))
            reach_real = sum(n for score, n in best.items() if score >= real) / DEALS
            reach_proposal = sum(n for score, n in best.items() if score >= proposal) / DEALS
            kind = "no sign twice in a group" if distinct else "dealt freely"
            line += f"\n      {kind}: a dealt set of groups has a set as good as {real} in {reach_real:.3f}, as good as the proposal's {proposal} in {reach_proposal:.3f}; median best {median(best)}"

        print(line)


def median(counts: Counter) -> int:
    values = sorted(counts.elements())
    return values[len(values) // 2]


def classes_kept(ring1: list[Group], rng: random.Random) -> None:
    first = [g for g in ring1 if set(g) <= CLASS_A]
    second = [g for g in ring1 if set(g) <= CLASS_B]
    print(f"  groups of o d l m f k: {' | '.join(' '.join(g) for g in first)}; groups of a r s v y: {' | '.join(' '.join(g) for g in second)}")
    if len(first) + len(second) != len(ring1):
        raise ValueError("a group of ring 1 mixes the two classes")

    proposal = exactly_one(ring1, HUB)
    inventory = inventory_of(ring1)
    for family, sizes in FAMILIES.items():
        search = SetSearch(inventory, sizes or range(1, len(inventory)))
        real = search.best_score(ring1)
        fixed = best = 0
        for _ in range(DEALS):
            dealt = deal(first, rng, distinct=True) + deal(second, rng, distinct=True)
            fixed += exactly_one(dealt, HUB) >= proposal
            best += search.best_score(dealt) >= real

        print(f"    signs dealt inside their class, no sign twice in a group: the fixed set o/r/s reaches {proposal} of {len(ring1)} in {fixed / DEALS:.3f}; some set of {family} reaches the real best {real} in {best / DEALS:.3f}")


def text_controls(name: str, lines: list[list[tuple[str, ...]]], rng: random.Random) -> None:
    inside, joins = text_pairs(lines)
    freq = Counter(s for pair in inside for s in pair)
    signs, weights = zip(*sorted(freq.items()))
    by_chance = [list(rng.choices(signs, weights, k=2)) for _ in range(20000)]
    search = SetSearch(sorted(MARK_INVENTORY), [3])
    print(f"  {name}")
    for kind, pool in (("inside a word", inside), ("across a word boundary", joins), ("drawn by frequency", by_chance)):
        top, winners = search.best(pool)
        fixed = best = 0
        for _ in range(SAMPLES):
            sample = rng.choices(pool, k=SAMPLE_SIZE)
            fixed += exactly_one(sample, HUB) >= 13
            best += search.best_score(sample) >= 13

        print(f"    {kind:22s} {len(pool):6d} pairs | {exactly_one(pool, HUB) / len(pool):.3f} | {exactly_one(pool, VOWEL_LIKE) / len(pool):.3f} | {' '.join(winners[0])} {top / len(pool):.3f} | {fixed / SAMPLES:.3f} | {best / SAMPLES:.3f}")


def text_pairs(lines: list[list[tuple[str, ...]]]) -> tuple[list[Group], list[Group]]:
    """
    Pairs of neighbouring signs of the text, both signs from the marks' inventory.

    Args:
        lines: Lines of words, a word a tuple of signs.

    Returns:
        Pairs inside a word, and pairs across a word boundary inside a line (both words of two signs or more).
    """
    inside: list[Group] = []
    joins: list[Group] = []
    for line in lines:
        words = [[FOLD.get(g, g) for g in word] for word in line]
        for word in words:
            inside += [[a, b] for a, b in zip(word, word[1:]) if a in MARK_INVENTORY and b in MARK_INVENTORY]

        for before, after in zip(words, words[1:]):
            if len(before) >= 2 and len(after) >= 2 and before[-1] in MARK_INVENTORY and after[0] in MARK_INVENTORY:
                joins.append([before[-1], after[0]])

    return inside, joins


def loose_runs(comma_breaks: bool, rng: random.Random) -> None:
    breaks = "dot and comma are breaks" if comma_breaks else "only the sure space is a break"
    runs = []
    for locus in read_loci(comma_breaks=comma_breaks):
        if locus.page == "f57v" or not any(len(item) >= 2 for item in locus.items):
            continue

        runs += [run for run in single_sign_runs(locus.items) if 2 <= len(run) <= 3 and "?" not in run]

    search = SetSearch(inventory_of(runs), [3])
    top, winners = search.best(runs)
    print(f"  {breaks}: {len(runs)} runs; o/r/s exactly one in {exactly_one(runs, HUB)} ({exactly_one(runs, HUB) / len(runs):.3f}), o/a/y in {exactly_one(runs, VOWEL_LIKE)} ({exactly_one(runs, VOWEL_LIKE) / len(runs):.3f}); best set of three {' '.join(winners[0])}: {top} ({top / len(runs):.3f})")
    if len(runs) < 2 * SAMPLE_SIZE:
        return

    fixed = best = 0
    for _ in range(SAMPLES):
        sample = rng.sample(runs, SAMPLE_SIZE)
        fixed += exactly_one(sample, HUB) >= 13
        best += search.best_score(sample) >= 13

    print(f"    15 runs drawn from them: the proposal's set gives 13 or more in {fixed / SAMPLES:.3f}; a set of three picked after looking gives 13 or more in {best / SAMPLES:.3f}")
    wheel = counted(mark_groups(PACK["ring1"])) + counted(mark_groups(PACK["ring3"]))
    also = [g for g in wheel if g in runs]
    print(f"    wheel groups that also stand as such a run in the book, in the same order: {len(also)} of {len(wheel)} ({' | '.join(' '.join(g) for g in also)})")
    both_orders = [g for g in wheel if g in runs or g[::-1] in runs]
    print(f"    in either order: {len(both_orders)} of {len(wheel)}")
    if all_distinct(wheel):
        dealt_hits = Counter(sum(g in runs for g in deal(wheel, rng, distinct=True)) for _ in range(DEALS))
        print(f"    wheel marks dealt anew (no sign twice in a group): as many groups among the book's runs in {sum(n for hits, n in dealt_hits.items() if hits >= len(also)) / DEALS:.3f}, mean {sum(hits * n for hits, n in dealt_hits.items()) / DEALS:.2f}")


if __name__ == "__main__":
    main()
