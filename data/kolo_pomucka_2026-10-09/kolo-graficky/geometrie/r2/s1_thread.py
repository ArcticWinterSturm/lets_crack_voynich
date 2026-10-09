"""
Play S1 and S2: what stands on the wheel (a) on the thread from the centre of the wheel to each word and
each sign of the two columns of f66r, (b) at the same height across the spine (a horizontal ruler, which
is also where the leaf falls when the sheet is folded shut). Just a listing to look at.
"""
import sheet

made = sheet.wheel()
print("WORDS: thread from the centre")
print(f"{'word':8} {'signs':9} {'angle':>6}  " + "  ".join(f"{sheet.SHORT[name]:>14}" for name in sheet.RINGS))
for word, x, y, signs in sheet.WORDS:
    angle = sheet.thread(x, y)
    print(f"{word:8} {signs:9} {angle:6.1f}  " + "  ".join(f"{sheet.standing_at(made, name, angle):>14}" for name in sheet.RINGS))
print()
print("SIGNS: thread from the centre")
for number, (sign, x, y) in enumerate(sheet.SIGNS, start=1):
    angle = sheet.thread(x, y)
    print(f"{number:2} {sign:4} line {str(sheet.LINE_OF_SIGN[number]):>4} {angle:6.1f}  " + "  ".join(f"{sheet.standing_at(made, name, angle):>14}" for name in sheet.RINGS))
print()
print("WORDS: same height (horizontal ruler / folded sheet)")
for word, x, y, signs in sheet.WORDS:
    cells = []
    for name in sheet.RINGS:
        angle = sheet.level(y, sheet.RADII[name])
        cells.append(f"{'above/below':>20}" if angle is None else f"{angle:5.1f} {sheet.standing_at(made, name, angle):>14}")
    print(f"{word:8} {signs:9} " + "  ".join(cells))
print()
print("SIGNS: same height")
for number, (sign, x, y) in enumerate(sheet.SIGNS, start=1):
    cells = []
    for name in sheet.RINGS:
        angle = sheet.level(y, sheet.RADII[name])
        cells.append(f"{'above/below':>20}" if angle is None else f"{angle:5.1f} {sheet.standing_at(made, name, angle):>14}")
    print(f"{number:2} {sign:4} " + "  ".join(cells))
