"""
How firm is 'each place has about fifteen settings' of the proposal 'A rest is a pair of places'?

The proposal counts, among rests of one unit (form 'clean', hands 1, 2 and 3, free forms NOT merged), the
different heads with their run of e that stand in at least 1 % of the rests (16) and the different tails (15).

Asked    1. The count under other thresholds (0.5 %, 1 %, 2 %), with the free forms merged the way the
            proposal's own table merges them, and over all units instead of rests of one unit.
         2. The same in every form of the corpus and for every hand.
         3. The other ways to make two places out of head, run and tail.
         4. Cuts that know nothing of the build: the rest cut after its first sign, after two signs, in the
            middle, before its last two signs, before its last sign. And the pattern itself on rests whose
            signs were put in shuffled order.
         5. The proposal's way to die on the form 'clean': the share of rests that need a head or a tail
            outside the two short lists, for the whole text, every hand and every page with at least FLOOR
            rests, with lists not merged and merged.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > settings_run.txt
"""

from __future__ import annotations

import lep
import random
import metrics
from collections import Counter

SEED = 20261010
SHARES = (0.005, 0.01, 0.02)
DISC = 17
FLOOR = 30
QUARTER = 0.25
HANDS = ("123", "1", "2", "3")
GROUPINGS = {
    "head": lambda unit: unit[0],
    "head with run": lambda unit: (unit[0], unit[1]),
    "run with tail": lambda unit: (unit[1], unit[2]),
    "tail": lambda unit: unit[2],
    "whole unit": lambda unit: unit,
}
CUTS = {
    "after the first sign": lambda rest: 1,
    "after two signs": lambda rest: min(2, len(rest) - 1),
    "in the middle": lambda rest: len(rest) // 2,
    "before the last two signs": lambda rest: max(1, len(rest) - 2),
    "before the last sign": lambda rest: len(rest) - 1,
}


