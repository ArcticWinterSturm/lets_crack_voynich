"""
Three looks at the mark pairs of rings 1 and 3 as a table 'this sign for that sign', checked on the wheel itself.

1. One position. If a pair "a b" says "a of ring 4 stands under b of the row", all pairs of a ring should hold at
   one turn of the inner disc. For every turn (0.25 degree steps) the pairs that hold within half a row cell are
   counted, in both orders (first sign on ring 4, or first sign on the row). Null: the single signs of ring 4
   dealt anew among their places and the 17 signs of the row dealt anew among the 17 places (same in all four
   copies); the best turn of every dealt wheel is taken the same way.
2. Order. Do the marks of ring 3, read from its start bar, follow the order of the single signs of ring 4 from
   its start bar (longest common subsequence)? Null: the marks of ring 3 in random order.
3. Does ring 4 bring the signs in the order of the row (rank correlation of first standings)? Null: random order.

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. python <this file>
"""

from __future__ import annotations

import signs
import numpy
import random

HALF_CELL = 2.65
STEP = 0.25
DEALS = 2000
SEED = 20261010
TURNS = numpy.arange(0, 360, STEP)


def main() -> None:
    rng = random.Random(SEED)
    row = [(cell["sign"].replace("169v", "169"), cell["middle"]) for cell in signs.row_cells()]
    row = [("f" if sign == "p" else sign, middle) for sign, middle in row]
    inner = [(item["text"], item["middle"]) for item in signs.ring4_items() if item["kind"] == "mark" or item["text"] in ("aiin", "ar")]
    one_position(row, inner, rng)
    order_of_ring3(rng)
    order_of_ring4(rng)


def one_position(row: list[tuple[str, float]], inner: list[tuple[str, float]], rng: random.Random) -> None:
    print("== 1. do the pairs name one position of the two discs? ==")
    pair_sets = {
        "ring 3": pairs_of(signs.RING3_GROUPS),
        "ring 1": pairs_of(signs.RING1_GROUPS),
        "rings 1 and 3": pairs_of(signs.RING3_GROUPS + signs.RING1_GROUPS),
    }
    for name, pairs in pair_sets.items():
        for order in ("first on ring 4 under second on row", "first on row over second on ring 4"):
            held, turn, which = best_turn(row, inner, pairs, order)
            usable = [pair for pair in pairs if usable_pair(row, inner, pair, order)]
            dealt = []
            for _ in range(DEALS):
                dealt_row, dealt_inner = dealt_wheel(row, inner, rng)
                dealt.append(best_turn(dealt_row, dealt_inner, pairs, order)[0])

            share = sum(score >= held for score in dealt) / DEALS
            print(f"{name}, {order}: {len(usable)} usable pairs of {len(pairs)}; best turn {turn:.2f} degrees clockwise holds {held}: {' '.join(a + '-' + b for a, b in which)}")
            print(f"    dealt wheels: mean best {sum(dealt) / DEALS:.2f}, at least {held} in {share:.3f}")


def pairs_of(groups: list[list[str]]) -> list[tuple[str, str]]:
    pairs = []
    for group in groups:
        for first, second in zip(group, group[1:]):
            if (first, second) not in pairs:
                pairs.append((first, second))

    return pairs


def usable_pair(row: list[tuple[str, float]], inner: list[tuple[str, float]], pair: tuple[str, str], order: str) -> bool:
    on_inner, on_row = (pair[0], pair[1]) if order.startswith("first on ring 4") else (pair[1], pair[0])

    return any(sign == on_inner for sign, _ in inner) and any(sign == on_row for sign, _ in row)


def best_turn(row: list[tuple[str, float]], inner: list[tuple[str, float]], pairs: list[tuple[str, str]], order: str) -> tuple[int, float, list[tuple[str, str]]]:
    holds = numpy.zeros((len(pairs), len(TURNS)), dtype=bool)
    for at, pair in enumerate(pairs):
        on_inner, on_row = (pair[0], pair[1]) if order.startswith("first on ring 4") else (pair[1], pair[0])
        for sign, below in inner:
            if sign != on_inner:
                continue

            for other, above in row:
                if other != on_row:
                    continue

                off = (below + TURNS - above + 180) % 360 - 180
                holds[at] |= numpy.abs(off) <= HALF_CELL

    counts = holds.sum(axis=0)
    best = int(counts.argmax())

    return int(counts[best]), float(TURNS[best]), [pair for at, pair in enumerate(pairs) if holds[at, best]]


