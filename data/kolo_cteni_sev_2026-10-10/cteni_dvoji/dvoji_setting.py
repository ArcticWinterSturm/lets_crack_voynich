"""
Is the hand a setting? A table 'hand A writes this where hand B writes that', built on half of the pairs of
writings and tried on the other half, on the three openings and between the wheel and leaf f66r.50.

Pairs     Two writings of the same word except the part (dvoji_parts.PARTS), one by hand A and one by hand B.
Built     On the pairs whose two writings both stand on pages with an even number in the order of the book. For
          every part and every value of it in hand A: the value hand B writes most often in the same word (every
          writing of hand B weighs one; an entry needs FLOOR of weight).
Tried     On the pairs whose two writings both stand on odd pages: the share of the writings of hand B that carry
          the value the table gives for the value of their partner in hand A. Beside it two rules without a
          table: 'copy' (hand B writes what hand A writes) and 'habit' (hand B writes its own commonest value of
          that part, whatever hand A writes; the commonest value is taken from the even pages).
          A setting in the sense of a renaming beats both. A habit of the hand beats only 'copy'.
Openings  The table 1 > 5 and 1 > 2, unchanged, on the first three words of ring 3 (hand 1) against f66r.50
          (hand 5) and f86v5.7 (hand 2), part by part, and 5 > 2 between the two pages.

Text      form clean; hands 1, 2, 3, 5.
Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > dvoji_setting_run.txt
"""

from __future__ import annotations

from collections import Counter
from collections import defaultdict

import dvoji_base as base
from dvoji_parts import PARTS

HANDS = "1235"
FLOOR = 5
SHOWN_PARTS = ("start", "e", "d", "dy", "kt", "pf", "bench", "n")
OPENINGS = {
    "wheel, ring 3 (hand 1)": ("1", "daiin otey ofchey"),
    "f66r.50 (hand 5)": ("5", "daiin oteedy opchedy"),
    "f86v5.7 (hand 2)": ("2", "daiin qoteedy opchey"),
}
COMPARED = (("wheel, ring 3 (hand 1)", "f66r.50 (hand 5)"), ("wheel, ring 3 (hand 1)", "f86v5.7 (hand 2)"), ("f66r.50 (hand 5)", "f86v5.7 (hand 2)"))

Groups = dict[str, dict[str, Counter]]


def main() -> None:
    lines = base.read("clean")
    units = [unit for line in lines for unit in line if unit is not None and not unit.mark and unit.hand in HANDS]
    order = {page: at for at, page in enumerate(dict.fromkeys(unit.page for line in lines for unit in line if unit is not None))}
    tables: dict[tuple[str, str, str], dict[str, tuple[str, float, float]]] = {}
    for part in SHOWN_PARTS:
        print(f"\n########## part {part}")
        halves = [grouped(units, part, order, parity) for parity in (0, 1)]
        for hand_a in HANDS:
            for hand_b in HANDS:
                if hand_a == hand_b:
                    continue

                table = built(halves[0], hand_a, hand_b)
                tables[part, hand_a, hand_b] = table
                habit = commonest(halves[0], hand_b)
                scores = tried(halves[1], hand_a, hand_b, table, habit)
                entries = ", ".join(f"{value_a} > {value_b} ({share:.0%} of {weight:.0f})" for value_a, (value_b, share, weight) in sorted(table.items(), key=lambda item: -item[1][2])[:6])
                if scores["weight"] < FLOOR:
                    continue

                print(f"  hand {hand_a} > hand {hand_b}: {entries}")
                print(f"      tried on {scores['weight']:.0f} writings of hand {hand_b} on odd pages: table {scores['table'] / scores['weight']:.1%}, copy {scores['copy'] / scores['weight']:.1%}, habit ({habit}) {scores['habit'] / scores['weight']:.1%}; entries that change the value: {sum(1 for value_a, (value_b, _, _) in table.items() if value_a != value_b)} of {len(table)}")

    print("\n########## the tables, unchanged, on the three openings")
    for name_a, name_b in COMPARED:
        hand_a, words_a = OPENINGS[name_a]
        hand_b, words_b = OPENINGS[name_b]
        print(f"\n  {name_a} > {name_b}")
        right = changed = changed_right = judged = 0
        for word_a, word_b in zip(words_a.split(), words_b.split()):
            for part in SHOWN_PARTS:
                found_a, found_b = PARTS[part](word_a), PARTS[part](word_b)
                if found_a is None or found_b is None:
                    continue

                value_a, value_b = found_a[1], found_b[1]
                entry = tables[part, hand_a, hand_b].get(value_a)
                given = entry[0] if entry else value_a
                judged += 1
                right += given == value_b
                changed += value_a != value_b
                changed_right += value_a != value_b and given == value_b
                print(f"      {word_a:8} > {word_b:8} {part:6} {value_a:5} written {value_b:5} table gives {given:5} {'ANO' if given == value_b else 'ne '}{'' if entry else ' (no entry: copied)'}")
        print(f"      right {right} of {judged}; of the {changed} parts that differ between the two writings the table gives {changed_right}; a table that copies everything gives {judged - changed} of {judged}")


def grouped(units: list[base.Unit], part: str, order: dict[str, int], parity: int) -> Groups:
    """
    hand > word except the part > values of the part, on the pages of one parity.
    """
    out: Groups = {hand: defaultdict(Counter) for hand in HANDS}
    for unit in units:
        if order[unit.page] % 2 != parity:
            continue

        found = PARTS[part](unit.text)
        if found is not None:
            out[unit.hand][found[0]][found[1]] += 1
    return out


def joint(groups: Groups, hand_a: str, hand_b: str) -> dict[str, Counter]:
    """
    For every value of hand A the values of hand B in the same words; every writing of hand B weighs one.
    """
    out: dict[str, Counter] = defaultdict(Counter)
    for word, values_b in groups[hand_b].items():
        values_a = groups[hand_a].get(word)
        if not values_a:
            continue

        total_a = sum(values_a.values())
        for value_a, times_a in values_a.items():
            for value_b, times_b in values_b.items():
                out[value_a][value_b] += times_b * times_a / total_a
    return out


def built(groups: Groups, hand_a: str, hand_b: str) -> dict[str, tuple[str, float, float]]:
    table = {}
    for value_a, values_b in joint(groups, hand_a, hand_b).items():
        weight = sum(values_b.values())
        if weight >= FLOOR:
            value_b, times = values_b.most_common(1)[0]
            table[value_a] = (value_b, times / weight, weight)
    return table


def commonest(groups: Groups, hand: str) -> str:
    counts = Counter()
    for values in groups[hand].values():
        counts.update(values)
    return counts.most_common(1)[0][0] if counts else "-"


def tried(groups: Groups, hand_a: str, hand_b: str, table: dict[str, tuple[str, float, float]], habit: str) -> dict[str, float]:
    scores = {"weight": 0.0, "table": 0.0, "copy": 0.0, "habit": 0.0}
    for value_a, values_b in joint(groups, hand_a, hand_b).items():
        given = table[value_a][0] if value_a in table else value_a
        for value_b, weight in values_b.items():
            scores["weight"] += weight
            scores["table"] += weight * (given == value_b)
            scores["copy"] += weight * (value_a == value_b)
            scores["habit"] += weight * (habit == value_b)
    return scores


if __name__ == "__main__":
    main()
