"""
Opponent's check of candidate K2 (ring 4 of f57v carries the same run of nine places twice: v l r m aiin d
170 c f in the first quarter and x l r 171 ar o r? y t in the second).

1  The two runs side by side, with the sign of the row over every item, counted three ways: the same item,
   the same kind by the kinds of the seeker, the same kind by kinds that do not lean on this pair of runs
   (letters by what the letter is; no class "round", no class "ending on a").
2  Every pair of runs of nine items that do not overlap (every shift of 9 to 26 items, every start): the most
   places of the same item and of the same kind; where the best pairs lie.
3  The same with the items of the ring dealt anew among its places (ORDERS times): how many places the best
   pair of runs has then.
4  The ring turned by 15 degrees: which of its items then stand under the same sign of the row.
5  How often an ordered pair of neighbours stands twice in a ring dealt anew (l r stands twice).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import random
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from collections import Counter

RING, ROW = "prstenec4", "prstenec2"
RUN = 9
ORDERS = 400
SEEKER = {
    "v": "mark", "x": "mark", "c": "mark", "170": "mark", "171": "mark",
    "k": "tall", "t": "tall", "f": "tall",
    "aiin": "a", "ar": "a", "dar": "a", "teodar": "a", "otodal": "a",
    "o": "round", "d": "round",
    "l": "l", "r": "r", "s": "s", "m": "m", "y": "y", "sheky": "y", "oteeody": "y",
}
PLAIN = {
    "v": "mark", "x": "mark", "c": "mark", "170": "mark", "171": "mark",
    "k": "tall", "t": "tall", "f": "tall",
    "aiin": "word", "ar": "word", "dar": "word", "teodar": "word", "otodal": "word", "sheky": "word", "oteeody": "word",
    "o": "o", "d": "d", "l": "l", "r": "r", "s": "s", "m": "m", "y": "y",
}


def best(texts: list[str], kinds: dict[str, str] | None) -> tuple[int, int, int]:
    """
    The most places two runs of RUN items that do not overlap share (same item, or same kind), with the
    shift and the start of the first run.
    """
    size = len(texts)
    found = (-1, 0, 0)
    for shift in range(RUN, size - RUN + 1):
        same = [(texts[at] == texts[(at + shift) % size]) if kinds is None else (kinds[texts[at]] == kinds[texts[(at + shift) % size]]) for at in range(size)]
        for start in range(size):
            count = sum(same[(start + step) % size] for step in range(RUN))
            if count > found[0]:
                found = (count, shift, start)
    return found


def repeated(texts: list[str]) -> int:
    """
    How many ordered pairs of neighbours (both single written signs) stand at least twice in the ring.
    """
    pairs = Counter((one, other) for one, other in zip(texts, texts[1:] + texts[:1]))
    return sum(1 for count in pairs.values() if count >= 2)


def main() -> None:
    rng = random.Random(4)
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    ring = wheel.standing(RING)
    row = wheel.standing(ROW)
    texts = [item.text for item in ring]
    print("ring 4 from its first item: " + " ".join(item.shown for item in ring))

    def over(item) -> str:
        nearest = min(range(len(row)), key=lambda place: virtual.apart(row[place].middle, item.middle))
        return f"Q{nearest // 17 + 1}.{nearest % 17 + 1} {row[nearest].shown}"

    print("\n# 1 the two runs, place by place (shift 13 items)")
    counts = Counter()
    for step in range(RUN):
        one, other = ring[1 + step], ring[14 + step]
        same = one.text == other.text
        seeker = SEEKER[one.text] == SEEKER[other.text]
        plain = PLAIN[one.text] == PLAIN[other.text]
        counts["same item"] += same
        counts["kind of the seeker"] += seeker
        counts["plain kind"] += plain
        print(f"  {step + 1}  {one.shown:<5} under {over(one):<10} {other.shown:<5} under {over(other):<10} same item {'yes' if same else 'no':<3} seeker's kind {'yes' if seeker else 'no':<3} plain kind {'yes' if plain else 'no'}")
    print("  " + ", ".join(f"{name}: {count} of {RUN}" for name, count in counts.items()))
    print(f"  before the runs: {ring[0].shown} against {ring[13].shown}; after them: {' '.join(item.shown for item in ring[10:13])} against {' '.join(item.shown for item in ring[23:26])}")

    print("\n# 2 the best pair of runs of nine anywhere on the ring (shifts 9 to 26 items)")
    for name, kinds in (("same item", None), ("kind of the seeker", SEEKER), ("plain kind", PLAIN)):
        count, shift, start = best(texts, kinds)
        print(f"  {name}: {count} of {RUN} at shift {shift}, runs starting at {ring[start].shown} ({start}) and {ring[(start + shift) % len(ring)].shown}")
    doubted = [("170" if item.doubted else item.text) for item in ring]
    for name, kinds in (("same item", None), ("kind of the seeker", SEEKER), ("plain kind", PLAIN)):
        count, shift, start = best(doubted, kinds)
        print(f"  the doubted sign read 170, {name}: {count} of {RUN} at shift {shift}, start {start}")

    print(f"\n# 3 the items of ring 4 dealt anew among its places, {ORDERS} times: places the best pair of runs shares")
    for name, kinds in (("same item", None), ("kind of the seeker", SEEKER), ("plain kind", PLAIN)):
        own = best(texts, kinds)[0]
        found = []
        for _ in range(ORDERS):
            moved = list(texts)
            rng.shuffle(moved)
            found.append(best(moved, kinds)[0])
        spread = Counter(found)
        print(f"  {name}: own {own}; dealt anew " + ", ".join(f"{count}: {many}" for count, many in sorted(spread.items())) + f"; at least {own}: {sum(1 for one in found if one >= own)} of {ORDERS}")

    print("\n# 4 ring 4 turned by half degrees: items under the same sign of the row (the nearest sign of the row within 3 degrees)")
    tried = []
    for half in range(720):
        turned = wheel.copy()
        turned.turn(RING, half / 2)
        same = [(item.shown, facing.middle) for item, facing in virtual.facing_same(turned, RING, ROW)]
        tried.append((len(same), half / 2, same))
    print(f"  as drawn: {tried[0][0]}: " + " ".join(f"{text}@{angle:.0f}" for text, angle in tried[0][2]))
    for turn in (13.5, 15.0, 23.0, 30.0, 105.0, 105.5):
        count, _, same = tried[int(turn * 2)]
        print(f"  by {turn:>5.1f}: {count}: " + " ".join(f"{text}@{angle:.0f}" for text, angle in same))
    spread = Counter(count for count, _, _ in tried)
    print("  how many of the 720 turns give how many: " + ", ".join(f"{count}: {many}" for count, many in sorted(spread.items())))

    print("\n# 5 ordered pairs of neighbours standing twice")
    own = repeated(texts)
    pairs = Counter((one, other) for one, other in zip(texts, texts[1:] + texts[:1]))
    print(f"  own: {own} ({', '.join(' '.join(pair) for pair, count in pairs.items() if count >= 2)})")
    found = []
    for _ in range(ORDERS):
        moved = list(texts)
        rng.shuffle(moved)
        found.append(repeated(moved))
    spread = Counter(found)
    print("  dealt anew: " + ", ".join(f"{count}: {many}" for count, many in sorted(spread.items())))
    twice = 0
    for _ in range(ORDERS * 5):
        moved = list(texts)
        rng.shuffle(moved)
        here = Counter((one, other) for one, other in zip(moved, moved[1:] + moved[:1]))
        twice += here["l", "r"] >= 2
    print(f"  l r itself at least twice: {twice} of {ORDERS * 5}")


if __name__ == "__main__":
    main()
