"""
The count the proposal 'lepidlo' gives as explained (words that carry the named start or rightly none) on texts
that cannot carry a tie between neighbouring words, and how far it moves with choices the proposal inherits.

Controls 1 the same lines with their words in shuffled order (SHUFFLES times): the tie to the word before is cut,
           every word keeps its own start and rest
         2 a rule that does not look at the word before at all: the commonest start for the first glyph of the
           rest (one line of the table for every first glyph), and the rule 'no start'
         3 a ring with its groups of marks dealt anew among the gaps between its words (DEALS times), and a ring
           with its words in shuffled order under the marks left in place
Choices  4 the same count on the leaf f66r with the table counted on other hands and on other forms of the text
Parts    the leaf f66r, f8r, f78r, f108v, and my own parts (f57r with f66v, the rest of hand 5, text of hand 4,
         f115r).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > controls_run.txt
"""

from __future__ import annotations

import own
import random
import claimed
import metrics
import statistics
import label_pages
from collections import Counter

SHUFFLES = 2000
DEALS = 5000
SEED = 20261010
PARTS = (("leaf f66r", ("f66r",)), ("f8r", ("f8r",)), ("f78r", ("f78r",)), ("f108v", ("f108v",)), ("f57r, f66v", ("f57r", "f66v")), ("hand 5: f41r f41v f48r f48v", ("f41r", "f41v", "f48r", "f48v")), ("hand 4, text", None), ("f115r", ("f115r",)))
HANDS = ("123", "1", "2", "3", "23")

Seen = tuple[str, str, str]


def main() -> None:
    rng = random.Random(SEED)
    table = own.seam_table()
    cells = lambda end, first: own.named_by_cells(table, end, first)
    column = column_rule(table)
    by_first = lambda end, first: column.get(first)
    no_start = lambda end, first: (own.NONE,)
    pages = label_pages.read()

    print("########## the rule that does not look at the word before: the commonest start for every first glyph of the rest")
    print("   " + "  ".join(f"{first}>{names[0]}" for first, names in column.items()))

    print(f"\n########## 1 and 2. words that carry the named start or rightly none, of the words checked; shuffled order {SHUFFLES} times")
    print(f"   {'part':28} | {'table':>12} | {'no start':>12} | {'first glyph only':>16} | {'shuffled order: mean, sd, most, times >= real':>46} | above shuffled")
    for name, chosen in PARTS:
        names = chosen or tuple(page for page in pages if pages[page].hand == "4")
        lines = [[seen(word) for word in ("".join(glyphs) for glyphs in line.words)] for page in names for line in pages[page].lines if line.kind.startswith("P") and line.words]
        real = count(cells, lines)
        dealt = [count(cells, [rng.sample(line, len(line)) for line in lines])[0] for _ in range(SHUFFLES)]
        mean = statistics.mean(dealt)
        print(f"   {name:28} | {told(real):>12} | {told(count(no_start, lines)):>12} | {told(count(by_first, lines)):>16} | {mean:8.1f} {statistics.pstdev(dealt):5.1f} {max(dealt):5} {sum(one >= real[0] for one in dealt):6} of {SHUFFLES:5}        | {real[0] - mean:+6.1f} ({(real[0] - mean) / real[1]:+.0%})")

    print("\n########## 3. the rings: marks dealt anew among the gaps, and words in shuffled order under the marks")
    for name, ring in (("ring 1", claimed.RING1), ("ring 3", claimed.RING3)):
        ring_controls(name, ring, cells, by_first, rng)

    print("\n########## 4. the leaf f66r under tables counted otherwise (the proposal: bucket form, hands 1, 2 and 3)")
    lines = [[seen("".join(glyphs)) for glyphs in line.words] for line in pages["f66r"].lines if line.kind.startswith("P") and line.words]
    for stack in metrics.STACKS:
        row = []
        for hands in HANDS:
            other = own.seam_table(hands, stack)
            row.append(f"hands {hands}: {told(count(lambda end, first: own.named_by_cells(other, end, first), lines))}")
        print(f"   {stack:9} " + "   ".join(row))


def column_rule(table: own.Table) -> dict[str, tuple[str, ...]]:
    by_first: dict[str, Counter] = {}
    for (_, first), starts in table.items():
        by_first.setdefault(first, Counter()).update(starts)
    return {first: (starts.most_common(1)[0][0],) for first, starts in sorted(by_first.items(), key=lambda item: -sum(item[1].values())) if sum(starts.values()) >= own.FLOOR}


