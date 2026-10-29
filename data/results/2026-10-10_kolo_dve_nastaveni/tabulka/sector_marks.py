"""
Do the two word rings carry the same marks in the same quarter? Both rings cut by count (cut N or B).
Counted: signs of the marks of ring3 that stand among the marks of ring1 in the same quarter.
Null: the marks of both rings dealt anew among their mark places (words stay).
"""

from __future__ import annotations

import random
import tab_common as tc

DRAWS = 5000
RNG = random.Random(31)


def signs_by_quarter(name: str, how: str, items: list[dict] | None = None) -> list[list[str]]:
    out = []
    for quarter in tc.cut(name, how, items):
        signs = []
        for item in quarter:
            if item is not None and item["kind"] == "mark":
                signs.extend("f" if glyph == "p" else glyph for glyph in tc.glyphs(item["text"]))
        out.append(signs)
    return out


def shared(outer: list[list[str]], inner: list[list[str]], turn: int) -> int:
    return sum(sign in outer[quarter] for quarter in range(4) for sign in inner[(quarter + turn) % 4])


def main() -> None:
    for how in ("N", "B"):
        outer, inner = signs_by_quarter("ring1", how), signs_by_quarter("ring3", how)
        print(f"cut {how}")
        for quarter in range(4):
            print(f"  quarter {quarter + 1}: ring1 marks {' '.join(outer[quarter])}  |  ring3 marks {' '.join(inner[quarter])}  |  of ring3 also in ring1: {' '.join(sign for sign in inner[quarter] if sign in outer[quarter]) or '-'}")
        real = {turn: shared(outer, inner, turn) for turn in range(4)}
        null = {turn: [] for turn in range(4)}
        null_best = []
        for _ in range(DRAWS):
            one = signs_by_quarter("ring1", how, tc.dealt("ring1", RNG))
            two = signs_by_quarter("ring3", how, tc.dealt("ring3", RNG))
            values = {turn: shared(one, two, turn) for turn in range(4)}
            for turn, value in values.items():
                null[turn].append(value)
            null_best.append(max(values.values()))
        total = sum(len(signs) for signs in inner)
        for turn in range(4):
            print(f"  ring3 turned by {turn} quarters: {real[turn]} of {total} signs shared; dealt mean {sum(null[turn]) / DRAWS:.2f}, share at least as many {tc.share(null[turn], real[turn]):.4f}")
        print(f"  best of the four turns of a dealt pair reaches {real[0]} in {tc.share(null_best, real[0]):.4f}")
        halves = sum(sign in outer[quarter] for quarter in (0, 1) for sign in inner[quarter])
        print(f"  first two quarters alone: {halves} of {sum(len(inner[quarter]) for quarter in (0, 1))}; last two: {real[0] - halves} of {sum(len(inner[quarter]) for quarter in (2, 3))}")


if __name__ == "__main__":
    main()
