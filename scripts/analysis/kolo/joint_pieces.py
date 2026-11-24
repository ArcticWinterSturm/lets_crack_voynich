"""
The text cut into pieces of the wheel f57v, and the hypotheses on how the scribe uses the wheel tried by the piece.

RemoteFox 19 Nov 2026: "dobre, tak to rozsekej a zkus znova hypotezy"; a hand-drawn copy of the wheel is never
exact, so whatever works cannot hang on exact angles. A word is cut into the fewest pieces, each a run of signs
inside one item of rings 1 to 4 (`cut`); the hypotheses are then tried on neighbouring pieces, first on angles
(the precision of a glyph), then in units a copy keeps (the order of the items, a ring turned by whole signs of the
row: 68 standings), then as counts of signs (where an item is cut).

cut               how the words fall apart: pieces a word, their lengths, in how many items a piece stands, the
                  commonest first, middle and last pieces. A description, no null.
thread            a piece ends on the ray where the next one starts on another ring (or on the same ring): the
                  pairs written with the best 1, 2, 4, 8 turns (0.5 degrees, 7 steps wide), every pair of rings 1,
                  3, 4. Null: the turned ring with its items in a new order (30 wheels).
row_marks         cuts inside an item of ring 1 (the piece stands there only): the sign of the row (ring 2) under
                  the cut, against all places an item of ring 1 can be cut.
row_marks_turned  the same cuts with ring 1 as drawn against ring 1 turned by every other 0.5 degrees.
row_piece         a word as a sign of the row and a piece from the ray of a copy of that sign (or a piece and the
                  sign after it): ring 1 as drawn against turned; rings 3 and 4 at their best turn against the ring
                  with its items in a new order (30 wheels, 12 for ring 1).
items             in units a copy keeps: walk (the next piece's item is k items on along the same ring, k up to 3)
                  and under (the next piece's item lies under the first one's at one standing of the turned ring,
                  or at a few). Pieces of two signs and more standing in at most three items. Null: the turned
                  ring's items in a new order (120 orders for the walk, 40 for under).
counts            where an item is cut, counted in signs: heads (the first n signs) and tails, against every cut of
                  the same items taken alike; what in the text tells the count (the piece before, the end of the
                  word before, the first sign, the piece after, the place in the word), in bits, against the same
                  column dealt anew inside the item (200 deals).
count_quarters    is the place of the cut (after the n-th sign) the number of the item's quarter or ring? Against
                  quarters (rings) dealt among the items (2000 deals). The cut by p / f in the line.
count_purity      does the quarter tell the cut at all, under any mapping quarter -> count? Purity summed over
                  quarters (and the three ways to pair them into halves) against quarters dealt among the items
                  (4000 deals); ch and sh as one sign or two strokes, counted from the left or the right.
fixed_seam        one fixed seam an item: a word is an item, a front, an end, or a front followed by an end (or up
                  to three parts). Which simple rule for the seam writes the most words, against one seam an item
                  laid at random (300 draws, 60 for three parts); the seam the text shows most is the ceiling.

Signs     the signs of joints.signs_of; a bench with a gallows is read as the bare gallows (what is merged). The
          wheel: box.wheel.windows.ring_items with the angles of box.sources.wheel.glyphs (joints.places_of).
Words     `pages`: f66r, f58r, f49v, f85r1 in RemoteFox's reading; `A`, `B`: the ZL pages in Currier's language A
          or B, RemoteFox's four pages among them (A and B are not disjoint from `pages`).
Control   no planted text: every "no" here is weak.

Run from data/ (`thread --words B` was never run):
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py cut
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py thread --words pages
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py thread --words A
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py row_marks
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py row_marks_turned
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py row_piece --words pages
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py items
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py counts
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py count_quarters
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py count_purity
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py fixed_seam
"""

from __future__ import annotations

import math
import bisect
import random
import argparse
import functools
import collections
from collections.abc import Callable

import numpy

from box import sources
from analysis.kolo import joints

RINGS = (1, 2, 3, 4)
BENCHED = {"ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}
STEPS = 720
REACH = 3
PLACES = 68
MOST_ITEMS = 3
SPECIAL = {"v", "x", "@169;v", "@170;", "@171;", "@172;"}
ROW = set("oldrkmfptsye")
TURNED_GROUPS = {
    "beaks v x": {"v", "x"},
    "v": {"v"},
    "x": {"x"},
    "f/p": {"f", "p"},
    "k": {"k"},
    "t": {"t"},
    "d": {"d"},
    "o": {"o"},
    "l": {"l"},
    "numbered 169v 170 171 172": {"@169;v", "@170;", "@171;", "@172;", "169v", "170", "171", "172"},
    "gap": {"gap"},
}
HALVES = {
    "quarters 1 2 3 4": {1: 1, 2: 2, 3: 3, 4: 4},
    "halves 13 | 24": {1: 1, 3: 1, 2: 2, 4: 2},
    "halves 12 | 34": {1: 1, 2: 1, 3: 2, 4: 2},
    "halves 14 | 23": {1: 1, 4: 1, 2: 2, 3: 2},
}
SEEDS = {
    "thread": 3,
    "row_piece": 9,
    "items": 13,
    "counts": 21,
    "count_quarters": 2,
    "count_purity": 8,
    "fixed_seam": 4,
}
DRAWS = {"thread": 30, "row_piece": 30, "items": 40, "counts": 200, "count_quarters": 2000, "count_purity": 4000}
SEAM_DRAWS = (300, 60)

Signs = tuple[str, ...]
Where = tuple[int, int, int, int]
Layout = dict[int, list[float]]
Lines = list[list[Signs]]
ItemsOf = Callable[[Signs], set[tuple[int, int]]]


def main() -> None:
    commands = {
        "cut": cut_report,
        "thread": thread,
        "row_marks": row_marks,
        "row_marks_turned": row_marks_turned,
        "row_piece": row_piece,
        "items": items_report,
        "counts": counts,
        "count_quarters": count_quarters,
        "count_purity": count_purity,
        "fixed_seam": fixed_seam,
    }
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[1])
    parser.add_argument("command", choices=tuple(commands))
    parser.add_argument("--words", default="pages,A,B")
    args = parser.parse_args()
    texts = args.words.split(",")
    if args.command in SEEDS and args.command != "thread":
        random.seed(SEEDS[args.command])
    commands[args.command](texts)


