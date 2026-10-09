"""
Opponent O15: the three drawn strokes at the start of the rings, each enlarged four times with the contrast
stretched and a grid of scan points every 20, to read their ends.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps

OUT = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/crack2/geometrie/oponent")
scan = Image.open("scans/f57v.jpg").convert("RGB")
boxes = {"ring1": (760, 700, 960, 880), "row": (880, 880, 1080, 1040), "ring3": (1040, 1000, 1180, 1140), "ring4": (1130, 1090, 1290, 1230)}
ZOOM = 4
for name, box in boxes.items():
    cut = scan.crop(box)
    cut = ImageOps.autocontrast(cut, cutoff=1)
    cut = cut.resize(((box[2] - box[0]) * ZOOM, (box[3] - box[1]) * ZOOM), Image.LANCZOS)
    pen = ImageDraw.Draw(cut)
    for x in range((box[0] // 20 + 1) * 20, box[2], 20):
        pen.line(((x - box[0]) * ZOOM, 0, (x - box[0]) * ZOOM, 14), fill=(255, 0, 0), width=1)
        pen.text(((x - box[0]) * ZOOM + 2, 14), str(x), fill=(200, 0, 0))
    for y in range((box[1] // 20 + 1) * 20, box[3], 20):
        pen.line((0, (y - box[1]) * ZOOM, 14, (y - box[1]) * ZOOM), fill=(255, 0, 0), width=1)
        pen.text((16, (y - box[1]) * ZOOM - 5), str(y), fill=(200, 0, 0))
    cut.save(OUT / f"p15_stroke_{name}.jpg", quality=92)
    print(name, cut.size)
