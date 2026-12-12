"""
Opponent O19: what is left of K8 and K1, and two loose ends.

A   Ring 1 quarter by quarter on the places of the row: for every item the place of the row its middle
    stands at, as a number with a fraction (9.5 is half way between the middles of the ninth and the tenth
    sign). The first and the third quarter side by side.
B   The spoke aralarar drawn on to the leaf: the sign of f66r whose thread is nearest, with every spoke.
C   Picture to K1: the scan of the wheel with the straight lines through the drawn strokes at the start,
    by which ends are taken.
D   The 34 signs of the column: the place of the row each thread crosses, two by two.
"""
import math
from pathlib import Path
import numpy
from PIL import Image, ImageDraw, ImageFont
import arch
import f57v_virtual_wheel as virtual

OUT = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/crack2/geometrie/oponent")
made = arch.wheel()
ring1 = made.standing("prstenec1")


def font(size: int) -> ImageFont.FreeTypeFont:
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def fraction_place(row: list[virtual.Standing], angle: float) -> float | None:
    middles = [row[0].middle + ((item.middle - row[0].middle) % 360) for item in row]
    at = row[0].middle + ((angle - row[0].middle + 180) % 360 - 180)
    if at < middles[0] - 4 or at > middles[-1] + 4:
        return None
    for index in range(len(middles) - 1):
        if middles[index] <= at <= middles[index + 1]:
            return index + 1 + (at - middles[index]) / (middles[index + 1] - middles[index])
    return 1 + (at - middles[0]) / (middles[1] - middles[0]) if at < middles[0] else 17 + (at - middles[-1]) / (middles[-1] - middles[-2])


print("A  RING 1 ON THE PLACES OF THE ROW, QUARTER BY QUARTER")
placed = {}
for number in (1, 2, 3, 4):
    row = arch.quarter_row(made, number)
    found = []
    for item in ring1:
        where = fraction_place(row, item.middle)
        if where is not None and (item.middle - row[0].start) % 360 <= (row[-1].end - row[0].start) % 360 + 2:
            found.append((where, item.shown))
    placed[number] = found
    print(f"   quarter {number}: " + "  ".join(f"{text}@{where:.1f}" for where, text in found))
print("   first and third quarter side by side (nearest by place):")
for where, text in placed[1]:
    other = min(placed[3], key=lambda pair: abs(pair[0] - where))
    print(f"      {text:10} {where:5.1f}   |   {other[1]:10} {other[0]:5.1f}   ({other[0] - where:+.1f})")

print()
print("B  THE SPOKES OF THE CENTRE DRAWN ON TO THE LEAF")
sign_angles = [arch.thread(x, y) for _, x, y in arch.SIGNS]
for spoke, heading in virtual.SPOKES.items():
    nearest = min(range(34), key=lambda index: virtual.apart(sign_angles[index], heading))
    apart = virtual.apart(sign_angles[nearest], heading)
    print(f"   {spoke:13} heads {heading:6.1f}: " + (f"sign {nearest + 1} ({arch.SIGNS[nearest][0]}) thread {sign_angles[nearest]:.1f}, {apart:.1f} off" if apart < 5 else "does not reach the leaf"))

print()
print("D  THE 34 SIGNS ON THE PLACES OF THE ROW")
ROW = arch.quarter_row(made, 2)
cells = []
for number, ((sign, _, _), angle) in enumerate(zip(arch.SIGNS, sign_angles), start=1):
    place, near, _ = arch.place_of(ROW, angle)
    cells.append(f"{number}:{sign}->{ROW[place - 1].shown}")
for start in range(0, 34, 6):
    print("   " + "  ".join(cells[start : start + 6]))
same = sum(1 for (sign, _, _), angle in zip(arch.SIGNS, sign_angles) if ROW[arch.place_of(ROW, angle)[0] - 1].text.removesuffix("v") == sign)
print(f"   signs that are the sign of the row their thread crosses: {same} of 34")

print()
print("C  PICTURE TO K1")
CX, CY = arch.CENTRE


def polar(angle: float, radius: float) -> tuple[float, float]:
    return radius * math.sin(math.radians(angle)), -radius * math.cos(math.radians(angle))


SEEKER = {"ring 1": (polar(307.3, 1175), polar(306.8, 1070)), "row": (polar(304.05, 970), polar(304.05, 880)), "ring 3": (polar(303.0, 790), polar(301.3, 690))}
OWN = {"ring 1": ((816 - CX, 757 - CY), (845 - CX, 785 - CY)), "row": ((955 - CX, 930 - CY), (1008 - CX, 974 - CY)), "ring 3": ((1072.5 - CX, 1032.5 - CY), (1137.5 - CX, 1098.75 - CY))}


def line_of(points) -> tuple[numpy.ndarray, numpy.ndarray]:
    ends = numpy.array(points, dtype=float)
    mean = ends.mean(axis=0)
    direction = numpy.linalg.svd(ends - mean)[2][0]
    if direction @ mean > 0:
        direction = -direction
    return mean - direction * (mean @ direction), direction


scan = Image.open("scans/f57v.jpg").convert("RGB")
REACH = 1260
cut = scan.crop((CX - REACH, CY - REACH, CX + REACH, CY + REACH))
pen = ImageDraw.Draw(cut)
drawn = [
    ("all six ends (finder)", [point for stroke in SEEKER.values() for point in stroke], (230, 0, 126)),
    ("stroke of the first ring alone", list(SEEKER["ring 1"]), (0, 140, 255)),
    ("stroke of the row alone (points to the centre)", list(SEEKER["row"]), (0, 170, 60)),
    ("stroke of the third ring alone", list(SEEKER["ring 3"]), (255, 140, 0)),
    ("all six ends (opponent)", [point for stroke in OWN.values() for point in stroke], (120, 0, 200)),
]
for label, points, ink in drawn:
    nearest, direction = line_of(points)
    miss = float(numpy.linalg.norm(nearest))
    start = nearest - direction * math.sqrt(1200**2 - miss**2)
    end = nearest + direction * math.sqrt(1200**2 - miss**2)
    pen.line([(REACH + start[0], REACH + start[1]), (REACH + end[0], REACH + end[1])], fill=ink, width=4)
for stroke in SEEKER.values():
    for x, y in stroke:
        pen.ellipse((REACH + x - 8, REACH + y - 8, REACH + x + 8, REACH + y + 8), outline=(0, 0, 0), width=3)
small = cut.resize((1500, 1500), Image.LANCZOS)
pen = ImageDraw.Draw(small)
pen.rectangle((0, 0, 1500, 150), fill=(255, 255, 255))
pen.text((10, 6), "K1: the line \"line of the start\" depending on which strokes are taken. The three strokes each point elsewhere,", fill=(0, 0, 0), font=font(24))
pen.text((10, 36), "the far end in the row comes out from 124° to 149° (signs y to r); f and p divide each of them.", fill=(0, 0, 0), font=font(24))
for index, (label, _, ink) in enumerate(drawn):
    pen.line((20 + (index % 3) * 500, 86 + (index // 3) * 30, 70 + (index % 3) * 500, 86 + (index // 3) * 30), fill=ink, width=5)
    pen.text((80 + (index % 3) * 500, 73 + (index // 3) * 30), label, fill=(0, 0, 0), font=font(21))
small.save(OUT / "obr_k1_primky.jpg", quality=88)
print("   picture", small.size)
