"""
The end of a word as a mask over one item of the wheel: which of the five signs `e e o d y` of oteeody are copied, or
one sign of the family of `a`, whatever the stem. A description with nulls, no reader. The hypothesis is the
builder's (data/results/2026-12-08_qok_fixed_place, `> ??`), not RemoteFox's.

Word      its first reading of box.sources as units (`ch`, `sh`, `ain`, `aiin`, a bench are one unit each).
Stem      the longest of STEMS the units of the word begin with (an axis of the builder's: the stems with a tall
          sign, `ch`, `sh` and single signs); the end is what follows. A word that begins with none has no stem and
          its whole is its end; a word that is its stem alone has an empty end, which no mask writes.
Mask      over a row of signs: the signs kept in their order, at least one ("any"), or with the last sign of the
          row always kept ("last"). A form is the EVA the kept signs spell; an end is written when it is a form.
          The mask of the hypothesis is over the last five signs of oteeody: 12 forms with the `y` kept, 23 without
          that condition.
Family    an end that is one unit of A_FAMILY.
Nulls     (a) the same mask over every row of WINDOW signs in a row of every item of rings 3 and 4 of 5 to 8 signs;
          (b) over RANDOM_ROWS rows of five units drawn from the units of the ends of the text by their counts;
          (c) over `e e o d y` in every other order; (d) the ends dealt among the words of one stem (the share
          cannot change: a check of the code).
Cover     the mask "any" over a whole item; items of rings 3 and 4 (and, apart, ring 1 too) taken greedily until
          their forms write COVERED of the ends. Against wheels of the same count of items and the same lengths
          with (i) the signs of those items dealt among them, (ii) every sign drawn from the units of the ends.
Bond      the mutual information, in bits, of the stem and the end over the words whose end the mask or the
          family writes; against the ends of those words dealt within a line and within a page.
Stretch   per paragraph (block of f66r): of its words with a masked end, how many keep the `o`, the `d`, both `e`;
          how many ends are of the family. The chi-square of each over the stretches of a page, summed over the
          pages, against the ends dealt among the words of the page.
Merged    nothing.

Run from data/:
    X="PYTHONPATH=../scripts:../workbench/b0/2026-12-07_disky:../workbench/b0/2026-12-08_vynech:../workbench/b0/2026-12-08_qok"
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_qok/qok_mask.py masks > results/2026-12-08_qok_fixed_place/mask_run.txt
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_qok/qok_mask.py paths > results/2026-12-08_qok_fixed_place/paths_unwritten_run.txt
"""

from __future__ import annotations

import math
import argparse
import functools
import itertools
import collections
from dataclasses import dataclass

import numpy as np

import skip_common
import disc_reader
import qok_common as common
from box import sources
from box.sources import f66r
from box.wheel import two_discs
from box.control import streams

MASKED = ("e", "e", "o", "d", "y")
WINDOW = len(MASKED)
A_FAMILY = ("aiin", "ain", "al", "ar", "am", "air")
STEMS = tuple(
    tuple(stem)
    for stem in (
        ("q", "o", "k"),
        ("q", "o", "t"),
        ("q", "o", "p"),
        ("q", "o", "f"),
        ("q", "o"),
        ("o", "k"),
        ("o", "t"),
        ("o", "p"),
        ("o", "f"),
        ("l", "k"),
        ("l", "t"),
        ("ch",),
        ("sh",),
        ("d",),
        ("s",),
        ("l",),
        ("r",),
        ("y",),
        ("k",),
        ("t",),
        ("p",),
        ("f",),
        ("q",),
        ("o",),
    )
)
SHOWN_STEMS = ("qok", "qot", "ok", "ot", "lk", "ch", "sh", "d")
TALL_STEMS = ("qok", "qot", "ok", "ot", "lk")
EVERY = "every word"
ANY = "any"
LAST = "last"
RANDOM_ROWS = 200
DRAWS = 200
WHEELS = 100
COVERED = 0.9
ITEM_SIGNS = range(5, 9)
TOP = 30
PATH_LEVEL = 3
PATH_NULLS = ("order", "page", "matched", "slip")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("masks", "paths"))
    args = parser.parse_args()

    frame = common.Frame(skip_common.layout())
    if args.what == "paths":
        print_paths(frame)
        return

    words = split_words(frame)
    discs = two_discs.Discs.drawn()
    print_shares(words, frame, discs)
    print_outside(words, frame, discs)
    print_cover(words, discs)
    print_bond(words, frame)
    print_stretches(words, frame)


