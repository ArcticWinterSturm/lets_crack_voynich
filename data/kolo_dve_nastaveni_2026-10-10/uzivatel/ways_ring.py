"""
Two ways of working through the word rings.

J  'both lines copy the same stretch':
   1. find the stretch of ring 3 or ring 1 (any start, clockwise or counter-clockwise, 1.7 times the
      line long) that the first line of the pair follows best;
   2. lay the second line against the same stretch;
   3. score = the alignment score of the second line (pairs in order, a pair counts likeness - 0.5,
      or rarity - 1.0 in the second variant).
   Null a: the words of the second line shuffled. Null c: the words of both rings dealt anew, steps 1-3 again.

K  'the word wears the row sign that stands over its item of ring 3' (after o d -> okeeod), block rary only:
   1. o of ring 4 under the sign of the line (as way A);
   2. the items of ring 3 from the start bar, a pair of marks as one item: daiin otey ofchey shes [o d]
      okeeod [l o] lkeeol dkedar, one per word of the line;
   3. read the row sign over the middle of the item;
   4. hit when the word of the line begins or ends with that sign (f = p).
   Null: the two turns drawn at random (every degree, or every cell); null b: two other signs of the row.

Run: python3 ways_ring.py [draws]
"""

from __future__ import annotations

import sys
import random
from common import PACK, all_blocks, glyphs, DESIGN
from wheel import Wheel, PLACE, ROW_ORDER, MIDDLE, CELLS, ROW_AT
from ways import paired, line_words, turn_for
from likeness import Rarity, plain

SPAN = 1.7
RINGS = ("ring1", "ring3")


def aligned(table: list[list[float]], order: list[int]) -> float:
    rows, columns = len(table), len(order)
    previous = [0.0] * (columns + 1)
    for row in range(1, rows + 1):
        current = [0.0] * (columns + 1)
        gain_row = table[row - 1]
        for column in range(1, columns + 1):
            top = previous[column] if previous[column] > current[column - 1] else current[column - 1]
            gain = gain_row[order[column - 1]]
            if gain > 0 and previous[column - 1] + gain > top:
                top = previous[column - 1] + gain
            current[column] = top
        previous = current
    return previous[columns]


class Stretches:
    def __init__(self, measure: str) -> None:
        self.measure = measure
        self.rarity = Rarity() if measure == "rarity" else None
        self.words = {name: [item["text"] for item in PACK[name] if item["kind"] == "word"] for name in RINGS}
        self.tables: dict[tuple[str, ...], dict[str, list[list[float]]]] = {}

    def table(self, line: tuple[str, ...]) -> dict[str, list[list[float]]]:
        if line not in self.tables:
            if self.measure == "rarity":
                self.tables[line] = {name: [[max(0.0, self.rarity.of(word, item) - 1.0) for item in self.words[name]] for word in line] for name in RINGS}
            else:
                self.tables[line] = {name: [[max(0.0, plain(word, item) - 0.5) for item in self.words[name]] for word in line] for name in RINGS}
        return self.tables[line]

    def best(self, line: tuple[str, ...], orders: dict[str, list[int]]) -> tuple[float, str, list[int]]:
        table = self.table(line)
        top = (-1.0, "", [])
        length = int(len(line) * SPAN) + 1
        for name in RINGS:
            order = orders[name]
            count = len(order)
            for direction in (1, -1):
                for start in range(count):
                    stretch = [order[(start + direction * at) % count] for at in range(min(length, count))]
                    score = aligned(table[name], stretch)
                    if score > top[0]:
                        top = (score, name, stretch)
        return top

    def score(self, first: tuple[str, ...], second: tuple[str, ...], orders: dict[str, list[int]]) -> float:
        _, name, stretch = self.best(first, orders)
        return aligned(self.table(second)[name], stretch)


