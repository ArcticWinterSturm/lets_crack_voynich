"""
The four places of the inner disc at which the last sign of ring 3, the beak v, stands under 169v of the row
(one in each quarter of the row), and what then stands under the words of ring 1.

For every place: under every item of ring 1 that has a tall sign or curves, the item of ring 3 on the same ray
(the middle of the ring 1 item); whether the two carry the same tall sign (k, t, p as f) or the other one; and
the two counts of curves. Then the same summed for every half degree of turn, to see whether the four places
stand out among all turns.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

from curves import curves

PACK = Path(__file__).parent.parent.parent / "isolog" / "pack.json"
READ_ON_SCAN = {"kedar": "tedar"}
TALL = re.compile(r"c?([ktpf])h?")
RAYS_171 = ("okey", "otey", "okeey", "k")


def main() -> None:
    pack = json.loads(PACK.read_text())
    inner = [dict(item, text=READ_ON_SCAN.get(item["text"], item["text"])) for item in pack["ring3"]]
    beak = inner[-1]["middle"]
    holders = [item for item in pack["row"] if item["sign"] == "169v"]
    places = [((holder["end"] - 1.3) - beak) % 360 for holder in holders]
    print("the beak v of ring 3 at", beak, "; the v of 169v of the row at", [round(holder["end"] - 1.3, 1) for holder in holders])
    print("the four places (turn of the inner disc clockwise):", [round(place, 1) for place in places])

    for place in places:
        print(f"\n== inner disc turned {place:.1f}")
        same, other, equal, more, less = report(pack["ring1"], inner, place, True)
        print(f"   tall sign: the same {same}, the other {other};   curves: equal {equal}, ring 3 more {more}, ring 3 fewer {less}")

    print("\n== every half degree: rays with the same tall sign, with the other tall sign (words of ring 1 over words of ring 3)")
    rows = []
    for half in range(720):
        same, other, equal, more, less = report(pack["ring1"], inner, half / 2, False)
        rows.append((half / 2, same, other, equal))
    print("   same tall sign, turns by number: " + ", ".join(f"{value}: {n}" for value, n in sorted(Counter(row[1] for row in rows).items())))
    print("   other tall sign, turns by number: " + ", ".join(f"{value}: {n}" for value, n in sorted(Counter(row[2] for row in rows).items())))
    print("   all with a tall sign on both rings, turns by number: " + ", ".join(f"{value}: {n}" for value, n in sorted(Counter(row[1] + row[2] for row in rows).items())))
    for place in places:
        turn, same, other, equal = rows[round(place * 2) % 720]
        print(f"   at {turn:5.1f}: same {same}, other {other}, equal counts {equal}")
    purest_other = sorted(rows, key=lambda row: (-(row[2] - row[1]), row[0]))[:8]
    purest_same = sorted(rows, key=lambda row: (-(row[1] - row[2]), row[0]))[:8]
    print("   turns with the most 'other' over 'same': " + ", ".join(f"{turn:.1f} ({other}:{same})" for turn, same, other, _ in purest_other))
    print("   turns with the most 'same' over 'other': " + ", ".join(f"{turn:.1f} ({same}:{other})" for turn, same, other, _ in purest_same))

    print("\n== the four rays of 171 of the row (ring 1: okey, otey, okeey, [k]) at every place")
    for place in places:
        shown = []
        for high in pack["ring1"]:
            if high["text"] in RAYS_171 and (high["text"] != "k" or high["kind"] == "mark"):
                low = under(inner, high["middle"], place)
                shown.append(f"{high['text']}/{low['text'] if low else '.'}")
        print(f"   {place:5.1f}: " + "   ".join(shown))


def report(outer: list[dict], inner: list[dict], turn: float, show: bool) -> tuple[int, int, int, int, int]:
    same = other = equal = more = less = 0
    for high in outer:
        if high["kind"] != "word":
            continue
        low = under(inner, high["middle"], turn)
        if low is None or low["kind"] != "word":
            continue
        signs = tall(high["text"]), tall(low["text"])
        counts = curves(high["text"]), curves(low["text"])
        note = ""
        if "-" not in signs:
            same += signs[0] == signs[1]
            other += signs[0] != signs[1]
            note = "same tall sign" if signs[0] == signs[1] else "other tall sign"
        if counts[0] or counts[1]:
            equal += counts[0] == counts[1]
            more += counts[1] > counts[0]
            less += counts[1] < counts[0]
        if show and (note or (counts[0] and counts[1])):
            print(f"   {high['middle']:6.1f}  {high['text']:<10} {counts[0]}   over   {low['text']:<10} {counts[1]}   {note}")
    return same, other, equal, more, less


def under(inner: list[dict], angle: float, turn: float) -> dict | None:
    for item in inner:
        if ((angle - turn) - item["start"]) % 360 <= (item["end"] - item["start"]) % 360:
            return item
    return None


def tall(word: str) -> str:
    found = TALL.search(word)
    return found.group(1).replace("f", "p") if found else "-"


if __name__ == "__main__":
    main()