@dataclass(frozen=True)
class Split:
    stem: str
    end: str
    units: tuple[str, ...]


def units_by_spelling() -> dict[str, tuple[str, ...]]:
    """Per spelled first reading of a word of the three texts its units."""
    found: dict[str, tuple[str, ...]] = {}
    for pages in disc_reader.UNITS.values():
        for page in pages:
            lines = f66r.lines() if page == f66r.PAGE else []
            lines += [line for paragraph in sources.page(page)[0].paragraphs for line in paragraph]
            for line in lines:
                for word in line:
                    units = tuple(word.readings()[0])
                    found["".join(units)] = units
    return found


def split(units: tuple[str, ...]) -> Split:
    """A word as its stem and its end (module, Stem)."""
    stem = max((stem for stem in STEMS if units[: len(stem)] == stem), key=len, default=())
    return Split("".join(stem), "".join(units[len(stem) :]), units[len(stem) :])


def split_words(frame: common.Frame) -> list[Split]:
    units = units_by_spelling()
    return [split(units[token.readings[0]]) for token in frame.tokens]


@functools.cache
def forms(row: tuple[str, ...], keep: str) -> frozenset[str]:
    """The forms of a mask over a row of signs (module, Mask)."""
    free = row if keep == ANY else row[:-1]
    tail = "" if keep == ANY else row[-1]
    found = {
        "".join(sign for sign, kept in zip(free, mask) if kept) + tail
        for mask in itertools.product((False, True), repeat=len(free))
    }
    return frozenset(found - {""})


def windows(item: tuple[str, ...]) -> list[tuple[str, ...]]:
    return [item[first : first + WINDOW] for first in range(len(item) - WINDOW + 1)]


def inner_items(discs: two_discs.Discs, signs: range = ITEM_SIGNS) -> list[tuple[int, tuple[str, ...]]]:
    """The different items of rings 3 and 4 of a count of signs, with their ring."""
    found = {(ring, item) for ring in two_discs.INNER_RINGS for item in discs.items(ring) if len(item) in signs}
    return sorted(found, key=lambda entry: (entry[1], entry[0]))


def groups_of(words: list[Split], frame: common.Frame) -> dict[tuple[str, str], list[Split]]:
    """Per text and group (every word, then each of SHOWN_STEMS) its words."""
    found: dict[tuple[str, str], list[Split]] = collections.defaultdict(list)
    for word, unit in zip(words, frame.unit_of):
        text = frame.unit_names[unit]
        found[text, EVERY].append(word)
        if word.stem in SHOWN_STEMS:
            found[text, word.stem].append(word)
    return found


def share(ends: collections.Counter, written: frozenset[str] | set[str]) -> float:
    return sum(count for end, count in ends.items() if end in written) / max(1, sum(ends.values()))


