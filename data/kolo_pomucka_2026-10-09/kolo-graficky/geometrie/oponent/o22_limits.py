"""
Opponent O22: the limits quoted in the opposition, measured from the edge of the page of the wheel (2900)
to the edge of the page of the leaf (97): how many points of sheet hidden in the binding K6 (twin pairs on
mirrored places) and K7 (breaks that meet a gap of ring 3) stand, for the leaf as registered and 10, 20 and
30 points higher and lower.
"""
import arch
import lines as glyph_lines

made = arch.wheel()
ROW = arch.quarter_row(made, 2)
NAMES = [word for word, _, _ in arch.WORDS]
EDGES = {"gutter_wheel": 2900, "gutter_leaf": 97}


def glyphs(word):
    return glyph_lines.GLYPHS.findall(word)


def twins(one, other):
    a, b = glyphs(one), glyphs(other)
    return a[:2] == b[:2] or (a[0] == b[0] and a[-1] == b[-1])


def k6(hidden, lift):
    found = {}
    for word, x, y in arch.WORDS:
        found.setdefault(arch.place_of(ROW, arch.thread(x, y, hidden=hidden, lift=lift, **EDGES))[0], []).append(word)
    count = 0
    for place in range(1, 9):
        other = 18 - place
        if place in found and other in found and any(twins(a, b) for a in found[place] for b in found[other]):
            count += 1
    return count


ring3 = made.standing("prstenec3")
GAPS = [(one.end, one.end + (other.start - one.end) % 360) for one, other in zip(ring3, ring3[1:] + ring3[:1]) if (other.start - one.end) % 360 < 180]
BREAKS = [(7, 8), (13, 14), (17, 18), (18, 19), (21, 22)]


def k7(hidden, lift):
    angles = [arch.thread(x, y, hidden=hidden, lift=lift, **EDGES) for _, x, y in arch.SIGNS]
    return sum(1 for before, after in BREAKS if any(min(angles[after - 1], high) - max(angles[before - 1], low) >= 0 for low, high in GAPS))


hiddens = list(range(0, 125, 5))
print("hidden (points beyond edge to edge): " + " ".join(f"{hidden:3}" for hidden in hiddens))
for lift in (-30, -20, -10, 0, 10, 20, 30):
    print(f"K6 lift {lift:+3}:                         " + " ".join(f"{k6(hidden, lift):3}" for hidden in hiddens))
for lift in (-30, -20, -10, 0, 10, 20, 30):
    print(f"K7 lift {lift:+3}:                         " + " ".join(f"{k7(hidden, lift):3}" for hidden in hiddens))
for number in (15, 16, 17, 18):
    sign, x, y = arch.SIGNS[number - 1]
    print(f"sign {number} ({sign}): thread {arch.thread(x, y, **EDGES):.1f} (edge to edge), {arch.thread(x, y, hidden=100, **EDGES):.1f} with 100 hidden, {arch.thread(x, y, lift=20, **EDGES):.1f} with the leaf 20 lower, {arch.thread(x, y, lift=-20, **EDGES):.1f} with the leaf 20 higher")
print("f of the row:", ROW[8].start, ROW[8].end, " 169v:", ROW[9].start, ROW[9].end)
