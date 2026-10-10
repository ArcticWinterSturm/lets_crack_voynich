"""
Looks at the wheel as a table of buckets, each against the ring with its items dealt anew
(words among word places, marks among mark places). Nothing here uses the leaf except the last look.
"""

from __future__ import annotations

import math
import random
import itertools
import tab_common as tc

DRAWS = 2000
RNG = random.Random(57)


def columns(quarters: list[list[dict | None]]) -> list[list[dict | None]]:
    size = max(len(quarter) for quarter in quarters)
    return [[quarter[cell] if cell < len(quarter) else None for quarter in quarters] for cell in range(size)]


def held_count(quarters, a: int, b: int) -> int:
    """
    Cells where the item of quarter a stands, glyph after glyph, inside the item of quarter b.
    """
    return sum(1 for left, right in zip(quarters[a], quarters[b]) if left is not None and right is not None and tc.held(left["text"], right["text"]))


def look_held() -> None:
    print("LOOK 1. A quarter holds the item of another quarter cell by cell (folded glyphs in order, equal items count).")
    pairs = [(a, b) for a in range(4) for b in range(4) if a != b]
    for name in tc.RING_NAMES:
        real = {(how, a, b): held_count(tc.cut(name, how), a, b) for how in ("N", "B") for a, b in pairs}
        null_all = []
        null_named = {key: [] for key in real}
        for _ in range(DRAWS):
            items = tc.dealt(name, RNG)
            values = {(how, a, b): held_count(tc.cut(name, how, items), a, b) for how in ("N", "B") for a, b in pairs}
            null_all.append(max(values.values()))
            for key, value in values.items():
                null_named[key].append(value)
        best = max(real, key=real.get)
        print(f"  {name}: best pair cut {best[0]} Q{best[1] + 1} inside Q{best[2] + 1}: {real[best]} cells; a dealt ring reaches that in this very pair in {tc.share(null_named[best], real[best]):.3f}, in its best of 24 pairs in {tc.share(null_all, real[best]):.3f}")
        table = "    all pairs (cut, a>b: cells): " + ", ".join(f"{how}{a + 1}>{b + 1}:{value}" for (how, a, b), value in sorted(real.items()) if value >= 2)
        print(table)
    quarters = tc.cut("ring4", "N")
    print("    ring4 cut N, Q3 inside Q4, cell by cell: " + ", ".join(f"{left['text']}>{right['text']}{'*' if tc.held(left['text'], right['text']) else ''}" for left, right in zip(quarters[2], quarters[3])))
    print()


def shared_columns(quarters) -> int:
    count = 0
    for column in columns(quarters):
        present = [item for item in column if item is not None]
        if len(present) < 3:
            continue
        common = set(tc.folded(present[0]["text"]))
        for item in present[1:]:
            common &= set(tc.folded(item["text"]))
        count += bool(common)
    return count


def look_shared() -> None:
    print("LOOK 2. Cells whose items in all quarters share one glyph (ring3 cut N, cell 4: o, aros, vo, otal).")
    for name in tc.RING_NAMES:
        for how in ("N", "B"):
            real = shared_columns(tc.cut(name, how))
            null = [shared_columns(tc.cut(name, how, tc.dealt(name, RNG))) for _ in range(DRAWS)]
            print(f"  {name} cut {how}: {real} cells of {tc.CELLS[name]}; dealt ring mean {sum(null) / len(null):.2f}, at least as many in {tc.share(null, real):.3f}")
    print()


def power(flags: list[int], cycles: int) -> float:
    count = len(flags)
    re = sum(flag * math.cos(2 * math.pi * cycles * at / count) for at, flag in enumerate(flags))
    im = sum(flag * math.sin(2 * math.pi * cycles * at / count) for at, flag in enumerate(flags))
    return (re * re + im * im) / count


def pure_columns(kinds: list[str], size: int, gap_after: int | None) -> int:
    """
    Kinds laid into rows of 'size' with one empty cell put after item 'gap_after' (None: no empty cell, -1: before the first).
    Returns the number of same-kind pairs standing in the same cell of two quarters.
    """
    laid: list[str | None] = list(kinds)
    if gap_after is not None:
        laid.insert(gap_after + 1, None)
    agree = 0
    for cell in range(size):
        column = [laid[at] for at in range(cell, len(laid), size)]
        column = [kind for kind in column if kind is not None]
        agree += sum(1 for a, b in itertools.combinations(column, 2) if a == b)
    return agree


