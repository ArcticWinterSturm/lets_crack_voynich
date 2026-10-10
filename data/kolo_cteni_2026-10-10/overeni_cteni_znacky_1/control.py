"""
Controls for the reading 'znacky': the same kind of reading, with the same freedom, on texts that cannot mean it.

The reading says: the pairs of marks of rings 3 and 1 are built round two signs, o and the hook, and it got there
by writing two signs of the transcription (r and s) as one. Three texts that cannot be heads of rules:

a. The rings with their marks dealt anew among the same places, read with the same freedom: for every deal the
   best of a family of readings is taken (no two signs written as one, or one pair of signs written as one), by
   the reading's own rule 'the two commonest signs carry the groups'. Two families: pairs of signs a reader
   could call one shape (LOOK_ALIKE, fixed before the run), and any pair of signs. The share of deals whose best
   reading is as rare as the best reading of the wheel is the share to set against 0.27 %.
b. The rest of the book: single signs standing side by side between words (two or three in a row), in paragraph
   lines and in the other loci, f57v left out. Steps 1 to 3 as on the wheel.
c. Pieces cut out of the words of ordinary pages: for every draw one page, and from the inside of its words as
   many pieces of the same lengths as the wheel has groups, taken only where all glyphs are signs that stand as
   marks (o d l y f s k r m sh a; p read as f and t as k). Steps 1 and 2, and the same null as for the wheel
   (marks dealt among the places of the groups of two or more).
d. The order of ring 4 with other measures of order than the one the reading reports.

The book is raw EVA through label_pages; nothing merged except p > f and t > k in part c.
Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. python <this file>
"""

from __future__ import annotations

import numpy
import random
import itertools
import label_pages
import wheel_marks
from collections import Counter
from wheel_marks import PACK
from wheel_marks import HOOK
from wheel_marks import PLACE
from wheel_marks import Places
from wheel_marks import show
from wheel_marks import share

DEALS = 20000
SEED = 20261012
LOOK_ALIKE = [("r", "s"), ("s", "sh"), ("k", "f"), ("a", "o"), ("a", "y"), ("l", "m"), ("v", "x"), ("d", "l")]
MARK_TEXT_SIGNS = {"o", "d", "l", "y", "f", "s", "k", "r", "m", "sh", "a"}
VARIANT = {"p": "f", "t": "k"}
DRAWS = 600
DEALS_PER_DRAW = 1500
PAGE_MINIMUM = 150


def main() -> None:
    rng = numpy.random.default_rng(SEED)
    dealt_rings_with_the_same_freedom(rng)
    loose_groups_in_the_book(rng)
    pieces_of_ordinary_words(rng)
    order_of_ring4_other_measures()


def dealt_rings_with_the_same_freedom(rng: numpy.random.Generator) -> None:
    print("== a. the rings with their marks dealt anew, read with the same freedom ==")
    column = [["f" if sign == "p" else sign for sign in signs] for _, signs in wheel_marks.column_groups()]
    for part, groups in (("marks of rings 3 and 1", wheel_marks.loop_groups()), ("sign groups of the leaf column (unseen part)", column)):
        places = Places(groups)
        rows = numpy.concatenate([places.as_written(), places.dealt(DEALS, rng)])
        families = {
            "one pair of look-alike signs written as one, or none": [None] + [pair for pair in LOOK_ALIKE if pair[0] in places.code and pair[1] in places.code],
            "any pair of signs written as one, or none": [None] + list(itertools.combinations(places.signs, 2)),
        }
        for name, merges in families.items():
            rarity = numpy.ones((len(merges), len(rows)))
            counts = []
            for at, merge in enumerate(merges):
                carried = two_commonest_carry(places, rows, merge)
                rarity[at] = share_at_least(carried[1:], carried)
                counts.append(int(carried[0]))

            best = rarity.min(axis=0)
            order = numpy.argsort(rarity[:, 0])
            print(f"-- {part}: {name} ({len(merges)} readings) --")
            print("   as written, rarest readings: " + "; ".join(f"{'none' if merges[at] is None else '~'.join(merges[at])}: {counts[at]} of {places.many.sum()}, dealt as many in {rarity[at, 0]:.4f}" for at in order[:6]))
            print(f"   the best reading as written stands at {best[0]:.4f}; the same marks dealt anew have a reading at least as rare in {share(best[1:] <= best[0] + 1e-12):.4f} of {DEALS} deals")

    print("   (rule of the reading: the two commonest signs after the merge, ties broken for the better count; groups of two or more that hold either)")


