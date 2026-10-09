"""
Opponent, K3: the four turns of ring 3 that put its 172 under a 172 of the row (one in every quarter), each
with half a degree either way: how many of the other marks of ring 3 then stand within a degree of the middle
of a sign of the row the book does not write. The same for its two other odd signs put on their like (the
beak under a beak of the row or under 169v).
"""

from __future__ import annotations

import o02_k1_nulls as nulls
import opp


def main() -> None:
    wheel = opp.wheel()
    row = [(item.text, item.start, item.end) for item in wheel.standing(opp.ROW)]
    third = [(item.text, item.start, item.end) for item in wheel.standing(nulls.THIRD)]
    special = {index for index in range(17) if row[index][0] in opp.SPECIAL}
    own = next(item for item in third if item[0] == "172")
    for index, sign in enumerate(row):
        if sign[0] != "172":
            continue
        exact = opp.signed(nulls.middle(sign), nulls.middle(own))
        said = []
        for off in (-0.5, 0.0, 0.5):
            found = nulls.counts(nulls.turned(third, exact + off), row, special)
            said.append(f"{exact + off:+7.1f}: first {found['split']} of 10, all {found['every']} of 14")
        print(f"172 of ring 3 under 172 of Q{index // 17 + 1}:  " + " | ".join(said))


if __name__ == "__main__":
    main()