def print_shares(words: list[Split], frame: common.Frame, discs: two_discs.Discs) -> None:
    print("== 1. the share of the words whose end the mask over `e e o d y` writes, and the same mask elsewhere")
    print("   tokens (types of ends); `last` = the last sign of the row always kept, `any` = at least one sign kept")
    print(f"   the mask can write {len(forms(MASKED, LAST))} ends (`last`) or {len(forms(MASKED, ANY))} (`any`)")
    rng = streams.np_rng(skip_common.SEED, "qok mask", "rows")
    items = [(ring, item, row) for ring, item in inner_items(discs) for row in windows(item)]
    orders = sorted(set(itertools.permutations(MASKED)) - {MASKED})
    family = frozenset(A_FAMILY)
    for (text, group), mine in groups_of(words, frame).items():
        ends = collections.Counter(word.end for word in mine)
        units = collections.Counter(unit for word in mine for unit in word.units)
        names, counts = zip(*sorted(units.items()))
        rows = [tuple(rng.choice(names, size=WINDOW, p=np.array(counts) / sum(counts))) for _ in range(RANDOM_ROWS)]
        print(f"\n  {text}, {group}: {len(mine)} words, {len(ends)} different ends")
        for keep in (LAST, ANY):
            mask = forms(MASKED, keep)
            drawn = share(ends, mask)
            used = sorted((end for end in mask if ends[end]), key=lambda end: -ends[end])
            types = f"{len(used)} of its {len(mask)} forms used"
            both = share(ends, mask | family)
            print(f"    {keep:4s} mask {drawn:.3f} ({types}), family of a {share(ends, family):.3f}, both {both:.3f}")
            by_item: dict[tuple[int, tuple[str, ...]], tuple[float, tuple[str, ...]]] = {}
            for ring, item, row in items:
                found = (share(ends, forms(row, keep)), row)
                by_item[ring, item] = max(by_item.get((ring, item), found), found)
            ranked = sorted(by_item.items(), key=lambda entry: -entry[1][0])
            listed = ", ".join(
                f"{''.join(item)} r{ring} [{' '.join(row)}] {value:.3f}" for (ring, item), (value, row) in ranked[:4]
            )
            print(f"         (a) best row of five per item, of {len(ranked)} items: {listed}")
            random = np.array([share(ends, forms(row, keep)) for row in rows])
            above = int((drawn > random).sum())
            print(
                f"         (b) random rows: mean {random.mean():.3f}, highest {random.max():.3f},"
                f" drawn above {above} of {RANDOM_ROWS}"
            )
            other = sorted(((share(ends, forms(order, keep)), order) for order in orders), reverse=True)
            better = sum(value > drawn for value, _ in other)
            top = ", ".join(f"{' '.join(order)} {value:.3f}" for value, order in other[:3])
            print(f"         (c) other orders of the five signs: {better} of {len(other)} write more; the best: {top}")
        if group == EVERY:
            dealt = collections.Counter(dealt_within_stem(mine, rng))
            same = share(dealt, forms(MASKED, LAST)) == share(ends, forms(MASKED, LAST))
            print(f"         (d) ends dealt among the words of a stem: the share is the same: {same}")
            used = [(end, ends[end]) for end in sorted(forms(MASKED, ANY), key=lambda end: -ends[end])]
            print("         forms and their words: " + " ".join(f"-{end} {count}" for end, count in used))
    print()


def dealt_within_stem(words: list[Split], rng: np.random.Generator) -> list[str]:
    by_stem: dict[str, list[str]] = collections.defaultdict(list)
    for word in words:
        by_stem[word.stem].append(word.end)
    return [end for ends in by_stem.values() for end in rng.permutation(ends)]


def print_outside(words: list[Split], frame: common.Frame, discs: two_discs.Discs) -> None:
    print("== 2. the commonest ends the mask over `e e o d y` (any) and the family of a do not write")
    print("   tokens: tutorial / hand 2 / hand 3; the items of the wheel whose signs, some left out, spell the end")
    written = forms(MASKED, ANY) | frozenset(A_FAMILY)
    counts: dict[str, np.ndarray] = {}
    for word, unit in zip(words, frame.unit_of):
        counts.setdefault(word.end, np.zeros(len(frame.unit_names), dtype=int))[unit] += 1
    items = {ring: sorted(set(discs.items(ring))) for ring in (two_discs.OUTER_RING, *two_discs.INNER_RINGS)}
    outside = sorted((end for end in counts if end not in written), key=lambda end: -counts[end].sum())
    total = sum(counts.values())
    left = sum(counts[end] for end in outside)
    print(f"   outside: {left} words of {total}, {len(outside)} ends of {len(counts)}")
    for end in outside[:TOP]:
        givers = [
            f"{''.join(item)} r{ring}"
            for ring, found in items.items()
            for item in found
            if len(item) > 1 and end in forms(item, ANY)
        ]
        tokens = "/".join(str(count) for count in counts[end])
        print(f"  -{end or '(empty)':10s} {tokens:>13s}  {', '.join(givers) or 'no item'}")
    print()


def greedy(ends: collections.Counter, items: list[tuple[str, ...]], most: int | None = None) -> list[tuple[int, float]]:
    """Items taken one by one, each time the one whose forms write most of the ends not yet written."""
    total = sum(ends.values())
    left = dict(ends)
    taken: list[tuple[int, float]] = []
    written = 0
    free = list(range(len(items)))
    while free and written / total < COVERED and (most is None or len(taken) < most):
        gains = [sum(left.get(form, 0) for form in forms(items[number], ANY)) for number in free]
        best = int(np.argmax(gains))
        if gains[best] == 0:
            break
        number = free.pop(best)
        for form in forms(items[number], ANY):
            left.pop(form, None)
        written += gains[best]
        taken.append((number, written / total))
    return taken


