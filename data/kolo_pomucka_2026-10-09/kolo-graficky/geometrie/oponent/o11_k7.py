"""
Opponent O11, candidate K7: the thread from the centre of the wheel to the sign of every line of f66r; the
breaks between paragraphs against the gaps of ring 3; the item of ring 3 as the pattern of its paragraph;
f and p by the place of the row.

A   The breaks (between paragraphs and round the sign with no line): the span between the two threads next
    to the break, the gap of ring 3 it meets and by how many degrees they overlap.
B   The count of breaks that meet a gap when more of the sheet is hidden in the binding and the leaf sits
    higher or lower.
C   Ring 3 turned by every half degree (720 turns) and the items of ring 3 laid in a new order with the
    same gaps (500 orders): how many of the five breaks meet a gap.
D   The other rings as they stand.
E   The item as the pattern of its paragraph by fixed rules (not chosen by eye): the share of words of every
    paragraph that carry the item whole, any pair of neighbouring glyphs of the item, the first pair; the
    paragraph with the highest share; and the same with the items dealt to the paragraphs in every other
    order.
F   Every word with f or p of the text of the leaf: its line, the thread of the line and the sign of the row
    the thread crosses.
"""
import random
import itertools
from pathlib import Path
import arch
import lines as glyph_lines
import f57v_virtual_wheel as virtual
from q_marker import read_lines

made = arch.wheel()
ROW = arch.quarter_row(made, 2)
NAMES = list(arch.PARAGRAPHS)
RINGS = ("prstenec1", "prstenec2", "prstenec3", "prstenec4")


def threads(hidden: float = 0.0, lift: float = 0.0) -> list[float]:
    return [arch.thread(x, y, hidden=hidden, lift=lift) for _, x, y in arch.SIGNS]


def breaks(angles: list[float]) -> list[tuple[str, float, float]]:
    found = []
    for before, after in zip(NAMES, NAMES[1:]):
        found.append((f"{before}|{after}", angles[arch.PARAGRAPHS[before][-1] - 1], angles[arch.PARAGRAPHS[after][0] - 1]))
    return found


def gaps(items) -> list[tuple[str, float, float]]:
    found = []
    for one, other in zip(items, items[1:] + items[:1]):
        if (other.start - one.end) % 360 > 180:
            continue
        found.append((f"{one.shown}|{other.shown}", one.end, one.end + (other.start - one.end) % 360))
    return found


def met(spans, found_gaps) -> list[tuple[str, str, float]]:
    hits = []
    for label, low, high in spans:
        best = None
        for name, gap_low, gap_high in found_gaps:
            for shift in (-360, 0, 360):
                overlap = min(high, gap_high + shift) - max(low, gap_low + shift)
                if overlap >= 0 and (best is None or overlap > best[2]):
                    best = (label, name, overlap)
        if best:
            hits.append(best)
    return hits


angles = threads()
print("A  BREAKS AGAINST THE GAPS OF RING 3 (gutter as seen)")
ring3 = made.standing("prstenec3")
for label, low, high in breaks(angles):
    hit = met([(label, low, high)], gaps(ring3))
    print(f"   {label:6} threads {low:6.1f}..{high:6.1f} ({high - low:.1f} wide)   " + (f"gap {hit[0][1]} overlap {hit[0][2]:.2f} deg" if hit else "no gap"))
print(f"   breaks that meet a gap: {len(met(breaks(angles), gaps(ring3)))} of 5")
seeker = [arch.thread(x, y, **arch.SEEKER) for _, x, y in arch.SIGNS]
print("   with the seeker's gutter: " + ", ".join(f"{label} {overlap:.2f}" for label, _, overlap in met(breaks(seeker), gaps(ring3))) + f"   ({len(met(breaks(seeker), gaps(ring3)))} of 5)")

print()
print("B  MORE HIDDEN IN THE BINDING (columns) AND THE LEAF HIGHER OR LOWER (rows): breaks that meet a gap of ring 3")
hiddens = list(range(-20, 160, 10))
print("lift  " + " ".join(f"{hidden:4}" for hidden in hiddens))
for lift in range(-40, 50, 10):
    print(f"{lift:+4}  " + " ".join(f"{len(met(breaks(threads(hidden, lift)), gaps(ring3))):4}" for hidden in hiddens))

print()
print("C  RING 3 TURNED AND RING 3 IN A NEW ORDER")
counts = []
for step in range(720):
    turned = [virtual.Standing(item.text, (item.start + step / 2) % 360, (item.end + step / 2) % 360) for item in ring3]
    counts.append(len(met(breaks(angles), gaps(turned))))
print("   turned by every half degree: " + "  ".join(f"{value} of 5: {counts.count(value)}" for value in sorted(set(counts))) + f"   mean {sum(counts) / len(counts):.2f}")
rng = random.Random(66)
widths = [(item.end - item.start) % 360 for item in ring3]
spaces = [(other.start - one.end) % 360 for one, other in zip(ring3, ring3[1:] + ring3[:1])]
counts = []
for _ in range(500):
    order = list(range(len(ring3)))
    rng.shuffle(order)
    rng_spaces = spaces[:]
    rng.shuffle(rng_spaces)
    at = ring3[0].start
    laid = []
    for index, space in zip(order, rng_spaces):
        laid.append(virtual.Standing(ring3[index].text, at % 360, (at + widths[index]) % 360))
        at += widths[index] + space
    counts.append(len(met(breaks(angles), gaps(laid))))
print("   items and gaps laid in a new order: " + "  ".join(f"{value} of 5: {counts.count(value)}" for value in sorted(set(counts))) + f"   mean {sum(counts) / len(counts):.2f}")

