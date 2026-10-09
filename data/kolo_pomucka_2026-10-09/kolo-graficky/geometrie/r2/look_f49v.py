"""
The scan of f49v with a scale of heights, whole and its left margin enlarged, to read where the 26 signs of
its column stand.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
scan = Image.open("scans/f49v.jpg").convert("RGB")
print(scan.size)
whole = scan.copy()
draw = ImageDraw.Draw(whole)
for y in range(0, scan.height, 100):
    draw.line([(0, y), (scan.width, y)], fill=(0, 120, 255), width=1)
    draw.text((4, y + 2), str(y), fill=(0, 60, 200), font=FONT)
scale = 1100 / whole.height
whole.resize((int(whole.width * scale), 1100), Image.LANCZOS).save(HERE / "f49v_whole.jpg", quality=88)
width = min(scan.width, int(scan.width * 0.42))
for number, top in enumerate(range(0, scan.height, scan.height // 2), start=1):
    bottom = min(top + scan.height // 2 + 40, scan.height)
    piece = scan.crop((0, top, width, bottom))
    zoom = 1000 / piece.height
    piece = piece.resize((int(piece.width * zoom), 1000), Image.LANCZOS)
    draw = ImageDraw.Draw(piece)
    for y in range((top // 20 + 1) * 20, bottom, 20):
        long = y % 100 == 0
        draw.line([(0, (y - top) * zoom), (26 if long else 12, (y - top) * zoom)], fill=(0, 100, 255), width=2)
        if long:
            draw.text((30, (y - top) * zoom - 10), str(y), fill=(0, 60, 200), font=FONT)
    for x in range(50, width, 50):
        draw.line([(x * zoom, 0), (x * zoom, 12)], fill=(220, 0, 0), width=2)
        draw.text((x * zoom + 2, 12), str(x), fill=(200, 0, 0), font=FONT)
    piece.save(HERE / f"f49v_left_{number}.jpg", quality=90)
    print(number, top, bottom, piece.size)
    if number == 2:
        break
