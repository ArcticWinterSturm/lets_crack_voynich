"""
Where the mark pairs of rings 1 and 3 stand in the book, and whether two signs carry the pairs.

1. Every pair of marks, as written and turned round: how often the two signs open a word, close a word, stand
   inside a word, meet over a space (first closes a word, second opens the next), or are a word by themselves.
   Paragraph text of the whole book, raw EVA, f57v left out.
2. Hubs. In the groups of two or three marks one sign (o) stands in half of them and the hook (r and s, one shape
   on the wheel) in most of the rest. Counted: the groups that hold the commonest sign, and the groups that hold
   the commonest or the second commonest, with r and s as one sign. Null: the same marks dealt anew among the
   same places of the same groups.

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. python <this file>
"""

from __future__ import annotations

import signs
import random
import label_pages
from collections import Counter

DEALS = 20000
SEED = 20261010
HOOK = {"r": "R", "s": "R"}


def main() -> None:
    in_the_book()
    hubs()


def in_the_book() -> None:
    opens: Counter[tuple[str, str]] = Counter()
    closes: Counter[tuple[str, str]] = Counter()
    inside: Counter[tuple[str, str]] = Counter()
    seam: Counter[tuple[str, str]] = Counter()
    whole: Counter[tuple[str, str]] = Counter()
    words = 0
    for name, page in label_pages.read().items():
        if name == "f57v":
            continue

        for line in page.lines:
            if not line.kind.startswith("P"):
                continue

            for word in line.words:
                words += 1
                glyphs = list(word)
                if len(glyphs) == 2:
                    whole[(glyphs[0], glyphs[1])] += 1

                if len(glyphs) >= 2:
                    opens[(glyphs[0], glyphs[1])] += 1
                    closes[(glyphs[-2], glyphs[-1])] += 1

                for first, second in zip(glyphs[1:], glyphs[2:-1]):
                    inside[(first, second)] += 1

            for first, second in zip(line.words, line.words[1:]):
                if first and second:
                    seam[(first[-1], second[0])] += 1

    print(f"== 1. the mark pairs in the paragraph text of the book ({words} words) ==")
    print(f"{'pair':8s} {'opens':>6s} {'closes':>7s} {'inside':>7s} {'seam':>6s} {'a word':>7s}   | turned: {'opens':>6s} {'closes':>7s} {'inside':>7s} {'seam':>6s} {'a word':>7s}")
    seen = []
    for groups in (signs.RING3_GROUPS, signs.RING1_GROUPS):
        for group in groups:
            parts = [part for sign in group for part in (("a", "r") if sign == "ar" else (sign,))]
            for pair in zip(parts, parts[1:]):
                if pair in seen:
                    continue

                seen.append(pair)
                back = (pair[1], pair[0])
                print(f"{pair[0] + ' ' + pair[1]:8s} {opens[pair]:6d} {closes[pair]:7d} {inside[pair]:7d} {seam[pair]:6d} {whole[pair]:7d}   |         {opens[back]:6d} {closes[back]:7d} {inside[back]:7d} {seam[back]:6d} {whole[back]:7d}")


def hubs() -> None:
    print()
    print("== 2. two signs carry the pairs ==")
    rng = random.Random(SEED)
    groups = [[HOOK.get(sign, sign) for sign in spread(group)] for group in signs.RING3_GROUPS + signs.RING1_GROUPS]
    observed = carried(groups)
    print("groups with r and s as one sign R: " + " | ".join(" ".join(group) for group in groups))
    print(f"groups of two or more: {observed[2]}; with the commonest sign {observed[0]}; with the commonest or the second {observed[1]}; the two never in one group: {observed[3]}")
    marks = [sign for group in groups for sign in group]
    sizes = [len(group) for group in groups]
    first, both, apart = [], [], 0
    for _ in range(DEALS):
        rng.shuffle(marks)
        dealt, at = [], 0
        for size in sizes:
            dealt.append(marks[at : at + size])
            at += size

        found = carried(dealt)
        first.append(found[0])
        both.append(found[1])
        apart += found[1] >= observed[1] and found[3]

    print(f"marks dealt anew among the same groups: commonest sign in {sum(first) / DEALS:.2f} groups on average, at least {observed[0]} in {sum(f >= observed[0] for f in first) / DEALS:.4f}")
    print(f"   commonest or second in {sum(both) / DEALS:.2f} on average, at least {observed[1]} in {sum(b >= observed[1] for b in both) / DEALS:.4f}; at least {observed[1]} and never together in {apart / DEALS:.4f}")


def spread(group: list[str]) -> list[str]:
    return [part for sign in group for part in (("a", "r") if sign == "ar" else (sign,))]


def carried(groups: list[list[str]]) -> tuple[int, int, int, bool]:
    counts = Counter(sign for group in groups for sign in group)
    (top, _), (second, _) = counts.most_common(2)
    many = [group for group in groups if len(group) >= 2]
    with_top = sum(top in group for group in many)
    with_either = sum(top in group or second in group for group in many)
    never_together = not any(top in group and second in group for group in many)

    return with_top, with_either, len(many), never_together


if __name__ == "__main__":
    main()
