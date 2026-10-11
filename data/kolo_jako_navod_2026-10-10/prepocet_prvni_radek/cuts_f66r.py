"""
The five one-leg tall signs of the column of single signs of f66r (at lines 57, 64, 65, 69 and 80), each cut
from the scan with the head of its line, enlarged: to count the loops (f one, p two).
"""

from PIL import Image
from PIL import ImageDraw
from pathlib import Path

OUT = Path(__file__).parent / "cuts"
SCAN = Image.open("scans/f66r.jpg").convert("RGB")
ROWS = (("line 57 (sign read f; text tocpheey)", 730, 880), ("line 63 (sign y; text pchof) and 64, 65 (signs read f, f)", 1170, 1450), ("line 69 (sign read f; text tosheo)", 1670, 1800), ("line 80 (sign read p; text daiin) and 81 (d)", 2480, 2660), ("line 50 (sign y; text pdaiin)", 250, 420))


def main() -> None:
    pieces = []
    for caption, top, bottom in ROWS:
        crop = SCAN.crop((150, top, 760, bottom))
        crop = crop.resize((crop.width * 2, crop.height * 2), Image.LANCZOS)
        pieces.append((caption, crop))
    sheet = Image.new("RGB", (max(p.width for _, p in pieces) + 16, sum(p.height + 22 for _, p in pieces) + 8), "white")
    draw = ImageDraw.Draw(sheet)
    y = 4
    for caption, crop in pieces:
        draw.text((8, y), caption, fill="black")
        sheet.paste(crop, (8, y + 14))
        y += crop.height + 22
    sheet.save(OUT / "f66r_column_tall.jpg", quality=90)
    print(sheet.size)


main()
