"""
Opponent O23, K7 by its own step 2 ("while the thread lies on the item the paragraph lasts"): for every
paragraph of f66r the item of a ring on which most of its lines lie with their threads (the item of the
paragraph), and how many lines of the leaf lie on the item of their paragraph. Counted for ring 3 as drawn,
for ring 3 turned by every half degree (720 turns), for the five breaks dealt anew among the lines (2000
deals, the wheel as drawn), and for rings 1 and 4. Also stricter readings of "the break falls into a gap":
the middle of the break in a gap, the last thread of the old paragraph in a gap, the first thread of the
new one in a gap.
"""
import random
import arch
import f57v_virtual_wheel as virtual

made = arch.wheel()
angles = [arch.thread(x, y) for _, x, y in arch.SIGNS]
UNITS = [list(members) for members in arch.PARAGRAPHS.values()]


def on_item(items, angle):
    for index, item in enumerate(items):
        if item.covers(angle):
            return index
    return None


def lines_on_own(items, units) -> tuple[int, list[str]]:
    total, said = 0, []
    for members in units:
        hits = [on_item(items, angles[number - 1]) for number in members]
        found = [hit for hit in hits if hit is not None]
        if not found:
            said.append(f"-:0/{len(members)}")
            continue
        best = max(set(found), key=found.count)
        total += found.count(best)
        said.append(f"{items[best].shown}:{found.count(best)}/{len(members)}")
    return total, said


def turned(items, by):
    return [virtual.Standing(item.text, (item.start + by) % 360, (item.end + by) % 360) for item in items]


rng = random.Random(23)
for ring in ("prstenec3", "prstenec1", "prstenec4"):
    items = made.standing(ring)
    real, said = lines_on_own(items, UNITS)
    turns = [lines_on_own(turned(items, step / 2), UNITS)[0] for step in range(720)]
    dealt = []
    for _ in range(2000):
        cuts = sorted(rng.sample(range(1, 34), 5))
        units, start = [], 1
        for cut in cuts + [34]:
            units.append(list(range(start, cut + 1)))
            start = cut + 1
        dealt.append(lines_on_own(items, units)[0])
    print(f"{ring}: lines on the item of their paragraph: {real} of 34   ({'  '.join(said)})")
    print(f"   ring turned: mean {sum(turns) / len(turns):.1f}, as many or more in {sum(1 for value in turns if value >= real)} of 720")
    print(f"   breaks dealt anew: mean {sum(dealt) / len(dealt):.1f}, as many or more in {sum(1 for value in dealt if value >= real)} of 2000")

print()
ring3 = made.standing("prstenec3")
gaps = [(one.end, one.end + (other.start - one.end) % 360) for one, other in zip(ring3, ring3[1:] + ring3[:1]) if (other.start - one.end) % 360 < 180]
inside = lambda angle: any(low <= angle <= high for low, high in gaps)
breaks = [(7, 8), (13, 14), (17, 18), (18, 19), (21, 22)]
print("stricter readings of 'the break falls into a gap of ring 3':")
print("   the span between the two threads touches a gap:", sum(1 for a, b in breaks if any(min(angles[b - 1], high) - max(angles[a - 1], low) >= 0 for low, high in gaps)), "of 5")
print("   the middle of the break lies in a gap:", sum(1 for a, b in breaks if inside((angles[a - 1] + angles[b - 1]) / 2)), "of 5")
print("   the last thread of the old paragraph lies in a gap:", sum(1 for a, b in breaks if inside(angles[a - 1])), "of 5")
print("   the first thread of the new paragraph lies in a gap:", sum(1 for a, b in breaks if inside(angles[b - 1])), "of 5")
print("   neither of the two threads lies in a gap (the break jumps from item to item):", sum(1 for a, b in breaks if not inside(angles[a - 1]) and not inside(angles[b - 1])), "of 5")
