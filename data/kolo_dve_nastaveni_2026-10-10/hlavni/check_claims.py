"""
Recount of three things the crackers of the workflow kolo-dve-nastaveni saw, before they go on the page.

1. Rings 1 and 3 of the wheel of f57v cut into quarters by count (13/13/13/12 and 8/8/8/7 items, the start
   bar no cell): how far apart are the matching cuts? Null: the items of each ring laid out again in another
   order, widths and gaps kept; share of deals whose three inner cuts are all at least as close.
2. The column of signs of f66r read as steps along the row of seventeen taken as a circle: how many
   neighbouring signs stand 1 to 8 places ahead? Null: the same signs dealt anew among the lines.
3. The signs of one block as one position of the wheel (every sign on ring 4 under the next sign of the block
   on the row, the last under the first, any copy): the blocks as the project reads them and as RemoteFox
   corrects them (salf: y f). No null here; a block of two signs does it by chance about every second time.

Nothing is merged except p = f and 169 = 169v on the row. Reads pack.json next to the crackers' folders.

Run: python3 -I check_claims.py > check_claims_run.txt
"""

from __future__ import annotations

import json
import random
import itertools
from pathlib import Path

PACK = Path(__file__).parent.parent / "pack.json"
SEED = 20261010
DEALS = 5000
SIGN_DEALS = 20000
TOLERANCE = 2.65
SAME = {"p": "f", "169": "169v"}
ROW = ["o", "l", "d", "r", "v", "x", "k", "m", "f", "169v", "t", "r?", "170", "171", "y", "c", "172"]
QUARTERS = {"ring1": (13, 26, 39), "ring3": (8, 16, 24)}
PROJECT = [("rary", "y o"), ("sals", "s sh"), ("qor", "y d o"), ("dary", "f 169"), ("ykeol", "x air d"), ("saly", "sh y"), ("salf", "f f"), ("fary", "y o"), ("qotesy", "d s f"), ("ykaly", "c 172"), ("doly", "x t"), ("saiin", "o 195 l"), ("qokal", "r t"), ("qolsa", "o x p"), ("raral", "d")]
CORRECTED = {"ykeol": "x air", "saly": "d sh", "salf": "y f", "fary": "f y o", "qolsa": "o x", "raral": "p d"}


def main() -> None:
    pack = json.loads(PACK.read_text())
    shared_cuts(pack)
    walk_of_signs()
    positions(pack)


def shared_cuts(pack: dict) -> None:
    print("1. Quarters by count: the cuts of ring 1 and ring 3")
    real = {name: cuts(layout(pack[name]), QUARTERS[name]) for name in QUARTERS}
    apart = [distance(one, other) for one, other in zip(real["ring1"], real["ring3"])]
    print("   ring 1 cuts at " + ", ".join(f"{angle:.1f}" for angle in real["ring1"]) + "; ring 3 at " + ", ".join(f"{angle:.1f}" for angle in real["ring3"]))
    print("   apart: " + ", ".join(f"{value:.1f}" for value in apart) + f" degrees; the widest {max(apart):.1f}")

    rng = random.Random(SEED)
    close = 0
    for _ in range(DEALS):
        dealt = {name: cuts(layout(pack[name], rng), QUARTERS[name]) for name in QUARTERS}
        if max(distance(one, other) for one, other in zip(dealt["ring1"], dealt["ring3"])) <= max(apart):
            close += 1
    print(f"   items of both rings in another order, widths and gaps kept: all three cuts as close in {close} of {DEALS} deals\n")


def layout(ring: list[dict], rng: random.Random | None = None) -> list[tuple[float, float]]:
    """
    The items of a ring as (start, end) along the ring from its first item; with rng their order is dealt anew
    and they are laid out again with the same gaps between the places.
    """
    origin = ring[0]["start"]
    widths = [(item["end"] - item["start"]) % 360 for item in ring]
    gaps = [(following["start"] - item["end"]) % 360 for item, following in zip(ring, ring[1:])]
    if rng is not None:
        rng.shuffle(widths)

    out, at = [], origin
    for place, width in enumerate(widths):
        out.append((at % 360, (at + width) % 360))
        at += width + (gaps[place] if place < len(gaps) else 0)
    return out


