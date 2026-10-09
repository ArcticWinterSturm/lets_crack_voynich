"""
Play S5: every quarter of the wheel folded over its axis. For each quarter and each of rings 1, 3 and 4 the
items before the axis (read towards the start of the quarter) beside the items after it, each with its
distance from the axis in degrees. The axis is tried at three places: the middle of the ninth sign of the
row (f or p), the gap between the ninth and tenth sign, the middle of the tenth (169 with its beak).
Words that read the same from both ends (by glyphs) are marked with *.
"""
import sheet
import lines as glyph_lines
import f57v_virtual_wheel as virtual

made = sheet.wheel()
row = made.standing("prstenec2")
quarters = [row[index * 17:(index + 1) * 17] for index in range(4)]


def glyphs(text: str) -> list[str]:
    return glyph_lines.GLYPHS.findall(text)


def palindrome(text: str) -> bool:
    found = glyphs(text)
    return len(found) >= 3 and found == found[::-1]


def signed(angle: float, axis: float) -> float:
    return (angle - axis + 180) % 360 - 180


for number, quarter in enumerate(quarters, start=1):
    ninth, tenth = quarter[8], quarter[9]
    start = quarter[0].start
    end = quarter[-1].end
    half = max(virtual.apart(start, ninth.middle), virtual.apart(end, ninth.middle)) + 6
    axes = {"ninth sign": ninth.middle, "gap 9|10": (ninth.end + ((tenth.start - ninth.end) % 360) / 2) % 360, "tenth sign": tenth.middle}
    print(f"=== QUARTER {number}: row {quarter[0].start:.1f}..{quarter[-1].end:.1f}; ninth {ninth.shown} {ninth.middle:.1f}; tenth {tenth.shown} {tenth.middle:.1f}")
    for ring in ("prstenec1", "prstenec3", "prstenec4"):
        for label, axis in axes.items():
            near = [(signed(item.middle, axis), item) for item in made.standing(ring) if abs(signed(item.middle, axis)) <= half]
            before = sorted([(-offset, item) for offset, item in near if offset < -1.0], key=lambda pair: pair[0])
            after = sorted([(offset, item) for offset, item in near if offset > 1.0], key=lambda pair: pair[0])
            on = [item for offset, item in near if abs(offset) <= 1.0]
            def said(pairs):
                return "  ".join(f"{item.shown}{'*' if palindrome(item.text) else ''}({offset:.0f})" for offset, item in pairs)
            print(f"  ring {sheet.SHORT[ring]} axis at {label:10} {axis:6.1f}  on it: {' '.join(item.shown for item in on) or '-'}")
            print(f"      before: {said(before)}")
            print(f"      after:  {said(after)}")
    print()
print("PALINDROMES ON THE WHEEL")
for ring in sheet.RINGS:
    for item in made.standing(ring):
        if palindrome(item.text):
            print(f"  ring {sheet.SHORT[ring]} {item.shown} {item.start:.1f}..{item.end:.1f} middle {item.middle:.1f}")