@functools.cache
def rings() -> dict[int, list[list[tuple[str, float, float]]]]:
    return {ring: joints.places_of(ring) for ring in RINGS}


@functools.cache
def runs() -> dict[Signs, list[Where]]:
    """Every run of signs inside an item, with where it stands: ring, item, first sign, one past the last."""
    out = collections.defaultdict(list)
    for ring, items in rings().items():
        for index, item in enumerate(items):
            signs = tuple(sign for sign, _, _ in item)
            for a in range(len(signs)):
                for b in range(a + 1, len(signs) + 1):
                    out[signs[a:b]].append((ring, index, a, b))
    return out


def item_signs(ring: int, index: int) -> Signs:
    return tuple(sign for sign, _, _ in rings()[ring][index])


def bare(word: Signs) -> Signs:
    return tuple(BENCHED.get(sign, sign) for sign in word)


@functools.cache
def cut(word: Signs) -> tuple[Signs, ...]:
    """The fewest pieces; among those the longest ones (the largest sum of squared lengths)."""
    known = runs()
    best: list[tuple[int, int, tuple[Signs, ...]] | None] = [None] * (len(word) + 1)
    best[0] = (0, 0, ())
    for end in range(1, len(word) + 1):
        for start in range(end):
            if best[start] is None:
                continue

            piece = word[start:end]
            if piece not in known and len(piece) > 1:
                continue

            count, squares, pieces = best[start]
            found = (count + 1, squares - len(piece) ** 2, pieces + (piece,))
            if best[end] is None or found[:2] < best[end][:2]:
                best[end] = found
    return best[-1][2]


def lines_of(which: str) -> Lines:
    return [[bare(word) for word in line if word] for line in joints.text_of(which)]


def located(piece: Signs) -> Where | None:
    """Where a piece of two signs and more stands, when it stands in one item only."""
    found = {(ring, index) for ring, index, _, _ in runs().get(piece, [])}
    return runs()[piece][0] if len(piece) > 1 and len(found) == 1 else None


def layout_of(order: dict[int, list[int]] | None = None) -> Layout:
    """The angle every item of every ring starts at; with an order, the ring's items laid anew in it."""
    out = {}
    for ring, items in rings().items():
        starts = [item[0][1] for item in items]
        if order and ring in order:
            gaps = [(b[0][1] - a[-1][2]) % 360 for a, b in zip(items, items[1:] + items[:1])]
            at, starts = items[0][0][1], [0.0] * len(items)
            for index, gap in zip(order[ring], gaps):
                starts[index] = at
                at = (at + (items[index][-1][2] - items[index][0][1]) % 360 + gap) % 360
        out[ring] = starts
    return out


def dealt_layout(ring: int) -> Layout:
    return layout_of({ring: random.sample(range(len(rings()[ring])), len(rings()[ring]))})


def edge(where: Where, layout: Layout, end: bool) -> float:
    ring, index, a, b = where
    item = rings()[ring][index]
    angle = item[b - 1][2] if end else item[a][1]
    return (layout[ring][index] + (angle - item[0][1]) % 360) % 360


def middle_of(ring: int, index: int, layout: Layout) -> float:
    item = rings()[ring][index]
    return (layout[ring][index] + ((item[-1][2] - item[0][1]) % 360) / 2) % 360


def quarter_of(angle: float, quarters: tuple[float, ...]) -> int:
    return max(range(4), key=lambda at: -((angle - quarters[at]) % 360)) + 1


def row_sign(angle: float) -> str:
    """The sign of the row (ring 2) at an angle, or `gap`."""
    for item in rings()[2]:
        sign, start, end = item[0]
        if (angle - start) % 360 <= (end - start) % 360:
            return sign
    return "gap"


def cut_report(texts: list[str]) -> None:
    known = runs()
    for which in texts:
        lines = lines_of(which)
        words = [word for line in lines for word in line]
        parts = [cut(word) for word in words]
        sizes = collections.Counter(min(len(one), 5) for one in parts)
        pieces = collections.Counter(piece for one in parts for piece in one)
        total = sum(pieces.values())
        print(f"\n===== {which}: {len(words)} words, {total} pieces, {total / len(words):.2f} a word")
        print(
            "  words of 1 / 2 / 3 / 4 / 5+ pieces: " + " / ".join(f"{sizes[n] / len(words):.2f}" for n in range(1, 6))
        )
        by_length = collections.Counter(min(len(piece), 5) for piece in pieces.elements())
        print("  pieces of 1 / 2 / 3 / 4 / 5+ signs: " + " / ".join(f"{by_length[n] / total:.2f}" for n in range(1, 6)))
        places = collections.Counter(
            min(len({(ring, item) for ring, item, _, _ in known.get(piece, [])}), 4)
            for piece in pieces.elements()
            if len(piece) > 1
        )
        longer = sum(places.values())
        print(
            "  pieces of two signs and more stand in 1 / 2 / 3 / 4+ items: "
            + " / ".join(f"{places[n] / longer:.2f}" for n in range(1, 5))
        )
        for name, pick in (("first", 0), ("last", -1)):
            seen = collections.Counter(one[pick] for one in parts if len(one) > 1)
            print(
                f"  {name} piece of a word of several: "
                + ", ".join(f"{''.join(piece)} {times}" for piece, times in seen.most_common(28))
            )
        middle = collections.Counter(piece for one in parts if len(one) > 2 for piece in one[1:-1])
        print("  middle piece: " + ", ".join(f"{''.join(piece)} {times}" for piece, times in middle.most_common(20)))
        whole = collections.Counter(one[0] for one in parts if len(one) == 1)
        print(
            "  whole word one piece: "
            + ", ".join(f"{''.join(piece)} {times}" for piece, times in whole.most_common(24))
        )
        ends = collections.Counter(a[-1] for one in parts for a in one[:-1])
        starts = collections.Counter(b[0] for one in parts for b in one[1:])
        print("  a cut comes after: " + ", ".join(f"{sign} {times}" for sign, times in ends.most_common(14)))
        print("  a cut comes before: " + ", ".join(f"{sign} {times}" for sign, times in starts.most_common(14)))
        for line in [line for line in lines if len(line) >= 6][:6]:
            print("    " + "  ".join("·".join("".join(piece) for piece in cut(word)) for word in line))


