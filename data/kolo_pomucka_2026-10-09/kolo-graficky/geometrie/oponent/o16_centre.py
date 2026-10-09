"""
Opponent O16: the centre of the wheel of f57v in four pieces, enlarged, with the bounds of the quarters
(the middle of the gap between the last sign of a quarter of the row and the first of the next) as thin
lines and a mark every 100 points from the centre, to see where the arms of the four figures end.
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps
import arch

OUT = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/crack2/geometrie/oponent")
CX, CY = 1728, 1459
made = arch.wheel()
row = made.standing("prstenec2")
bounds = []
for number in range(4):
    last, first = row[17 * number - 1], row[17 * number]
    bounds.append((last.end + ((first.start - last.end) % 360) / 2) % 360)
print("bounds of the quarters:", [round(bound, 1) for bound in bounds])
scan = Image.open("scans/f57v.jpg").convert("RGB")
REACH = 540
ZOOM = 2
whole = scan.crop((CX - REACH, CY - REACH, CX + REACH, CY + REACH))
whole = whole.resize((2 * REACH * ZOOM, 2 * REACH * ZOOM), Image.LANCZOS)
pen = ImageDraw.Draw(whole)
spot = lambda angle, radius: ((REACH + radius * math.sin(math.radians(angle))) * ZOOM, (REACH - radius * math.cos(math.radians(angle))) * ZOOM)
for bound in bounds:
    pen.line([spot(bound, 150), spot(bound, 530)], fill=(0, 120, 255), width=1)
    pen.text(spot(bound + 1.5, 500), f"{bound:.0f}", fill=(0, 60, 200))
for radius in (200, 300, 400, 500):
    for angle in range(0, 360, 10):
        x, y = spot(angle, radius)
        pen.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(255, 80, 0))
    pen.text(spot(3, radius), str(radius), fill=(200, 60, 0))
for angle in range(0, 360, 30):
    pen.text(spot(angle, 520), str(angle), fill=(160, 0, 160))
half = REACH * ZOOM
for name, box in {"nw": (0, 0, half + 100, half + 100), "ne": (half - 100, 0, 2 * half, half + 100), "sw": (0, half - 100, half + 100, 2 * half), "se": (half - 100, half - 100, 2 * half, 2 * half)}.items():
    whole.crop(box).save(OUT / f"p16_centre_{name}.jpg", quality=90)
print(whole.size)
