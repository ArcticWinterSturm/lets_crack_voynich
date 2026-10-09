"""
Opponent O12, candidate K8: ring 1 folded over the axis of the quarter.

Depth  For an axis the items of a ring on its two sides are paired from the axis outwards (the nearest
       with the nearest, by the middle of the ink; an item whose ink covers the axis is the middle and is
       left out). A pair holds when both are marks (a single glyph, or the two-glyph marks vs, ar, yf, vo)
       or both are words, and their distances from the axis differ by no more than 4 degrees. The depth is
       the number of pairs that hold in a row from the axis.
A      The depth for ring 1 in every quarter about the gap between the ninth and the tenth sign of the row,
       with the pairs written out; the same for rings 3 and 4.
B      The axis slid over the whole wheel by half a degree: at how many of the 720 places the depth is 4 or
       more, and where.
C      The items of ring 1 of a quarter laid in a new order with the same gaps (1000 orders): the depth
       about the same axis.
D      The words that stand against each other: twins by fixed rules; the same rules on all pairs of words
       of ring 1.
E      Where the pairs of marks of ring 1 stand under the row (which places of the row).
F      Every item of the wheel that reads the same from both ends (in glyphs).
"""
import random
import arch
import lines as glyph_lines
import f57v_reading as reading
import f57v_virtual_wheel as virtual

made = arch.wheel()
TOLERANCE = 4.0
REACH = 47.0


def glyphs(word: str) -> list[str]:
    return glyph_lines.GLYPHS.findall(word)


def is_mark(name: str, item: virtual.Standing) -> bool:
    return len(glyphs(item.text)) == 1 or (name, item.text) in reading.RED or item.text in ("169v", "170", "171", "172")


def signed(angle: float, axis: float) -> float:
    return (angle - axis + 180) % 360 - 180


def folded(name: str, items: list[virtual.Standing], axis: float) -> tuple[int, list[str]]:
    left = sorted((-signed(item.middle, axis), item) for item in items if not item.covers(axis) and -REACH <= signed(item.middle, axis) < 0)
    right = sorted((signed(item.middle, axis), item) for item in items if not item.covers(axis) and 0 <= signed(item.middle, axis) <= REACH)
    depth, said, broken = 0, [], False
    for (far_left, one), (far_right, other) in zip(left, right):
        holds = is_mark(name, one) == is_mark(name, other) and abs(far_left - far_right) <= TOLERANCE
        if holds and not broken:
            depth += 1
        else:
            broken = True
        said.append(f"{one.shown} {far_left:.1f} | {other.shown} {far_right:.1f}{'' if holds else ' (no)'}")
    return depth, said


def axis_of(number: int) -> float:
    row = arch.quarter_row(made, number)
    return (row[8].end + ((row[9].start - row[8].end) % 360) / 2) % 360


print("A  THE DEPTH OF THE MIRROR ABOUT THE GAP BETWEEN THE NINTH AND TENTH SIGN OF THE ROW")
for name in ("prstenec1", "prstenec3", "prstenec4"):
    for number in (1, 2, 3, 4):
        axis = axis_of(number)
        depth, said = folded(name, made.standing(name), axis)
        middle = [item.shown for item in made.standing(name) if item.covers(axis)]
        print(f"   {name} quarter {number} axis {axis:6.1f}: depth {depth}   middle: {' '.join(middle) or '-'}   " + "; ".join(said[: depth + 2]))

print()
print("B  THE AXIS SLID OVER THE WHOLE WHEEL (720 places): where ring 1 has depth 4 or more")
ring1 = made.standing("prstenec1")
deep = [(step / 2, folded("prstenec1", ring1, step / 2)[0]) for step in range(720)]
runs, at = [], None
for angle, depth in deep:
    if depth >= 4:
        if at is None:
            at = [angle, angle, depth]
        at[1], at[2] = angle, max(at[2], depth)
    elif at is not None:
        runs.append(tuple(at))
        at = None
print(f"   places with depth 4 or more: {sum(1 for _, depth in deep if depth >= 4)} of 720; depth 3 or more: {sum(1 for _, depth in deep if depth >= 3)}")
for low, high, depth in runs:
    nearest = min((1, 2, 3, 4), key=lambda number: abs(signed((low + high) / 2, axis_of(number))))
    print(f"      {low:6.1f}..{high:6.1f} (best depth {depth}); the axis of quarter {nearest} is at {axis_of(nearest):.1f}")