def two_commonest_carry(places: Places, rows: numpy.ndarray, merge: tuple[str, str] | None) -> numpy.ndarray:
    """
    The groups of two or more that hold the commonest or the second commonest sign, when the two signs of the
    merge are written as one; with ties the better count of every row is taken.
    """
    classes = [[sign] for sign in places.signs if merge is None or sign not in merge] + ([list(merge)] if merge else [])
    written = Counter(places.signs[code] for code in places.written)
    sizes = [sum(written[sign] for sign in klass) for klass in classes]
    ranked = sorted(set(sizes), reverse=True)
    top = [klass for klass, size in zip(classes, sizes) if size == ranked[0]]
    second = top if len(top) > 1 else [klass for klass, size in zip(classes, sizes) if size == ranked[1]]
    best = numpy.zeros(len(rows), dtype=int)
    for first in top:
        for other in second:
            if first is other:
                continue

            best = numpy.maximum(best, (places.holds(rows, first) | places.holds(rows, other)).sum(axis=1))

    return best


def share_at_least(dealt: numpy.ndarray, values: numpy.ndarray) -> numpy.ndarray:
    """
    For every value the share of the dealt values that are at least as large.
    """
    ordered = numpy.sort(dealt)

    return 1.0 - numpy.searchsorted(ordered, values, side="left") / len(ordered)


def loose_groups_in_the_book(rng: numpy.random.Generator) -> None:
    print()
    print("== b. the rest of the book: two or three single signs side by side between words ==")
    for name, wanted in (("paragraph lines", lambda kind: kind.startswith("P")), ("other loci (labels, rings, rays)", lambda kind: not kind.startswith("P"))):
        groups = []
        for page_name, page in label_pages.read().items():
            if page_name == "f57v":
                continue

            for line in page.lines:
                if wanted(line.kind):
                    groups += runs_of_single_signs(line.words)

        hooked = wheel_marks.renamed(groups, HOOK)
        sorts = wheel_marks.sorted_by_hubs(hooked, "o", "R")
        many = len(hooked)
        print(f"-- {name}: {many} groups --")
        print("   commonest groups: " + ", ".join(f"{' '.join(group)} {count}" for group, count in Counter(tuple(group) for group in groups).most_common(14)))
        print(f"   commonest signs with the hook: {wheel_marks.commonest(hooked, 5)}")
        print(f"   step 2: hold o {len(sorts['first'])}, hold the hook {len(sorts['second'])}, both {len(sorts['both'])}, neither {len(sorts['neither'])}: o or the hook in {(many - len(sorts['neither'])) / many:.3f} of the groups (wheel 12 of 14 = 0.857)")
        places = Places(hooked)
        rows = places.dealt(4000, rng)
        carried, _ = places.carried(rows, "o", "R")
        seen, _ = places.carried(places.as_written(), "o", "R")
        print(f"   the same signs dealt anew among the same groups: mean {carried.mean():.1f}, at least {seen[0]} in {share(carried >= seen[0]):.4f}")
        if many < 14:
            continue

        apart = Places(groups)
        top = wheel_marks.commonest(groups, 2)
        apart_rows = apart.dealt(4000, rng)
        apart_carried, _ = apart.carried(apart_rows, top[0][0], top[1][0])
        apart_seen, _ = apart.carried(apart.as_written(), top[0][0], top[1][0])
        print(f"   r and s apart: commonest signs {wheel_marks.commonest(groups, 5)}; the two commonest carry {apart_seen[0]} of {many} ({apart_seen[0] / many:.3f}); dealt anew: mean {apart_carried.mean():.1f}, at least as many in {share(apart_carried >= apart_seen[0]):.4f}")

        fourteen = [carried_by_o_and_hook([hooked[at] for at in rng.choice(many, 14, replace=False)]) for _ in range(20000)]
        print(f"   14 of these groups drawn at random: o or the hook carry at least 12 in {share(numpy.array([c for c, _ in fourteen]) >= 12):.4f}; and never together in {share(numpy.array([c >= 12 and apart for c, apart in fourteen])):.4f}; never together alone in {share(numpy.array([apart for _, apart in fourteen])):.4f}")


