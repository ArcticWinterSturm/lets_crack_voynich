"""
The right part of the wheel (f57v) and the left margin of f66r as they lie on one side of the sheet,
registered by the top edge at the spine, with a height scale. Three pieces from top to bottom.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
CENTRE = (1728, 1459)
SPINE_WHEEL, SPINE_LEAF = 2930, 100

wheel = Image.open("scans/f57v.jpg").convert("RGB")
leaf = Image.open("scans/f66r.jpg").convert("RGB")
left = wheel.crop((1900, 0, SPINE_WHEEL, 3000))
right = leaf.crop((SPINE_LEAF, 0, SPINE_LEAF + 1100, 3000))
sheet = Image.new("RGB", (left.width + right.width, 3000), "white")
sheet.paste(left, (0, 0))
sheet.paste(right, (left.width, 0))
draw = ImageDraw.Draw(sheet)
for y in range(0, 3000, 100):
    draw.line([(left.width - 30, y), (left.width + 30, y)], fill=(0, 120, 255), width=2)
    draw.text((left.width + 34, y - 14), str(y), fill=(0, 60, 200), font=FONT)
draw.line([(0, CENTRE[1]), (sheet.width, CENTRE[1])], fill=(220, 0, 0), width=3)
for number, top in enumerate((150, 1000, 1850), start=1):
    piece = sheet.crop((0, top, sheet.width, top + 950))
    piece = piece.resize((piece.width * 3 // 4, piece.height * 3 // 4), Image.LANCZOS)
    piece.save(HERE / f"gutter_{number}.jpg", quality=88)
    print(piece.size)