for name in ("prstenec3", "prstenec4"):
    items = made.standing(name)
    counts = [folded(name, items, step / 2)[0] for step in range(720)]
    print(f"   {name}: places with depth 4 or more: {sum(1 for depth in counts if depth >= 4)} of 720")

print()
print("C  THE ITEMS OF RING 1 OF A QUARTER LAID IN A NEW ORDER WITH THE SAME GAPS (1000 orders)")
rng = random.Random(8)
for number in (1, 2, 3, 4):
    row = arch.quarter_row(made, number)
    low, high = row[0].start, row[-1].end
    inside = [item for item in ring1 if (item.middle - low) % 360 <= (high - low) % 360]
    widths = [(item.end - item.start) % 360 for item in inside]
    spaces = [(other.start - one.end) % 360 for one, other in zip(inside, inside[1:])]
    axis = axis_of(number)
    real = folded("prstenec1", inside, axis)[0]
    depths = []
    for _ in range(1000):
        order = list(range(len(inside)))
        rng.shuffle(order)
        gaps = spaces[:]
        rng.shuffle(gaps)
        at = inside[0].start
        laid = []
        for place, index in enumerate(order):
            laid.append(virtual.Standing(inside[index].text, at % 360, (at + widths[index]) % 360))
            at += widths[index] + (gaps[place] if place < len(gaps) else 0)
        depths.append(folded("prstenec1", laid, axis)[0])
    print(f"   quarter {number}: as drawn (items of the quarter only) {real}; new orders: " + "  ".join(f"{value}: {depths.count(value)}" for value in sorted(set(depths))))

print()
print("D  THE WORDS THAT STAND AGAINST EACH OTHER")
against = [("soeos", "sos"), ("okees", "soefchees"), ("saly", "okey"), ("opaiin", "karody"), ("pchchy", "okeey"), ("oty", "daram")]
words1 = [item.text for item in ring1 if not is_mark("prstenec1", item)]
rules = {
    "same first two glyphs, or first and last (rule of K6)": lambda a, b: glyphs(a)[:2] == glyphs(b)[:2] or (glyphs(a)[0] == glyphs(b)[0] and glyphs(a)[-1] == glyphs(b)[-1]),
    "same first glyph": lambda a, b: glyphs(a)[0] == glyphs(b)[0],
    "same last glyph": lambda a, b: glyphs(a)[-1] == glyphs(b)[-1],
    "same last two glyphs": lambda a, b: glyphs(a)[-2:] == glyphs(b)[-2:],
}
for label, rule in rules.items():
    hits = [f"{a}|{b}" for a, b in against if rule(a, b)]
    every = [(a, b) for index, a in enumerate(words1) for b in words1[index + 1 :]]
    share = sum(1 for a, b in every if rule(a, b)) / len(every)
    print(f"   {label:54}: {len(hits)} of {len(against)}  {' '.join(hits):40}  (any two words of ring 1: {100 * share:.0f} %)")

print()
print("E  WHERE THE MARKS OF RING 1 STAND UNDER THE ROW")
row_all = made.standing("prstenec2")
for item in ring1:
    if not is_mark("prstenec1", item):
        continue
    nearest = min(range(len(row_all)), key=lambda place: arch.off(row_all[place], item.middle))
    quarter, place = nearest // 17 + 1, nearest % 17 + 1
    print(f"   {item.shown:3} {item.middle:6.1f}  quarter {quarter} place {place:2} {row_all[nearest].shown:5} ({arch.off(row_all[nearest], item.middle):.1f} off the ink), {signed(item.middle, axis_of(quarter)):+6.1f} from the axis")

print()
print("F  ITEMS THAT READ THE SAME FROM BOTH ENDS (two glyphs or more)")
for name in ("prstenec1", "prstenec2", "prstenec3", "prstenec4"):
    for item in made.standing(name):
        made_of = glyphs(item.text)
        if len(made_of) >= 2 and made_of == made_of[::-1] and item.text not in ("169v", "170", "171", "172"):
            quarter = min((1, 2, 3, 4), key=lambda number: abs(signed(item.middle, axis_of(number))))
            print(f"   {name} {item.shown:8} {item.middle:6.1f}   {signed(item.middle, axis_of(quarter)):+6.1f} from the axis of quarter {quarter}")
print("   words of ring 1: " + " ".join(words1))