def look_kinds() -> None:
    print("LOOK 3. Is the pattern of words and marks around a ring four-fold? Power of the mark pattern at k cycles per ring, and same-kind pairs in the same cell.")
    for name in tc.RING_NAMES:
        kinds = [item["kind"] for item in tc.ring(name)]
        flags = [int(kind == "mark") for kind in kinds]
        size = tc.CELLS[name]
        spectrum = {cycles: power(flags, cycles) for cycles in range(1, 9)}
        null_four, null_top, null_gap, null_n, null_b = [], [], [], [], []
        real_n = pure_columns(kinds, size, None)
        real_b = pure_columns(kinds, size, -1)
        gaps = {gap: pure_columns(kinds, size, gap) for gap in range(-1, len(kinds))}
        best_gap = max(gaps, key=gaps.get)
        for _ in range(DRAWS):
            shuffled = kinds[:]
            RNG.shuffle(shuffled)
            shuffled_flags = [int(kind == "mark") for kind in shuffled]
            null_four.append(power(shuffled_flags, 4))
            null_top.append(max(power(shuffled_flags, cycles) for cycles in range(2, 9)))
            null_n.append(pure_columns(shuffled, size, None))
            null_b.append(pure_columns(shuffled, size, -1))
            null_gap.append(max(pure_columns(shuffled, size, gap) for gap in range(-1, len(kinds))))
        print(f"  {name}: " + "".join("M" if flag else "w" for flag in flags))
        print("    power by cycles: " + "  ".join(f"k{cycles}:{value:.2f}" for cycles, value in spectrum.items()))
        print(f"    k=4: {spectrum[4]:.2f}; shuffled kinds reach it in {tc.share(null_four, spectrum[4]):.3f}; any k of 2..8 reaches it in {tc.share(null_top, spectrum[4]):.3f}")
        print(f"    same-kind pairs in a cell: cut N {real_n} (share {tc.share(null_n, real_n):.3f}), cut B {real_b} (share {tc.share(null_b, real_b):.3f}); best place of the one empty cell: after item {best_gap} ({tc.ring(name)[best_gap]['text'] if best_gap >= 0 else 'start bar'}) with {gaps[best_gap]} (best-of-places share {tc.share(null_gap, gaps[best_gap]):.3f})")
        ranked = sorted(gaps.items(), key=lambda pair: -pair[1])[:6]
        print("    empty cell after item: " + ", ".join(f"{gap}:{value}" for gap, value in ranked))
    print()


def cell_likeness(quarters, floor: float) -> tuple[float, int]:
    total, pairs, strong = 0.0, 0, 0
    for column in columns(quarters):
        words = [item for item in column if item is not None and item["kind"] == "word"]
        for left, right in itertools.combinations(words, 2):
            value = tc.likeness(left["text"], right["text"])
            total += value
            pairs += 1
            strong += value >= floor
    return (total / pairs if pairs else 0.0), strong


def look_cells() -> None:
    print("LOOK 4. Are words in the same cell of two quarters alike? Mean likeness of such pairs and pairs at least 0.8 alike (ring1 cut B cell 0: okey, otey).")
    for name in ("ring1", "ring3"):
        for how in ("N", "B"):
            mean, strong = cell_likeness(tc.cut(name, how), 0.8)
            null_mean, null_strong = [], []
            for _ in range(DRAWS):
                value, count = cell_likeness(tc.cut(name, how, tc.dealt(name, RNG)), 0.8)
                null_mean.append(value)
                null_strong.append(count)
            print(f"  {name} cut {how}: mean {mean:.3f} (dealt {sum(null_mean) / DRAWS:.3f}, share {tc.share(null_mean, mean):.3f}); strong pairs {strong} (dealt {sum(null_strong) / DRAWS:.2f}, share {tc.share(null_strong, strong):.3f})")
    items = tc.ring("ring1")
    words = [item for item in items if item["kind"] == "word"]
    print("  ring1, pairs of words at least 0.8 alike and how many items apart they stand:")
    for left, right in itertools.combinations(words, 2):
        if tc.likeness(left["text"], right["text"]) >= 0.8:
            print(f"    {left['text']}({left['index']}) {right['text']}({right['index']}) apart {right['index'] - left['index']}")
    print()


def overlap_likeness(outer, inner, turn: int, floor: float) -> tuple[float, int]:
    """
    Quarter q of the outer ring over quarter q+turn of the inner ring, cells laid by proportion; words only.
    """
    total, pairs, strong = 0.0, 0, 0
    for quarter in range(4):
        above = outer[quarter]
        below = inner[(quarter + turn) % 4]
        for a, left in enumerate(above):
            for b, right in enumerate(below):
                if left is None or right is None or left["kind"] != "word" or right["kind"] != "word":
                    continue
                if max(a / len(above), b / len(below)) < min((a + 1) / len(above), (b + 1) / len(below)) - 1e-9:
                    value = tc.likeness(left["text"], right["text"])
                    total += value
                    pairs += 1
                    strong += value >= floor
    return (total / pairs if pairs else 0.0), strong


