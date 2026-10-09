"""
Play S2: the thread from the centre of the wheel to the sign of each line of f66r, by paragraphs.

Breaks      For every break between paragraphs (and around the sign that has no line) the span between the
            two threads next to it, and the gaps between items of each ring that fall into that span.
Paragraphs  For every paragraph the items of each ring that its threads cross.
Patterns    Three patterns read off the items of ring 3 (ked from dkedar, gallows followed by y from yf,
            ar/or from aros), counted in every paragraph: how many words of the paragraph carry them.
Mirror      The words of the first column on the places of the row their threads cross, and the pairs
            that fall on places symmetric about the axis of the quarter (place 9).
"""
import re
from pathlib import Path
import sheet
import f57v_virtual_wheel as virtual
from q_marker import read_lines

made = sheet.wheel()
PARAGRAPHS = {"P1": range(1, 8), "P2": range(8, 14), "P3": range(14, 18), "o": range(18, 19), "P4": range(19, 22), "P5": range(22, 35)}
angles = [sheet.thread(x, y) for _, x, y in sheet.SIGNS]

print("BREAKS")
names = list(PARAGRAPHS)
for before, after in zip(names, names[1:]):
    low, high = angles[PARAGRAPHS[before][-1] - 1], angles[PARAGRAPHS[after][0] - 1]
    cells = []
    for ring in sheet.RINGS:
        items = made.standing(ring)
        found = []
        for one, other in zip(items, items[1:] + items[:1]):
            gap_low, gap_high = one.end, other.start
            if (gap_high - gap_low) % 360 > 180:
                continue
            if gap_low <= high and gap_high >= low:
                found.append(f"{one.shown}|{other.shown} {gap_low:.1f}-{gap_high:.1f}")
        cells.append(f"{sheet.SHORT[ring]}: " + (", ".join(found) or "no gap"))
    print(f"{before}|{after}  threads {low:.1f}..{high:.1f}   " + "   ".join(cells))

print()
print("PARAGRAPHS")
for name, members in PARAGRAPHS.items():
    low, high = angles[members[0] - 1], angles[members[-1] - 1]
    cells = []
    for ring in sheet.RINGS:
        crossed = [item.shown for item in made.standing(ring) if any(item.covers(angles[number - 1]) for number in members)]
        cells.append(f"{sheet.SHORT[ring]}: " + " ".join(crossed))
    print(f"{name:3} signs {members[0]:2}-{members[-1]:2}  threads {low:5.1f}..{high:5.1f}  " + "   ".join(cells))

print()
print("PATTERNS")
lines = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type == "P"]
print(len(lines), "lines of f66r")
line_paragraph = {}
for name, members in PARAGRAPHS.items():
    for number in members:
        line = sheet.LINE_OF_SIGN[number]
        if line:
            line_paragraph[line] = name
tests = {
    "ked (k, e.., o?, d)": re.compile(r"k(e+)(o?)d"),
    "gallows then y": re.compile(r"[ktpf]y"),
    "ar or or": re.compile(r"[ao]r"),
    "aiin or aiir": re.compile(r"aii[nr]"),
    "word starts ch or sh": re.compile(r"^[cs]h"),
}
ordered = sorted(lines, key=lambda line: int(str(line.number).split(".")[0]) if str(line.number).replace(".", "").isdigit() else 0)
texts = {}
for index, line in enumerate(lines[:32], start=1):
    texts[index] = [word.replace(",", "") for word in line.words]
for label, test in tests.items():
    cells = []
    total = 0
    for name in ("P1", "P2", "P3", "P4", "P5"):
        words = [word for index, found in texts.items() if line_paragraph.get(index) == name for word in found]
        hits = [word for word in words if test.search(word)]
        total += len(hits)
        cells.append(f"{name} {len(hits):2}/{len(words):3}")
    print(f"{label:22} " + "   ".join(cells) + f"   leaf {total}")
print({index: (line_paragraph.get(index), " ".join(found)) for index, found in list(texts.items())[:3]})

print()
print("MIRROR")
row = [item for item in made.standing("prstenec2")]
quarter = [item for item in row if 44 <= item.middle <= 135]
placed = {}
for word, x, y, signs in sheet.WORDS:
    angle = sheet.thread(x, y)
    def distance(item) -> float:
        return 0.0 if item.covers(angle) else min(virtual.apart(item.start, angle), virtual.apart(item.end, angle))
    nearest = min(quarter, key=distance)
    place = quarter.index(nearest) + 1
    placed.setdefault(place, []).append(word)
    print(f"{word:7} {angle:6.1f}  place {place:2} {nearest.shown:5} off {distance(nearest):.2f}")
print()
for place in range(1, 10):
    twin = 18 - place
    print(f"place {place:2} {quarter[place - 1].shown:5} {' '.join(placed.get(place, ['-'])):14} | place {twin:2} {quarter[twin - 1].shown:5} {' '.join(placed.get(twin, ['-']))}")
