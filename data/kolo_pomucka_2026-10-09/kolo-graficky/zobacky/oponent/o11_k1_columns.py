"""
Opponent, K1: "at the same sign of the row the same kind of thing stands in three or four quarters". The four
columns the finder names, counted strictly (an item counts when its ink overlaps the ink of the sign of the
row), on the real rings and on rings with units and gaps dealt again; and the free search the finder did by
eye: over all seventeen places and a fixed list of kinds, how many columns (place, kind) have the kind in all
four quarters, and in three or more.
"""

from __future__ import annotations

import random
import o02_k1_nulls as nulls
import opp
import f66r_wheel_match as match

DEALS = 300
GALLOWS = ("k", "t", "p", "f")
FIRST_MARKS = {"o", "d", "l", "g", "f", "s", "y", "a", "r", "k", "sh", "v", "vs", "ar"}


def glyphs(text: str) -> tuple[str, ...]:
    return (text,) if text.isdigit() else match.glyphs(text)


def o_gallows(text: str) -> bool:
    found = glyphs(text)
    return len(found) >= 2 and found[0] == "o" and found[1] in GALLOWS


def has(pair: tuple[str, str]):
    return lambda text: any(glyphs(text)[index : index + 2] == pair for index in range(len(glyphs(text)) - 1))


def gallows_e(text: str) -> bool:
    found = glyphs(text)
    return any(found[index] in GALLOWS and found[index + 1] == "e" for index in range(len(found) - 1))


KINDS = {
    "o + gallows": o_gallows,
    "has ar": has(("a", "r")),
    "has al": has(("a", "l")),
    "gallows + e": gallows_e,
    "starts with d": lambda text: glyphs(text)[0] == "d" and len(glyphs(text)) > 1,
    "starts with s": lambda text: glyphs(text)[0] == "s" and len(glyphs(text)) > 1,
    "has aiin": lambda text: "aiin" in text,
    "a mark": lambda text: len(glyphs(text)) == 1 or text in ("vs", "vo", "yf"),
}


def over(items: list[nulls.Item], sign: nulls.Item) -> list[str]:
    """
    The items whose ink overlaps the ink of the sign of the row.
    """
    return [text for text, start, end in items if (start - sign[1]) % 360 <= (sign[2] - sign[1]) % 360 or (sign[1] - start) % 360 <= (end - start) % 360]


def quarters(items: list[nulls.Item], row: list[nulls.Item], places: tuple[int, ...], kind) -> int:
    return sum(1 for quarter in range(4) if any(kind(text) for place in places for text in over(items, row[quarter * 17 + place])))


def k_e_pair(items: list[nulls.Item], row: list[nulls.Item]) -> int:
    count = 0
    for quarter in range(4):
        here = [text for place in (15, 16) for text in over(items, row[quarter * 17 + place])]
        count += any(gallows_e(text) for text in here) or ("k" in here and any(glyphs(text)[0] == "e" for text in here))
    return count


def columns(items: list[nulls.Item], row: list[nulls.Item]) -> tuple[int, int]:
    full = three = 0
    for place in range(17):
        for kind in KINDS.values():
            count = quarters(items, row, (place,), kind)
            full += count == 4
            three += count >= 3
    return full, three


def shuffled(items: list[nulls.Item], rng: random.Random, marks: set[str]) -> list[nulls.Item]:
    saved = nulls.MARKS
    nulls.MARKS = marks
    try:
        return nulls.shuffled(items, rng)
    finally:
        nulls.MARKS = saved


def main() -> None:
    wheel = opp.wheel()
    row = [(item.text, item.start, item.end) for item in wheel.standing(opp.ROW)]
    first = [(item.text, item.start, item.end) for item in wheel.standing("prstenec1")]
    third = [(item.text, item.start, item.end) for item in wheel.standing("prstenec3")]
    named = {
        "ring 1 over 171: o + gallows": lambda ring1, ring3: quarters(ring1, row, (13,), lambda text: o_gallows(text) or text == "o"),
        "ring 1 over x: has ar, or the marks a, ar": lambda ring1, ring3: quarters(ring1, row, (5,), lambda text: has(("a", "r"))(text) or text == "a"),
        "ring 1 over x or k: the same": lambda ring1, ring3: quarters(ring1, row, (5, 6), lambda text: has(("a", "r"))(text) or text == "a"),
        "ring 3 under c or 172: gallows + e, or k and e-": lambda ring1, ring3: k_e_pair(ring3, row),
        "ring 3 under 169v: a mark": lambda ring1, ring3: quarters(ring3, row, (9,), KINDS["a mark"]),
    }
    rng = random.Random(57)
    deals = [(shuffled(first, rng, FIRST_MARKS), shuffled(third, rng, nulls.MARKS)) for _ in range(DEALS)]
    print("== the finder's columns, quarters of four (strictly: ink over ink)")
    for name, count in named.items():
        real = count(first, third)
        found = [count(ring1, ring3) for ring1, ring3 in deals]
        spread = {value: found.count(value) for value in sorted(set(found))}
        print(f"   {name}: real {real}; dealt rings {spread}; as many or more {sum(1 for value in found if value >= real)} of {DEALS}")

    print("\n== free search: columns (place of 17 x kind of 8) with the kind in all four quarters / in three or more")
    for name, items, marks in (("ring 1", first, FIRST_MARKS), ("ring 3", third, nulls.MARKS)):
        real = columns(items, row)
        found = [columns(shuffled(items, rng, marks), row) for _ in range(DEALS)]
        fulls = sorted(one[0] for one in found)
        threes = sorted(one[1] for one in found)
        print(f"   {name}: real {real[0]} full columns and {real[1]} with three or more; dealt rings: full median {fulls[len(fulls) // 2]} (5th to 95th percentile {fulls[len(fulls) // 20]} to {fulls[-len(fulls) // 20]}), three or more median {threes[len(threes) // 2]} ({threes[len(threes) // 20]} to {threes[-len(threes) // 20]}); rings with at least one full column {sum(1 for value in fulls if value >= 1)} of {DEALS}; as many full columns as real or more {sum(1 for value in fulls if value >= real[0])}, as many with three or more {sum(1 for value in threes if value >= real[1])}")
        best = [(place + 1, row[place][0], kind) for place in range(17) for kind, test in KINDS.items() if quarters(items, row, (place,), test) >= 3]
        print("      real columns with three or more: " + "; ".join(f"{place} {sign}: {kind} ({quarters(items, row, (place - 1,), KINDS[kind])})" for place, sign, kind in best))


if __name__ == "__main__":
    main()
