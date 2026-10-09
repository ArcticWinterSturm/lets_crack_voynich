"""
Opponent O14: the drawn line at the start of the rings, cut out of the scan without turning (so a straight
line stays straight), with a grid of scan points and the rays from the centre at 300 to 310 degrees.
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/crack2/geometrie/oponent")
CX, CY = 1728, 1459
scan = Image.open("scans/f57v.jpg").convert("RGB")
box = (680, 660, 1300, 1160)
ZOOM = 2
cut = scan.crop(box).resize(((box[2] - box[0]) * ZOOM, (box[3] - box[1]) * ZOOM), Image.LANCZOS)
plain = cut.copy()
pen = ImageDraw.Draw(cut)
for angle in (300, 302, 304, 306, 308, 310):
    points = []
    for radius in (600, 1250):
        x = CX + radius * math.sin(math.radians(angle))
        y = CY - radius * math.cos(math.radians(angle))
        points.append(((x - box[0]) * ZOOM, (y - box[1]) * ZOOM))
    pen.line(points, fill=(0, 140, 255), width=1)
    pen.text((points[1][0] + 4, points[1][1] + 4), str(angle), fill=(0, 80, 200))
for radius in (639, 827, 1020):
    for step in range(2960, 3140):
        angle = step / 10
        x = CX + radius * math.sin(math.radians(angle))
        y = CY - radius * math.cos(math.radians(angle))
        pen.point(((x - box[0]) * ZOOM, (y - box[1]) * ZOOM), fill=(255, 120, 0))
for x in range(700, 1300, 100):
    pen.text(((x - box[0]) * ZOOM, 2), str(x), fill=(200, 0, 0))
for y in range(700, 1160, 100):
    pen.text((2, (y - box[1]) * ZOOM), str(y), fill=(200, 0, 0))
cut.save(OUT / "p14_start_line_grid.jpg", quality=90)
plain.save(OUT / "p14_start_line_plain.jpg", quality=92)
print(cut.size)