def seen(written: str) -> Seen:
    """
    What the count needs of a written word: its start, the first glyph of its rest and its last glyph (the last
    two with free forms merged).
    """
    start, _, _ = own.shape(own.glyphs(written, False))
    merged = own.glyphs(written, True)
    return start, own.shape(merged)[1], merged[-1]


def count(namer, lines: list[list[Seen]]) -> tuple[int, int]:
    fit = checked = 0
    for line in lines:
        for before, word in zip(line, line[1:]):
            names = namer(before[2], word[1])
            if names is None:
                continue

            checked += 1
            fit += word[0] in names
    return fit, checked


def told(found: tuple[int, int]) -> str:
    return f"{found[0]} of {found[1]}" + (f" {found[0] / found[1]:.0%}" if found[1] else "")


def ring_controls(name: str, ring: str, cells, by_first, rng: random.Random) -> None:
    listed = [(token.strip("[]"), token.startswith("[")) for token in ring.split()]
    real = ring_count(cells, listed)
    print(f"\n   {name}: after a mark {real[0]} of {real[1]}, after a word {real[2]} of {real[3]}; by the first glyph only: after a mark {ring_count(by_first, listed)[0]} of {ring_count(by_first, listed)[1]}, after a word {ring_count(by_first, listed)[2]} of {ring_count(by_first, listed)[3]}")

    words = [item for item, is_mark in listed if not is_mark]
    groups, group = [], []
    for item, is_mark in listed:
        if is_mark:
            group.append(item)
        elif group:
            groups.append(group)
            group = []
    if group:
        groups.append(group)

    dealt = []
    for _ in range(DEALS):
        gaps = rng.sample(range(len(words)), len(groups))
        order = rng.sample(groups, len(groups))
        placed = dict(zip(gaps, order))
        again = []
        for place, word in enumerate(words):
            again += [(mark, True) for mark in placed.get(place, [])] + [(word, False)]
        dealt.append(ring_count(cells, again))
    print_ring_null("marks dealt anew among the gaps", real, dealt)

    slots = [place for place, (_, is_mark) in enumerate(listed) if not is_mark]
    dealt = []
    for _ in range(DEALS):
        again = list(listed)
        for slot, word in zip(slots, rng.sample(words, len(words))):
            again[slot] = (word, False)
        dealt.append(ring_count(cells, again))
    print_ring_null("words in shuffled order, marks in place", real, dealt)


def ring_count(namer, listed: list[tuple[str, bool]]) -> tuple[int, int, int, int]:
    """
    Words with the named start or rightly none after a mark (fit, checked) and after a word (fit, checked).
    """
    out = [0, 0, 0, 0]
    for place, (item, is_mark) in enumerate(listed):
        if is_mark or len(own.glyphs(item, False)) < 2:
            continue

        before, before_is_mark = listed[place - 1]
        start, first, _ = seen(item)
        names = namer(own.glyphs(before, True)[-1], first)
        if names is None:
            continue

        out[1 if before_is_mark else 3] += 1
        out[0 if before_is_mark else 2] += start in names
    return tuple(out)


def print_ring_null(name: str, real: tuple[int, int, int, int], dealt: list[tuple[int, int, int, int]]) -> None:
    share = lambda fit, checked: fit / checked if checked else 0.0
    gap = share(real[0], real[1]) - share(real[2], real[3])
    marks = [share(one[0], one[1]) for one in dealt]
    words = [share(one[2], one[3]) for one in dealt]
    all_fit = sum(1 for one in dealt if one[1] >= real[1] and one[0] == one[1])
    as_good = sum(1 for one in dealt if one[0] >= real[0])
    gaps = sum(1 for one in dealt if share(one[0], one[1]) - share(one[2], one[3]) >= gap)
    few_words = sum(1 for one in dealt if one[2] <= real[2])
    print(f"      {name}: after a mark mean share {statistics.mean(marks):.0%} (checked {statistics.mean(one[1] for one in dealt):.1f}), after a word {statistics.mean(words):.0%} (checked {statistics.mean(one[3] for one in dealt):.1f})")
    print(f"         deals with at least {real[0]} fits after a mark: {as_good} of {len(dealt)}; with every checked word after a mark fitting and at least {real[1]} checked: {all_fit}; with the gap mark - word at least the real {gap:+.0%}: {gaps}; with at most {real[2]} fits after a word: {few_words}")


if __name__ == "__main__":
    main()
