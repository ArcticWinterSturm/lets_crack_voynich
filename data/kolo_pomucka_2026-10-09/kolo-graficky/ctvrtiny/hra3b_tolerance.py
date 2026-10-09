"""
Play 3b: how much the best turn of ring 3 (marks of ring 1 over the same letter of a word of ring 3) depends
on the tolerance, and the same look for ring 3 against ring 4 and for ring 1 turned against ring 3.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import kvlib
import hra3_ctvrt_otocky as play


def table(upper: list, lower: list, near: float) -> list[tuple[int, float]]:
    play.NEAR = near
    out = []
    turn = -180.0
    while turn < 180:
        out.append((len(play.hits(upper, lower, turn)), turn))
        turn += play.STEP
    return out


def main() -> None:
    made = kvlib.wheel()
    marks1, words1 = play.letters(made, "prstenec1", True), play.letters(made, "prstenec1", False)
    marks3, words3 = play.letters(made, "prstenec3", True), play.letters(made, "prstenec3", False)
    marks4, words4 = play.letters(made, "prstenec4", True), play.letters(made, "prstenec4", False)
    for near in (0.6, 0.8, 1.0, 1.25, 1.5, 2.0):
        counts = table(marks1, words3, near)
        best = sorted(counts, reverse=True)[:5]
        back = max(count for count, turn in counts if -88.0 <= turn <= -85.0)
        print(f"near {near:4.2f}: best {[(turn, count) for count, turn in best]}; quarter back (-88 to -85): {back}; turns with as many: {sum(1 for count, _ in counts if count >= back)} of {len(counts)}; drawn {counts[360][0]}")
    print("ring 3 marks over the same sign of ring 4 (ring 3 turned), near 1.0")
    counts = table(marks4, marks3, 1.0)
    print("  best", sorted(counts, reverse=True)[:6], "quarter back", [c for c in counts if -88 <= c[1] <= -85])
    play.NEAR = 1.0
    for turn in (-86.0, -86.9):
        print(f"  at {turn}: 1 over 3 words {play.hits(marks1, words3, turn)}")
        print(f"  at {turn}: 4 under 3 marks {play.hits(marks4, marks3, turn)}")
        print(f"  at {turn}: 4 under 3 words {play.hits(marks4, words3, turn)}")
        print(f"  at {turn}: words of 1 over words of 3, same first glyph near: ", [(a, b) for (g, x, a) in words1 for (h, y, b) in words3 if g == h and play.apart(x, y + turn) <= 1.0][:40])


if __name__ == "__main__":
    main()