def print_cover(words: list[Split], discs: two_discs.Discs) -> None:
    print(f"== 2b. the fewest items of the wheel whose masks (any, over the whole item) write {COVERED} of the ends")
    print("    all three texts together; nulls: wheels of as many items of the same lengths, the signs of the items")
    print("    dealt among them (`dealt`) or every sign drawn from the units of the ends (`random`)")
    ends = collections.Counter(word.end for word in words)
    names, counts = zip(*sorted(collections.Counter(unit for word in words for unit in word.units).items()))
    weights = np.array(counts) / sum(counts)
    rng = streams.np_rng(skip_common.SEED, "qok mask", "cover")
    for label, rings in (("rings 3 and 4", two_discs.INNER_RINGS), ("rings 1, 3 and 4", (1, *two_discs.INNER_RINGS))):
        items = sorted({item for ring in rings for item in discs.items(ring) if len(item) > 1})
        taken = greedy(ends, items)
        every = share(ends, set().union(*(forms(item, ANY) for item in items)))
        print(f"\n  {label}: {len(items)} different items of more than one sign; all of them write {every:.3f}")
        for place, (number, reached) in enumerate(taken, 1):
            item = items[number]
            print(f"    {place:2d}. {''.join(item):10s} ({len(forms(item, ANY)):3d} forms)  {reached:.3f}")
        signs = [sign for item in items for sign in item]
        lengths = [len(item) for item in items]
        nulls = {"dealt": [], "random": []}
        for _ in range(WHEELS):
            mixed = iter(rng.permutation(signs))
            nulls["dealt"].append([tuple(next(mixed) for _ in range(size)) for size in lengths])
            nulls["random"].append([tuple(rng.choice(names, size=size, p=weights)) for size in lengths])
        for kind, wheels in nulls.items():
            found = [greedy(ends, wheel, most=len(taken)) for wheel in wheels]
            at = np.array([steps[-1][1] if steps else 0.0 for steps in found])
            one = np.array([steps[0][1] if steps else 0.0 for steps in found])
            reach = sum(steps[-1][1] >= COVERED for steps in found if steps)
            print(
                f"    {kind:6s}: the first item writes {one.mean():.3f} (highest {one.max():.3f}; drawn {taken[0][1]:.3f},"
                f" above {int((taken[0][1] > one).sum())} of {WHEELS}); {len(taken)} items write {at.mean():.3f}"
                f" (highest {at.max():.3f}; drawn {taken[-1][1]:.3f}, above {int((taken[-1][1] > at).sum())} of {WHEELS});"
                f" {reach} wheels reach {COVERED}"
            )
    print()


def information(stems: np.ndarray, ends: np.ndarray) -> float:
    """The mutual information of two labellings of the same words, in bits (plug-in)."""
    count = len(stems)
    pairs = collections.Counter(zip(stems.tolist(), ends.tolist()))
    first = collections.Counter(stems.tolist())
    second = collections.Counter(ends.tolist())
    return sum(
        both / count * math.log2(both * count / (first[stem] * second[end])) for (stem, end), both in pairs.items()
    )