print()
print("D  THE OTHER RINGS AS THEY STAND")
for ring in RINGS:
    items = made.standing(ring)
    hits = met(breaks(angles), gaps(items))
    inside = [item for item in items if 50 <= item.middle <= 130]
    print(f"   {ring}: {len(hits)} of 5   ({len(inside)} items between 50 and 130 deg)   " + ", ".join(f"{label} {name} {overlap:.1f}" for label, name, overlap in hits))

print()
print("E  THE ITEM AS THE PATTERN OF ITS PARAGRAPH, BY FIXED RULES")
text_lines = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type == "P"]
LINES = {"P1": range(1, 8), "P2": range(8, 14), "P3": range(14, 18), "P4": range(18, 21), "P5": range(21, 33)}
words = {name: [tuple(glyph_lines.GLYPHS.findall(word)) for number in members for word in text_lines[number - 1].words] for name, members in LINES.items()}
print("   words: " + ", ".join(f"{name} {len(found)}" for name, found in words.items()))
ITEMS = {"P1": ["dkedar"], "P2": ["yf"], "P3": ["aros"], "P4": ["y"], "P5": ["chedaiin", "k"]}


def has_run(word: tuple[str, ...], run: tuple[str, ...]) -> bool:
    return any(word[start : start + len(run)] == run for start in range(len(word) - len(run) + 1))


def rules(item: str) -> dict[str, callable]:
    made_of = tuple(glyph_lines.GLYPHS.findall(item))
    pairs = [made_of[k : k + 2] for k in range(len(made_of) - 1)] or [made_of]
    return {
        "whole item": lambda word: has_run(word, made_of),
        "any pair of neighbours": lambda word: any(has_run(word, pair) for pair in pairs),
        "first pair": lambda word: has_run(word, pairs[0]),
        "inner pairs (no first, no last)": lambda word: any(has_run(word, pair) for pair in (pairs[1:-1] or pairs)),
    }


def share(found: list[tuple[str, ...]], test) -> float:
    return sum(1 for word in found if test(word)) / len(found)


for rule in ("whole item", "any pair of neighbours", "first pair", "inner pairs (no first, no last)"):
    table = {}
    for owner, items in ITEMS.items():
        for item in items:
            test = rules(item)[rule]
            table[(owner, item)] = {name: share(found, test) for name, found in words.items()}
    print(f"   rule: {rule}")
    own = 0
    for (owner, item), shares in table.items():
        top = max(shares, key=shares.get)
        tops = [name for name, value in shares.items() if value == shares[top] and value > 0]
        fits = owner in tops and len(tops) == 1
        own += fits
        print(f"      {item:9} (of {owner})  " + "  ".join(f"{name} {100 * value:4.0f}%" for name, value in shares.items()) + f"   highest: {'/'.join(tops) or 'none'}{'  <- its own' if fits else ''}")
    dealt = []
    owners = list(ITEMS)
    for order in itertools.permutations(owners):
        if list(order) == owners:
            continue
        count = 0
        for (owner, item), shares in table.items():
            given = order[owners.index(owner)]
            top = max(shares, key=shares.get)
            tops = [name for name, value in shares.items() if value == shares[top] and value > 0]
            count += given in tops and len(tops) == 1
        dealt.append(count)
    print(f"      items whose own paragraph has the highest share: {own} of {len(table)}; with the items dealt to the paragraphs otherwise (119 orders): " + "  ".join(f"{value}: {dealt.count(value)}" for value in sorted(set(dealt))))

print()
print("   the seeker's three patterns, with the pattern of yf as written (y then a gallows) beside the one counted (a gallows then y)")
import re
seeker_tests = {
    "ked (dkedar)": re.compile(r"k(e+)(o?)d"),
    "gallows then y (counted for yf)": re.compile(r"[ktpf]y"),
    "y then gallows (yf as written)": re.compile(r"y[ktpf]"),
    "ar or or (aros)": re.compile(r"[ao]r"),
    "ar only (aros)": re.compile(r"ar"),
    "os (aros)": re.compile(r"os"),
}
plain = {name: [word.replace(",", "") for number in members for word in text_lines[number - 1].words] for name, members in LINES.items()}
for label, test in seeker_tests.items():
    print(f"      {label:34} " + "  ".join(f"{name} {sum(1 for word in found if test.search(word)):2}/{len(found):3}" for name, found in plain.items()))

print()
print("F  EVERY WORD WITH f OR p: LINE, THREAD OF THE LINE, SIGN OF THE ROW ON THE THREAD")
line_sign = {}
for sign_number in range(1, 35):
    if sign_number <= 17:
        line_sign.setdefault(sign_number, sign_number)
    elif sign_number == 18:
        continue
    elif sign_number <= 25:
        line_sign.setdefault(sign_number - 1, sign_number)
    else:
        line_sign.setdefault(sign_number - 2, sign_number)
at_axis = {"f": 0, "p": 0}
elsewhere = {"f": 0, "p": 0}
for number, line in enumerate(text_lines, start=1):
    for word in line.words:
        for letter in ("f", "p"):
            if letter in word.replace("cph", "p").replace("cfh", "f"):
                angle = angles[line_sign[number] - 1]
                place, near, _ = arch.place_of(ROW, angle)
                sign = ROW[place - 1].shown
                where = sign if near == 0 else f"({sign}, {near:.1f} off)"
                on_axis = sign in ("f", "169v")
                (at_axis if on_axis else elsewhere)[letter] += 1
                print(f"   line {number:2} {word:14} has {letter}   thread {angle:6.1f}   row: {where}")
print(f"   f: {at_axis['f']} words on lines whose thread stands at f or 169 of the row, {elsewhere['f']} elsewhere")
print(f"   p: {at_axis['p']} words on lines whose thread stands at f or 169 of the row, {elsewhere['p']} elsewhere")
