"""
Opponent, K1: the marks of ring 3 and the signs of the row measured again from the ink of the scan, and how
far each mark stands from the sign of the row nearest to it (table angles and measured ink side by side).
"""

from __future__ import annotations

import opp

MARKS = {"o", "d", "l", "yf", "s", "y", "k", "x", "vo", "sh", "172", "v"}


def main() -> None:
    wheel = opp.wheel()
    row = wheel.standing(opp.ROW)
    row_ink = []
    print("== row: table against ink (start, end; middle of table, middle of ink span, centre of mass)")
    for sign in row:
        found = opp.measured(opp.ROW, sign.start, sign.end)
        row_ink.append(found)
        if sign.text in opp.SPECIAL:
            print(f"   {sign.shown:<5} table {sign.start:7.2f} {sign.end:7.2f} mid {sign.middle:7.2f} | ink {found[0]:7.2f} {found[1]:7.2f} mid {(found[0] + opp.signed(found[1], found[0]) / 2) % 360:7.2f} mass {found[2]:7.2f}")

    print("== ring 3: every single mark, table and ink, and the sign of the row nearest to it by ink")
    for item in wheel.standing("prstenec3"):
        if item.text not in MARKS:
            continue
        found = opp.measured("prstenec3", item.start, item.end)
        ink_middle = (found[0] + opp.signed(found[1], found[0]) / 2) % 360
        best = min(range(len(row)), key=lambda place: opp.apart((row_ink[place][0] + opp.signed(row_ink[place][1], row_ink[place][0]) / 2) % 360, ink_middle))
        sign, sign_ink = row[best], row_ink[best]
        sign_middle = (sign_ink[0] + opp.signed(sign_ink[1], sign_ink[0]) / 2) % 360
        table_best = min(row, key=lambda other: opp.apart(other.middle, item.middle))
        covered = opp.signed(ink_middle, sign_ink[0]) >= 0 and opp.signed(sign_ink[1], ink_middle) >= 0
        print(
            f"   {item.shown:<4} table {item.start:7.2f} {item.end:7.2f} mid {item.middle:7.2f} ~ {table_best.shown:<5} {opp.signed(item.middle, table_best.middle):+5.2f}"
            f" | ink {found[0]:7.2f} {found[1]:7.2f} mid {ink_middle:7.2f} mass {found[2]:7.2f} ~ {sign.shown:<5} mid {opp.signed(ink_middle, sign_middle):+5.2f} mass {opp.signed(found[2], sign_ink[2]):+5.2f} {'under its ink' if covered else 'not under its ink'}"
        )


if __name__ == "__main__":
    main()
