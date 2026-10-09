"""
Opponent O6: the corners of both scans at the gutter (top and bottom) with a grid, to check the registration
of the two halves of the sheet (the top edge at the gutter, the height of the leaf).
"""
from PIL import Image, ImageDraw
from pathlib import Path

OUT = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/crack2/geometrie/oponent")
cuts = {
    "f66r_top": ("scans/f66r.jpg", (0, 0, 520, 420)),
    "f66r_bottom": ("scans/f66r.jpg", (0, 3287, 520, 3707)),
    "f57v_top": ("scans/f57v.jpg", (2508, 0, 3028, 420)),
    "f57v_bottom": ("scans/f57v.jpg", (2508, 3349, 3028, 3769)),
}
for name, (path, box) in cuts.items():
    cut = Image.open(path).convert("RGB").crop(box)
    cut = cut.resize((cut.width * 2, cut.height * 2), Image.LANCZOS)
    pen = ImageDraw.Draw(cut)
    for y in range((box[1] // 50 + 1) * 50, box[3], 50):
        pen.line((0, (y - box[1]) * 2, cut.width, (y - box[1]) * 2), fill=(0, 120, 255), width=1)
        pen.text((4, (y - box[1]) * 2 + 2), str(y), fill=(0, 60, 200))
    for x in range((box[0] // 50 + 1) * 50, box[2], 50):
        pen.line(((x - box[0]) * 2, 0, (x - box[0]) * 2, cut.height), fill=(255, 120, 0), width=1)
        pen.text(((x - box[0]) * 2 + 2, 2), str(x), fill=(200, 60, 0))
    cut.save(OUT / f"p06_{name}.jpg", quality=88)
