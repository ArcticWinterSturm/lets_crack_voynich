"""
The two discs in a given position: what stands over what, ray by ray.

For a turn of the inner disc (ring 3, ring 4) the items of ring 1 and of ring 3 in the order their starts are
met clockwise from a given angle (the two rings woven into one run), with the signs of the row and of ring 4
that stand on the same rays. A look, nothing is counted.

Run: python3 polohy.py TURN FROM SPAN [TURN FROM SPAN ...]
"""

from __future__ import annotations

import sys
import kolo


def woven(turn: float, start: float, span: float) -> list[str]:
    outer, inner = kolo.outer(), kolo.inner(turn)
    met = []
    for name in ("ring1", "ring3"):
        for item in (outer | inner)[name]:
            ahead = (item.start - start) % 360
            if ahead <= span:
                met.append((ahead, name, item))
    lines = [f"inner disc turned {turn:+.1f} deg; the two word rings woven clockwise from {start:.1f} deg over {span:.0f} deg"]
    for ahead, name, item in sorted(met, key=lambda found: found[0]):
        row = " ".join(f"{sign.text}({kolo.row_quarter(sign)}.{kolo.row_place(sign)})" for sign in outer["row"] if kolo.covers(item, sign.middle))
        under = " ".join(kolo.said(sign) for sign in inner["ring4"] if kolo.covers(item, sign.middle) or kolo.covers(sign, item.middle))
        lines.append(f"  {item.start:6.1f}-{item.end:6.1f}  {'R1' if name == 'ring1' else 'R3'}  {kolo.said(item):11s} row: {row:28s} ring 4: {under}")
    return lines


def main() -> None:
    given = sys.argv[1:]
    while given:
        turn, start, span = (float(value) for value in given[:3])
        given = given[3:]
        print("\n".join(woven(turn, start, span)) + "\n")


if __name__ == "__main__":
    main()
