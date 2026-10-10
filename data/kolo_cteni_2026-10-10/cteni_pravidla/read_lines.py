"""
Sign by sign through the two sign rings, the way a person with the wheel in hand would go.

A: find the sign on ring 4, read the row sign over it.   B: find the sign on the row, read ring 4 under it.
Which copy of a sign: "first" from the start bar, "walk" (the finger goes on clockwise from where it stands;
it starts at the start bar at every word), "e" (the number of e after the sign counts the copies on).
Usage: read_lines.py <folder of this script> <design|unseen|all>
"""

from __future__ import annotations

import sys
from collections import Counter

sys.path.insert(0, sys.argv[1])
import wheel

START = 299.0


def from_bar(item: dict) -> float:
    return wheel.arc(START, item["middle"])


def pick(ring: list[dict], sign: str, rule: str, finger: float, count: int) -> dict | None:
    found = sorted(wheel.copies(ring, sign), key=from_bar)
    if not found:
        return None
    if rule == "first":
        return found[0]
    if rule == "e":
        return found[count % len(found)]
    return min(found, key=lambda item: (wheel.arc(finger, item["middle"]) or 360.0))


def read_a(word: str, turn: float, rule: str, bench: str = "c") -> list[str]:
    out = []
    finger = START
    for sign, count in wheel.signs(word, bench):
        item = pick(wheel.RING4, sign, rule, finger, count)
        if item is None:
            out.append(f"({sign or 'e'})")
            continue
        finger = item["middle"]
        cell = wheel.row_over(item, turn)
        out.append(cell["sign"] if cell else "_")
    return out


def read_b(word: str, turn: float, rule: str, bench: str = "c") -> list[str]:
    out = []
    finger = START
    for sign, count in wheel.signs(word, bench):
        cell = pick(wheel.ROW, wheel.ROW_NAME.get(sign, sign), rule, finger, count)
        if cell is None and sign == "f":
            cell = pick(wheel.ROW, "p", rule, finger, count)
        if cell is None:
            out.append(f"({sign or 'e'})")
            continue
        finger = cell["middle"]
        item = wheel.ring4_under(cell, turn)
        out.append(item["text"] if item else "_")
    return out


def main() -> None:
    which = sys.argv[2]
    tally: dict[str, Counter] = {}
    for column, sign, locus, words in wheel.leaf_lines():
        if column not in wheel.BLOCK_TURN:
            continue
        design = locus in ("f66r.50", "f66r.51")
        if which == "design" and not design or which == "unseen" and design:
            continue
        turn = wheel.BLOCK_TURN[column]
        print(f"\n{locus}  block {column}  sign {sign}  inner disc turned {turn}")
        print("  " + " ".join(words))
        print("  cut:        " + "   ".join(".".join(f"{s}{'e' * c}" for s, c in wheel.signs(w)) for w in words))
        for name, reader in (("A ring4>row", read_a), ("B row>ring4", read_b)):
            for rule in ("first", "walk", "e"):
                read = [reader(w, turn, rule) for w in words]
                print(f"  {name} {rule:5s}: " + "   ".join(".".join(r) for r in read))
                tally.setdefault(f"{name} {rule}", Counter()).update(s for r in read for s in r)
    print("\nwhat comes out, how often:")
    for name, counts in tally.items():
        total = sum(counts.values())
        print(f"  {name}: {total} signs; " + ", ".join(f"{s} {n}" for s, n in counts.most_common()))


if __name__ == "__main__":
    main()
