"""
The step on his example, from the side of 'written twice': pdaiin and the lines f66r.50 and f66r.51, the opening
of ring 3 and line f86v5.7, word by word.

For every word   the letter before the paragraph (place), the start that is written and the start the seam table
                 gives in that place (rule; the table 'end + first' of dvoji_start, counted on the whole book
                 without the word's own line), the dress part by part with what the hand writes most often in
                 the same word (setting: habit of the hand), and what is left: the loose rest, with how many
                 times the book writes that rest and how many different written words it covers.
For every run    of three neighbouring rests of the line: in how many other lines the same row stands (level
                 strict and level loose), with up to SHOWN of the places as written.
The third place  f86v6.36 begins 'dairal daiin' and f86v6.40 begins 'daiin ar qotal'; ring 3 ends 'daiin aiin
                 otal daro' and 'dairal' stands outside the wheel. Counted against the null that keeps the seam
                 (DEALS deals of the words inside every page): lines of the book that begin with the row of
                 three rests 'N N kal' (level loose), pages that have one, and how often page f86v6 or any page
                 of sheet N1 gets one; and how often a line begins with the rest of dairal followed by an N.

Text      form clean; the wheel as the project reads it.
Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > dvoji_example_run.txt
"""

from __future__ import annotations

import random
from collections import Counter
from collections import defaultdict

import dvoji_base as base
from dvoji_parts import PARTS
from dvoji_count_runs import seam_shuffle

SHOWN = 4
DEALS = 200
SEED = 20261016
LINES = ("f57v.R3", "f66r.50", "f86v5.7", "f66r.51")
DRESS = ("e", "d", "kt", "pf", "bench", "n")


def main() -> None:
    lines = base.read("clean")
    units = [unit for line in lines for unit in line if unit is not None and not unit.mark]
    rests = Counter(base.key(unit.text, "loose") for unit in units)
    spellings = defaultdict(set)
    for unit in units:
        spellings[base.key(unit.text, "loose")].add(unit.text)
    ranks = {rest: at for at, (rest, _) in enumerate(rests.most_common(), 1)}
    seam = seam_table(lines)
    habits = habit_table(units)

    for where in LINES:
        line = next(line for line in lines if line[0] is not None and line[0].where == where)
        if where == "f57v.R3":
            line = line[:7]
        hand = line[0].hand
        print(f"\n########## {where} (hand {hand}): {' '.join(('[' + unit.text + ']') if unit.mark else unit.written for unit in line)}")
        before = "|"
        for unit in line:
            if unit.mark:
                before = base.glyphs(unit.text)[-1]
                print(f"   [{unit.text}]  a mark: read as the end of what stands before the next word")
                continue

            start, rest = base.cut(unit.text)
            given = seam.get((before, rest[0]))
            rule = f"after -{before} before {rest[0]}: table gives {given[0] or 'nothing'} ({given[1]:.0%} of {given[2]})" if given else f"after -{before} before {rest[0]}: no entry"
            fits = "" if not given else " fits" if (given[0] == start) else " DOES NOT FIT"
            dress = []
            for part in DRESS:
                found = PARTS[part](unit.text)
                if found is None:
                    continue

                usual = habits.get((part, hand, found[0]))
                dress.append(f"{part} {found[1]}" + (f" (hand {hand} writes {usual[0]} {usual[1]:.0%} of {usual[2]})" if usual else " (hand writes this word nowhere else)"))
            rest_key = base.key(unit.text, "loose")
            letter = f"letter {unit.letter} | " if unit.letter != "-" else ""
            print(f"   {unit.written:10} {letter}start {start or '-':2} | {rule}{fits}")
            print(f"              dress: {'; '.join(dress) or 'none'}")
            print(f"              left: {rest_key:10} written {rests[rest_key]:5} times in the book (rank {ranks[rest_key]}), in {len(spellings[rest_key])} different spellings")
            before = base.glyphs(unit.text)[-1]

        for level in ("strict", "loose"):
            print(f"   runs of three at level {level}:")
            places = rows_of(lines, level)
            words = [unit for unit in line if not unit.mark]
            for at in range(len(words) - 2):
                if any(unit.mark for unit in line[line.index(words[at]) : line.index(words[at + 2]) + 1]):
                    continue

                row = tuple(base.key(unit.text, level) for unit in words[at : at + 3])
                others = [found for found in places[row] if found[0].where != where]
                shown = "; ".join(f"{found[0].where} (hand {found[0].hand}) {' '.join(unit.written for unit in found)}" for found in others[:SHOWN])
                print(f"      {' '.join(row):28} in {len({found[0].where for found in others}):3} other lines{': ' + shown if others else ''}")

    third_place(lines)


