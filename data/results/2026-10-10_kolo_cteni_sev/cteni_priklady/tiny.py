"""
Two small numbers: (1) the last marks of the groups of rings 1 and 3 cover all nine first places of the row;
how often when the marks of every group are put in random order; (2) 8 of 19 against a share of 63 % and 72 %;
(3) the walk of the last marks along the row taken as a circle (next sign 1 to 8 places ahead), as the sign
column of f66r was counted in trial 24.

Run: python3 tiny.py > tiny_run.txt
"""

from __future__ import annotations

import math
import random

GROUPS = [["o", "d"], ["l", "o"], ["y", "f"], ["s", "y"], ["k"], ["x"], ["v", "o"], ["sh"], ["172"], ["v"], ["v"], ["v", "s", "a", "r"], ["o", "d"], ["l", "m"], ["f", "o"], ["sh"], ["s", "y"], ["a", "r"], ["v", "r"], ["d", "o", "l"], ["o", "k"]]
ROW = "o l d r v x k m f 169 t r? 170 171 y c 172".split()
NINE = set(ROW[:9])


def main() -> None:
    rng = random.Random(20261010)
    real = {group[-1] for group in GROUPS}
    print("last marks cover of the nine first places:", sorted(real & NINE), len(real & NINE))
    hits = 0
    deals = 100000
    for _ in range(deals):
        last = {rng.choice(group) for group in GROUPS}
        hits += NINE <= last
    print(f"marks of every group in random order: all nine covered in {hits / deals:.1%}")
    for share in (0.63, 0.72):
        tail = sum(math.comb(19, k) * share**k * (1 - share) ** (19 - k) for k in range(0, 9))
        print(f"8 or fewer of 19 at a share of {share:.0%}: {tail:.1%}")
    place = {sign: number for number, sign in enumerate(ROW)}
    for name, groups in (("ring 3", GROUPS[:10]), ("ring 1", GROUPS[10:])):
        signs = [group[-1] for group in groups if group[-1] in place]
        ahead = sum(1 <= (place[b] - place[a]) % 17 <= 8 for a, b in zip(signs, signs[1:]))
        print(f"{name}: last marks on the row {' '.join(signs)}: next sign 1 to 8 places ahead {ahead} of {len(signs) - 1}")


if __name__ == "__main__":
    main()