def look_rings() -> None:
    print("LOOK 5. Ring1 over ring3 in the table: quarter over quarter, the inner wheel turned by 0..3 quarters, cells by proportion; words that overlap.")
    real = {}
    for how in ("N", "B"):
        for turn in range(4):
            real[(how, turn)] = overlap_likeness(tc.cut("ring1", how), tc.cut("ring3", how), turn, 0.7)
    null_best_mean, null_best_strong = [], []
    for _ in range(DRAWS // 2):
        ring1, ring3 = tc.dealt("ring1", RNG), tc.dealt("ring3", RNG)
        values = [overlap_likeness(tc.cut("ring1", how, ring1), tc.cut("ring3", how, ring3), turn, 0.7) for how in ("N", "B") for turn in range(4)]
        null_best_mean.append(max(value[0] for value in values))
        null_best_strong.append(max(value[1] for value in values))
    for (how, turn), (mean, strong) in real.items():
        print(f"  cut {how} turn {turn}: mean {mean:.3f}, pairs at least 0.7 alike {strong}")
    top_mean = max(value[0] for value in real.values())
    top_strong = max(value[1] for value in real.values())
    print(f"  best mean {top_mean:.3f}: dealt rings reach it in their best of 8 in {tc.share(null_best_mean, top_mean):.3f}; best strong {top_strong}: {tc.share(null_best_strong, top_strong):.3f}")
    print()


def own_place(name: str, how: str, items=None, slack: float = 0.0) -> int:
    """
    Marks that are signs of the row and stand in the cell that lies under their own place of the row.
    """
    count = 0
    for quarter in tc.cut(name, how, items):
        size = len(quarter)
        for cell, item in enumerate(quarter):
            if item is None or item["kind"] != "mark":
                continue
            for glyph in tc.glyphs(item["text"]):
                sign = "f" if glyph == "p" else glyph
                if sign in tc.ROW_SIGNS:
                    at = (tc.ROW_SIGNS.index(sign) + 0.5) / 17 * size
                    count += cell - slack <= at < cell + 1 + slack
    return count


def look_own_place() -> None:
    print("LOOK 6. Marks standing in the cell under their own sign of the row (quarter of n cells laid under the 17 places).")
    for name in tc.RING_NAMES:
        for how in ("N", "B"):
            real = own_place(name, how)
            null = [own_place(name, how, tc.dealt(name, RNG)) for _ in range(DRAWS)]
            print(f"  {name} cut {how}: {real} marks; dealt mean {sum(null) / DRAWS:.2f}, share {tc.share(null, real):.3f}")
    print()


def look_sign_column() -> None:
    print("LOOK 7. The column of signs on the leaf against the order of the row (project reading, all 15 blocks).")
    blocks = [[line["sign"] for line in block["lines"]] for block in tc.PACK["leaf_project"]]
    place = {sign: at for at, sign in enumerate(tc.ROW_SIGNS)}
    place.update({"169": place["169v"], "p": place["f"]})

    def measure(groups: list[list[str]]) -> tuple[int, int, int, int]:
        ahead, pairs, next_place, odd = 0, 0, 0, 0
        for group in groups:
            for first, second in zip(group, group[1:]):
                if first in place and second in place and first != second:
                    step = (place[second] - place[first]) % 17
                    pairs += 1
                    ahead += 1 <= step <= 8
                    next_place += step == 1
                    odd += step in (1, 3, 5, 7)
        return ahead, pairs, next_place, odd

    ahead, pairs, next_place, odd = measure(blocks)
    flat = [sign for group in blocks for sign in group]
    null_ahead, null_next, null_odd = [], [], []
    for _ in range(DRAWS * 2):
        shuffled = flat[:]
        RNG.shuffle(shuffled)
        groups, at = [], 0
        for group in blocks:
            groups.append(shuffled[at:at + len(group)])
            at += len(group)
        a, p, n, o = measure(groups)
        null_ahead.append(a / p if p else 0)
        null_next.append(n)
        null_odd.append(o / p if p else 0)
    print("  signs by block: " + " | ".join(" ".join(group) for group in blocks))
    steps = []
    for group in blocks:
        for first, second in zip(group, group[1:]):
            if first in place and second in place:
                steps.append(f"{first}>{second}:{(place[second] - place[first]) % 17}")
    print("  steps along the row inside a block (places clockwise, mod 17): " + ", ".join(steps))
    print(f"  second sign 1..8 places ahead of the first: {ahead} of {pairs}; signs dealt anew among the lines reach that share in {tc.share(null_ahead, ahead / pairs):.3f}")
    print(f"  second sign exactly the next place: {next_place}; dealt reach that in {tc.share(null_next, next_place):.3f}")
    print(f"  step 1, 3, 5 or 7: {odd} of {pairs}; dealt reach that share in {tc.share(null_odd, odd / pairs):.3f}")
    print()


def main() -> None:
    look_held()
    look_shared()
    look_kinds()
    look_cells()
    look_rings()
    look_own_place()
    look_sign_column()


if __name__ == "__main__":
    main()