def runs_of_single_signs(words: list[tuple[str, ...]]) -> list[list[str]]:
    """
    The runs of two or three one-glyph words that have a longer word (or the end of the line) on both sides.
    """
    runs: list[list[str]] = []
    run: list[str] = []
    for word in list(words) + [("", "")]:
        if len(word) == 1:
            run.append(word[0])
            continue

        if 2 <= len(run) <= 3:
            runs.append(run)

        run = []

    return runs


def carried_by_o_and_hook(groups: list[list[str]]) -> tuple[int, bool]:
    with_either = sum("o" in group or "R" in group for group in groups)
    with_both = sum("o" in group and "R" in group for group in groups)

    return with_either, with_both == 0


def pieces_of_ordinary_words(rng: numpy.random.Generator) -> None:
    print()
    print("== c. pieces cut out of the words of ordinary pages ==")
    sizes = [len(group) for group in wheel_marks.loop_groups() if len(group) >= 2]
    wheel = Places([group for group in wheel_marks.renamed(wheel_marks.loop_groups(), HOOK) if len(group) >= 2])
    wheel_rows = wheel.dealt(DEALS, rng)
    wheel_carried, wheel_apart = wheel.carried(wheel_rows, "o", "R")
    wheel_seen, _ = wheel.carried(wheel.as_written(), "o", "R")
    wheel_best = wheel.best_pair(wheel_rows)
    wheel_rarity = share(wheel_carried >= wheel_seen[0])
    wheel_best_rarity = share(wheel_best >= wheel.best_pair(wheel.as_written())[0])
    print(f"   the wheel under the null used here (marks dealt among the places of its 14 groups): o and the hook carry {wheel_seen[0]} of 14, at least as many in {wheel_rarity:.4f}; best two signs {int(wheel.best_pair(wheel.as_written())[0])}, at least as many in {wheel_best_rarity:.4f}")
    pages = pieces_by_page()
    print(f"   pages with at least {PAGE_MINIMUM} paragraph words and pieces of every length: {len(pages)}")
    picker = random.Random(SEED)
    found = []
    examples = []
    for _ in range(DRAWS):
        page = picker.choice(sorted(pages))
        groups = [list(picker.choice(pages[page][size])) for size in sizes]
        hooked = wheel_marks.renamed(groups, HOOK)
        places = Places(hooked)
        rows = places.dealt(DEALS_PER_DRAW, rng)
        seen, seen_apart = (places.carried(places.as_written(), "o", "R") if "R" in places.code and "o" in places.code else (numpy.array([sum("o" in group or "R" in group for group in hooked)]), numpy.array([True])))
        carried = places.carried(rows, "o", "R")[0] if "R" in places.code and "o" in places.code else numpy.full(DEALS_PER_DRAW, seen[0])
        best_seen = int(places.best_pair(places.as_written())[0])
        best = places.best_pair(rows)
        found.append((int(seen[0]), bool(seen_apart[0]), share(carried >= seen[0]), best_seen, share(best >= best_seen)))
        if len(examples) < 3:
            examples.append(f"{page}: {show(groups)}")

    carried = numpy.array([row[0] for row in found])
    apart = numpy.array([row[1] for row in found])
    rarity = numpy.array([row[2] for row in found])
    best = numpy.array([row[3] for row in found])
    best_rarity = numpy.array([row[4] for row in found])
    print("   three draws: " + " || ".join(examples))
    print(f"   {DRAWS} draws: o and the hook carry on average {carried.mean():.2f} of 14 pieces; at least 12 in {share(carried >= 12):.3f}; at least 12 and never together in {share((carried >= 12) & apart):.3f}")
    print(f"   o and the hook as rare against their own deals as on the wheel ({wheel_rarity:.4f} or less): {share(rarity <= wheel_rarity):.3f} of the draws; rarer than 0.05: {share(rarity <= 0.05):.3f}")
    print(f"   best two signs, whichever: on average {best.mean():.2f} of 14; at least 12 in {share(best >= 12):.3f}; as rare against their own deals as on the wheel ({wheel_best_rarity:.4f} or less): {share(best_rarity <= wheel_best_rarity):.3f}; rarer than 0.05: {share(best_rarity <= 0.05):.3f}")


