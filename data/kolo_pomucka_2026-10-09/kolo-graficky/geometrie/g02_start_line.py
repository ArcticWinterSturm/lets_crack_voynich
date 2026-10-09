"""
Play: the line drawn at the start of the rings laid on as a ruler. The straight line through the six ends
of the three drawn strokes (STROKES of f57v_quarters.py, read by eye there) is drawn across the whole wheel
and the whole leaf; printed is what it crosses on every ring on the far side, and where it leaves the leaf.

Run from data/: PYTHONPATH=../scripts:<zobacky>:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import math
import numpy
import geo
import zob
from PIL import Image
from PIL import ImageDraw

STROKES = {"prstenec1": ((307.3, 1175), (306.8, 1070)), "prstenec2": ((304.05, 970), (304.05, 880)), "prstenec3": ((303.0, 790), (301.3, 690))}
INK = {"prstenec1": 1100, "prstenec2": 925, "prstenec3": 733, "prstenec4": 572}
CENTRE = numpy.array(zob.CENTRE, dtype=float)


def from_centre(angle: float, radius: float) -> numpy.ndarray:
    return numpy.array([radius * math.sin(math.radians(angle)), -radius * math.cos(math.radians(angle))])


def wheel_angle(point: numpy.ndarray) -> float:
    return math.degrees(math.atan2(point[0], -point[1])) % 360


def fitted() -> tuple[numpy.ndarray, numpy.ndarray]:
    """
    The point of the line nearest to the centre and its direction (towards the far side of the wheel).
    """
    ends = numpy.array([from_centre(angle, radius) for stroke in STROKES.values() for angle, radius in stroke])
    mean = ends.mean(axis=0)
    direction = numpy.linalg.svd(ends - mean)[2][0]
    if direction @ mean > 0:
        direction = -direction
    return mean - direction * (mean @ direction), direction


def crossing(nearest: numpy.ndarray, direction: numpy.ndarray, radius: float, side: int) -> float:
    return wheel_angle(nearest + side * direction * math.sqrt(radius**2 - nearest @ nearest))


def main() -> None:
    made = geo.wheel()
    nearest, direction = fitted()
    print(f"line: nearest to the centre {numpy.linalg.norm(nearest):.0f} points at {wheel_angle(nearest):.1f} deg, heading {wheel_angle(direction):.1f} deg")
    for name, radius in INK.items():
        near, far = crossing(nearest, direction, radius, -1), crossing(nearest, direction, radius, 1)
        print(f"  {name} (ink at {radius}): start side {near:6.1f} -> {zob.at(made, name, near)}   far side {far:6.1f} -> {zob.at(made, name, far)}")
    for radius in (505, 450, 400, 350, 300, 250, 200, 179):
        if radius <= numpy.linalg.norm(nearest):
            continue
        print(f"  centre, radius {radius}: start side {crossing(nearest, direction, radius, -1):6.1f}   far side {crossing(nearest, direction, radius, 1):6.1f}")
    scan = Image.open(zob.SCAN).convert("RGB")
    width, height = scan.size
    point = CENTRE + nearest
    spans = []
    for edge, axis in ((0, 0), (width, 0), (0, 1), (height, 1)):
        if abs(direction[axis]) < 1e-9:
            continue
        along = (edge - point[axis]) / direction[axis]
        hit = point + along * direction
        if -1 <= hit[0] <= width + 1 and -1 <= hit[1] <= height + 1:
            spans.append((along, hit))
    spans.sort(key=lambda pair: pair[0])
    print("  leaves the scan at: " + "; ".join(f"({hit[0]:.0f}, {hit[1]:.0f})" for _, hit in spans) + f"   scan is {width} x {height}")
    pen = ImageDraw.Draw(scan)
    pen.line([tuple(spans[0][1]), tuple(spans[-1][1])], fill=(230, 0, 126), width=3)
    for stroke in STROKES.values():
        for angle, radius in stroke:
            spot = CENTRE + from_centre(angle, radius)
            pen.ellipse([spot[0] - 9, spot[1] - 9, spot[0] + 9, spot[1] + 9], outline=(0, 120, 255), width=3)
    pen.ellipse([CENTRE[0] - 6, CENTRE[1] - 6, CENTRE[0] + 6, CENTRE[1] + 6], fill=(255, 0, 0))
    small = scan.resize((width // 3, height // 3), Image.LANCZOS)
    small.save(geo.HERE / "g02_line_whole_leaf.jpg", quality=88)
    far = CENTRE + from_centre(crossing(nearest, direction, 925, 1), 925)
    box = (int(far[0] - 420), int(far[1] - 420), int(far[0] + 420), int(far[1] + 420))
    scan.crop(box).save(geo.HERE / "g02_line_far_end.jpg", quality=90)
    near = CENTRE + from_centre(crossing(nearest, direction, 925, -1), 925)
    box = (int(near[0] - 420), int(near[1] - 420), int(near[0] + 420), int(near[1] + 420))
    scan.crop(box).save(geo.HERE / "g02_line_start_end.jpg", quality=90)
    middle = CENTRE + nearest
    box = (int(middle[0] - 420), int(middle[1] - 420), int(middle[0] + 420), int(middle[1] + 420))
    scan.crop(box).save(geo.HERE / "g02_line_middle.jpg", quality=90)
    print("pictures: g02_line_whole_leaf.jpg, g02_line_far_end.jpg, g02_line_start_end.jpg, g02_line_middle.jpg")


if __name__ == "__main__":
    main()