def dealt_in_groups(values: np.ndarray, groups: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    out = values.copy()
    for group in np.unique(groups):
        mine = np.flatnonzero(groups == group)
        out[mine] = values[rng.permutation(mine)]
    return out


def print_bond(words: list[Split], frame: common.Frame) -> None:
    print("== 3. is the end free of the stem? the mutual information of stem and end, in bits, over the words with")
    print("   a stem whose end the mask (any) or the family of a writes; nulls: the ends of those words dealt within")
    print(f"   a line / a page, {DRAWS} draws: mean, highest (drawn above how many)")
    written = forms(MASKED, ANY) | frozenset(A_FAMILY)
    rng = streams.np_rng(skip_common.SEED, "qok mask", "bond")
    taken = np.array([bool(word.stem) and word.end in written for word in words])
    tall = np.array([word.stem in TALL_STEMS for word in words])
    for unit, name in enumerate(frame.unit_names):
        mine = np.flatnonzero(taken & tall & (frame.unit_of == unit))
        stems = np.array([words[number].stem for number in mine])
        ends = np.array([words[number].end for number in mine])
        drawn = information(stems, ends)
        text = f"  {name:9s} only the stems {' '.join(TALL_STEMS)}: {len(mine):5d} words, {len(set(ends))} ends: {drawn:.4f} bits"
        for label, groups in (("line", frame.line_of[mine]), ("page", frame.page_of[mine])):
            null = np.array([information(stems, dealt_in_groups(ends, groups, rng)) for _ in range(DRAWS)])
            text += f" | {label} {null.mean():.4f}, {null.max():.4f} ({int((drawn > null).sum())})"
        print(text)
    for unit, name in enumerate(frame.unit_names):
        mine = np.flatnonzero(taken & (frame.unit_of == unit))
        stems = np.array([words[number].stem for number in mine])
        ends = np.array([words[number].end for number in mine])
        drawn = information(stems, ends)
        entropy = information(ends, ends)
        text = f"  {name:9s} {len(mine):5d} words, {len(set(stems))} stems, {len(set(ends))} ends, H(end) {entropy:.3f}: {drawn:.4f} bits"
        for label, groups in (("line", frame.line_of[mine]), ("page", frame.page_of[mine])):
            null = np.array([information(stems, dealt_in_groups(ends, groups, rng)) for _ in range(DRAWS)])
            text += f" | {label} {null.mean():.4f}, {null.max():.4f} ({int((drawn > null).sum())})"
        print(text)
        table = collections.Counter(zip(stems.tolist(), ends.tolist()))
        top_ends = [end for end, _ in collections.Counter(ends.tolist()).most_common(10)]
        print(
            f"    {'stem':5s} {'words':>6s} "
            + " ".join(f"{'-' + end:>6s}" for end in top_ends)
            + "   (share of the words of the stem)"
        )
        for stem in SHOWN_STEMS:
            count = int((stems == stem).sum())
            if count:
                print(f"    {stem:5s} {count:6d} " + " ".join(f"{table[stem, end] / count:6.2f}" for end in top_ends))
    print()


FEATURES = {
    "keeps o": lambda end: "o" in end,
    "keeps d": lambda end: "d" in end,
    "keeps both e": lambda end: end.startswith("ee"),
    "keeps an e": lambda end: end.startswith("e"),
}


def chi_square(marks: np.ndarray, stretches: np.ndarray, pages: np.ndarray) -> float:
    """The chi-square of a mark over the stretches of a page, summed over the pages."""
    total = 0.0
    for page in np.unique(pages):
        mine = pages == page
        rate = marks[mine].mean()
        if rate in (0.0, 1.0):
            continue
        for stretch in np.unique(stretches[mine]):
            here = marks[mine & (stretches == stretch)]
            total += (here.sum() - rate * len(here)) ** 2 / (rate * (1 - rate) * len(here))
    return total


def print_stretches(words: list[Split], frame: common.Frame) -> None:
    print("== 3b. what changes between the stretches of a page: of the words with a masked end (any), how many keep")
    print("    the `o`, the `d`, both `e`, an `e`; and of the words with a masked end or one of the family, how many")
    print("    are of the family. chi-square over the stretches of a page, summed over pages; null: the ends dealt")
    print(f"    among those words of the page, {DRAWS} draws: mean (drawn above how many)")
    mask = forms(MASKED, ANY)
    rng = streams.np_rng(skip_common.SEED, "qok mask", "stretches")
    stretch_of = frame.where.text.stretch_of
    for unit, name in enumerate(frame.unit_names):
        masked = np.flatnonzero((frame.unit_of == unit) & np.array([word.end in mask for word in words]))
        either = np.flatnonzero(
            (frame.unit_of == unit) & np.array([word.end in mask or word.end in A_FAMILY for word in words])
        )
        tests = [(label, masked, mark) for label, mark in FEATURES.items()]
        tests.append(("of the family of a", either, lambda end: end in A_FAMILY))
        for label, mine, mark in tests:
            marks = np.array([mark(words[number].end) for number in mine], dtype=float)
            drawn = chi_square(marks, stretch_of[mine], frame.page_of[mine])
            null = np.array(
                [
                    chi_square(dealt_in_groups(marks, frame.page_of[mine], rng), stretch_of[mine], frame.page_of[mine])
                    for _ in range(DRAWS)
                ]
            )
            print(
                f"  {name:9s} {label:19s} {int(marks.sum()):5d} of {len(mine):5d}: chi-square {drawn:7.1f}"
                f" | null {null.mean():7.1f}, highest {null.max():7.1f} ({int((drawn > null).sum()):3d})"
            )
    print("\n  the stretches of f57r, f88v and f66r: words with a masked end, keeping o / d / both e; of the family")
    tutorial = frame.unit_names.index("tutorial")
    for number, stretch in enumerate(frame.where.text.stretches):
        mine = [word for word, at, unit in zip(words, stretch_of, frame.unit_of) if at == number and unit == tutorial]
        if not mine:
            continue
        ends = [word.end for word in mine if word.end in mask]
        family = sum(word.end in A_FAMILY for word in mine)
        kept = " ".join(f"{sum(mark(end) for end in ends):3d}" for mark in list(FEATURES.values())[:3])
        common_ends = " ".join(f"-{end} {count}" for end, count in collections.Counter(ends).most_common(5))
        print(
            f"    {stretch.name:22s} {len(mine):3d} words, masked {len(ends):3d}: {kept} | family {family:2d} | {common_ends}"
        )
    print()


def print_paths(frame: common.Frame) -> None:
    level = common.LEVELS[PATH_LEVEL]
    print("== 4. the path of the turns when the disc does not move for free at a word no turn writes")
    print(f"   level `{level.name}`, by lines; share of all words of the unit on the best path; `moves` = as before,")
    print("   `stands` = a step is taken only at a word with a turn, `breaks` = the path goes on from any turn after")
    print("   such a word; nulls: mean share (drawn above how many of 20)")
    drawn = common.written(common.ways_of(two_discs.Discs.drawn(), frame.vocabulary), two_discs.Discs.drawn(), frame)
    found: dict[tuple[str, str], list[np.ndarray]] = collections.defaultdict(list)
    for unwritten in common.UNWRITTEN:
        found["drawn", unwritten].append(common.paths(drawn.turns, frame, unwritten=unwritten))
    for kind in PATH_NULLS:
        rng = streams.np_rng(skip_common.SEED, "qok", kind)
        for draw in range(skip_common.DRAWS):
            if kind in common.TEXT_NULLS:
                turns, order = drawn.turns, common.new_order(frame, kind, rng)
            else:
                discs = common.wheel(kind, draw)
                turns, order = common.written(common.ways_of(discs, frame.vocabulary), discs, frame).turns, None
            for unwritten in common.UNWRITTEN:
                found[kind, unwritten].append(common.paths(turns, frame, order, unwritten))
    line = common.CONTEXTS.index("line")
    free = common.STEPS.index(common.FREE)
    for unit, name in enumerate(frame.unit_names):
        total = int((frame.unit_of == unit).sum())
        print(f"\n  {name} ({total} words)")
        print(
            f"    {'unwritten':9s} {'step':>5s} {'share':>6s} "
            + "".join(f"{kind:>14s}" for kind in PATH_NULLS)
            + "   of the words with a turn: drawn, matched"
        )
        for unwritten in common.UNWRITTEN:
            for s, step in enumerate(common.STEPS[:-1]):
                value = found["drawn", unwritten][0][unit, PATH_LEVEL, line, s]
                row = ""
                for kind in PATH_NULLS:
                    null = np.array([sums[unit, PATH_LEVEL, line, s] for sums in found[kind, unwritten]])
                    row += f"  {null.mean() / total:6.3f} ({skip_common.above(value, null):2d})"
                reach = found["drawn", unwritten][0][unit, PATH_LEVEL, line, free]
                matched = np.array(
                    [
                        sums[unit, PATH_LEVEL, line, s] / sums[unit, PATH_LEVEL, line, free]
                        for sums in found["matched", unwritten]
                    ]
                )
                row += f"   {value / reach:.3f}, {matched.mean():.3f} ({skip_common.above(value / reach, matched):2d})"
                print(f"    {unwritten:9s} {step:5d} {value / total:6.3f} {row}")
    print()


if __name__ == "__main__":
    main()