def pieces_by_page() -> dict[str, dict[int, list[tuple[str, ...]]]]:
    """
    For every ordinary page the runs of neighbouring glyphs inside one word that are all mark signs, by length.
    """
    pages: dict[str, dict[int, list[tuple[str, ...]]]] = {}
    for name, page in label_pages.read().items():
        words = [word for line in page.lines if line.kind.startswith("P") for word in line.words]
        if name in ("f57v", "f66r") or len(words) < PAGE_MINIMUM:
            continue

        pieces: dict[int, list[tuple[str, ...]]] = {2: [], 3: [], 4: []}
        for word in words:
            glyphs = [VARIANT.get(glyph, glyph) for glyph in word]
            for size in pieces:
                for start in range(len(glyphs) - size + 1):
                    piece = tuple(glyphs[start : start + size])
                    if all(glyph in MARK_TEXT_SIGNS for glyph in piece):
                        pieces[size].append(piece)

        if all(pieces.values()):
            pages[name] = pieces

    return pages


def order_of_ring4_other_measures() -> None:
    print()
    print("== d. the order of ring 4 against the row, other measures ==")
    ring4 = [item["text"] for item in PACK["ring4"] if item["kind"] == "mark" or item["text"] == "aiin"]
    shuffler = random.Random(SEED)
    measures = {"rank correlation of first standings (the reading)": rank_correlation, "pairs of signs in the order of the row (Kendall)": kendall, "longest run of signs rising along the row": longest_rising, "first five standings among the first eight places": opening}
    seen = {name: measure(standings(ring4)) for name, measure in measures.items()}
    dealt = {name: [] for name in measures}
    for _ in range(DEALS):
        mixed = ring4[:]
        shuffler.shuffle(mixed)
        places = standings(mixed)
        for name, measure in measures.items():
            dealt[name].append(measure(places))

    for name in measures:
        values = numpy.array(dealt[name])
        print(f"   {name:55s} {seen[name]:+.2f}; shuffled with its repeats: mean {values.mean():+.2f}, at least as high in {share(values >= seen[name] - 1e-9):.4f}")

    three_rings_as_a_family(ring4, shuffler)


def three_rings_as_a_family(ring4: list[str], shuffler: random.Random) -> None:
    """
    The reading reports four figures of order (ring 4, marks of ring 3, marks of ring 1, their sum). Every ring
    is shuffled with its repeats; the share of shuffled wheels whose rarest figure is as rare as the wheel's.
    """
    rings = [ring4] + [[sign for group in wheel_marks.mark_groups(ring, spread_ar=False) for sign in group] for ring in wheel_marks.RINGS_OF_MARKS]
    rows = [[rank_correlation(standings(ring)) for ring in rings]]
    for _ in range(DEALS // 2):
        figures = []
        for ring in rings:
            mixed = ring[:]
            shuffler.shuffle(mixed)
            figures.append(rank_correlation(standings(mixed)))

        rows.append(figures)

    figures = numpy.array(rows)
    figures = numpy.column_stack([figures, figures.sum(axis=1)])
    rarity = numpy.column_stack([share_at_least(figures[1:, column], figures[:, column] - 1e-9) for column in range(figures.shape[1])])
    best = rarity.min(axis=1)
    print(f"   the four figures of the reading (ring 4, ring 3, ring 1, sum): {' '.join(f'{figure:+.2f}' for figure in figures[0])}; rarity {' '.join(f'{value:.4f}' for value in rarity[0])}")
    print(f"   a wheel with every ring shuffled has a figure at least as rare as the rarest of these in {share(best[1:] <= best[0] + 1e-12):.4f}")


def standings(sequence: list[str]) -> list[int]:
    seen: list[int] = []
    for sign in sequence:
        at = PLACE.get(sign)
        if at and at not in seen:
            seen.append(at)

    return seen


def rank_correlation(places: list[int]) -> float:
    ranks = numpy.argsort(numpy.argsort(places))

    return float(numpy.corrcoef(ranks, numpy.arange(len(places)))[0, 1])


def kendall(places: list[int]) -> float:
    pairs = list(itertools.combinations(places, 2))

    return sum(1 if first < second else -1 for first, second in pairs) / len(pairs)


def longest_rising(places: list[int]) -> float:
    longest = [1] * len(places)
    for at, place in enumerate(places):
        for before in range(at):
            if places[before] < place:
                longest[at] = max(longest[at], longest[before] + 1)

    return float(max(longest))


def opening(places: list[int]) -> float:
    return float(sum(place <= 8 for place in places[:5]))


if __name__ == "__main__":
    main()
