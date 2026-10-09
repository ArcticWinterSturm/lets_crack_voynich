"""
Opponent, K1: what hangs where at the other turns of ring 3 that do as well as the drawn position.
"""

from __future__ import annotations

import o02_k1_nulls as nulls
import opp


def main() -> None:
    wheel = opp.wheel()
    row = [(item.text, item.start, item.end) for item in wheel.standing(opp.ROW)]
    third = [(item.text, item.start, item.end) for item in wheel.standing(nulls.THIRD)]
    special = {index for index in range(17) if row[index][0] in opp.SPECIAL}
    for by in (0.0, 60.5, 62.5, 63.0, 63.5, 108.5, -86.9):
        items = nulls.turned(third, by)
        print(f"== ring 3 turned by {by:+.1f}: {nulls.counts(items, row, special)}")
        for item in nulls.split(items):
            if item[0] in nulls.MARKS:
                place, off = nulls.nearest(row, nulls.middle(item))
                sign = row[place]
                print(f"   {item[0]:<4} {nulls.middle(item):7.2f}  Q{place // 17 + 1} place {place % 17 + 1:>2} {sign[0]:<5} off {off:+5.2f}  {'special' if place % 17 in special else 'letter'}{'  HIT' if place % 17 in special and abs(off) <= nulls.TIGHT else ''}")


if __name__ == "__main__":
    main()