def thread(texts: list[str]) -> None:
    for which in texts:
        random.seed(SEEDS["thread"])
        lines = lines_of(which)
        for name, seam in (("inside a word", False), ("over the space", True)):
            pairs = piece_pairs(lines, seam)
            kinds = [kind for kind in pairs if pairs[kind] >= (1 if which == "pages" else 4)]
            weight = numpy.array([pairs[kind] for kind in kinds], dtype=float)
            print(
                f"\n===== {which}, neighbouring pieces {name}: {int(weight.sum())} pairs, {len(kinds)} kinds; a turn is "
                f"{360 / STEPS}° wide {REACH * 2 + 1} steps; {DRAWS['thread']} wheels with the turned ring's items in "
                "a new order"
            )
            print(
                "  still > turned: pairs both rings can write at all | written with the best 1 / 2 / 4 / 8 turns | "
                "dealt wheels the same (mean, and the range for 1 turn) | wheels as good with 1 / 4 turns"
            )
            for still in (1, 3, 4):
                for turned in (1, 3, 4):
                    thread_rings(pairs, kinds, weight, still, turned)


def piece_pairs(lines: Lines, seam: bool) -> collections.Counter:
    """Neighbouring pieces of two signs and more: inside a word, or the last of a word with the first of the next."""
    out = collections.Counter()
    for line in lines:
        parts = [cut(word) for word in line]
        if seam:
            found = [(a[-1], b[0]) for a, b in zip(parts, parts[1:])]
        else:
            found = [pair for one in parts for pair in zip(one, one[1:])]
        out.update(pair for pair in found if len(pair[0]) > 1 and len(pair[1]) > 1)
    return out


def thread_rings(pairs: collections.Counter, kinds: list, weight: numpy.ndarray, still: int, turned: int) -> None:
    draws = DRAWS["thread"]
    own_table = met_on_ray(kinds, still, turned, layout_of())
    able = float(weight @ own_table.any(axis=1))
    own = greedy_turns(own_table, weight, 8)
    null = [greedy_turns(met_on_ray(kinds, still, turned, dealt_layout(turned)), weight, 8) for _ in range(draws)]
    mean = [sum(one[at] for one in null) / len(null) for at in (0, 1, 3, 7)]
    first = [one[0] for one in null]
    good_one = sum(one[0] >= own[0] for one in null)
    good_four = sum(one[3] >= own[3] for one in null)
    flag = "  <<<" if good_one == 0 or good_four == 0 else ""
    print(
        f"  {still} > {turned}: able {able:5.0f} | {own[0]:4.0f} / {own[1]:4.0f} / {own[3]:4.0f} / {own[7]:4.0f} | "
        f"{mean[0]:4.0f} / {mean[1]:4.0f} / {mean[2]:4.0f} / {mean[3]:4.0f} ({min(first):.0f}-{max(first):.0f}) | "
        f"{good_one}/{draws}, {good_four}/{draws}{flag}"
    )
    if flag:
        best = int((weight @ own_table).argmax())
        shown = sorted(((pairs[kind], kind) for kind, hit in zip(kinds, own_table[:, best]) if hit), reverse=True)[:14]
        print(
            f"      best turn {best * 360 / STEPS:.1f}°: "
            + ", ".join(f"{''.join(a)}·{''.join(b)} {times}" for times, (a, b) in shown)
        )


def met_on_ray(kinds: list[tuple[Signs, Signs]], still: int, turned: int, layout: Layout) -> numpy.ndarray:
    """For every kind of pair the turns of `turned` at which the first piece ends on the ray where the second starts."""
    known = runs()
    out = numpy.zeros((len(kinds), STEPS), dtype=bool)
    for row, (first, second) in enumerate(kinds):
        for a in known[first]:
            if a[0] != still:
                continue

            for b in known[second]:
                if b[0] != turned or (still == turned and a[1] == b[1]):
                    continue

                turn = round(((edge(a, layout, True) - edge(b, layout, False)) % 360) / (360 / STEPS))
                for near in range(turn - REACH, turn + REACH + 1):
                    out[row, near % STEPS] = True
    if still == turned:
        out[:, : REACH + 1] = False
        out[:, -REACH:] = False
    return out


def greedy_turns(table: numpy.ndarray, weight: numpy.ndarray, turns: int) -> list[float]:
    """The pairs written with the best one turn, then with the best two, and so on."""
    left, got, out = weight.copy(), 0.0, []
    for _ in range(turns):
        score = left @ table
        best = int(score.argmax())
        got += float(score[best])
        left = left * ~table[:, best]
        out.append(got)
    return out


