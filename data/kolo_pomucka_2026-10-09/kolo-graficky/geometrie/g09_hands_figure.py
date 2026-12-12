"""
Picture: the six hands of the four figures in the centre of the wheel of f57v, where they end (read off the
enlarged scan by eye, g03_centre_*.jpg), against the bounds of the quarters, the ends of the inscriptions
and the inner edge of ring 4. Printed: angle and distance from the centre of every hand, the nearest bound,
and what stands on its ray in ring 4 and in the row.

Run from data/: PYTHONPATH=../scripts:<zobacky>:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import math
import numpy
import geo
import zob
import g02_start_line as start
from PIL import Image
from PIL import ImageDraw

# fingertips in points of the scan from the centre of the wheel (x right, y down), read by eye
HANDS = {
    "upper, left": (-185, -143),
    "upper, right": (290, -350),
    "right figure, fist": (225, 125),
    "lower, raised": (190, 197),
    "lower, pale": (-305, 360),
    "left figure": (-285, 222),
}
ENDS = {"arkaldy (end)": (-150, -215), "otardaly (y)": (-183, -128), "otodaram (o)": (305, -325), "okeely (y)": (150, 165), "okear (r)": (-265, 230), "olkeedal (l)": (-245, 265), "aralarar (end)": (285, -183)}
REACH = 660
SCALE = 1.35
INNER, OUTER = 255, 464


def polar(point: tuple[float, float]) -> tuple[float, float]:
    return math.degrees(math.atan2(point[0], -point[1])) % 360, math.hypot(*point)


def main() -> None:
    made = geo.wheel()
    bounds = [304.27, 44.67, 134.1, 219.12]
    scan = Image.open(zob.SCAN).convert("RGB")
    cx, cy = zob.CENTRE
    cut = scan.crop((cx - REACH, cy - REACH, cx + REACH, cy + REACH))
    cut = cut.resize((int(cut.width * SCALE), int(cut.height * SCALE)), Image.LANCZOS)
    pen = ImageDraw.Draw(cut, "RGBA")
    spot = lambda point: ((point[0] + REACH) * SCALE, (point[1] + REACH) * SCALE)
    for radius, ink in ((INNER, (20, 90, 200, 150)), (OUTER, (225, 110, 0, 170))):
        box = [spot((-radius, -radius)), spot((radius, radius))]
        pen.ellipse([box[0][0], box[0][1], box[1][0], box[1][1]], outline=ink, width=3)
    for number, bound in enumerate(bounds):
        inner, outer = start.from_centre(bound, 120), start.from_centre(bound, 650)
        pen.line([spot(inner), spot(outer)], fill=(0, 0, 0, 200), width=3)
        label = start.from_centre(bound + 2.5, 618)
        pen.text(spot(label), f"{(number + 3) % 4 + 1}|{number + 1}", fill=(0, 0, 0), font=zob.font(26), anchor="mm", stroke_width=4, stroke_fill="white")
    print("hand: angle, distance from the centre; nearest bound of quarters; ring 4 and row on its ray")
    for name, point in HANDS.items():
        angle, radius = polar(point)
        nearest = min(bounds, key=lambda bound: geo.virtual.apart(bound, angle))
        x, y = spot(point)
        ink = (20, 90, 200, 255) if radius < 300 else (225, 110, 0, 255) if radius > 420 else (150, 0, 150, 255)
        pen.ellipse([x - 26, y - 26, x + 26, y + 26], outline=ink, width=6)
        pen.text((x, y - 44), f"{radius:.0f}", fill=ink[:3], font=zob.font(26), anchor="mm", stroke_width=4, stroke_fill="white")
        print(f"  {name:22s} {angle:6.1f} deg, {radius:4.0f} points; bound at {nearest:.0f} is {geo.virtual.apart(nearest, angle):4.1f} deg away; ring 4: {zob.at(made, 'prstenec4', angle)}; row: {zob.at(made, 'prstenec2', angle)}")
    print("ends of inscriptions: angle, distance")
    for name, point in ENDS.items():
        angle, radius = polar(point)
        x, y = spot(point)
        pen.rectangle([x - 9, y - 9, x + 9, y + 9], outline=(200, 0, 0, 255), width=4)
        print(f"  {name:18s} {angle:6.1f} deg, {radius:4.0f} points")
    pen.text((16, 12), "blue circle: hand inside, at the end of an inscription (blue ring); orange: hand at the fourth ring (orange ring); violet: hand of the left figure", fill=(0, 0, 0), font=zob.font(22), stroke_width=4, stroke_fill="white")
    pen.text((16, 42), "red square: end (start) of an inscription; black: bounds of the quarters; the number is the distance of the hand from the centre", fill=(0, 0, 0), font=zob.font(22), stroke_width=4, stroke_fill="white")
    path = geo.HERE / "obr_ruce.jpg"
    cut.convert("RGB").save(path, quality=88)
    print(path, cut.size)


if __name__ == "__main__":
    main()