def dealt_wheel(row: list[tuple[str, float]], inner: list[tuple[str, float]], rng: random.Random) -> tuple[list[tuple[str, float]], list[tuple[str, float]]]:
    order = signs.ROW[:]
    dealt = order[:]
    rng.shuffle(dealt)
    renamed = dict(zip(order, dealt))
    inner_signs = [sign for sign, _ in inner]
    rng.shuffle(inner_signs)

    return [(renamed[sign], middle) for sign, middle in row], [(sign, middle) for sign, (_, middle) in zip(inner_signs, inner)]


def order_of_ring3(rng: random.Random) -> None:
    print()
    print("== 2. do the marks of ring 3 follow the order of the single signs of ring 4? ==")
    inner = signs.RING4_SINGLES
    for name, marks in (("ring 3 marks", signs.RING3), ("ring 1 marks", signs.RING1), ("leaf column", signs.COLUMN)):
        length, common = lcs(marks, inner)
        dealt = []
        for _ in range(DEALS):
            mixed = marks[:]
            rng.shuffle(mixed)
            dealt.append(lcs(mixed, inner)[0])

        print(f"{name} ({len(marks)}) against ring 4 singles ({len(inner)}): longest common subsequence {length}: {' '.join(common)}")
        print(f"    same marks in random order: mean {sum(dealt) / DEALS:.2f}, at least {length} in {sum(score >= length for score in dealt) / DEALS:.3f}")


def lcs(first: list[str], second: list[str]) -> tuple[int, list[str]]:
    table = [[0] * (len(second) + 1) for _ in range(len(first) + 1)]
    for i, a in enumerate(first):
        for j, b in enumerate(second):
            table[i + 1][j + 1] = table[i][j] + 1 if a == b else max(table[i][j + 1], table[i + 1][j])

    common = []
    i, j = len(first), len(second)
    while i and j:
        if first[i - 1] == second[j - 1]:
            common.append(first[i - 1])
            i -= 1
            j -= 1
        elif table[i - 1][j] >= table[i][j - 1]:
            i -= 1
        else:
            j -= 1

    return table[-1][-1], common[::-1]


def order_of_ring4(rng: random.Random) -> None:
    print()
    print("== 3. does ring 4 bring the signs in the order of the row? ==")
    for name, sequence in (("ring 4 singles", signs.RING4_SINGLES), ("ring 3 marks", signs.RING3), ("ring 1 marks", signs.RING1), ("leaf column", signs.COLUMN)):
        first_seen = first_standings(sequence)
        observed = spearman(first_seen)
        dealt = []
        kept = []
        for _ in range(DEALS):
            mixed = first_seen[:]
            rng.shuffle(mixed)
            dealt.append(spearman(mixed))
            whole = sequence[:]
            rng.shuffle(whole)
            kept.append(spearman(first_standings(whole)))

        print(f"{name}: row places in order of first standing: {' '.join(map(str, first_seen))}")
        print(f"    rank correlation with the row order {observed:+.2f}; first standings in random order at least as high in {sum(score >= observed for score in dealt) / DEALS:.3f}")
        print(f"    the same row of signs shuffled with its repeats: mean {sum(kept) / DEALS:+.2f}, at least as high in {sum(score >= observed for score in kept) / DEALS:.3f}")


def first_standings(sequence: list[str]) -> list[int]:
    first_seen: list[int] = []
    for sign in sequence:
        place = signs.PLACE.get(sign)
        if place and place not in first_seen:
            first_seen.append(place)

    return first_seen


def spearman(places: list[int]) -> float:
    ranks = numpy.argsort(numpy.argsort(places))
    positions = numpy.arange(len(places))

    return float(numpy.corrcoef(ranks, positions)[0, 1])


if __name__ == "__main__":
    main()
