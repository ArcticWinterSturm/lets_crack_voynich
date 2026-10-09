"""
Play S3: how firmly do the words of the first column of f66r sit on their places of the row when the
geometry of the sheet is moved: the spine 40 points left or right, the leaf 15 points up or down, the
start or the end of the word taken in place of its middle, the eye of the rosette as the pivot.
One row to a variant: the place of the row for each of the 15 words (x: between two signs, more than
one degree from both).
"""
import math
import sheet
import f57v_virtual_wheel as virtual

made = sheet.wheel()
quarter = [item for item in made.standing("prstenec2") if 44 <= item.middle <= 135]
after = [item for item in made.standing("prstenec2") if 135 < item.middle <= 150]
EYE = (13, -15)


def place(angle: float) -> str:
    def distance(item) -> float:
        return 0.0 if item.covers(angle) else min(virtual.apart(item.start, angle), virtual.apart(item.end, angle))
    nearest = min(quarter + after, key=distance)
    mark = "" if distance(nearest) <= 1.0 else "?"
    return nearest.shown + mark


def angle_of(x: float, y: float, spine: float, lift: float, pivot: tuple[float, float]) -> float:
    sx, sy = sheet.on_sheet(x, y)
    sx, sy = sx + spine, sy + lift
    seen = math.degrees(math.atan2(sx - sheet.CENTRE[0] - pivot[0], sheet.CENTRE[1] + pivot[1] - sy)) % 360
    if pivot == (0, 0):
        return seen
    radius = sheet.RADII["prstenec2"]
    px, py = pivot
    direction = (math.sin(math.radians(seen)), -math.cos(math.radians(seen)))
    b = px * direction[0] + py * direction[1]
    c = px * px + py * py - radius * radius
    reach = -b + math.sqrt(b * b - c)
    hit = (px + reach * direction[0], py + reach * direction[1])
    return math.degrees(math.atan2(hit[0], -hit[1])) % 360


print(f"{'variant':34} " + " ".join(f"{word:6}" for word, *_ in sheet.WORDS))
variants = [("as measured", 0, 0, 0, (0, 0))]
variants += [(f"spine {shift:+d}", 0, shift, 0, (0, 0)) for shift in (-40, 40)]
variants += [(f"leaf {lift:+d} down", 0, 0, lift, (0, 0)) for lift in (-15, 15)]
variants += [("start of the word", -50, 0, 0, (0, 0)), ("end of the word", 50, 0, 0, (0, 0))]
variants += [("pivot in the eye of the rosette", 0, 0, 0, EYE)]
variants += [("sign column distance (x=310)", None, 0, 0, (0, 0))]
for label, along, spine, lift, pivot in variants:
    cells = []
    for word, x, y, signs in sheet.WORDS:
        px = 310 if along is None else x + along
        cells.append(f"{place(angle_of(px, y, spine, lift, pivot)):6}")
    print(f"{label:34} " + " ".join(cells))
