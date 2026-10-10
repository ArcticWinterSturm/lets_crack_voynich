"""
Is a mark group two signs that meet across a word boundary (the proposal: a join) or two neighbouring signs
of one word?

For every different pair of the fifteen groups, in the order written and in the other order: how often the
two signs stand next to each other inside a word, and how often as last sign of a word and first sign of
the next word of the line (both words of two signs or more), each with its lift over what the frequencies of
the two places give. Paragraph text of hand 1 (which wrote the wheel) and of the whole book, in all six
forms of the corpus (metrics.STACKS; the table of pairs is printed for the text as written and for the
bucket form, the summary line for all); t counts as k and p as f, nothing else is merged; v is no sign of
the text, so groups with v cannot be looked up. The triple d o l is taken as d o and o l.

Also: where in the group the sign of the set o / r / s stands, which says how many groups the reading
"the set sign, then the sign that follows it across a word boundary" has to read against the order written.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import sys
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))

import corpus
from marks import HUB
from marks import PACK
from marks import counted
from marks import members
from metrics import STACKS
from marks import mark_groups

FOLD = {"t": "k", "p": "f"}
OVER = 1.5
ENOUGH = 5


def main() -> None:
    groups = counted(mark_groups(PACK["ring1"])) + counted(mark_groups(PACK["ring3"]))
    place_of_set_sign(groups)
    pairs = []
    for group in groups:
        for pair in zip(group, group[1:]):
            if pair not in pairs:
                pairs.append(pair)

    for form, layers in STACKS.items():
        for hands, name in (("1", "hand 1"), (None, "whole book")):
            report(f"{form}, {name}", corpus.lines(layers, kind="P", hands=hands), pairs, form in ("written", "bucket"))


def report(name: str, lines: list[list[tuple[str, ...]]], pairs: list[tuple[str, str]], whole_table: bool) -> None:
    inside, across = neighbours(lines)
    print(f"\n{name}: {sum(inside.values())} neighbours inside words, {sum(across.values())} joins across a word boundary")
    if whole_table:
        print("  pair   | inside a word: written order, other order | across a boundary: written order, other order")

    tally: Counter = Counter()
    for first, second in pairs:
        if "v" in (first, second):
            continue

        cells = [look(inside, first, second), look(inside, second, first), look(across, first, second), look(across, second, first)]
        if whole_table:
            print(f"  {first} {second:4s} | {shown(cells[0])}, {shown(cells[1])} | {shown(cells[2])}, {shown(cells[3])}")

        for key, cell in zip(("inside, written", "inside, other", "across, written", "across, other"), cells):
            tally[key] += is_over(cell)

        tally["pairs"] += 1
        tally["across only when turned"] += is_over(cells[3]) and not is_over(cells[2])
        tally["neither order across"] += not is_over(cells[3]) and not is_over(cells[2])

    print(f"  of {tally['pairs']} pairs without v, at least {ENOUGH} times and {OVER} times over chance: inside a word in the written order {tally['inside, written']}, in the other order {tally['inside, other']}; across a boundary in the written order {tally['across, written']}, only when turned {tally['across only when turned']}, in neither order {tally['neither order across']}")


def place_of_set_sign(groups: list[list[str]]) -> None:
    first = [g for g in groups if members(g, HUB) == 1 and g[0] in HUB]
    last = [g for g in groups if members(g, HUB) == 1 and g[-1] in HUB]
    middle = [g for g in groups if members(g, HUB) == 1 and g[0] not in HUB and g[-1] not in HUB]
    print(f"the sign of the set stands first in {len(first)} groups ({' | '.join(' '.join(g) for g in first)}), last in {len(last)} ({' | '.join(' '.join(g) for g in last)}), in the middle in {len(middle)} ({' | '.join(' '.join(g) for g in middle)})")


def neighbours(lines: list[list[tuple[str, ...]]]) -> tuple[Counter, Counter]:
    """
    Counts of sign pairs in the text.

    Args:
        lines: Lines of words, a word a tuple of signs.

    Returns:
        Neighbouring signs inside a word, and last sign of a word with the first sign of the next word.
    """
    inside: Counter = Counter()
    across: Counter = Counter()
    for line in lines:
        words = [[FOLD.get(g, g) for g in word] for word in line]
        for word in words:
            inside.update(zip(word, word[1:]))

        across.update((before[-1], after[0]) for before, after in zip(words, words[1:]) if len(before) >= 2 and len(after) >= 2)

    return inside, across


def look(counts: Counter, first: str, second: str) -> tuple[int, float]:
    total = sum(counts.values())
    as_first = sum(n for (a, _), n in counts.items() if a == first)
    as_second = sum(n for (_, b), n in counts.items() if b == second)
    found = counts[(first, second)]
    if not as_first or not as_second:
        return found, 0.0

    return found, found * total / (as_first * as_second)


def shown(cell: tuple[int, float]) -> str:
    return f"{cell[0]:5d} x{cell[1]:4.1f}"


def is_over(cell: tuple[int, float]) -> bool:
    return cell[0] >= ENOUGH and cell[1] >= OVER


if __name__ == "__main__":
    main()
