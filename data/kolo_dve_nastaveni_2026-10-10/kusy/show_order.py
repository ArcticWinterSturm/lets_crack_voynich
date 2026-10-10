"""
The order of pieces the search learns, shown: the best placing of the front pieces (without start) and of the back
pieces on a disc of 17 places under the shifts of the row (D1), from the design blocks alone and from all blocks;
block rary walked through column by column; and blocks with the same shift set side by side (same shift, same map?).

Run: python3 show_order.py (through the project environment, needs numpy)
"""

from __future__ import annotations

import random
import kusy_engine as ke
from collections import Counter
from collections import defaultdict

RESTARTS = 60
SIZE = 17


def main() -> None:
    rng = random.Random(9)
    wheel = ke.Wheel()
    leaf = ke.real_leaf()
    pairs = ke.pairs_of(leaf)
    for unit in ("front0", "back"):
        print(f"\n=== {unit}, shift from the row of 17 (D1) ===")
        for title, design in (("design blocks alone", True), ("all blocks", None)):
            found = ke.constraints(pairs, wheel, unit, "D1", design)
            usable = sum(1 for a, b, k in found if (a != b and k != 0) or (a == b and k == 0))
            score, places = ke.placed(found, SIZE, rng, RESTARTS, keep=True)
            print(f"  {title}: columns with both signs on the row {len(found)}, of them possible for a turned disc {usable}; the best placing satisfies {score}; best placings found {len(places)}")
            disc = [""] * SIZE
            for p, at in places[0].items():
                disc[at] = str(p)
            print("     disc (place 0..16): " + " | ".join(piece or "." for piece in disc))
            if design:
                kept = places
        print("  block rary, shift 3 (y at place 14, o at place 0 of the row), by the first best placing of the design blocks:")
        for is_design, lines, first, second, a, b in pairs:
            if lines != (0, 0, 1):
                continue
            x, y = ke.piece(a, unit), ke.piece(b, unit)
            place = kept[0]
            told = f"place {place[x]} + 3 = {(place[x] + 3) % SIZE}, there stands {next((p for p, at in place.items() if at == (place[x] + 3) % SIZE), 'nothing')}" if x in place else "not on the disc"
            print(f"     {a:<10} {x:<8} -> {b:<10} {y:<8}  {told}; written {y}: {'right' if x in place and y in place and (place[y] - place[x]) % SIZE == 3 else 'wrong'}")
    print("\n=== same shift, same map? blocks set side by side (D1) ===")
    for unit in ("front0", "back"):
        by_shift = defaultdict(list)
        names = {at: name for at, (name, _, _) in enumerate(leaf)}
        for is_design, lines, first, second, a, b in pairs:
            k = wheel.shift("D1", first, second)
            if k is None:
                continue
            x, y = ke.piece(a, unit), ke.piece(b, unit)
            if k == 0:
                by_shift[0].append((names[lines[0]], first, second, x, y))
            elif 2 * k > SIZE:
                by_shift[SIZE - k].append((names[lines[0]], second, first, y, x))
            else:
                by_shift[k].append((names[lines[0]], first, second, x, y))
        print(f"  {unit}")
        for k in sorted(by_shift):
            rows = by_shift[k]
            blocks = sorted({(name, s1, s2) for name, s1, s2, _, _ in rows})
            maps = defaultdict(Counter)
            for name, s1, s2, x, y in rows:
                maps[x][y] += 1
            repeated = {x: seen for x, seen in maps.items() if sum(seen.values()) > 1}
            agree = sum(n * (n - 1) // 2 for seen in repeated.values() for n in seen.values())
            total = sum(sum(seen.values()) * (sum(seen.values()) - 1) // 2 for seen in repeated.values())
            print(f"     shift {k}: {len(rows)} columns from " + ", ".join(f"{name} {s1}>{s2}" for name, s1, s2 in blocks) + f"; pieces of line 1 that come more than once: " + "; ".join(f"{x} -> " + ", ".join(f"{y} x{n}" for y, n in seen.most_common()) for x, seen in sorted(repeated.items(), key=lambda item: -sum(item[1].values()))) + f"; pairs of columns with the same piece in line 1: {total}, of them with the same piece in line 2: {agree}")


if __name__ == "__main__":
    main()
