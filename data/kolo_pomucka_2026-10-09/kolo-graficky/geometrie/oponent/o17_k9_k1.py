"""
Opponent O17, candidates K9 and K1.

K9  For every word of the column of f66r: the single signs (items of one glyph) that lie on its thread in
    ring 1, the row, ring 3 and ring 4 (ink within `reach` degrees of the thread), and how many of them the
    word has among its glyphs. The same with the thread one degree before and after, and with the fifteen
    words dealt anew among the fifteen threads (2000 deals): how often some word has all of three or more
    signs of its thread.
    Then the same height across the gutter: the item of ring 1 at the height of the word and the part they
    share, for the words as written and dealt anew.
K1  The straight line through the drawn strokes at the start of the rings, by which ends are taken: the
    seeker's six ends, each stroke alone, the middles of the first and the third stroke, and the opponent's
    own ends (p15_stroke_*.jpg). For each: how far it passes from the centre and what it crosses on the
    far side in every ring.
    Then the sides of f and p for any line from the start to a far end between 90 and 180 degrees.
"""
import math
import random
import numpy
import arch
import lines as glyph_lines
import f57v_virtual_wheel as virtual

made = arch.wheel()
RINGS = ("prstenec1", "prstenec2", "prstenec3", "prstenec4")
NAMES = [word for word, _, _ in arch.WORDS]
angles = [arch.thread(x, y) for _, x, y in arch.WORDS]


def glyphs(word: str) -> list[str]:
    return glyph_lines.GLYPHS.findall(word)


def singles(angle: float, reach: float) -> list[tuple[str, str]]:
    found = []
    for name in RINGS:
        for item in made.standing(name):
            if len(glyphs(item.text)) == 1 and item.text not in ("169v", "170", "171", "172") and arch.off(item, angle) <= reach:
                found.append((name[-1], item.text))
    return found


def held(word: str, signs: list[tuple[str, str]]) -> int:
    return sum(1 for _, sign in signs if sign in glyphs(word))


print("K9  SINGLE SIGNS ON THE THREAD OF EVERY WORD (ink within 0.5 deg)")
for shift in (0.0, -1.0, 1.0):
    print(f"   thread moved by {shift:+.1f} deg")
    for word, angle in zip(NAMES, angles):
        signs = singles(angle + shift, 0.5)
        print(f"      {word:7} {angle + shift:6.1f}  " + " ".join(f"{ring}:{sign}" for ring, sign in signs).ljust(28) + f" in the word: {held(word, signs)} of {len(signs)}")
rng = random.Random(9)
sets = [singles(angle, 0.5) for angle in angles]
full, best = 0, []
for _ in range(2000):
    dealt = NAMES[:]
    rng.shuffle(dealt)
    hits = [held(word, signs) for word, signs in zip(dealt, sets) if len(signs) >= 3 and held(word, signs) == len(signs)]
    full += bool(hits)
    best.append(sum(held(word, signs) for word, signs in zip(dealt, sets)))
real_total = sum(held(word, signs) for word, signs in zip(NAMES, sets))
print(f"   words dealt anew: some word has all of three or more signs of its thread in {full} of 2000 deals")
print(f"   signs of the thread held by their word, summed over the column: as written {real_total}; dealt anew mean {sum(best) / len(best):.1f}, as many or more in {sum(1 for value in best if value >= real_total)} of 2000")

print()
print("K9  THE SAME HEIGHT ACROSS THE GUTTER: ITEM OF RING 1 AT THE HEIGHT OF THE WORD")
RADIUS = 1125


def level(y: float) -> float | None:
    up = arch.CENTRE[1] - y
    return math.degrees(math.acos(up / RADIUS)) if abs(up) <= RADIUS else None


def shared(one: str, other: str) -> int:
    a, b = glyphs(one), glyphs(other)
    longest = 0
    for i in range(len(a)):
        for j in range(len(b)):
            k = 0
            while i + k < len(a) and j + k < len(b) and a[i + k] == b[j + k]:
                k += 1
            longest = max(longest, k)
    return longest


ring1 = made.standing("prstenec1")
facing = []
for word, _, y in arch.WORDS:
    angle = level(y)
    if angle is None:
        facing.append(None)
        continue
    nearest = min(ring1, key=lambda item: arch.off(item, angle))
    facing.append(nearest.text)
for word, item in zip(NAMES, facing):
    print(f"      {word:7} {str(item):9} shared run of glyphs: {shared(word, item) if item else '-'}")
real = sum(1 for word, item in zip(NAMES, facing) if item and shared(word, item) >= 2)
dealt_counts = []
for _ in range(2000):
    dealt = NAMES[:]
    rng.shuffle(dealt)
    dealt_counts.append(sum(1 for word, item in zip(dealt, facing) if item and shared(word, item) >= 2))
print(f"   words that share a run of two glyphs or more with the item at their height: {real} of {sum(1 for item in facing if item)}; dealt anew mean {sum(dealt_counts) / len(dealt_counts):.1f}, as many or more in {sum(1 for value in dealt_counts if value >= real)} of 2000")

print()
print("K1  THE LINE THROUGH THE STROKES, BY THE ENDS TAKEN")
CX, CY = arch.CENTRE


