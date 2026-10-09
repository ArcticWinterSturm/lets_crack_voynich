"""
Opponent O20, K7 from the other side: the wheel is left as drawn and the five breaks of f66r are dealt anew
among the 33 places between two neighbouring signs of the column (2000 deals). Counted: how many of the
five breaks meet a gap of ring 3; the same for ring 1 and ring 4. And how many of all 33 places between two
neighbouring signs meet a gap of each ring at all.
"""
import random
import arch
import f57v_virtual_wheel as virtual

made = arch.wheel()
angles = [arch.thread(x, y) for _, x, y in arch.SIGNS]
REAL = [7, 13, 17, 18, 21]


def gaps(items):
    found = []
    for one, other in zip(items, items[1:] + items[:1]):
        if (other.start - one.end) % 360 > 180:
            continue
        found.append((one.end, one.end + (other.start - one.end) % 360))
    return found


def meets(after: int, found) -> bool:
    low, high = angles[after - 1], angles[after]
    return any(min(high, gap_high) - max(low, gap_low) >= 0 for gap_low, gap_high in found)


rng = random.Random(7)
for ring in ("prstenec1", "prstenec3", "prstenec4"):
    found = gaps(made.standing(ring))
    every = [after for after in range(1, 34) if meets(after, found)]
    real = sum(1 for after in REAL if meets(after, found))
    counts = []
    for _ in range(2000):
        dealt = rng.sample(range(1, 34), 5)
        counts.append(sum(1 for after in dealt if meets(after, found)))
    print(f"{ring}: places between two signs that meet a gap: {len(every)} of 33 ({' '.join(str(after) for after in every)})")
    print(f"   the five breaks as written: {real} of 5; dealt anew: " + "  ".join(f"{value}: {counts.count(value)}" for value in sorted(set(counts))) + f"   mean {sum(counts) / len(counts):.2f}")
