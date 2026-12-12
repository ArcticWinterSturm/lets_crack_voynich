"""
Picture: the line drawn at the start of the rings laid on as a ruler across the wheel of f57v. Shown are
the line through the three drawn strokes, the diameter at a right angle to it (it runs along the
inscription ocfhor okear), the two stretches of ring 4 the line makes (single signs, words), every item
that carries f or p, and what the line crosses at both ends. Printed is the same in words.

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

REACH = 1420
SCALE = 0.62
LETTERS = (20, 90, 200)
WORDS = (225, 110, 0)
LINE = (230, 0, 126)
AXIS = (0, 140, 70)
F_INK = (0, 150, 60)
P_INK = (200, 0, 0)


class Canvas:
    def __init__(self) -> None:
        scan = Image.open(zob.SCAN).convert("RGB")
        cx, cy = zob.CENTRE
        self.left, self.top = cx - REACH, cy - REACH
        square = Image.new("RGB", (2 * REACH, 2 * REACH), "white")
        square.paste(scan, (-self.left, -self.top))
        self.image = square.resize((int(2 * REACH * SCALE), int(2 * REACH * SCALE)), Image.LANCZOS)
        self.pen = ImageDraw.Draw(self.image, "RGBA")

    def spot(self, point: numpy.ndarray) -> tuple[float, float]:
        return ((point[0] + REACH) * SCALE, (point[1] + REACH) * SCALE)

    def polar(self, angle: float, radius: float) -> tuple[float, float]:
        return self.spot(start.from_centre(angle, radius))

    def line(self, one: numpy.ndarray, other: numpy.ndarray, ink: tuple[int, int, int], width: int = 4, dash: int = 0) -> None:
        if not dash:
            self.pen.line([self.spot(one), self.spot(other)], fill=ink + (235,), width=width)
            return
        length = numpy.linalg.norm(other - one)
        steps = int(length // dash)
        for step in range(0, steps, 2):
            a = one + (other - one) * (step * dash / length)
            b = one + (other - one) * (min((step + 1) * dash, length) / length)
            self.pen.line([self.spot(a), self.spot(b)], fill=ink + (235,), width=width)

    def arc(self, radius: float, low: float, high: float, ink: tuple[int, int, int], width: int = 9) -> None:
        span = (high - low) % 360
        points = [self.polar(low + span * step / 200, radius) for step in range(201)]
        self.pen.line(points, fill=ink + (200,), width=width, joint="curve")

    def text(self, angle: float, radius: float, said: str, ink: tuple[int, int, int], size: int = 26, anchor: str = "mm") -> None:
        self.pen.text(self.polar(angle, radius), said, fill=ink, font=zob.font(size), anchor=anchor, stroke_width=4, stroke_fill="white")

    def dot(self, angle: float, radius: float, ink: tuple[int, int, int], size: int = 11) -> None:
        x, y = self.polar(angle, radius)
        self.pen.ellipse([x - size, y - size, x + size, y + size], outline=ink + (255,), width=4)


def main() -> None:
    made = geo.wheel()
    nearest, direction = start.fitted()
    foot = float(numpy.linalg.norm(nearest))
    bearing = start.wheel_angle(nearest)
    canvas = Canvas()
    half = math.sqrt(1330**2 - foot**2)
    canvas.line(nearest - direction * (half + 120), nearest + direction * half, LINE, 5)
    across = nearest / foot
    canvas.line(-across * 1300, across * 1300, AXIS, 4, dash=26)
    near4, far4 = start.crossing(nearest, direction, 572, -1), start.crossing(nearest, direction, 572, 1)
    canvas.arc(648, near4, far4, LETTERS)
    canvas.arc(648, far4, near4, WORDS)
    ring4 = made.standing("prstenec4")
    on_letters = [item for item in ring4 if (item.middle - near4) % 360 < (far4 - near4) % 360]
    on_words = [item for item in ring4 if item not in on_letters]
    print(f"line: {foot:.0f} points from the centre, foot at {bearing:.1f} deg; crosses ring 4 at {near4:.1f} and {far4:.1f}")
    print(f"ring 4 from the near end clockwise to the far end ({len(on_letters)} items): " + " ".join(item.shown for item in on_letters))
    print(f"ring 4 from the far end on ({len(on_words)} items): " + " ".join(item.shown for item in on_words))
    single = lambda item: len(geo.zob.virtual.match.shown(item.text)) <= 3 and item.text not in ("dar", "aiin", "ar")
    print(f"   single signs: {sum(single(item) for item in on_letters)} of {len(on_letters)} on the first stretch, {sum(single(item) for item in on_words)} of {len(on_words)} on the second")
    radii = {"prstenec1": 1100, "prstenec2": 925, "prstenec3": 733, "prstenec4": 572}
    print("items with f or p and the side of the line they stand on:")
    for name in ("prstenec1", "prstenec2", "prstenec3", "prstenec4"):
        near, far = start.crossing(nearest, direction, radii[name], -1), start.crossing(nearest, direction, radii[name], 1)
        for item in made.standing(name):
            if "f" not in item.text and "p" not in item.text:
                continue
            first = (item.middle - near) % 360 < (far - near) % 360
            ink = F_INK if "f" in item.text else P_INK
            canvas.dot(item.middle, radii[name], ink, 16)
            print(f"   ring {name[-1]} {item.shown:10s} at {item.middle:5.0f}: {'first stretch (letters)' if first else 'second stretch (words)'}")
    for name, radius in radii.items():
        for side, where in ((-1, "near"), (1, "far")):
            angle = start.crossing(nearest, direction, radius, side)
            print(f"   {where} end, ring {name[-1]}: {angle:6.1f} -> {zob.at(made, name, angle)}")
    canvas.text(far4 + 4.5, 520, "y | dar", (0, 0, 0), 30)
    canvas.text(start.crossing(nearest, direction, 733, 1) - 1, 800, "x", (0, 0, 0), 30)
    canvas.text(start.crossing(nearest, direction, 925, 1) - 4, 1005, "d", (0, 0, 0), 30)
    canvas.text(start.crossing(nearest, direction, 1100, 1) + 1, 1215, "oty | pchchy", (0, 0, 0), 30)
    canvas.text(302, 1280, "saiin | v saly", (0, 0, 0), 28)
    canvas.text(296, 985, "172 | o l", (0, 0, 0), 28)
    canvas.text(296, 460, "l | o v l", (0, 0, 0), 28)
    canvas.text(bearing - 14, 150, "ocfhor", (0, 0, 0), 26)
    canvas.text(bearing + 6, 330, "okear", (0, 0, 0), 26)
    canvas.text(46, 1290, "perpendicular through the centre", AXIS, 26)
    canvas.text(20, 700, "single signs: o … y", LETTERS, 30)
    canvas.text(228, 700, "words", WORDS, 30)
    canvas.pen.text((20, 16), "Pink: the line through the three strokes drawn at the start of the rings. Green circle: item with f. Red: item with p.", fill=(0, 0, 0), font=zob.font(24), stroke_width=4, stroke_fill="white")
    path = geo.HERE / "obr_cara_zacatku.jpg"
    canvas.image.convert("RGB").save(path, quality=88)
    print(path, canvas.image.size)


if __name__ == "__main__":
    main()
