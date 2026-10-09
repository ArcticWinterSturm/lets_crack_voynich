"""
Play 3, nothing measured: does ring 4 of f57v repeat itself? Seen by eye: the first quarter and the second
look like one run of ten items written twice, the second time a quarter and two places further
(v l r m aiin d 170 c f s against x l r 171 ar o r? y t l).

Every shift of the ring against itself is tried, two ways: by items (item i against item i + shift) and by
angle (the ring turned by half degrees, an item against the item whose middle then lies within REACH).
Counted: pairs that are the same item, and pairs of the same kind. The kinds were said before the count:
marks the book does not write (v x c 170 171), tall signs (k t f), items ending a + n, r or l (aiin ar dar
teodar otodal), round signs (o d), l, r (with r?), s, m, y (with the words on -y).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import sevlib
import f57v_virtual_wheel as virtual

REACH = 3.0
KINDS = {
    "v": "mark", "x": "mark", "c": "mark", "170": "mark", "171": "mark",
    "k": "tall", "t": "tall", "f": "tall",
    "aiin": "a", "ar": "a", "dar": "a", "teodar": "a", "otodal": "a",
    "o": "round", "d": "round",
    "l": "l", "r": "r", "s": "s", "m": "m", "y": "y", "sheky": "y", "oteeody": "y",
}


def main() -> None:
    made = sevlib.wheel()
    ring = made.standing(sevlib.INNER)
    texts = [item.text for item in ring]
    print("ring 4:", " ".join(item.shown for item in ring))
    print()
    print("# by items: shift, same item, same kind, the pairs of the same kind")
    for shift in range(1, len(ring)):
        same = [(texts[at], texts[(at + shift) % len(ring)]) for at in range(len(ring)) if texts[at] == texts[(at + shift) % len(ring)]]
        kind = [(texts[at], texts[(at + shift) % len(ring)]) for at in range(len(ring)) if KINDS[texts[at]] == KINDS[texts[(at + shift) % len(ring)]]]
        print(f"  {shift:>2}  same {len(same):>2}  kind {len(kind):>2}  " + " ".join(f"{one}~{other}" for one, other in kind))
    print()
    print("# by angle: the best turns (half degrees), same kind within REACH of the middle")
    tried = []
    for half in range(1, 720):
        turn = half / 2
        pairs = []
        for item in ring:
            there = (item.middle + turn) % 360
            facing = min(ring, key=lambda other: virtual.apart(other.middle, there))
            if facing is not item and virtual.apart(facing.middle, there) <= REACH and KINDS[item.text] == KINDS[facing.text]:
                pairs.append((item.text, facing.text))
        tried.append((len(pairs), turn, pairs))
    shown = []
    for count, turn, pairs in sorted(tried, key=lambda found: (-found[0], found[1])):
        if all(virtual.apart(turn, other) > 4 for other in shown):
            shown.append(turn)
            print(f"  {turn:>6.1f}  kind {count:>2}  " + " ".join(f"{one}~{other}" for one, other in pairs))
        if len(shown) == 12:
            break
    print()
    print("# the two runs side by side: item, middle, and how far the second lies from the first (degrees, places)")
    row = made.standing(sevlib.ROW)
    for at in range(1, 14):
        one, other = ring[at], ring[at + 13]
        apart = (other.middle - one.middle) % 360
        places = (sevlib.place_of(row, other.middle) - sevlib.place_of(row, one.middle)) % 68
        print(f"  {one.shown:<6} {one.middle:6.1f}   {other.shown:<6} {other.middle:6.1f}   {apart:6.1f}  {places:5.1f}")


if __name__ == "__main__":
    main()
