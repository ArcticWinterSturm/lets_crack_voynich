"""
Opponent O2: the left strip of f66r (word column and sign column) at full size with a grid, in five pieces,
to read the places of the words and signs off the scan independently of the seeker's table.
"""
from PIL import Image, ImageDraw
from pathlib import Path

OUT = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/crack2/geometrie/oponent")
scan = Image.open("scans/f66r.jpg").convert("RGB")
LEFT, RIGHT = 0, 560
pieces = [(250, 760), (720, 1230), (1190, 1700), (1660, 2170), (2130, 2660)]
for number, (top, bottom) in enumerate(pieces, start=1):
    cut = scan.crop((LEFT, top, RIGHT, bottom))
    cut = cut.resize((cut.width * 2, cut.height * 2), Image.LANCZOS)
    pen = ImageDraw.Draw(cut)
    for y in range((top // 50 + 1) * 50, bottom, 50):
        pen.line((0, (y - top) * 2, cut.width, (y - top) * 2), fill=(0, 120, 255), width=1)
        pen.text((cut.width - 70, (y - top) * 2 + 2), str(y), fill=(0, 60, 200))
    for x in range(50, RIGHT, 50):
        pen.line((x * 2, 0, x * 2, cut.height), fill=(255, 120, 0), width=1)
        pen.text((x * 2 + 2, 2), str(x), fill=(200, 60, 0))
    cut.save(OUT / f"p02_leaf_strip_{number}.jpg", quality=90)
    print(number, top, bottom, cut.size)
