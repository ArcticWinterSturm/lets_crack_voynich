"""
Play S7: is the ninth place of the row the middle of the mirror of the word column of f66r?

The 15 words stand on the places of the row of the second quarter that their threads cross (listing s2).
Two words count as twins by a fixed rule: the same first two glyphs, or the same first and the same last
glyph. For an axis at place 8, 8.5, 9, 9.5 and 10 the pairs of places mirrored over it are listed with
the twin pairs among them. The same for the plain order in the column (word i with word 16 - i and its
neighbours), without any geometry.
"""
import lines as glyph_lines

PLACED = {1: ["rary"], 2: ["sals"], 3: ["qor"], 4: ["dary"], 5: ["ykeol"], 7: ["saly"], 9: ["salf"], 10: ["fary"], 11: ["qotesy"], 13: ["ykaly"], 14: ["doly", "saiin"], 15: ["qokal"], 16: ["qolsa"], 17: ["raral"]}
COLUMN = ["rary", "sals", "qor", "dary", "ykeol", "saly", "salf", "fary", "qotesy", "ykaly", "doly", "saiin", "qokal", "qolsa", "raral"]


def glyphs(word: str) -> list[str]:
    return glyph_lines.GLYPHS.findall(word)


def twins(one: str, other: str) -> bool:
    a, b = glyphs(one), glyphs(other)
    return a[:2] == b[:2] or (a[0] == b[0] and a[-1] == b[-1])


print("PLACES OF THE ROW (threads)")
for axis in (8.0, 8.5, 9.0, 9.5, 10.0):
    found, pairs = [], 0
    for place in range(1, 18):
        other = int(round(2 * axis - place))
        if other <= place or not 1 <= other <= 17:
            continue
        if place in PLACED and other in PLACED:
            pairs += 1
            hit = [(a, b) for a in PLACED[place] for b in PLACED[other] if twins(a, b)]
            if hit:
                found.append("|".join(hit[0]))
    print(f"axis at place {axis:4}: {len(found)} twin pairs of {pairs} pairs of places with words   {' '.join(found)}")
print()
print("ORDER IN THE COLUMN (no geometry)")
for centre in (7.0, 7.5, 8.0, 8.5, 9.0):
    found, pairs = [], 0
    for index in range(1, 16):
        other = int(round(2 * centre - index))
        if other <= index or not 1 <= other <= 15:
            continue
        pairs += 1
        if twins(COLUMN[index - 1], COLUMN[other - 1]):
            found.append(f"{COLUMN[index - 1]}|{COLUMN[other - 1]}")
    print(f"middle at word {centre:4}: {len(found)} twin pairs of {pairs}   {' '.join(found)}")
