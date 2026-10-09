"""
Picture for play S1: the sheet with the wheel (left) and the leaf f66r (right) joined at the spine, and the
threads from the centre of the wheel to the sign before each line, one colour to a paragraph. A second
picture is the same cut to the quarter of the wheel that faces the leaf.
"""
from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFont
import sheet

HERE = Path(__file__).parent
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PARAGRAPHS = {1: range(1, 8), 2: range(8, 14), 3: range(14, 18), 0: range(18, 19), 4: range(19, 22), 5: range(22, 35)}
COLOURS = {1: (214, 39, 40), 2: (31, 119, 180), 3: (44, 160, 44), 0: (0, 0, 0), 4: (148, 103, 189), 5: (255, 127, 14)}


def paragraph_of(sign_number: int) -> int:
    return next(name for name, members in PARAGRAPHS.items() if sign_number in members)


wheel_scan = Image.open("scans/f57v.jpg").convert("RGB")
leaf_scan = Image.open("scans/f66r.jpg").convert("RGB")
left = wheel_scan.crop((0, 0, sheet.SPINE_WHEEL, 3000))
right = leaf_scan.crop((sheet.SPINE_LEAF, 0, sheet.SPINE_LEAF + 1500, 3000))
page = Image.new("RGB", (left.width + right.width, 3000), "white")
page.paste(left, (0, 0))
page.paste(right, (left.width, 0))
draw = ImageDraw.Draw(page, "RGBA")
cx, cy = sheet.CENTRE
for number, (sign, x, y) in enumerate(sheet.SIGNS, start=1):
    colour = COLOURS[paragraph_of(number)]
    sx, sy = sheet.on_sheet(x, y)
    draw.line([(cx, cy), (sx - 22, sy)], fill=colour + (150,), width=3)
made = sheet.wheel()
for name in ("prstenec3",):
    inner, outer = sheet.BANDS[name]
    for item in made.standing(name):
        if not 44 <= item.middle <= 135:
            continue
        for radius in (inner + 8, outer - 8):
            box = [cx - radius, cy - radius, cx + radius, cy + radius]
            draw.arc(box, item.start - 90, item.end - 90, fill=(0, 0, 0, 255), width=5)
        for angle in (item.start, item.end):
            a = math.radians(angle)
            draw.line([(cx + (inner + 8) * math.sin(a), cy - (inner + 8) * math.cos(a)), (cx + (outer - 8) * math.sin(a), cy - (outer - 8) * math.cos(a))], fill=(0, 0, 0, 255), width=5)
draw.line([(cx, cy), (page.width, cy)], fill=(120, 120, 120, 200), width=2)
whole = page.resize((page.width // 3, page.height // 3), Image.LANCZOS)
whole.save(HERE / "fig_threads_sheet.jpg", quality=88)
print(whole.size)
cut = page.crop((cx - 50, 150, 3500, 2800))
cut = cut.resize((cut.width * 6 // 10, cut.height * 6 // 10), Image.LANCZOS)
cut.save(HERE / "fig_threads_quarter.jpg", quality=88)
print(cut.size)
