"""
Marks of a word: signs that stand outside the run of the wheel f57v the rest of the word copies.

RemoteFox 19 Nov 2026: "okay, pokracuj, pak to zkus nejak vyuzit ohledne pouziti kola". A word cut into pieces
of the wheel (analysis.kolo.joint_pieces) is mostly two or three pieces; with a leading q, a ch / sh anywhere and
a final dy taken out, more words are one run of one item. Are those signs marks, and what do they say about the
wheel?

out        one sign at the start, one sign anywhere, one ending taken out of every word: the share of words whose
           rest is one run of one item (or a whole item), for every three of 11 starts x 12 signs x 13 endings,
           every three ranked among the threes that take out a like mass of signs (within 0.03 of the signs).
use        q, ch, sh, dy out; the rest standing in one item of ring 1, 3 or 4 gives the word a ring and a quarter.
           Mutual information (bits) of a mark with the ring or quarter of the word, and with "the same ring /
           quarter as the word before". Null: rings and quarters dealt anew among the items (1000 deals).
high       k t p f ch sh folded into one sign X (the high place), in the text and on the wheel: the share of words
           that are one run of one item, against six other signs folded the same way (400 draws from 18 signs);
           with a leading q and a final dy taken out too. Then the frames (items with X) and what the text puts
           in X.
start_end  a word as a start (up to and with the high place in the first three signs, q aside) looked for as the
           start of an item, and an end (2 signs and more) as the end of an item. Are the two items the same,
           neighbours along a ring (walk, k = 1, 2), or one under the other at some standing of a ring turned by
           whole signs of the row (68 standings)? The same for the end of a word and the start of the next. Null:
           the turned ring's items in a new order (120 orders for the walk, 40 for under).

Signs     the signs of joints.signs_of, a bench with a gallows read as the bare gallows (joint_pieces.lines_of).
          What is merged: the marks taken out; in `high` the six high signs into X.
Words     `pages`: f66r, f58r, f49v, f85r1 in RemoteFox's reading; `A`, `B`: the ZL pages in Currier's language A
          or B, RemoteFox's four pages among them (A and B are not disjoint from `pages`).
Control   no planted text: every "yes" here is weak and every "no" too.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/word_marks.py out
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/word_marks.py use
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/word_marks.py high
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/word_marks.py start_end
"""

from __future__ import annotations

import math
import random
import argparse
import itertools
import collections

from box import sources
from analysis.kolo import joint_pieces as pieces

STARTS = ("q", "o", "y", "d", "s", "l", "k", "t", "ch", "sh", "")
INSIDE = ("ch", "sh", "e", "o", "k", "t", "l", "d", "a", "y", "r", "")
ENDS = (
    ("d", "y"),
    ("y",),
    ("l",),
    ("r",),
    ("n",),
    ("m",),
    ("o", "l"),
    ("a", "r"),
    ("o", "r"),
    ("e", "y"),
    ("i", "n"),
    ("s",),
    (),
)
PICKS = (
    ("q", "ch", "dy"),
    ("q", "", ""),
    ("", "ch", ""),
    ("", "", "dy"),
    ("q", "", "dy"),
    ("q", "sh", "dy"),
    ("q", "e", "dy"),
    ("q", "o", "dy"),
    ("o", "ch", "dy"),
    ("q", "ch", "y"),
)
LIKE_MASS = 0.03
MARKS = ("q", "ch", "sh", "dy")
HIGH = ("k", "t", "p", "f", "ch", "sh")
POOL = ("o", "e", "a", "i", "d", "y", "l", "r", "s", "n", "m", "k", "t", "p", "f", "ch", "sh", "q")
FOLDINGS = (
    ("nothing folded", ()),
    ("k t p f", HIGH[:4]),
    ("ch sh", HIGH[4:]),
    ("k t", ("k", "t")),
    ("k t p f ch sh", HIGH),
    ("k t ch sh", ("k", "t", "ch", "sh")),
)
SEEDS = {"use": 6, "high": 12, "start_end": 17}
DRAWS = {"use": 1000, "high": 400, "start_end": 40}

Signs = tuple[str, ...]