def cuts(items: list[tuple[float, float]], places: tuple[int, ...]) -> list[float]:
    """
    The angle of the middle of the gap before each item that opens a quarter.
    """
    return [(items[place - 1][1] + (items[place][0] - items[place - 1][1]) % 360 / 2) % 360 for place in places]


def distance(one: float, other: float) -> float:
    return abs((one - other + 180) % 360 - 180)


def walk_of_signs() -> None:
    print("2. The column of signs of f66r as steps along the row taken as a circle")
    column = [SAME.get(sign, sign) for _, signs in PROJECT for sign in signs.split()]
    real, steps = ahead(column)
    print("   steps between neighbouring signs that both stand on the row: " + " ".join(str(step) for step in steps))
    print(f"   1 to 8 places ahead: {real} of {len(steps)}")

    rng = random.Random(SEED)
    high = 0
    for _ in range(SIGN_DEALS):
        dealt = column[:]
        rng.shuffle(dealt)
        count, found = ahead(dealt)
        if found and count / len(found) >= real / len(steps):
            high += 1
    print(f"   signs dealt anew among the lines: a share at least as large in {high} of {SIGN_DEALS} deals\n")


def ahead(column: list[str]) -> tuple[int, list[int]]:
    steps = [(ROW.index(following) - ROW.index(sign)) % len(ROW) for sign, following in zip(column, column[1:]) if sign in ROW and following in ROW]
    return sum(1 <= step <= 8 for step in steps), steps


def positions(pack: dict) -> None:
    print("3. The signs of a block as one position of the wheel")
    row: dict[str, list[float]] = {}
    for cell in pack["row"]:
        row.setdefault(SAME.get(cell["sign"], cell["sign"]), []).append(cell["middle"])
    ring: dict[str, list[float]] = {}
    for item in pack["ring4"]:
        ring.setdefault(SAME.get(item["text"], item["text"]), []).append(item["middle"])

    holds = {"project": [0, 0], "corrected": [0, 0]}
    for word, signs in PROJECT:
        line = f"   {word:8}"
        for reading, group in (("project", signs), ("corrected", CORRECTED.get(word, signs))):
            found = position([SAME.get(sign, sign) for sign in group.split()], row, ring)
            if found is None:
                line += f" | {group:8} cannot be tried        "
                continue

            turn, off = found
            trivial = len(set(group.split())) == 1
            if not trivial:
                holds[reading][1] += 1
                holds[reading][0] += off <= TOLERANCE
            line += f" | {group:8} turn {turn:6.1f}, off {off:5.2f} " + ("same sign" if trivial else "holds    " if off <= TOLERANCE else "no       ")
        print(line)
    for reading, (count, of) in holds.items():
        print(f"   {reading}: holds in {count} of {of} blocks that can be tried (blocks of one sign or of one sign twice left out)")


def position(signs: list[str], row: dict[str, list[float]], ring: dict[str, list[float]]) -> tuple[float, float] | None:
    if len(signs) < 2 or any(sign not in row or sign not in ring for sign in signs):
        return None

    turns = [[(above - below) % 360 for below in ring[inner] for above in row[outer]] for inner, outer in zip(signs, signs[1:] + signs[:1])]
    best = min(itertools.product(*turns), key=spread)
    start = min(best, key=lambda first: max((angle - first) % 360 for angle in best))
    return (start + spread(best) / 2) % 360, spread(best) / 2


def spread(angles: tuple[float, ...]) -> float:
    return min(max((angle - start) % 360 for angle in angles) for start in angles)


if __name__ == "__main__":
    main()
