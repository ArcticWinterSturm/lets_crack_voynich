"""
Exploration 2: which lines of the leaf follow a stretch of ring 1 or ring 3, with the likeness
weighed by rarity in the book (likeness.py).

Score of a line against a stretch: best monotone alignment, a pair counts rarity - FLOOR when positive.
Stretch: the words of a ring from a start, clockwise or counter-clockwise, at most SPAN times the line.
Null: the words of each ring dealt anew among its word places (marks are not used here).

Run: python3 explore_follow2.py [draws] [floor]
"""

from __future__ import annotations

import sys
import random
from common import PACK, all_blocks, flat
from likeness import Rarity

SPAN = 1.7


def gains(line: list[str], words: list[str], rarity: Rarity, floor: float) -> list[list[float]]:
    return [[max(0.0, rarity.of(word, item) - floor) for item in words] for word in line]


def aligned(table: list[list[float]], order: list[int]) -> tuple[float, list[tuple[int, int]]]:
    """
    table[line word][ring word]; order = indices of the ring words of the stretch, in reading order.
    """
    rows, columns = len(table), len(order)
    best = [[0.0] * (columns + 1) for _ in range(rows + 1)]
    step = [[0] * (columns + 1) for _ in range(rows + 1)]
    for row in range(1, rows + 1):
        gain_row = table[row - 1]
        for column in range(1, columns + 1):
            top, move = best[row - 1][column], 1
            if best[row][column - 1] > top:
                top, move = best[row][column - 1], 2
            gain = gain_row[order[column - 1]]
            if gain > 0 and best[row - 1][column - 1] + gain > top:
                top, move = best[row - 1][column - 1] + gain, 3
            best[row][column], step[row][column] = top, move

    pairs = []
    row, column = rows, columns
    while row and column:
        move = step[row][column]
        if move == 3:
            pairs.append((row - 1, order[column - 1]))
            row, column = row - 1, column - 1
        elif move == 1:
            row -= 1
        else:
            column -= 1
    return best[rows][columns], pairs[::-1]


def best_stretch(tables: dict[str, list[list[float]]], orders: dict[str, list[int]], length: int, rings: tuple[str, ...], directions: tuple[int, ...]) -> tuple[float, str, int, int, list]:
    """
    orders[name] = the dealing: position on the ring -> index of the word standing there.
    """
    top = (0.0, "", 0, 1, [])
    for name in rings:
        order = orders[name]
        count = len(order)
        for direction in directions:
            for start in range(count):
                stretch = [order[(start + direction * at) % count] for at in range(min(length, count))]
                score, pairs = aligned(tables[name], stretch)
                if score > top[0]:
                    top = (score, name, start, direction, pairs)
    return top


def main() -> None:
    draws = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    floor = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    rng = random.Random(57)
    rarity = Rarity()
    rings = {name: [item["text"] for item in PACK[name] if item["kind"] == "word"] for name in ("ring1", "ring3")}
    lines = []
    for block in all_blocks():
        for line in block["lines"]:
            lines.append((block["word"], line["sign"], flat(line)))

    tables = [{name: gains(words, rings[name], rarity, floor) for name in rings} for _, _, words in lines]
    rarity.save()
    identity = {name: list(range(len(words))) for name, words in rings.items()}
    views = {"both rings, both directions": (("ring1", "ring3"), (1, -1)), "ring3 clockwise": (("ring3",), (1,)), "ring1 clockwise": (("ring1",), (1,))}
    print(f"floor {floor}, {draws} deals of the ring words")
    for view, (names, directions) in views.items():
        print(f"\n== {view}")
        real = [best_stretch(table, identity, int(len(words) * SPAN) + 1, names, directions) for table, (_, _, words) in zip(tables, lines)]
        beaten = [0] * len(lines)
        deals = random.Random(rng.random())
        for _ in range(draws):
            dealt = {name: deals.sample(identity[name], len(identity[name])) for name in rings}
            for at, (table, (_, _, words)) in enumerate(zip(tables, lines)):
                if best_stretch(table, dealt, int(len(words) * SPAN) + 1, names, directions)[0] >= real[at][0] - 1e-9:
                    beaten[at] += 1
        for (block, sign, words), (score, name, start, direction, pairs), count in zip(lines, real, beaten):
            way = "cw" if direction == 1 else "ccw"
            shown = ", ".join(f"{words[one]}~{rings[name][other]}[{other}]" for one, other in pairs) if name else ""
            print(f"{block:7s} {sign:4s} {score:5.2f}  null {count / draws:5.3f}  {name} {way} from word {start}: {shown}")


if __name__ == "__main__":
    main()