def way_j(blocks: list[dict], measure: str, draws: int, seed: int) -> dict:
    stretches = Stretches(measure)
    identity = {name: list(range(len(stretches.words[name]))) for name in RINGS}
    pairs = []
    for block in blocks:
        lines = [tuple(word for _, word in line_words(line)) for line in block["lines"]]
        pairs.extend((block["word"], lines[one], lines[other]) for one in range(len(lines)) for other in range(one + 1, len(lines)))
    real = sum(stretches.score(first, second, identity) for _, first, second in pairs)
    rng = random.Random(seed)
    beaten_a = beaten_c = 0
    mean_a = mean_c = 0.0
    for _ in range(draws):
        total = 0.0
        for _, first, second in pairs:
            mixed = list(second)
            rng.shuffle(mixed)
            total += stretches.score(first, tuple(mixed), identity)
        beaten_a += total >= real - 1e-9
        mean_a += total / draws
        dealt = {name: rng.sample(identity[name], len(identity[name])) for name in RINGS}
        total = sum(stretches.score(first, second, dealt) for _, first, second in pairs)
        beaten_c += total >= real - 1e-9
        mean_c += total / draws
    if stretches.rarity:
        stretches.rarity.save()
    return {"variant": f"J/{measure}", "score": real, "pairs": len(pairs), "shares": {"a": beaten_a / draws, "c": beaten_c / draws}, "means": {"a": mean_a, "c": mean_c}}


ITEMS_K = [[0], [1], [2], [3], [4, 5], [6], [7, 8], [9], [10]]


def k_hits(wheel: Wheel, geometry: str, turns: list[float], lines: list[list[str]]) -> tuple[int, list]:
    hits = 0
    shown = []
    for turn, words in zip(turns, lines):
        row = []
        for items, word in zip(ITEMS_K, words):
            signs = {ROW_ORDER[wheel.row_over(geometry, "ring3", item, turn) % 17] for item in items}
            signs = {"f" if sign in ("f", "p") else sign.replace("169v", "169") for sign in signs}
            edge = {glyphs(word)[0], glyphs(word)[-1]}
            edge = {"f" if sign == "p" else sign for sign in edge}
            hit = bool(signs & edge)
            hits += hit
            row.append((word, "+".join(sorted(signs)), hit))
        shown.append(row)
    return hits, shown


def way_k(draws: int, seed: int) -> None:
    wheel = Wheel()
    block = next(block for block in all_blocks() if block["word"] == "rary")
    lines = [[word for _, word in line_words(line)] for line in block["lines"]]
    signs = [line["sign"] for line in block["lines"]]
    rng = random.Random(seed)
    for geometry in ("angle", "count"):
        turns = [turn_for(wheel, geometry, sign) for sign in signs]
        hits, shown = k_hits(wheel, geometry, turns, lines)
        print(f"\nK/{geometry}: {hits} hits of 18 words")
        for sign, row in zip(signs, shown):
            print(f"   {sign}: " + "  ".join(f"{word}<{over}{'*' if hit else ''}" for word, over, hit in row))
        full = 360.0 if geometry == "angle" else 1.0
        random_turns = sum(k_hits(wheel, geometry, [rng.random() * full, rng.random() * full], lines)[0] >= hits for _ in range(draws)) / draws
        row_signs = [sign for sign in ROW_ORDER]
        other_signs = 0
        for _ in range(draws):
            pair = rng.sample(row_signs, 2)
            other_signs += k_hits(wheel, geometry, [turn_for(wheel, geometry, sign.replace("169v", "169")) for sign in pair], lines)[0] >= hits
        print(f"   share of two random turns with as many hits: {random_turns:.3f}; of two other signs of the row: {other_signs / draws:.3f}")


def main() -> None:
    draws = int(sys.argv[1]) if len(sys.argv) > 1 else 500
    blocks = all_blocks()
    groups = {
        "design (rary, qor)": [block for block in blocks if block["word"] in DESIGN],
        "held-out (all other blocks)": [block for block in blocks if block["word"] not in DESIGN],
    }
    for title, chosen in groups.items():
        print(f"== way J, {title}; {draws} draws")
        for at, measure in enumerate(("plain", "rarity")):
            result = way_j(chosen, measure, draws, 300 + at)
            print(f"   {result['variant']:10s} score of the second lines {result['score']:6.2f} over {result['pairs']} pairs   null a: mean {result['means']['a']:6.2f} share {result['shares']['a']:.3f}   null c: mean {result['means']['c']:6.2f} share {result['shares']['c']:.3f}", flush=True)
    print("\n== way K, block rary only")
    way_k(draws * 4, 77)


if __name__ == "__main__":
    main()
