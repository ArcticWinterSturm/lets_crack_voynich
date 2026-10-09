"""
The two halves of the sheet side by side as scanned: f57v (the wheel) on the left, f66r on the right, in
one scale, to see what stands at which height. A grid of heights in points of the scan every 250.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)

wheel = Image.open("scans/f57v.jpg").convert("RGB")
leaf = Image.open("scans/f66r.jpg").convert("RGB")
print("f57v", wheel.size, "f66r", leaf.size)
height = max(wheel.height, leaf.height)
sheet = Image.new("RGB", (wheel.width + leaf.width, height), "white")
sheet.paste(wheel, (0, 0))
sheet.paste(leaf, (wheel.width, 0))
draw = ImageDraw.Draw(sheet)
for y in range(0, height, 250):
    draw.line([(0, y), (sheet.width, y)], fill=(0, 120, 255), width=2)
    draw.text((wheel.width - 120, y + 4), str(y), fill=(0, 60, 200), font=FONT)
draw.line([(0, 1459), (sheet.width, 1459)], fill=(220, 0, 0), width=4)
draw.line([(1728, 0), (1728, height)], fill=(220, 0, 0), width=4)
small = sheet.resize((sheet.width // 3, sheet.height // 3), Image.LANCZOS)
small.save(HERE / "sheet_side_by_side.jpg", quality=88)
print(small.size)
strip = leaf.crop((0, 0, 900, leaf.height))
strip_draw = ImageDraw.Draw(strip)
for y in range(0, leaf.height, 100):
    strip_draw.line([(0, y), (60, y)], fill=(0, 120, 255), width=2)
    strip_draw.text((64, y - 18), str(y), fill=(0, 60, 200), font=FONT)
strip_draw.line([(0, 1459), (900, 1459)], fill=(220, 0, 0), width=3)
for number, (top, bottom) in enumerate(((0, 1300), (1200, 2500), (2400, 3700)), start=1):
    strip.crop((0, top, 900, min(bottom, leaf.height))).save(HERE / f"leaf_left_strip_{number}.jpg", quality=90)
