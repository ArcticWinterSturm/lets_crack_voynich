"""
The left margin of f66r (word column and sign column) enlarged, with a fine scale of heights and of
distances from the left edge of the scan, for reading the places of the signs and words by eye.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
LEFT, RIGHT, ZOOM = 60, 480, 2

scan = Image.open("scans/f66r.jpg").convert("RGB")
for number, top in enumerate(range(300, 2650, 480), start=1):
    bottom = min(top + 520, 2700)
    piece = scan.crop((LEFT, top, RIGHT, bottom)).resize(((RIGHT - LEFT) * ZOOM, (bottom - top) * ZOOM), Image.LANCZOS)
    draw = ImageDraw.Draw(piece)
    for y in range((top // 20 + 1) * 20, bottom, 20):
        long = y % 100 == 0
        draw.line([(0, (y - top) * ZOOM), (30 if long else 14, (y - top) * ZOOM)], fill=(0, 100, 255), width=2)
        if long:
            draw.line([(0, (y - top) * ZOOM), (piece.width, (y - top) * ZOOM)], fill=(120, 180, 255), width=1)
            draw.text((34, (y - top) * ZOOM - 12), str(y), fill=(0, 60, 200), font=FONT)
    for x in range((LEFT // 50 + 1) * 50, RIGHT, 50):
        draw.line([((x - LEFT) * ZOOM, 0), ((x - LEFT) * ZOOM, 16)], fill=(220, 0, 0), width=2)
        draw.text(((x - LEFT) * ZOOM + 3, 2), str(x), fill=(200, 0, 0), font=FONT)
    piece.save(HERE / f"leaf_ruler_{number}.jpg", quality=90)
    print(number, top, bottom, piece.size)
