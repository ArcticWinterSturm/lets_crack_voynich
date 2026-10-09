"""
Opponent O10, candidate K6: the words of the column of f66r on the places of the row by a thread from the
centre of the wheel, and the pairs of places mirrored over the ninth place.

A   The threads from the opponent's own places of the words, with the gutter as it is seen on both scans
    and with the seeker's numbers: the place of the row for each word, how far the thread is from the ink
    of that sign and how far from the next nearest sign.
B   The same count of twin pairs (the seeker's fixed rule) when more of the sheet is hidden in the binding
    (0 to 150 points) and the leaf sits higher or lower (-40 to +40 points): a table.
C   The mirror of the geometry itself: the words whose threads are mirror images over the horizontal axis
    of the wheel, and the twins among them.
D   The words dealt anew among the fifteen places of the column (the geometry kept): twin pairs.
E   The other quarters of the row turned to the leaf (the ninth place put where the ninth place of the
    second quarter stands, and the middle of the quarter put on the middle of the second quarter).
F   A row of seventeen even places over the span of the second quarter.
G   The axis half a place on (the gap between the ninth and the tenth sign, the axis of K8).
H   Other plain rules for a twin.
"""
import random
import arch
import lines as glyph_lines
import f57v_virtual_wheel as virtual

made = arch.wheel()
ROW = arch.quarter_row(made, 2)
NAMES = [word for word, _, _ in arch.WORDS]


def glyphs(word: str) -> list[str]:
    return glyph_lines.GLYPHS.findall(word)


def twins(one: str, other: str) -> bool:
    a, b = glyphs(one), glyphs(other)
    return a[:2] == b[:2] or (a[0] == b[0] and a[-1] == b[-1])


def placed(row, angles, names) -> dict[int, list[str]]:
    found: dict[int, list[str]] = {}
    for name, angle in zip(names, angles):
        found.setdefault(arch.place_of(row, angle)[0], []).append(name)
    return found


def mirrored(found: dict[int, list[str]], axis: float = 9.0, rule=twins) -> tuple[int, int, list[str]]:
    hits, pairs = [], 0
    for place in range(1, 18):
        other = int(round(2 * axis - place))
        if other <= place or not 1 <= other <= 17:
            continue
        if place in found and other in found:
            pairs += 1
            hit = [(a, b) for a in found[place] for b in found[other] if rule(a, b)]
            if hit:
                hits.append("|".join(hit[0]))
    return len(hits), pairs, hits


print("A  THREADS")
for label, words, kwargs in (
    ("opponent's places, gutter as seen (2912 | 94)", arch.WORDS, {}),
    ("seeker's places and gutter (2930 | 100)", arch.SEEKER_WORDS, arch.SEEKER),
):
    angles = [arch.thread(x, y, **kwargs) for _, x, y in words]
    print(label)
    for (word, _, _), angle in zip(words, angles):
        place, near, second = arch.place_of(ROW, angle)
        edge = "" if second - near > 1.0 else f"   <- the next sign is only {second - near:.2f} deg further"
        print(f"   {word:7} {angle:6.1f}  place {place:2} {ROW[place - 1].shown:5} off the ink {near:4.2f}, next nearest sign {second:4.2f}{edge}")
    count, pairs, hits = mirrored(placed(ROW, angles, NAMES))
    print(f"   twin pairs on mirrored places: {count} of {pairs}   {' '.join(hits)}")
    inked = sum(1 for angle in angles if arch.place_of(ROW, angle)[1] <= 0.4)
    print(f"   threads in the ink of a sign or within 0.4 deg: {inked} of 15")
cover = sum(1 for tenth in range(int(ROW[0].start * 10), int(ROW[-1].end * 10)) if arch.place_of(ROW, tenth / 10)[1] <= 0.4)
whole = int(ROW[-1].end * 10) - int(ROW[0].start * 10)
print(f"   (any angle of the quarter is in the ink of a sign or within 0.4 deg with chance {cover / whole:.2f}: {15 * cover / whole:.1f} of 15 expected)")

print()
print("B  MORE OF THE SHEET HIDDEN IN THE BINDING (columns: points hidden) AND THE LEAF HIGHER OR LOWER (rows)")
hiddens = list(range(-20, 160, 10))
print("lift  " + " ".join(f"{hidden:4}" for hidden in hiddens))
for lift in range(-40, 50, 10):
    cells = []
    for hidden in hiddens:
        angles = [arch.thread(x, y, hidden=hidden, lift=lift) for _, x, y in arch.WORDS]
        cells.append(f"{mirrored(placed(ROW, angles, NAMES))[0]:4}")
    print(f"{lift:+4}  " + " ".join(cells))