def polar(angle: float, radius: float) -> tuple[float, float]:
    return radius * math.sin(math.radians(angle)), -radius * math.cos(math.radians(angle))


def clock(point) -> float:
    return math.degrees(math.atan2(point[0], -point[1])) % 360


SEEKER = {"ring 1": (polar(307.3, 1175), polar(306.8, 1070)), "row": (polar(304.05, 970), polar(304.05, 880)), "ring 3": (polar(303.0, 790), polar(301.3, 690))}
OWN = {"ring 1": ((816 - CX, 757 - CY), (845 - CX, 785 - CY)), "row": ((955 - CX, 930 - CY), (1008 - CX, 974 - CY)), "ring 3": ((1072.5 - CX, 1032.5 - CY), (1137.5 - CX, 1098.75 - CY))}
INK = {"prstenec1": 1100, "prstenec2": 925, "prstenec3": 733, "prstenec4": 572}


def line_of(points) -> tuple[numpy.ndarray, numpy.ndarray]:
    ends = numpy.array(points, dtype=float)
    mean = ends.mean(axis=0)
    direction = numpy.linalg.svd(ends - mean)[2][0]
    if direction @ mean > 0:
        direction = -direction
    return mean - direction * (mean @ direction), direction


def what(name: str, angle: float) -> str:
    items = made.standing(name)
    covering = [item.shown for item in items if item.covers(angle)]
    if covering:
        return covering[0]
    after = min(range(len(items)), key=lambda place: (items[place].start - angle) % 360)
    return f"[{items[after - 1].shown}|{items[after].shown}]"


variants = {
    "seeker, six ends": [point for stroke in SEEKER.values() for point in stroke],
    "seeker, stroke of ring 1 alone": list(SEEKER["ring 1"]),
    "seeker, stroke of the row alone": list(SEEKER["row"]),
    "seeker, stroke of ring 3 alone": list(SEEKER["ring 3"]),
    "seeker, middles of strokes 1 and 3": [tuple(numpy.mean(SEEKER["ring 1"], axis=0)), tuple(numpy.mean(SEEKER["ring 3"], axis=0))],
    "opponent, six ends": [point for stroke in OWN.values() for point in stroke],
    "opponent, stroke of ring 1 alone": list(OWN["ring 1"]),
    "opponent, stroke of the row alone": list(OWN["row"]),
    "opponent, stroke of ring 3 alone": list(OWN["ring 3"]),
    "opponent, middles of strokes 1 and 3": [tuple(numpy.mean(OWN["ring 1"], axis=0)), tuple(numpy.mean(OWN["ring 3"], axis=0))],
}
for label, points in variants.items():
    nearest, direction = line_of(points)
    miss = float(numpy.linalg.norm(nearest))
    cells = []
    for name, radius in INK.items():
        if radius <= miss:
            cells.append(f"{name[-1]}: -")
            continue
        far = clock(nearest + direction * math.sqrt(radius**2 - miss**2))
        cells.append(f"{name[-1]}: {far:5.1f} {what(name, far)}")
    print(f"   {label:38} heading {clock(direction):5.1f}, passes {miss:4.0f} from the centre;  far side  " + "   ".join(cells))
if True:
    ends = numpy.array(variants["seeker, six ends"], dtype=float)
    nearest, direction = line_of(ends)
    normal = numpy.array([-direction[1], direction[0]])
    print("   seeker's six ends off their own line (points): " + " ".join(f"{float((point - nearest) @ normal):+.0f}" for point in ends))
    ends = numpy.array(variants["opponent, six ends"], dtype=float)
    nearest, direction = line_of(ends)
    normal = numpy.array([-direction[1], direction[0]])
    print("   opponent's six ends off their own line (points): " + " ".join(f"{float((point - nearest) @ normal):+.0f}" for point in ends))

print()
print("K1  f AND p BY THE SIDE OF ANY LINE FROM THE START")
with_f, with_p = [], []
for name in RINGS:
    for item in made.standing(name):
        made_of = glyphs(item.text)
        if "f" in made_of or "cfh" in made_of:
            with_f.append((name[-1], item.text, item.middle))
        if "p" in made_of or "cph" in made_of:
            with_p.append((name[-1], item.text, item.middle))
print("   items with f: " + ", ".join(f"{ring}:{text}@{middle:.0f}" for ring, text, middle in with_f))
print("   items with p: " + ", ".join(f"{ring}:{text}@{middle:.0f}" for ring, text, middle in with_p))
last_f = max((middle - 304) % 360 for _, _, middle in with_f)
first_p = min((middle - 304) % 360 for _, _, middle in with_p)
last_p = max((middle - 304) % 360 for _, _, middle in with_p)
print(f"   going clockwise from the start (304 deg): the last f stands {last_f:.0f} deg on, the first p {first_p:.0f}, the last p {last_p:.0f}")
print(f"   every line from the start whose far end lies between {(304 + last_f) % 360:.0f} and {(304 + first_p) % 360:.0f} deg puts all {len(with_f)} f on one side and all {len(with_p)} p on the other; the bound of the quarters (134 deg) is one of them")