def row_marks(texts: list[str]) -> None:
    """Cuts inside an item of ring 1 (the piece stands there only): what sign of the row lies under the cut."""
    layout = layout_of()
    every = collections.Counter()
    for index, item in enumerate(rings()[1]):
        for at in range(1, len(item)):
            every[row_sign(edge((1, index, at, len(item)), layout, False))] += 1
    for which in texts:
        seen, kinds = collections.Counter(), collections.Counter()
        for where, end in ring1_cuts(which):
            sign = row_sign(edge(where, layout, end))
            seen[sign] += 1
            kinds[(sign, where[1], where[3] if end else where[2])] += 1
        total, base, spots = sum(seen.values()), sum(every.values()), len(kinds)
        by_spot = collections.Counter(sign for sign, _, _ in kinds)

        def special(found: collections.Counter) -> int:
            return sum(times for sign, times in found.items() if sign in SPECIAL)

        print(
            f"\n===== {which}: {total} cuts inside items of ring 1 at {spots} places of the ring; the ring has {base} "
            "places where an item can be cut"
        )
        print(
            f"  over a special sign of the row (v x 169v 170 171 172): cuts {special(seen) / total:.2f}, places "
            f"cut {special(by_spot) / spots:.2f}, all places {special(every) / base:.2f}"
        )
        print(
            f"  over a gap of the row: cuts {seen['gap'] / total:.2f}, places cut {by_spot['gap'] / spots:.2f}, all "
            f"places {every['gap'] / base:.2f}"
        )
        print(
            "  by the sign of the row, cuts / places cut / all places: "
            + "  ".join(f"{sign} {seen[sign]}/{by_spot[sign]}/{every[sign]}" for sign, _ in every.most_common())
        )
        print(
            "  the commonest cuts: "
            + ", ".join(
                f"{''.join(item_signs(1, index)[:at])}|{''.join(item_signs(1, index)[at:])} over {sign} {times}"
                for (sign, index, at), times in kinds.most_common(16)
            )
        )


def ring1_cuts(which: str) -> list[tuple[Where, bool]]:
    """Every cut inside an item of ring 1 of a piece standing there only: (where, the cut is the piece's end)."""
    out = []
    for line in lines_of(which):
        for word in line:
            for piece in cut(word):
                found = runs().get(piece, [])
                if len(piece) < 2 or len(found) != 1 or found[0][0] != 1:
                    continue

                _, index, a, b = found[0]
                if a > 0:
                    out.append((found[0], False))
                if b < len(rings()[1][index]):
                    out.append((found[0], True))
    return out


def row_marks_turned(texts: list[str]) -> None:
    layout = layout_of()
    for which in texts:
        cuts = collections.Counter(round(edge(where, layout, end), 2) for where, end in ring1_cuts(which))
        total = sum(cuts.values())
        print(
            f"\n===== {which}: {total} cuts at {len(cuts)} places of ring 1; drawn standing against {STEPS - 1} other "
            "turns of ring 1 over the row"
        )
        for weighted in (True, False):
            tables = []
            for step in range(STEPS):
                seen = collections.Counter()
                for angle, times in cuts.items():
                    seen[row_sign((angle + step * 360 / STEPS) % 360)] += times if weighted else 1
                tables.append(seen)
            size = total if weighted else len(cuts)
            print(
                f"  {'cuts' if weighted else 'places cut'} ({size}): group: drawn | other turns mean (min-max) | turns "
                "with as few | turns with as many"
            )
            for name, signs in TURNED_GROUPS.items():
                values = [sum(found[sign] for sign in signs) for found in tables]
                own, rest = values[0], values[1:]
                print(
                    f"    {name:<26} {own:5d} | {sum(rest) / len(rest):7.1f} ({min(rest)}-{max(rest)}) | "
                    f"{sum(one <= own for one in rest):3d} | {sum(one >= own for one in rest):3d}"
                )


def row_piece(texts: list[str]) -> None:
    """
    A word as a sign of the row and a piece copied from the ray of that sign: the first piece is one sign and the
    next piece starts on a ray of a copy of that sign in the row; the same for a piece and the one sign after it
    (the piece ends on the ray).
    """
    known = runs()
    for which in texts:
        heads, tails = collections.Counter(), collections.Counter()
        for line in lines_of(which):
            for word in line:
                parts = cut(word)
                for a, b in zip(parts, parts[1:]):
                    if len(a) == 1 and a[0] in ROW and len(b) > 1:
                        heads[(a[0], b)] += 1
                    if len(b) == 1 and b[0] in ROW and len(a) > 1:
                        tails[(b[0], a)] += 1
        print(
            f"\n===== {which}: sign then piece {sum(heads.values())} ({len(heads)} kinds), piece then sign "
            f"{sum(tails.values())} ({len(tails)} kinds)"
        )
        for name, found, end in (
            ("sign then piece (the piece starts on the ray of the sign)", heads, False),
            ("piece then sign (the piece ends on the ray of the sign)", tails, True),
        ):
            print(f"  {name}")
            for ring in (1, 3, 4):
                own, hits = row_piece_scores(found, ring, end, layout_of())
                able = sum(
                    times for (_, piece), times in found.items() if any(where[0] == ring for where in known[piece])
                )
                best = max(range(STEPS), key=own.__getitem__)
                if ring == 1:
                    rest = own[1:]
                    print(
                        f"    ring 1 as drawn: {own[0]} of {able} | ring 1 turned: mean {sum(rest) / len(rest):.0f} "
                        f"({min(rest)}-{max(rest)}), turns as good {sum(one >= own[0] for one in rest)}/{len(rest)}; "
                        f"best turn {best * 360 / STEPS:.1f}° {own[best]}"
                    )
                    print("       as drawn: " + row_piece_shown(sorted(hits[0], reverse=True)[:10], end))
                null = [
                    max(row_piece_scores(found, ring, end, dealt_layout(ring))[0])
                    for _ in range(DRAWS["row_piece"] if ring != 1 else 12)
                ]
                as_good = sum(one >= own[best] for one in null)
                print(
                    f"    ring {ring} best turn {best * 360 / STEPS:.1f}°: {own[best]} of {able} | items in a new order, "
                    f"best turn: mean {sum(null) / len(null):.0f} ({min(null)}-{max(null)}), wheels as good "
                    f"{as_good}/{len(null)}"
                )
                if as_good == 0:
                    print("       <<< " + row_piece_shown(sorted(hits[best], reverse=True)[:12], end))


def row_piece_scores(found: collections.Counter, ring: int, end: bool, layout: Layout) -> tuple[list[int], dict]:
    out = [0] * STEPS
    hits = collections.defaultdict(list)
    for (sign, piece), times in found.items():
        turns = set()
        for where in runs()[piece]:
            if where[0] != ring:
                continue

            angle = edge(where, layout, end) + (-0.6 if end else 0.6)
            for step in range(STEPS):
                if row_sign((angle + step * 360 / STEPS) % 360) == sign:
                    turns.add(step)
        for step in turns:
            out[step] += times
            hits[step].append((times, sign, piece))
    return out, hits


