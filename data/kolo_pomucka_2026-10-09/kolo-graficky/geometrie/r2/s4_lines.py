"""
Play S4: does a line of f66r carry the item of the wheel that its thread crosses?

An item of rings 1, 3 or 4 of three glyphs and more counts as carried by a line when a word of the line
equals it or is one glyph apart, both merged (q before o dropped, k/t, p/f, ch/sh one sign, runs of e and
of i one glyph, edy read as ey; a gallows or y, d, s in front of the first word of a line may be taken
off). Listed for the true threads, and counted for the threads moved by whole lines (the wrong rule), to
see what the hit costs. No test against chance.
"""
import re
from pathlib import Path
import sheet
from q_marker import read_lines
import lines as glyph_lines

made = sheet.wheel()
angles = {sheet.LINE_OF_SIGN[number]: sheet.thread(x, y) for number, (_, x, y) in enumerate(sheet.SIGNS, start=1) if sheet.LINE_OF_SIGN[number]}
text = [[word.replace(",", "") for word in line.words] for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type == "P"][:32]


def merged(word: str) -> tuple[str, ...]:
    word = re.sub(r"^q(?=o)", "", word)
    word = re.sub(r"edy$", "ey", word)
    out = []
    for glyph in glyph_lines.GLYPHS.findall(word):
        glyph = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}.get(glyph, glyph)
        if glyph.startswith("i"):
            glyph = "i"
        if glyph == "e" and out and out[-1] == "e":
            continue
        out.append(glyph)
    return tuple(out)


def apart(one: tuple[str, ...], other: tuple[str, ...]) -> int:
    if one == other:
        return 0
    if abs(len(one) - len(other)) > 1:
        return 2
    if len(one) == len(other):
        return 1 if sum(a != b for a, b in zip(one, other)) == 1 else 2
    short, long = sorted((one, other), key=len)
    return 1 if any(long[:cut] + long[cut + 1:] == short for cut in range(len(long))) else 2


def forms(word: str, first: bool) -> list[tuple[str, ...]]:
    out = [merged(word)]
    if first and len(word) > 3 and word[0] in "ptkfyds":
        out.append(merged(word[1:]))
    return out


def crossed(angle: float, reach: float = 0.5) -> list:
    out = []
    for ring in ("prstenec1", "prstenec3", "prstenec4"):
        for item in made.standing(ring):
            if len(glyph_lines.GLYPHS.findall(item.text)) < 3:
                continue
            if item.covers(angle) or min(abs((item.start - angle + 180) % 360 - 180), abs((item.end - angle + 180) % 360 - 180)) <= reach:
                out.append(item)
    return out


def carried(line: int, angle: float) -> list[str]:
    out = []
    for item in crossed(angle):
        target = merged(item.text)
        for place, word in enumerate(text[line - 1]):
            best = min(apart(form, target) for form in forms(word, place == 0))
            if best <= 1:
                out.append(f"{item.shown}{'=' if best == 0 else '~'}{word}")
                break
    return out


print("TRUE THREADS")
hits = 0
for line in range(1, 33):
    items = crossed(angles[line])
    found = carried(line, angles[line])
    hits += bool(found)
    print(f"{line:2} {angles[line]:6.1f}  on the thread: {' '.join(item.shown for item in items):28}  carried: {' '.join(found) or '-'}")
print("lines that carry an item of their thread:", hits, "of 32")
print()
print("THREADS MOVED BY WHOLE LINES (line n read with the thread of line n + shift)")
for shift in range(-12, 13):
    count = 0
    of = 0
    for line in range(1, 33):
        other = line + shift
        if not 1 <= other <= 32:
            continue
        of += 1
        count += bool(carried(line, angles[other]))
    print(f"shift {shift:+3d}: {count:2} of {of}")
