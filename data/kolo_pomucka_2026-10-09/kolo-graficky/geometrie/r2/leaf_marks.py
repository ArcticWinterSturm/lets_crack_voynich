"""
Where the signs of the second column of f66r and the words of the first column stand in the scan: ink
blobs found down two vertical strips, printed with their boxes, and drawn over the strip for checking by eye.
"""
from pathlib import Path
import numpy
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

HERE = Path(__file__).parent
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)

scan = Image.open("scans/f66r.jpg").convert("RGB")
grey = numpy.asarray(scan.convert("L")).astype(float)
smooth = ndimage.uniform_filter(grey, 61)
ink = (smooth - grey) > 22


def blobs(left: int, right: int, top: int, bottom: int, least: int, join: int) -> list[tuple[int, int, int, int]]:
    part = ink[top:bottom, left:right]
    grown = ndimage.binary_dilation(part, structure=numpy.ones((join, join)))
    labels, count = ndimage.label(grown)
    out = []
    for number, found in enumerate(ndimage.find_objects(labels), start=1):
        mass = int((part & (labels == number)).sum())
        if mass < least:
            continue
        rows, columns = found
        out.append((left + columns.start, top + rows.start, left + columns.stop, top + rows.stop))
    return sorted(out, key=lambda box: box[1])


signs = blobs(255, 350, 300, 2640, 120, 9)
words = blobs(100, 255, 300, 2640, 350, 25)
print("SIGNS", len(signs))
for number, box in enumerate(signs, start=1):
    print(number, box, "middle", (box[0] + box[2]) // 2, (box[1] + box[3]) // 2)
print("WORDS", len(words))
for number, box in enumerate(words, start=1):
    print(number, box, "middle", (box[0] + box[2]) // 2, (box[1] + box[3]) // 2)

strip = scan.crop((60, 250, 760, 2700))
draw = ImageDraw.Draw(strip)
for number, box in enumerate(signs, start=1):
    draw.rectangle([box[0] - 60, box[1] - 250, box[2] - 60, box[3] - 250], outline=(220, 0, 0), width=2)
    draw.text((box[2] - 60 + 3, box[1] - 250), str(number), fill=(220, 0, 0), font=FONT)
for number, box in enumerate(words, start=1):
    draw.rectangle([box[0] - 60, box[1] - 250, box[2] - 60, box[3] - 250], outline=(0, 90, 220), width=2)
    draw.text((box[0] - 60 - 26, box[1] - 250), str(number), fill=(0, 90, 220), font=FONT)
for number, top in enumerate((0, 800, 1600), start=1):
    strip.crop((0, top, 700, min(top + 850, strip.height))).save(HERE / f"leaf_marks_{number}.jpg", quality=90)