def seam_table(lines: list[base.Line]) -> dict[tuple[str, str], tuple[str, float, int]]:
    """
    After this end, before this first glyph of the rest: the commonest start, its share and the number of pairs.
    """
    found = defaultdict(Counter)
    for line in lines:
        for at, unit in enumerate(line):
            if unit is None or unit.mark or at == 0 or line[at - 1] is None or line[at - 1].mark:
                continue

            start, rest = base.cut(unit.text)
            found[base.glyphs(line[at - 1].text)[-1], rest[0]][start] += 1
    return {key: (counts.most_common(1)[0][0], counts.most_common(1)[0][1] / sum(counts.values()), sum(counts.values())) for key, counts in found.items()}


def habit_table(units: list[base.Unit]) -> dict[tuple[str, str, str], tuple[str, float, int]]:
    found = defaultdict(Counter)
    for unit in units:
        for part in DRESS:
            cut_out = PARTS[part](unit.text)
            if cut_out is not None:
                found[part, unit.hand, cut_out[0]][cut_out[1]] += 1
    return {key: (counts.most_common(1)[0][0], counts.most_common(1)[0][1] / sum(counts.values()), sum(counts.values())) for key, counts in found.items()}


def rows_of(lines: list[base.Line], level: str) -> dict[tuple[str, ...], list[list[base.Unit]]]:
    out = defaultdict(list)
    for line in lines:
        for at in range(len(line) - 2):
            three = line[at : at + 3]
            if any(unit is None or unit.mark for unit in three):
                continue

            out[tuple(base.key(unit.text, level) for unit in three)].append(three)
    return out


def third_place(lines: list[base.Line]) -> None:
    print("\n########## the end of ring 3 on f86v6, against the null that keeps the seam")
    row = tuple(base.key(word, "loose") for word in ("daiin", "aiin", "otal"))
    pair = (base.key("dairal", "loose"), base.key("daiin", "loose"))
    real = opened(lines, row, pair)
    print(f"   row of three {' '.join(row)}: {real['places']} places in the book, {real['openers']} lines begin with it on {real['opener pages']} pages: {', '.join(real['where'])}")
    print(f"   pair {' '.join(pair)}: {real['pair places']} places, {real['pair openers']} lines begin with it: {', '.join(real['pair where'])}")
    rng = random.Random(SEED)
    counts = Counter()
    sums = Counter()
    for _ in range(DEALS):
        deal = opened(seam_shuffle(lines, rng), row, pair)
        sums["places"] += deal["places"]
        sums["openers"] += deal["openers"]
        sums["pair places"] += deal["pair places"]
        counts["a line of f86v6 begins with the row"] += "f86v6" in deal["opener page set"]
        counts["a line of a page of sheet N1 begins with the row"] += bool(deal["opener sheets"] & {"N1"})
        counts["a line of f86v5 or f86v6 begins with the row"] += bool(deal["opener page set"] & {"f86v5", "f86v6"})
        counts["some line of the book begins with the pair"] += deal["pair openers"] > 0
        counts["f86v6 has both: a line beginning with the row and a line beginning with the pair"] += "f86v6" in deal["opener page set"] and "f86v6" in deal["pair opener page set"]
    print(f"   null, {DEALS} deals: places of the row {sums['places'] / DEALS:.1f} a deal, lines beginning with it {sums['openers'] / DEALS:.1f}, places of the pair {sums['pair places'] / DEALS:.2f}")
    for name, times in counts.items():
        print(f"      {name}: {times} of {DEALS}")
    print(f"   real: f86v6 begins a line with the row: {'f86v6' in real['opener page set']}; with the pair: {'f86v6' in real['pair opener page set']}")


def opened(lines: list[base.Line], row: tuple[str, ...], pair: tuple[str, ...]) -> dict:
    out = {"places": 0, "openers": 0, "where": [], "opener page set": set(), "opener sheets": set(), "pair places": 0, "pair openers": 0, "pair where": [], "pair opener page set": set()}
    for line in lines:
        keys = [None if unit is None or unit.mark else base.key(unit.text, "loose") for unit in line]
        first = next((unit for unit in line if unit is not None), None)
        if first is None or first.page == "f57v":
            continue

        for at in range(len(keys) - 2):
            if tuple(keys[at : at + 3]) == row:
                out["places"] += 1
                if at == 0:
                    out["openers"] += 1
                    out["where"].append(first.where)
                    out["opener page set"].add(first.page)
                    out["opener sheets"].add(first.sheet)
        for at in range(len(keys) - 1):
            if tuple(keys[at : at + 2]) == pair:
                out["pair places"] += 1
                if at == 0:
                    out["pair openers"] += 1
                    out["pair where"].append(first.where)
                    out["pair opener page set"].add(first.page)
    out["opener pages"] = len(out["opener page set"])
    return out


if __name__ == "__main__":
    main()
