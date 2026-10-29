"""
At the two places of the inner disc (its last sign v under 169v of the first and of the second quarter of the row):
what stands on the four rays of every place of the row, in ring 1 and in ring 3.

An item stands on the ray of a sign of the row when its ink overlaps the ink of the sign by at least HOLD degrees.
For every place of the row (1 to 17) the four rays are printed and counted: rays where both rings carry a word
with k or t, and of those how many with the same and how many with the other tall sign.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from curves import curves

PACK = Path(__file__).parent.parent.parent / "isolog" / "pack.json"
READ_ON_SCAN = {"kedar": "tedar"}
TURNS = (64.0, 157.1)
HOLD = 1.0
TALL = re.compile(r"[kt]")


def main() -> None:
    pack = json.loads(PACK.read_text())
    inner = [dict(item, text=READ_ON_SCAN.get(item["text"], item["text"])) for item in pack["ring3"]]
    for turn in TURNS:
        print(f"\n== inner disc turned {turn}: place of the row, then for the four quarters ring 1 / ring 3 on the ray")
        for place in range(17):
            shown = []
            both = same = other = 0
            for sign in pack["row"]:
                if sign["place"] != place:
                    continue
                high = held(pack["ring1"], sign["start"], sign["end"], 0.0)
                low = held(inner, sign["start"], sign["end"], turn)
                shown.append(f"{said(high)} / {said(low)}")
                pairs = [(a, b) for a in high for b in low if a["kind"] == "word" and b["kind"] == "word" and TALL.search(a["text"]) and TALL.search(b["text"])]
                if pairs:
                    both += 1
                    a, b = pairs[0]
                    if TALL.search(a["text"]).group() == TALL.search(b["text"]).group():
                        same += 1
                    else:
                        other += 1
            print(f"   {place + 1:2d} {pack['row'][place]['sign']:<5} " + "   |   ".join(f"{text:<28}" for text in shown) + f"   both with k or t: {both} (same {same}, other {other})")

    print("\n== the turn that lays ring 3 under its twin of ring 1")
    for high, low in (("daiir", "daiin"), ("otey", "otey")):
        a = next(item for item in pack["ring1"] if item["text"] == high)
        b = next(item for item in pack["ring3"] if item["text"] == low)
        print(f"   {high} of ring 1 at {a['middle']}, {low} of ring 3 at {b['middle']}: turn {(a['middle'] - b['middle']) % 360:.1f}")
    a = next(item for item in pack["ring1"] if item["text"] == "k" and item["kind"] == "mark")
    b = next(item for item in pack["ring3"] if item["text"] == "k" and item["kind"] == "mark")
    print(f"   mark k of ring 1 at {a['middle']}, mark k of ring 3 at {b['middle']}: turn {(a['middle'] - b['middle']) % 360:.1f}")
    first, second = (item for item in pack["ring1"] if item["text"] in ("okey", "okeey"))
    print(f"   okey at {first['middle']} and okeey at {second['middle']} of ring 1: {(second['middle'] - first['middle']) % 360:.1f} degrees apart")


def held(items: list[dict], start: float, end: float, turn: float) -> list[dict]:
    return [item for item in items if overlap(start, end, (item["start"] + turn) % 360, (item["end"] + turn) % 360) >= HOLD]


def said(items: list[dict]) -> str:
    return " ".join(f"{item['text']}:{curves(item['text'])}" if item["kind"] == "word" else f"[{item['text']}]" for item in items) or "."


def overlap(a_start: float, a_end: float, b_start: float, b_end: float) -> float:
    a_length = (a_end - a_start) % 360
    b_length = (b_end - b_start) % 360
    offset = (b_start - a_start) % 360
    return max(min(a_length, shift + b_length) - max(0.0, shift) for shift in (offset, offset - 360))


if __name__ == "__main__":
    main()