def main() -> None:
    commands = {"out": marks_out, "use": marks_use, "high": high_place, "start_end": start_end}
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[1])
    parser.add_argument("command", choices=tuple(commands))
    parser.add_argument("--words", default="pages,A,B")
    args = parser.parse_args()
    if args.command in SEEDS:
        random.seed(SEEDS[args.command])
    commands[args.command](args.words.split(","))


def word_counts(which: str) -> collections.Counter:
    return collections.Counter(word for line in pieces.lines_of(which) for word in line)


def whole_items() -> set[Signs]:
    return {pieces.item_signs(ring, index) for ring in pieces.RINGS for index in range(len(pieces.rings()[ring]))}


def left(word: Signs, start: str, inside: str, end: Signs) -> Signs:
    """The word with the start sign, the ending and every copy of the inside sign taken out."""
    if start and word[:1] == (start,):
        word = word[1:]
    if end and word[-len(end) :] == end:
        word = word[: -len(end)]
    if inside:
        word = tuple(sign for sign in word if sign != inside)
    return word


def marks_out(texts: list[str]) -> None:
    known = pieces.runs()
    whole = whole_items()
    for which in texts:
        words = word_counts(which)
        total = sum(words.values())
        signs = sum(len(word) * times for word, times in words.items())
        rows = []
        for start, inside, end in itertools.product(STARTS, INSIDE, ENDS):
            run = item = empty = gone = 0
            for word, times in words.items():
                rest = left(word, start, inside, end)
                gone += (len(word) - len(rest)) * times
                if not rest:
                    empty += times
                elif rest in whole:
                    item += times
                    run += times
                elif rest in known:
                    run += times
            rows.append(((start, inside, "".join(end)), gone / signs, run / total, item / total, empty / total))
        base = next(row for row in rows if row[0] == ("", "", ""))
        print(
            f"\n===== {which}: {total} words; nothing taken out: one run of one item {base[2]:.3f}, a whole item {base[3]:.3f}"
        )
        print(
            "  marks start / anywhere / end: signs taken out | one run of an item | a whole item | nothing left || "
            "among threes taking out a like mass (±0.03): rank by run, by whole item, of how many"
        )
        for pick in PICKS:
            row = next(row for row in rows if row[0] == pick)
            like = [other for other in rows if abs(other[1] - row[1]) <= LIKE_MASS]
            by_run = 1 + sum(other[2] > row[2] for other in like)
            by_item = 1 + sum(other[3] > row[3] for other in like)
            print(
                f"    {'/'.join(part or '-' for part in pick):<12} {row[1]:.3f} | {row[2]:.3f} | {row[3]:.3f} | "
                f"{row[4]:.3f} || {by_run}, {by_item} of {len(like)}"
            )
        for name, column in (("'a whole item'", 3), ("'one run of an item'", 2)):
            print(
                f"  the best threes by {name} gained for every sign taken out"
                + (" (at least 0.05 of the signs out):" if column == 3 else ":")
            )
            scored = sorted(
                (row for row in rows if row[1] >= 0.05), key=lambda row: -(row[column] - base[column]) / row[1]
            )[:10]
            for row in scored:
                print(
                    f"    {'/'.join(part or '-' for part in row[0]):<12} out {row[1]:.3f}  run {row[2]:.3f}  whole "
                    f"{row[3]:.3f}  gain a sign {(row[column] - base[column]) / row[1]:.2f}"
                )


def strip(word: Signs) -> tuple[Signs, Signs, dict[str, str]]:
    """
    The word without q at the start, dy at the end and every ch / sh; the marks found; for ch and sh whether they
    stood before, inside or after what is left.
    """
    marks, where = [], {}
    if word[:1] == ("q",):
        marks.append("q")
        word = word[1:]
    if word[-2:] == ("d", "y"):
        marks.append("dy")
        word = word[:-2]
    rest = tuple(sign for sign in word if sign not in ("ch", "sh"))
    for sign in ("ch", "sh"):
        if sign in word:
            marks.append(sign)
            before = len([one for one in word[: word.index(sign)] if one not in ("ch", "sh")])
            where[sign] = "before" if before == 0 else "after" if before == len(rest) else "inside"
    return rest, tuple(marks), where


