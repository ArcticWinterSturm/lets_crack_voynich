"""
The inner disc (ring 3 with ring 4) turned against the outer one (ring 1 with the row): at which turn do the two
rings of words stand in register?

For every half degree of turn, three counts on the rays: marks of ring 3 under marks of ring 1 (middle of the
ring 3 mark within REACH degrees of the span of a ring 1 mark); words of ring 3 under a ring 1 word that is the
same or one sign away; words under a word with the same count of curves (not zero). Then the whole table for
the turn given as argument: what of ring 3 and ring 4 stands under every item of ring 1 and under the row.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> [turn]
"""

from __future__ import annotations

import json
import random
import sys
from collections import Counter
from pathlib import Path

from curves import GLYPHS, curves

PACK = Path(__file__).parent.parent.parent / "isolog" / "pack.json"
READ_ON_SCAN = {"kedar": "tedar"}
REACH = 1.5
DEALS = 300


def main() -> None:
    pack = json.loads(PACK.read_text())
    outer = [dict(item) for item in pack["ring1"]]
    inner = [dict(item, text=READ_ON_SCAN.get(item["text"], item["text"])) for item in pack["ring3"]]
    rows = [(turn / 2, *score(outer, inner, turn / 2)) for turn in range(720)]
    print("== marks under marks | words under a like word | words under a word of the same count, by turn")
    for name, column in (("marks under marks", 1), ("like words", 2), ("same count", 3)):
        spread = Counter(row[column] for row in rows)
        print(f"{name}: " + ", ".join(f"{value}: {n} turns" for value, n in sorted(spread.items())))
    print(f"as drawn: marks {rows[0][1]}, like words {rows[0][2]}, same count {rows[0][3]}")
    total = sorted(rows, key=lambda row: -(row[1] + row[2] + row[3]))
    print("the twelve best turns by the sum of the three:")
    for turn, marks, like, same, said in total[:12]:
        print(f"   turn {turn:5.1f}: marks {marks}, like words {like}, same count {same}   {said}")

    rng = random.Random(3)
    best_found = max(row[1] + row[2] + row[3] for row in rows)
    best_marks = max(row[1] for row in rows)
    as_good = as_good_marks = 0
    for _ in range(DEALS):
        dealt = deal(inner, rng)
        scores = [score(outer, dealt, turn)[:3] for turn in range(0, 360, 1)]
        as_good += max(sum(found) for found in scores) >= best_found
        as_good_marks += max(found[0] for found in scores) >= best_marks
    print(f"ring 3 with its items dealt anew in order (the same widths and gaps), best turn of each: the sum as large as {best_found} in {as_good} of {DEALS}; marks under marks as many as {best_marks} in {as_good_marks} of {DEALS}")

    if len(sys.argv) > 1:
        table(pack, float(sys.argv[1]))


def score(outer: list[dict], inner: list[dict], turn: float) -> tuple[int, int, int, str]:
    marks = like = same = 0
    said = []
    for low in inner:
        middle = (low["middle"] + turn) % 360
        for high in outer:
            if not within(middle, high["start"], high["end"], REACH if low["kind"] == "mark" else 0.0):
                continue
            if low["kind"] == "mark" and high["kind"] == "mark":
                marks += 1
                said.append(f"[{high['text']}]/[{low['text']}]")
            if low["kind"] == "word" and high["kind"] == "word":
                if distance(high["text"], low["text"]) <= 1:
                    like += 1
                    said.append(f"{high['text']}/{low['text']}")
                if curves(low["text"]) and curves(low["text"]) == curves(high["text"]):
                    same += 1
                    said.append(f"{high['text']}={low['text']}")
    return marks, like, same, " ".join(said)


def within(angle: float, start: float, end: float, reach: float) -> bool:
    length = (end - start) % 360
    return (angle - start + reach) % 360 <= length + 2 * reach


def distance(first: str, second: str) -> int:
    a, b = GLYPHS.findall(first), GLYPHS.findall(second)
    previous = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        current = [i]
        for j, y in enumerate(b, 1):
            current.append(min(previous[j] + 1, current[j - 1] + 1, previous[j - 1] + (x != y)))
        previous = current
    return previous[-1]


def deal(inner: list[dict], rng: random.Random) -> list[dict]:
    """
    The items of the ring in a new order, written one after another with their own widths and the gaps in a new order.
    """
    widths = [((item["end"] - item["start"]) % 360, item["kind"], item["text"]) for item in inner]
    gaps = [(second["start"] - first["end"]) % 360 for first, second in zip(inner, inner[1:] + inner[:1])]
    rng.shuffle(widths)
    rng.shuffle(gaps)
    out, place = [], 0.0
    for (width, kind, text), gap in zip(widths, gaps):
        out.append({"start": place, "middle": place + width / 2, "end": place + width, "kind": kind, "text": text})
        place += width + gap
    return out


def table(pack: dict, turn: float) -> None:
    print(f"\n== the inner disc turned {turn} degrees clockwise: under every item of ring 1, what the row has, and what ring 3 and ring 4 have there now")
    for high in pack["ring1"]:
        row = [item["sign"] for item in pack["row"] if within(item["middle"], high["start"], high["end"], 0.8)]
        below = []
        for ring in ("ring3", "ring4"):
            found = [READ_ON_SCAN.get(item["text"], item["text"]) for item in pack[ring] if overlap(high["start"], high["end"], (item["start"] + turn) % 360, (item["end"] + turn) % 360) > 0.6]
            below.append(" ".join(found) or ".")
        shown = high["text"] if high["kind"] == "word" else f"[{high['text']}]"
        print(f"   {high['middle']:6.1f}  {shown:<11} row {' '.join(row) or '.':<10} ring 3: {below[0]:<22} ring 4: {below[1]}")


def overlap(a_start: float, a_end: float, b_start: float, b_end: float) -> float:
    a_length = (a_end - a_start) % 360
    b_length = (b_end - b_start) % 360
    offset = (b_start - a_start) % 360
    return max(min(a_length, shift + b_length) - max(0.0, shift) for shift in (offset, offset - 360))


if __name__ == "__main__":
    main()
