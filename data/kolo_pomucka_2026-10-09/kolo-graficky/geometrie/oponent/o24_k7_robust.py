"""
Opponent O24, K7 once more: lines of f66r on the item of their paragraph (ring 3), for the sheet put
together otherwise (more hidden in the binding, the leaf higher or lower, measured from the edge of the
page of the wheel at 2900 to the edge of the page of the leaf at 97), each with the share of the 720 turns
of ring 3 that give as many or more. Then the price of having tried three rings: for every turn all three
rings 1, 3 and 4 are turned by the same angle and the best of the three counts is taken, against the best
of the three as drawn; the same for the five breaks dealt anew.
"""
import random
import arch
import f57v_virtual_wheel as virtual

made = arch.wheel()
EDGES = {"gutter_wheel": 2900, "gutter_leaf": 97}
UNITS = [list(members) for members in arch.PARAGRAPHS.values()]
RINGS = {name: made.standing(name) for name in ("prstenec1", "prstenec3", "prstenec4")}


def on_item(items, angle):
    for index, item in enumerate(items):
        if item.covers(angle):
            return index
    return None


def own(items, units, angles) -> int:
    total = 0
    for members in units:
        found = [hit for hit in (on_item(items, angles[number - 1]) for number in members) if hit is not None]
        if found:
            total += max(found.count(value) for value in set(found))
    return total


def turned(items, by):
    return [virtual.Standing(item.text, (item.start + by) % 360, (item.end + by) % 360) for item in items]


print("ring 3, lines on the item of their paragraph / turns of the ring (of 720) that give as many or more")
hiddens = list(range(0, 110, 10))
print("lift   " + " ".join(f"{hidden:>7}" for hidden in hiddens))
ring3 = RINGS["prstenec3"]
all_turned = [turned(ring3, step / 2) for step in range(720)]
for lift in (-30, -20, -10, 0, 10, 20, 30):
    cells = []
    for hidden in hiddens:
        angles = [arch.thread(x, y, hidden=hidden, lift=lift, **EDGES) for _, x, y in arch.SIGNS]
        real = own(ring3, UNITS, angles)
        more = sum(1 for items in all_turned if own(items, UNITS, angles) >= real)
        cells.append(f"{real:>2}/{more:<4}")
    print(f"{lift:+4}   " + " ".join(cells))

print()
angles = [arch.thread(x, y, **EDGES) for _, x, y in arch.SIGNS]
as_drawn = {name: own(items, UNITS, angles) for name, items in RINGS.items()}
print("as drawn:", as_drawn, " best of the three:", max(as_drawn.values()))
best_turned = []
for step in range(720):
    best_turned.append(max(own(turned(items, step / 2), UNITS, angles) for items in RINGS.values()))
print(f"all three rings turned together, the best of the three: as many or more than the best as drawn in {sum(1 for value in best_turned if value >= max(as_drawn.values()))} of 720")
rng = random.Random(24)
best_dealt = []
for _ in range(2000):
    cuts = sorted(rng.sample(range(1, 34), 5))
    units, start = [], 1
    for cut in cuts + [34]:
        units.append(list(range(start, cut + 1)))
        start = cut + 1
    best_dealt.append(max(own(items, units, angles) for items in RINGS.values()))
print(f"breaks dealt anew, the best of the three rings: as many or more in {sum(1 for value in best_dealt if value >= max(as_drawn.values()))} of 2000")