def information(pairs: list[tuple]) -> float:
    both = collections.Counter(pairs)
    first = collections.Counter(a for a, _ in pairs)
    second = collections.Counter(b for _, b in pairs)
    total = len(pairs)
    return sum(times / total * math.log2(times * total / (first[a] * second[b])) for (a, b), times in both.items())


def marks_use(texts: list[str]) -> None:
    known = pieces.runs()
    quarters = sources.wheel.geometry().quarters
    layout = pieces.layout_of()
    draws = DRAWS["use"]
    place = {}
    for ring in (1, 3, 4):
        for index in range(len(pieces.rings()[ring])):
            place[(ring, index)] = (ring, pieces.quarter_of(pieces.middle_of(ring, index, layout), quarters))
    keys = sorted(place)
    for which in texts:
        total = runs = located = 0
        rows, spots = [], collections.defaultdict(collections.Counter)
        split = collections.Counter()
        for line in pieces.lines_of(which):
            before = None
            for word in line:
                total += 1
                rest, marks, where = strip(word)
                for sign, spot in where.items():
                    spots[sign][spot] += 1
                found = {(ring, index) for ring, index, _, _ in known.get(rest, [])} if len(rest) > 1 else set()
                runs += bool(rest) and rest in known
                item = next(iter(found)) if len(found) == 1 and next(iter(found))[0] != 2 else None
                if item:
                    located += 1
                    rows.append((item, marks, before))
                    for sign in ("ch", "sh"):
                        if where.get(sign) == "inside":
                            split[(sign, word[word.index(sign) - 1])] += 1
                before = item
        print(
            f"\n===== {which}: {total} words; with q, ch, sh, dy out one run of an item {runs / total:.3f}; standing in "
            f"one item (two signs and more) {located} ({located / total:.2f})"
        )
        print(
            "  where ch / sh stands against what is left: "
            + "; ".join(
                f"{sign}: before {spots[sign]['before']}, inside {spots[sign]['inside']}, after {spots[sign]['after']}"
                for sign in ("ch", "sh")
            )
        )
        print(
            "  inside: the sign ch / sh comes right after: "
            + ", ".join(f"{a}·{sign} {times}" for (sign, a), times in split.most_common(12))
        )
        own = mark_information(rows, place)
        null = collections.defaultdict(list)
        for _ in range(draws):
            mixed = dict(zip(keys, random.sample([place[key] for key in keys], len(keys))))
            for key, value in mark_information(rows, mixed).items():
                null[key].append(value)
        print("  mark ~ what: bits (dealt mean, max; deals as good)")
        for mark in MARKS:
            cells = []
            for name in ("ring", "quarter", "ring stays", "quarter stays"):
                values = null[(mark, name)]
                value = own[(mark, name)]
                as_good = sum(one >= value for one in values)
                flag = " <<<" if as_good <= draws // 100 else ""
                cells.append(
                    f"{name} {value:.4f} ({sum(values) / len(values):.4f}, {max(values):.4f}; {as_good}/{draws}){flag}"
                )
            print(f"    {mark:<3} " + "   ".join(cells))
        print(
            "  shares of the words with the mark / without it, by ring 1 3 4 and by quarter 1 2 3 4; the word before "
            "from the same ring, the same quarter"
        )
        for mark in MARKS:
            cells = [mark_shares(rows, place, mark, has) for has in (True, False)]
            print(f"    {mark:<3} with {cells[0]}  |  without {cells[1]}")


def mark_information(rows: list[tuple], labels: dict) -> dict:
    out = {}
    for mark in MARKS:
        for name, column in (("ring", 0), ("quarter", 1)):
            out[(mark, name)] = information([(mark in marks, labels[item][column]) for item, marks, _ in rows])
            moved = [
                (mark in marks, labels[item][column] == labels[before][column])
                for item, marks, before in rows
                if before
            ]
            out[(mark, name + " stays")] = information(moved)
    return out