print("which pairs hold, leaf as registered, by points hidden:")
for hidden in (0, 20, 40, 60, 80, 100, 150):
    angles = [arch.thread(x, y, hidden=hidden) for _, x, y in arch.WORDS]
    found = placed(ROW, angles, NAMES)
    count, pairs, hits = mirrored(found)
    print(f"   hidden {hidden:3}: {count} of {pairs}  {' '.join(hits):48}  places: " + " ".join(f"{name}={ROW[arch.place_of(ROW, angle)[0] - 1].shown}" for name, angle in zip(NAMES, angles)))

print()
print("C  THE MIRROR OF THE GEOMETRY (threads mirrored over the horizontal axis of the wheel, 90 deg)")
angles = [arch.thread(x, y) for _, x, y in arch.WORDS]
for index, (word, angle) in enumerate(zip(NAMES, angles)):
    image = 180 - angle
    other = min(range(15), key=lambda k: abs(angles[k] - image))
    if other > index:
        print(f"   {word:7} {angle:6.1f} <-> {NAMES[other]:7} {angles[other]:6.1f}  (mirror image of the first: {image:6.1f})  twins: {'yes' if twins(word, NAMES[other]) else 'no'}")

print()
print("D  THE WORDS DEALT ANEW AMONG THE FIFTEEN PLACES OF THE COLUMN (2000 deals, geometry kept)")
rng = random.Random(57)
counts = []
for _ in range(2000):
    dealt = NAMES[:]
    rng.shuffle(dealt)
    counts.append(mirrored(placed(ROW, angles, dealt))[0])
print("   twin pairs: " + "  ".join(f"{value}: {counts.count(value)}" for value in sorted(set(counts))) + f"   (as written: {mirrored(placed(ROW, angles, NAMES))[0]})")

print()
print("E  OTHER QUARTERS OF THE ROW TURNED TO THE LEAF")
for number in (1, 2, 3, 4):
    quarter = arch.quarter_row(made, number)
    for label, turn in (
        ("ninth place on the ninth place of quarter 2", ROW[8].middle - quarter[8].middle),
        ("169v on 169v of quarter 2", ROW[9].middle - quarter[9].middle),
        ("middle of the quarter on the middle of quarter 2", (ROW[0].start + ((ROW[-1].end - ROW[0].start) % 360) / 2) - (quarter[0].start + ((quarter[-1].end - quarter[0].start) % 360) / 2)),
    ):
        turned = [virtual.Standing(item.text, (item.start + turn) % 360, (item.end + turn) % 360, item.doubted) for item in quarter]
        found = placed(turned, angles, NAMES)
        count, pairs, hits = mirrored(found)
        print(f"   quarter {number}, {label:48}: {count} of {pairs}   {' '.join(hits)}")

print()
print("F  A ROW OF SEVENTEEN EVEN PLACES OVER THE SPAN OF THE SECOND QUARTER")
span = (ROW[-1].end - ROW[0].start) % 360
even = [virtual.Standing(item.text, ROW[0].start + span * place / 17 + 1.0, ROW[0].start + span * (place + 1) / 17 - 1.0) for place, item in enumerate(ROW)]
count, pairs, hits = mirrored(placed(even, angles, NAMES))
print(f"   {count} of {pairs}   {' '.join(hits)}")

print()
print("G  THE AXIS MOVED")
for axis in (8.0, 8.5, 9.0, 9.5, 10.0):
    count, pairs, hits = mirrored(placed(ROW, angles, NAMES), axis)
    print(f"   axis at place {axis:4}: {count} of {pairs}   {' '.join(hits)}")

print()
print("H  OTHER PLAIN RULES FOR A TWIN (as written | dealt anew, mean of 2000)")
rules = {
    "seeker: first two glyphs, or first and last": twins,
    "same first glyph": lambda a, b: glyphs(a)[0] == glyphs(b)[0],
    "same first two glyphs": lambda a, b: glyphs(a)[:2] == glyphs(b)[:2],
    "same last glyph": lambda a, b: glyphs(a)[-1] == glyphs(b)[-1],
    "same first and last glyph": lambda a, b: glyphs(a)[0] == glyphs(b)[0] and glyphs(a)[-1] == glyphs(b)[-1],
    "same last two glyphs": lambda a, b: glyphs(a)[-2:] == glyphs(b)[-2:],
}
for label, rule in rules.items():
    real = mirrored(placed(ROW, angles, NAMES), rule=rule)
    dealt_counts = []
    for _ in range(2000):
        dealt = NAMES[:]
        rng.shuffle(dealt)
        dealt_counts.append(mirrored(placed(ROW, angles, dealt), rule=rule)[0])
    among = sum(1 for a in range(15) for b in range(a + 1, 15) if rule(NAMES[a], NAMES[b]))
    print(f"   {label:46}: {real[0]} of {real[1]}  {' '.join(real[2]):44} | {sum(dealt_counts) / len(dealt_counts):.2f}   (twins among all 105 pairs of words: {among})")
