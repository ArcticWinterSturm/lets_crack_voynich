"""
Opponent O3: the right edge of f57v (the gutter side of the wheel) at full size with a grid, three pieces.
"""
from PIL import Image, ImageDraw
from pathlib import Path

OUT = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/crack2/geometrie/oponent")
scan = Image.open("scans/f57v.jpg").convert("RGB")
LEFT, RIGHT = 2500, 3028
pieces = [(60, 620), (900, 1460), (1420, 1980), (2400, 2960)]
for number, (top, bottom) in enumerate(pieces, start=1):
    cut = scan.crop((LEFT, top, RIGHT, bottom))
    cut = cut.resize((cut.width * 2, cut.height * 2), Image.LANCZOS)
    pen = ImageDraw.Draw(cut)
    for y in range((top // 50 + 1) * 50, bottom, 50):
        pen.line((0, (y - top) * 2, cut.width, (y - top) * 2), fill=(0, 120, 255), width=1)
        pen.text((4, (y - top) * 2 + 2), str(y), fill=(0, 60, 200))
    for x in range((LEFT // 50 + 1) * 50, RIGHT, 50):
        pen.line(((x - LEFT) * 2, 0, (x - LEFT) * 2, cut.height), fill=(255, 120, 0), width=1)
        pen.text(((x - LEFT) * 2 + 2, 2), str(x), fill=(200, 60, 0))
    cut.save(OUT / f"p03_wheel_gutter_{number}.jpg", quality=90)
    print(number, top, bottom, cut.size)
