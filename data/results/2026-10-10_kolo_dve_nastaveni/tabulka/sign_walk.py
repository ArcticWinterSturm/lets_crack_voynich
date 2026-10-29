"""
The column of signs of f66r against the order of the row: steps between neighbouring signs, inside blocks, between blocks
and over the whole column; and which rings carry the signs of the leaf at all.
"""

from __future__ import annotations

import random
import engine
import tab_common as tc

DRAWS = 20000
RNG = random.Random(66)


def main() -> None:
    blocks = [[line["sign"] for line in block["lines"]] for block in tc.PACK["leaf_project"]]
    flat = [sign for group in blocks for sign in group]
    place = {sign: at for at, sign in enumerate(tc.ROW_SIGNS)}
    place.update({"169": place["169v"], "p": place["f"]})
    inside = {at for at in range(len(flat) - 1)}
    edges, at = set(), 0
    for group in blocks:
        at += len(group)
        edges.add(at - 1)

    def count(signs: list[str], which: str) -> tuple[int, int]:
        ahead = pairs = 0
        for at in range(len(signs) - 1):
            if which == "inside" and at in edges or which == "between" and at not in edges:
                continue
            first, second = signs[at], signs[at + 1]
            if first in place and second in place and first != second:
                pairs += 1
                ahead += 1 <= (place[second] - place[first]) % 17 <= 8
        return ahead, pairs

    print("column: " + " ".join(flat))
    for which in ("inside", "between", "all"):
        ahead, pairs = count(flat, which)
        null = []
        for _ in range(DRAWS):
            moved = flat[:]
            RNG.shuffle(moved)
            a, p = count(moved, which)
            null.append(a / p if p else 0.0)
        steps = [(place[flat[at + 1]] - place[flat[at]]) % 17 for at in range(len(flat) - 1) if flat[at] in place and flat[at + 1] in place and flat[at] != flat[at + 1] and not (which == "inside" and at in edges) and not (which == "between" and at not in edges)]
        print(f"  neighbours {which:7}: second sign 1..8 places ahead in {ahead} of {pairs}; signs dealt anew reach that share in {tc.share(null, ahead / pairs):.4f}; steps {steps}")
    print()
    kinds = sorted(set(flat))
    tables = engine.Tables("N")
    print(f"{len(kinds)} kinds of signs on the leaf: " + " ".join(kinds))
    on_row = [sign for sign in kinds if engine.ALIAS.get(sign, sign) in tc.ROW_SIGNS]
    print(f"  on the row: {len(on_row)} ({' '.join(on_row)})")
    for name in tc.RING_NAMES:
        found = [sign for sign in kinds if tables.sign_item(name, sign) is not None]
        print(f"  among the marks of {name}: {len(found)} ({' '.join(found)})  [air read as ar, 169 as 169v, p as f]")
    nowhere = [sign for sign in kinds if engine.ALIAS.get(sign, sign) not in tc.ROW_SIGNS and all(tables.sign_item(name, sign) is None for name in tc.RING_NAMES)]
    print(f"  nowhere on the wheel: {nowhere}")
    lines = sum(len(group) for group in blocks)
    for rule, ring in (("r4", "ring4"), ("own", "ring1"), ("own", "ring3"), ("row", "ring1"), ("any", "ring1")):
        readable = sum(tables.sign_quarter(rule, ring, sign) is not None for sign in flat)
        print(f"  rule '{rule}' ({ring}): gives a quarter for {readable} of {lines} line signs")


if __name__ == "__main__":
    main()