def main() -> None:
    rng = random.Random(SEED)
    book = {(stack, hands): [(page, lep.rest_of(word)) for page, word in lep.book_words(hands, stack)] for stack in metrics.STACKS for hands in HANDS}
    clean = [rest for _, rest in book["clean", "123"]]

    print("########## 1. form 'clean', hands 1, 2 and 3: settings above a share of the units, by threshold, merging and which units are counted")
    print(f"   {'units counted':18} {'merged':6} {'piece':14} {'units':>6} {'differ':>6} {'>0.5%':>5} {'>1%':>4} {'>2%':>4} {'17 cover':>8} {'bits':>5} {'2^bits':>6}")
    for counted in ("rests of one unit", "all units"):
        for merge in (False, True):
            found = units_of(clean, merge, counted)
            for name, piece in GROUPINGS.items():
                print(f"   {counted:18} {'yes' if merge else 'no':6} {name:14} " + row(Counter(piece(unit) for unit in found)))

    print("\n########## 2. every form and hand: heads with run above 1 % / tails above 1 % (rests of one unit), not merged and merged")
    print(f"   {'form':9} " + " ".join(f"{'hands ' + hands + ' plain':>16} {'merged':>8}" for hands in HANDS))
    for stack in metrics.STACKS:
        cells = []
        for hands in HANDS:
            rests = [rest for _, rest in book[stack, hands]]
            for merge in (False, True):
                found = units_of(rests, merge, "rests of one unit")
                cells.append(f"{lep.above(Counter((head, run) for head, run, _ in found), 0.01)} / {lep.above(Counter(tail for _, _, tail in found), 0.01)}")
        print(f"   {stack:9} " + " ".join(f"{plain:>16} {together:>8}" for plain, together in zip(cells[::2], cells[1::2])))

    print("\n########## 3. and 4. two places made in other ways (form 'clean', hands 1, 2 and 3, not merged)")
    print(f"   {'two places':44} {'rests':>6} | {'first >1%':>9} {'bits':>5} | {'second >1%':>10} {'bits':>5} | shared bits")
    one = units_of(clean, False, "rests of one unit")
    for name, first, second in (("head with run | tail (the proposal)", "head with run", "tail"), ("head | run with tail", "head", "run with tail")):
        print(f"   {name:44} {len(one):6} | " + pair_row([(GROUPINGS[first](unit), GROUPINGS[second](unit)) for unit in one]))
    long_enough = [rest for rest in clean if len(rest) > 1]
    for name, place in CUTS.items():
        print(f"   {'cut ' + name:44} {len(long_enough):6} | " + pair_row([(rest[: place(rest)], rest[place(rest) :]) for rest in long_enough]))
    mixed = [tuple(rng.sample(rest, len(rest))) for rest in clean]
    for counted in ("rests of one unit", "all units"):
        found = units_of(mixed, False, counted)
        print(f"   {'signs shuffled, pattern, ' + counted:44} {len(found):6} | " + pair_row([((head, run), tail) for head, run, tail in found]))
    found = units_of(clean, False, "all units")
    print(f"   {'the proposal over all units':44} {len(found):6} | " + pair_row([((head, run), tail) for head, run, tail in found]))

    print(f"\n########## 5. form 'clean': rests that need a head with run or a tail outside the two short lists (pages with at least {FLOOR} rests)")
    for merge in (False, True):
        found = units_of(clean, merge, "rests of one unit")
        fronts, tails = Counter((head, run) for head, run, _ in found), Counter(tail for _, _, tail in found)
        plain_heads = Counter(head for head, _, _ in found)
        lists = {
            "above 1 %": (pieces_above(fronts, 0.01), pieces_above(tails, 0.01), True),
            "17 commonest": ({piece for piece, _ in fronts.most_common(DISC)}, {piece for piece, _ in tails.most_common(DISC)}, True),
            "17 heads without run, 17 tails": ({piece for piece, _ in plain_heads.most_common(DISC)}, {piece for piece, _ in tails.most_common(DISC)}, False),
        }
        for name, (some_heads, some_tails, with_run) in lists.items():
            print(f"   lists {name} ({len(some_heads)} and {len(some_tails)}), free forms {'merged' if merge else 'not merged'}")
            for hands in HANDS:
                by_page: dict[str, list] = {}
                for page, rest in book["clean", hands]:
                    by_page.setdefault(page, []).append(outside(rest, merge, some_heads, some_tails, with_run))
                everything = [value for values in by_page.values() for value in values]
                shares = [(sum(values) / len(values), page) for page, values in by_page.items() if len(values) >= FLOOR]
                print(f"      hands {hands:3}: {len(everything):6} rests, outside {sum(everything) / len(everything):5.1%}; pages above a quarter {sum(share > QUARTER for share, _ in shares):3} of {len(shares):3}; worst page {max(shares)[1]} {max(shares)[0]:.1%}")


def units_of(rests: list, merge: bool, counted: str) -> list:
    cut = [lep.units(lep.merged(rest) if merge else rest) for rest in rests]
    if counted == "rests of one unit":
        return [found[0] for found in cut if len(found) == 1 and found[0][0] != "?"]

    return [unit for found in cut for unit in found if unit[0] != "?"]


def row(seen: Counter) -> str:
    bits = lep.entropy(seen)
    return f"{sum(seen.values()):6} {len(seen):6} " + " ".join(f"{lep.above(seen, share):{width}}" for share, width in zip(SHARES, (5, 4, 4))) + f" {lep.cover(seen, DISC):8.1%} {bits:5.2f} {2**bits:6.1f}"


def pair_row(pairs: list[tuple]) -> str:
    first, second = Counter(one for one, _ in pairs), Counter(other for _, other in pairs)
    shared = lep.entropy(first) + lep.entropy(second) - lep.entropy(Counter(pairs))
    return f"{lep.above(first, 0.01):9} {lep.entropy(first):5.2f} | {lep.above(second, 0.01):10} {lep.entropy(second):5.2f} | {shared:.2f}"


def pieces_above(seen: Counter, share: float) -> set:
    total = sum(seen.values())
    return {piece for piece, times in seen.items() if times / total >= share}


def outside(rest: tuple, merge: bool, heads: set, tails: set, with_run: bool) -> bool:
    return any(((head, run) if with_run else head) not in heads or tail not in tails for head, run, tail in lep.units(lep.merged(rest) if merge else rest))


if __name__ == "__main__":
    main()