def row_piece_shown(rows: list[tuple[int, str, Signs]], end: bool) -> str:
    return ", ".join(
        f"{''.join(piece)}·{sign} {times}" if end else f"{sign}·{''.join(piece)} {times}" for times, sign, piece in rows
    )


def spans_of(layout: Layout) -> dict[int, list[set[int]]]:
    """For every item of every ring the places of the row (0 to 67) it lies over."""
    starts = sorted(item[0][1] for item in rings()[2])

    def place(angle: float) -> int:
        return (bisect.bisect_right(starts, angle % 360) - 1) % PLACES

    out = {}
    for ring, items in rings().items():
        out[ring] = []
        for index, item in enumerate(items):
            first = place(layout[ring][index] + 0.3)
            last = place(layout[ring][index] + (item[-1][2] - item[0][1]) % 360 - 0.3)
            out[ring].append({(first + step) % PLACES for step in range((last - first) % PLACES + 1)})
    return out


def items_of(piece: Signs) -> set[tuple[int, int]]:
    """The items a piece of two signs and more stands in, when they are at most MOST_ITEMS."""
    found = {(ring, index) for ring, index, _, _ in runs().get(piece, [])}
    return found if len(piece) > 1 and len(found) <= MOST_ITEMS else set()


def walk_steps(
    pairs: collections.Counter, order: list[int], ring: int, first_of: ItemsOf, second_of: ItemsOf
) -> collections.Counter:
    """For every step k along the ring (-size/2 to size/2) the pairs whose second item is k items after the first."""
    size = len(order)
    at = {index: spot for spot, index in enumerate(order)}
    out = collections.Counter()
    for (a, b), times in pairs.items():
        steps = {
            (at[j] - at[i] + size // 2) % size - size // 2
            for r1, i in first_of(a)
            if r1 == ring
            for r2, j in second_of(b)
            if r2 == ring
        }
        for step in steps:
            out[step] += times
    return out


def standings_cover(
    pairs: collections.Counter, first_of: ItemsOf, second_of: ItemsOf, still: int, turned: int, layout: Layout
) -> tuple[list[int], int, list]:
    """
    The pairs whose second item lies under the first one's (their spans over the row share a place) at the best
    1, 2, 3, 4 standings of the turned ring (greedily); the pairs some standing can write; the best standing and
    the pairs it writes.
    """
    spans = spans_of(layout)
    kinds = []
    for (a, b), times in pairs.items():
        good = set()
        for r1, i in first_of(a):
            if r1 != still:
                continue

            for r2, j in second_of(b):
                if r2 == turned:
                    good |= {(x - y) % PLACES for x in spans[still][i] for y in spans[turned][j]}
        if good:
            kinds.append((times, good, (a, b)))
    able = sum(times for times, _, _ in kinds)
    left, got, out, first = list(kinds), 0, [], []
    for _ in range(4):
        score = collections.Counter()
        for times, good, _ in left:
            for turn in good:
                score[turn] += times
        if not score:
            out.append(got)
            continue

        best, gain = score.most_common(1)[0]
        if not out:
            first = [best] + sorted(((times, kind) for times, good, kind in left if best in good), reverse=True)[:12]
        got += gain
        out.append(got)
        left = [one for one in left if best not in one[1]]
    return out, able, first


def items_report(texts: list[str]) -> None:
    """
    The hypotheses by the piece in units a hand-drawn copy of the wheel keeps. Walk: the next piece of a word comes
    from the item k further on along the same ring. Under: the next piece comes from an item of another ring that
    lies under the item of the first piece, at one standing of the turned ring, or at a few.
    """
    draws = DRAWS["items"]
    for which in texts:
        lines = lines_of(which)
        for name, seam in (("inside a word", False), ("over the space", True)):
            pairs = collections.Counter()
            for line in lines:
                parts = [cut(word) for word in line]
                if seam:
                    found = [(a[-1], b[0]) for a, b in zip(parts, parts[1:])]
                else:
                    found = [pair for one in parts for pair in zip(one, one[1:])]
                pairs.update(pair for pair in found if items_of(pair[0]) and items_of(pair[1]))
            print(f"\n===== {which}, neighbouring pieces {name}: {sum(pairs.values())} pairs, {len(pairs)} kinds")
            print(
                "  walk along one ring: the next piece's item is k items on: pairs | items in a new order mean (min-max) | wheels as good"
            )
            for ring in (1, 3, 4):
                size = len(rings()[ring])
                own = walk_steps(pairs, list(range(size)), ring, items_of, items_of)
                null = [
                    walk_steps(pairs, random.sample(range(size), size), ring, items_of, items_of)
                    for _ in range(draws * 3)
                ]
                cells = []
                for step in (-3, -2, -1, 0, 1, 2, 3):
                    values = [one[step] for one in null]
                    as_good = sum(value >= own[step] for value in values)
                    mark = " <<<" if step and as_good == 0 and own[step] >= 5 else ""
                    cells.append(
                        f"k {step:+d}: {own[step]} | {sum(values) / len(values):.0f} ({min(values)}-{max(values)}) | "
                        f"{as_good}/{len(values)}{mark}"
                    )
                print(f"    ring {ring}:  " + "   ".join(cells))
            print(
                "  under: first piece's ring > next piece's ring: pairs both can write | written at the best 1 / 2 / 4 "
                "standings | new order the same, mean (1 standing min-max) | wheels as good with 1 / 4"
            )
            for still in (1, 3, 4):
                for turned in (1, 3, 4):
                    if still == turned:
                        continue

                    own, able, first = standings_cover(pairs, items_of, items_of, still, turned, layout_of())
                    null = [
                        standings_cover(pairs, items_of, items_of, still, turned, dealt_layout(turned))[0]
                        for _ in range(draws)
                    ]
                    ones, fours = [one[0] for one in null], [one[3] for one in null]
                    good_one, good_four = sum(one >= own[0] for one in ones), sum(one >= own[3] for one in fours)
                    flag = " <<<" if good_one == 0 or good_four == 0 else ""
                    print(
                        f"    {still} > {turned}: able {able:5d} | {own[0]:5d} / {own[1]:5d} / {own[3]:5d} | "
                        f"{sum(ones) / len(ones):6.0f} ({min(ones)}-{max(ones)}) / 4: {sum(fours) / len(fours):6.0f} | "
                        f"{good_one}/{draws}, {good_four}/{draws}{flag}"
                    )
                    if flag and first:
                        print(
                            f"        best standing: turned by {first[0]} places: "
                            + ", ".join(f"{''.join(a)}·{''.join(b)} {times}" for times, (a, b) in first[1:])
                        )


def entropy(found: collections.Counter) -> float:
    total = sum(found.values())
    return -sum(times / total * math.log2(times / total) for times in found.values() if times)


def held(rows: list[tuple], given: int | None) -> float:
    """The entropy of the count given the item, and also given the column `given` of the row."""
    groups = collections.defaultdict(collections.Counter)
    for row in rows:
        groups[(row[0],) if given is None else (row[0], row[given])][row[1]] += 1
    total = len(rows)
    return sum(sum(found.values()) / total * entropy(found) for found in groups.values())


def counts(texts: list[str]) -> None:
    """
    Where an item of the wheel is cut, counted in signs: pieces of two signs and more that stand in one item only.
    A head is the start of an item cut short (the first n signs), a tail is its end (from the n-th sign on).
    """
    for which in texts:
        heads, tails, whole, middle = [], [], 0, 0
        for line in lines_of(which):
            before_word = "^"
            for word in line:
                parts = cut(word)
                for at, piece in enumerate(parts):
                    where = located(piece)
                    if where is None:
                        continue

                    ring, index, a, b = where
                    item = item_signs(ring, index)
                    prior = "".join(parts[at - 1]) if at else "^"
                    after = "".join(parts[at + 1]) if at + 1 < len(parts) else "$"
                    columns = (
                        prior if len(prior) <= 2 else "piece",
                        before_word,
                        word[0],
                        after if len(after) <= 2 else "piece",
                        at,
                    )
                    if a == 0 and b == len(item):
                        whole += 1
                    elif a == 0:
                        heads.append(("".join(item), b) + columns + (item,))
                    elif b == len(item):
                        tails.append(("".join(item), a) + columns + (item,))
                    else:
                        middle += 1
                before_word = word[-1]
        print(
            f"\n===== {which}: located pieces: whole item {whole}, head of an item {len(heads)}, tail of an item "
            f"{len(tails)}, middle {middle}"
        )
        for name, rows in (
            ("HEAD (the first n signs of the item)", heads),
            ("TAIL (the item from its n-th sign on)", tails),
        ):
            count_side(name, rows)


def count_side(name: str, rows: list[tuple]) -> None:
    print(f"\n  {name}: {len(rows)}")
    from_left = collections.Counter(row[1] for row in rows)
    from_right = collections.Counter(len(row[-1]) - row[1] for row in rows)
    every_left, every_right = collections.Counter(), collections.Counter()
    edge_own, edge_every = collections.Counter(), collections.Counter()
    for row in rows:
        item = row[-1]
        for place in range(1, len(item)):
            every_left[place] += 1 / (len(item) - 1)
            every_right[len(item) - place] += 1 / (len(item) - 1)
            edge_every[(item[place - 1], item[place])] += 1 / (len(item) - 1)
        edge_own[(item[row[1] - 1], item[row[1]])] += 1
    size = len(rows)
    print(
        "    cut after the n-th sign from the left, share (every cut of the same items alike): "
        + "  ".join(f"{n}: {from_left[n] / size:.2f} ({every_left[n] / size:.2f})" for n in range(1, 7))
    )
    print(
        "    signs left to the right of the cut, share (alike):                              "
        + "  ".join(f"{n}: {from_right[n] / size:.2f} ({every_right[n] / size:.2f})" for n in range(1, 7))
    )
    after_sign, every_after = collections.Counter(), collections.Counter()
    before_sign, every_before = collections.Counter(), collections.Counter()
    for (a, b), times in edge_own.items():
        after_sign[a] += times
        before_sign[b] += times
    for (a, b), times in edge_every.items():
        every_after[a] += times
        every_before[b] += times
    print(
        "    the cut comes after the sign (alike): "
        + "  ".join(
            f"{sign} {times / size:.2f} ({every_after[sign] / size:.2f})" for sign, times in after_sign.most_common(10)
        )
    )
    print(
        "    the cut comes before the sign (alike): "
        + "  ".join(
            f"{sign} {times / size:.2f} ({every_before[sign] / size:.2f})"
            for sign, times in before_sign.most_common(10)
        )
    )
    base = held(rows, None)
    draws = DRAWS["counts"]
    print(
        f"    the count given the item: {base:.3f} bits left; what takes more off (bits, the same column dealt anew "
        "inside the item: mean, max; draws as good)"
    )
    by_item = collections.defaultdict(list)
    for at, row in enumerate(rows):
        by_item[row[0]].append(at)
    for label, column in (
        ("the piece before", 2),
        ("last sign of the word before", 3),
        ("first sign of the word", 4),
        ("the piece after", 5),
        ("place of the piece in the word", 6),
    ):
        gain = base - held(rows, column)
        null = []
        for _ in range(draws):
            values = [row[column] for row in rows]
            for spots in by_item.values():
                mixed = [values[at] for at in spots]
                random.shuffle(mixed)
                for at, value in zip(spots, mixed):
                    values[at] = value
            null.append(
                base - held([row[:column] + (value,) + row[column + 1 :] for row, value in zip(rows, values)], column)
            )
        print(
            f"      {label:<30} {gain:.3f}  ({sum(null) / len(null):.3f}, {max(null):.3f}; {sum(one >= gain for one in null)}/{draws})"
        )
    print("    the commonest items and where they are cut (n: times):")
    places = collections.defaultdict(collections.Counter)
    signs = {}
    for row in rows:
        places[row[0]][row[1]] += 1
        signs.setdefault(row[0], row[-1])
    for item, found in sorted(places.items(), key=lambda one: -sum(one[1].values()))[:12]:
        print(
            f"      {item:<10} "
            + "  ".join(
                f"{''.join(signs[item][:n])}|{''.join(signs[item][n:])} {times}" for n, times in sorted(found.items())
            )
        )


def item_cuts(which: str, marks: dict | None = None) -> dict[tuple[int, int], collections.Counter]:
    """
    For every item the places it is cut at (after the n-th sign) by pieces standing in it only; with `marks`, also
    the cuts by the p / f of the line (lines with only p, only f, both, none).
    """
    found = collections.defaultdict(collections.Counter)
    for line in lines_of(which):
        letters = {sign for word in line for sign in word if sign in "pf"}
        mark = "p" if letters == {"p"} else "f" if letters == {"f"} else "both" if letters else "none"
        for word in line:
            for piece in cut(word):
                where = located(piece)
                if where is None:
                    continue

                ring, index, a, b = where
                for place in {a, b} - {0, len(rings()[ring][index])}:
                    found[(ring, index)][place] += 1
                    if marks is not None:
                        marks[(ring, index, place)][mark] += 1
    return found


def count_quarters(texts: list[str]) -> None:
    """
    Is the place an item is cut at (after its n-th sign) told by the quarter or the ring the item lies in, and for
    items cut at several places, by p or f in the line (the half of the row the text shows)?
    """
    quarters = sources.wheel.geometry().quarters
    layout = layout_of()
    draws = DRAWS["count_quarters"]
    for which in texts:
        marks = collections.defaultdict(collections.Counter)
        cuts = item_cuts(which, marks)
        rows = [
            (ring, quarter_of(middle_of(ring, index, layout), quarters), found, "".join(item_signs(ring, index)), index)
            for (ring, index), found in cuts.items()
        ]
        print(f"\n===== {which}: {len(rows)} items cut, {sum(sum(row[2].values()) for row in rows)} cuts")
        for name, column in (("quarter", 1), ("ring", 0)):
            for level in ("items by their commonest cut", "cuts"):
                found = collections.Counter()
                for row in rows:
                    if level == "cuts":
                        for place, times in row[2].items():
                            found[(row[column], min(place, 4))] += times
                    else:
                        found[(row[column], min(row[2].most_common(1)[0][0], 4))] += 1
                print(f"  {name}, {level}: cut after the 1st / 2nd / 3rd / 4th+ sign")
                for key in sorted({key for key, _ in found}):
                    total = sum(found[(key, n)] for n in range(1, 5))
                    match = f"   match n = {name} number: {found[(key, key)] / total:.2f}" if name == "quarter" else ""
                    print(
                        f"    {name} {key}: "
                        + " / ".join(f"{found[(key, n)]:5d}" for n in range(1, 5))
                        + "   shares "
                        + " / ".join(f"{found[(key, n)] / total:.2f}" for n in range(1, 5))
                        + match
                    )
            own = sum(1 for row in rows if min(row[2].most_common(1)[0][0], 4) == row[column])
            values = [row[column] for row in rows]
            null = []
            for _ in range(draws):
                mixed = random.sample(values, len(values))
                null.append(sum(1 for row, value in zip(rows, mixed) if min(row[2].most_common(1)[0][0], 4) == value))
            print(
                f"    items whose commonest cut n equals their {name} number: {own} of {len(rows)}; {name}s dealt among "
                f"the items {sum(null) / len(null):.1f} ({min(null)}-{max(null)}), draws as good "
                f"{sum(one >= own for one in null)}/{draws}"
            )
        print("  items by quarter with their cuts:")
        for quarter in (1, 2, 3, 4):
            shown = sorted((row for row in rows if row[1] == quarter), key=lambda row: -sum(row[2].values()))[:9]
            print(
                f"    quarter {quarter}: "
                + ", ".join(
                    f"{row[3]}(r{row[0]}) " + "/".join(f"{place}:{times}" for place, times in sorted(row[2].items()))
                    for row in shown
                )
            )
        print("  items cut at several places: the cut by the lines' p / f (lines with only p | only f | both | none)")
        for ring, _, found, name, index in sorted(rows, key=lambda row: -sum(row[2].values())):
            if len([times for times in found.values() if times >= 15]) < 2:
                continue

            print(
                f"    {name}: "
                + "   ".join(
                    f"after {place}: "
                    + " | ".join(str(marks[(ring, index, place)][mark]) for mark in ("p", "f", "both", "none"))
                    for place, times in sorted(found.items())
                    if times >= 15
                )
            )


def purity(labels: list[int], tables: list[collections.Counter]) -> int:
    rows = collections.defaultdict(collections.Counter)
    for label, found in zip(labels, tables):
        rows[label].update(found)
    return sum(max(row.values()) for row in rows.values())


def count_purity(texts: list[str]) -> None:
    """
    Does the quarter an item lies in tell where it is cut? Purity: for every quarter the commonest count of signs
    before the cut, summed (any mapping quarter -> count, so nothing is picked after looking), against the quarters
    dealt anew among the items.
    """
    quarters = sources.wheel.geometry().quarters
    layout = layout_of()
    draws = DRAWS["count_purity"]
    for which in texts:
        cuts = item_cuts(which)
        keys = sorted(cuts)
        where = [quarter_of(middle_of(ring, index, layout), quarters) for ring, index in keys]
        print(
            f"\n===== {which}: {len(keys)} items, {sum(sum(found.values()) for found in cuts.values())} cuts; {draws} "
            "deals of the quarters among the items"
        )
        for strokes in (False, True):
            for side in ("left", "right"):
                by_cuts, by_items = [], []
                for key in keys:
                    found = collections.Counter()
                    for place, times in cuts[key].items():
                        found[signs_counted(key, place, side, strokes)] += times
                    by_cuts.append(found)
                    by_items.append(collections.Counter({found.most_common(1)[0][0]: 1}))
                print(f"  ch/sh as {'two strokes' if strokes else 'one sign'}, counted from the {side}:")
                for name, grouping in HALVES.items():
                    cells = []
                    for level, tables in (("items", by_items), ("cuts", by_cuts)):
                        own = purity([grouping[q] for q in where], tables)
                        null = [
                            purity([grouping[q] for q in random.sample(where, len(where))], tables)
                            for _ in range(draws)
                        ]
                        total = sum(sum(found.values()) for found in tables)
                        cells.append(
                            f"{level} {own}/{total} (dealt {sum(null) / len(null):.1f}, max {max(null)}; as good "
                            f"{sum(one >= own for one in null)}/{draws})"
                        )
                    print(f"    {name:<18} " + "   ".join(cells))
                if not strokes and side == "left":
                    rows = collections.defaultdict(collections.Counter)
                    for q, found in zip(where, by_items):
                        rows[q].update(found)
                    print(
                        "      items by quarter, commonest cut after 1/2/3/4/5+: "
                        + "   ".join(f"q{q}: " + "/".join(str(rows[q][n]) for n in range(1, 6)) for q in (1, 2, 3, 4))
                    )
        print("  items (ring, quarter, cuts counted from the left in signs):")
        for q in (1, 2, 3, 4):
            print(
                f"    q{q}: "
                + ", ".join(
                    f"{''.join(item_signs(*key))} "
                    + "/".join(f"{place}:{times}" for place, times in sorted(cuts[key].items()))
                    for key, quarter in zip(keys, where)
                    if quarter == q
                )
            )


def signs_counted(key: tuple[int, int], place: int, side: str, strokes: bool) -> int:
    """The signs before (left) or after (right) the cut, ch and sh as two strokes or one sign; 5 and more is 5."""
    signs = item_signs(*key)
    part = signs[:place] if side == "left" else signs[place:]
    return min(sum(2 if strokes and sign in ("ch", "sh") else 1 for sign in part), 5)


def fixed_seam(texts: list[str]) -> None:
    """
    One seam an item: every item of the wheel is a front and an end with one fixed seam between them. A word is an
    item, a front, an end, or a front (or item) followed by an end (or item).
    """
    every = [tuple(sign for sign, _, _ in item) for ring in RINGS for item in rings()[ring]]
    rules = {
        "after the 2nd sign": [2 if len(item) > 2 else None for item in every],
        "after the 3rd sign": [3 if len(item) > 3 else None for item in every],
        "after the 3rd, short items after the 2nd": [
            3 if len(item) > 3 else 2 if len(item) > 2 else None for item in every
        ],
        "before the last 2 signs": [len(item) - 2 if len(item) > 2 else None for item in every],
        "before the last 3 signs": [len(item) - 3 if len(item) > 3 else None for item in every],
        "in the middle (longer front)": [(len(item) + 1) // 2 if len(item) > 1 else None for item in every],
        "in the middle (longer end)": [len(item) // 2 if len(item) > 1 else None for item in every],
    }
    for which in texts:
        words = collections.Counter(word for line in lines_of(which) for word in line)
        shown = collections.defaultdict(collections.Counter)
        for word, times in words.items():
            for piece in cut(word):
                where = located(piece)
                if where is not None:
                    ring, index, a, b = where
                    item = item_signs(ring, index)
                    for place in {a, b} - {0, len(item)}:
                        shown[item][place] += times
        own = [shown[item].most_common(1)[0][0] if shown[item] else None for item in every]
        print(f"\n===== {which}: {sum(words.values())} words, {len(words)} kinds")
        for triple, draws in zip((False, True), SEAM_DRAWS):
            print(
                f"  a word is {'up to three parts (front, any part, end)' if triple else 'one or two parts (front + end)'}: "
                "share of words written (of kinds)"
            )
            null = []
            for _ in range(draws):
                seams = [random.randrange(1, len(item)) if len(item) > 1 else None for item in every]
                null.append(written(words, every, seams, triple)[0])
            print(f"    one seam an item at random: mean {sum(null) / len(null):.3f} ({min(null):.3f}-{max(null):.3f})")
            bare_items = written(words, every, [None] * len(every), triple)
            print(f"    no seam (whole items only): {bare_items[0]:.3f} ({bare_items[1]:.3f})")
            for name, seams in list(rules.items()) + [("the seam the text shows most (ceiling)", own)]:
                share, kinds, _ = written(words, every, seams, triple)
                print(
                    f"    {name:<42} {share:.3f} ({kinds:.3f})   random seams as good {sum(one >= share for one in null)}/{len(null)}"
                )
            if triple:
                _, _, missed = written(words, every, rules["after the 3rd, short items after the 2nd"], True)
                top = sorted(missed, key=lambda word: -words[word])[:40]
                print(
                    "    not written under 'after the 3rd, short after the 2nd', three parts: "
                    + ", ".join(f"{''.join(word)} {words[word]}" for word in top)
                )


def written(
    words: collections.Counter, every: list[Signs], seams: list[int | None], triple: bool
) -> tuple[float, float, list]:
    """The share of words (and of kinds) written as front + end of the items cut at their seams, and the rest."""
    fronts, ends = set(), set()
    for item, seam in zip(every, seams):
        fronts.add(item)
        ends.add(item)
        if seam:
            fronts.add(item[:seam])
            ends.add(item[seam:])
    single = fronts | ends
    done = collections.Counter()
    for word, times in words.items():
        good = word in single or any(word[:at] in fronts and word[at:] in ends for at in range(1, len(word)))
        if not good and triple:
            good = any(
                word[:a] in fronts and word[a:b] in single and word[b:] in ends
                for a in range(1, len(word))
                for b in range(a + 1, len(word))
            )
        if good:
            done[word] = times
    return (
        sum(done.values()) / sum(words.values()),
        len(done) / len(words),
        [word for word in words if word not in done],
    )


if __name__ == "__main__":
    main()