def mark_shares(rows: list[tuple], place: dict, mark: str, has: bool) -> str:
    part = [(item, before) for item, marks, before in rows if (mark in marks) == has]
    rings = collections.Counter(place[item][0] for item, _ in part)
    fourths = collections.Counter(place[item][1] for item, _ in part)
    pairs = [(item, before) for item, before in part if before]
    same_ring = sum(place[a][0] == place[b][0] for a, b in pairs) / max(1, len(pairs))
    same_quarter = sum(place[a][1] == place[b][1] for a, b in pairs) / max(1, len(pairs))
    size = max(1, len(part))
    return (
        f"{len(part):5d}: rings "
        + "/".join(f"{rings[r] / size:.2f}" for r in (1, 3, 4))
        + " quarters "
        + "/".join(f"{fourths[q] / size:.2f}" for q in (1, 2, 3, 4))
        + f" same ring {same_ring:.2f} same quarter {same_quarter:.2f}"
    )


def fold(word: Signs, merged: frozenset) -> Signs:
    return tuple("X" if sign in merged else sign for sign in word)


def q_dy_out(word: Signs) -> Signs:
    """The word without a leading q and a final dy (dy stays when it is all that is left)."""
    if word[:1] == ("q",):
        word = word[1:]
    if word[-2:] == ("d", "y") and len(word) > 2:
        word = word[:-2]
    return word


def folded_runs(merged: frozenset) -> tuple[set[Signs], set[Signs]]:
    items = [fold(item, merged) for item in whole_items_in_order()]
    return set(items), {item[a:b] for item in items for a in range(len(item)) for b in range(a + 1, len(item) + 1)}


def whole_items_in_order() -> list[Signs]:
    return [pieces.item_signs(ring, index) for ring in pieces.RINGS for index in range(len(pieces.rings()[ring]))]


def shares(words: collections.Counter, merged: frozenset, stripped: bool) -> tuple[float, float]:
    whole, runs = folded_runs(merged)
    run = full = 0
    for word, times in words.items():
        short = fold(q_dy_out(word) if stripped else word, merged)
        run += times * (short in runs)
        full += times * (short in whole)
    total = sum(words.values())
    return run / total, full / total


def high_place(texts: list[str]) -> None:
    draws = DRAWS["high"]
    for which in texts:
        words = word_counts(which)
        print(f"\n===== {which}: share of words that are one run of one item / a whole item")
        for stripped in (False, True):
            print(f"  {'q at the start and dy at the end taken out' if stripped else 'words as written'}:")
            for name, merged in FOLDINGS:
                run, full = shares(words, frozenset(merged), stripped)
                extra = ""
                if merged:
                    null = [shares(words, frozenset(random.sample(POOL, len(merged))), stripped) for _ in range(draws)]
                    extra = (
                        f"   other {len(merged)} signs folded: run {sum(one[0] for one in null) / len(null):.3f} (max "
                        f"{max(one[0] for one in null):.3f}), as good {sum(one[0] >= run for one in null)}/{draws}; whole "
                        f"{sum(one[1] for one in null) / len(null):.3f} (max {max(one[1] for one in null):.3f}), as good "
                        f"{sum(one[1] >= full for one in null)}/{draws}"
                    )
                print(f"    {name:<16} run {run:.3f}  whole {full:.3f}{extra}")
        merged = frozenset(HIGH)
        _, runs = folded_runs(merged)
        frames = collections.defaultdict(collections.Counter)
        missed = collections.Counter()
        for word, times in words.items():
            rest = q_dy_out(word)
            short = fold(rest, merged)
            if short in runs and "X" in short:
                frames["".join(short)]["".join(sign for sign in rest if sign in merged) or "-"] += times
            elif short not in runs:
                missed["".join(word)] += times
        print("  frames (X is the high place) with what the text puts there:")
        for frame, found in sorted(frames.items(), key=lambda one: -sum(one[1].values()))[:14]:
            print(
                f"    {frame:<10} {sum(found.values()):5d}:  "
                + "  ".join(f"{value} {times}" for value, times in found.most_common(8))
            )
        print("  still not a run: " + ", ".join(f"{word} {times}" for word, times in missed.most_common(36)))


def split(word: Signs) -> tuple[Signs, Signs] | None:
    """The start (up to and with the high place in the first three signs) and the end of a word."""
    for at, sign in enumerate(word[:3]):
        if sign in HIGH:
            return word[: at + 1], word[at + 1 :]
    return None


def start_end(texts: list[str]) -> None:
    draws = DRAWS["start_end"]
    items = {ring: [pieces.item_signs(ring, index) for index in range(len(pieces.rings()[ring]))] for ring in (1, 3, 4)}
    starts, ends = collections.defaultdict(set), collections.defaultdict(set)
    for ring, row in items.items():
        for index, item in enumerate(row):
            for size in range(1, len(item) + 1):
                starts[item[:size]].add((ring, index))
                if size >= 2:
                    ends[item[-size:]].add((ring, index))
    for which in texts:
        inside, seam = collections.Counter(), collections.Counter()
        words = parsed = 0
        for line in pieces.lines_of(which):
            before = None
            for word in line:
                words += 1
                parts = split(word)
                if parts:
                    parsed += 1
                    start, end = parts
                    bare = start[1:] if start[:1] == ("q",) and start[1:] in starts else start
                    if bare in starts and end in ends:
                        inside[(bare, end)] += 1
                    if before and bare in starts:
                        seam[(before, bare)] += 1
                    before = end if end in ends else None
                else:
                    before = word[-3:] if word[-3:] in ends else word[-2:] if word[-2:] in ends else None
        print(f"\n===== {which}: {words} words, with a high place in the first three signs {parsed}")
        for name, pairs, first_of, second_of in (
            ("start and end of one word", inside, starts, ends),
            ("end of a word and start of the next", seam, ends, starts),
        ):
            total = sum(pairs.values())
            same = sum(times for (a, b), times in pairs.items() if first_of[a] & second_of[b])
            print(f"  {name}: {total} pairs, {len(pairs)} kinds; both in one item {same} ({same / max(1, total):.2f})")
            print("    walk: the second is k items on along the ring: pairs | new order mean (min-max) | as good")
            for ring in (1, 3, 4):
                size = len(items[ring])
                own = pieces.walk_steps(pairs, list(range(size)), ring, first_of.__getitem__, second_of.__getitem__)
                null = [
                    pieces.walk_steps(
                        pairs, random.sample(range(size), size), ring, first_of.__getitem__, second_of.__getitem__
                    )
                    for _ in range(draws * 3)
                ]
                cells = []
                for step in (-2, -1, 1, 2):
                    values = [one[step] for one in null]
                    as_good = sum(value >= own[step] for value in values)
                    mark = " <<<" if as_good == 0 else ""
                    cells.append(
                        f"k {step:+d}: {own[step]} | {sum(values) / len(values):.0f} ({min(values)}-{max(values)}) | "
                        f"{as_good}/{len(values)}{mark}"
                    )
                print(f"      ring {ring}:  " + "   ".join(cells))
            print(
                "    under: first's ring > second's ring: able | written at the best 1 / 2 / 4 standings | new order: "
                "1 mean (min-max), 4 mean | as good 1 / 4"
            )
            for still in (1, 3, 4):
                for turned in (1, 3, 4):
                    if still == turned:
                        continue

                    own, able, first = pieces.standings_cover(
                        pairs, first_of.__getitem__, second_of.__getitem__, still, turned, pieces.layout_of()
                    )
                    null = [
                        pieces.standings_cover(
                            pairs,
                            first_of.__getitem__,
                            second_of.__getitem__,
                            still,
                            turned,
                            pieces.dealt_layout(turned),
                        )[0]
                        for _ in range(draws)
                    ]
                    ones, fours = [one[0] for one in null], [one[3] for one in null]
                    good_one, good_four = sum(one >= own[0] for one in ones), sum(one >= own[3] for one in fours)
                    flag = " <<<" if good_one == 0 or good_four == 0 else ""
                    print(
                        f"      {still} > {turned}: able {able:5d} | {own[0]:5d} / {own[1]:5d} / {own[3]:5d} | "
                        f"{sum(ones) / len(ones):6.0f} ({min(ones)}-{max(ones)}), {sum(fours) / len(fours):6.0f} | "
                        f"{good_one}/{draws}, {good_four}/{draws}{flag}"
                    )
                    if flag and first:
                        print(
                            f"          best standing, turned by {first[0]} places: "
                            + ", ".join(f"{''.join(a)}·{''.join(b)} {times}" for times, (a, b) in first[1:])
                        )


if __name__ == "__main__":
    main()
