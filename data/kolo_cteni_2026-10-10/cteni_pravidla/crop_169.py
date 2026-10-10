import sys

from PIL import Image, ImageDraw

sys.path.insert(0, sys.argv[1])
import wheel
from unwrap import unwrap

out = sys.argv[1]
scan = Image.open("scans/f57v.jpg").convert("RGB")
RADII = {"ring1": (1050, 1170), "row": (860, 970), "ring3": (650, 770), "ring4": (495, 605)}


def tile(ring, start, end, label):
    r0, r1 = RADII[ring]
    strip = unwrap(scan, start, end, r0, r1, (r0 + r1) / 2 * 3.14159 / 180)
    strip = strip.resize((strip.width * 4, strip.height * 4), Image.LANCZOS)
    canvas = Image.new("RGB", (strip.width, strip.height + 22), "white")
    canvas.paste(strip, (0, 22))
    ImageDraw.Draw(canvas).text((3, 4), label, fill="black")
    return canvas


tiles = []
for cell in wheel.ROW:
    if cell["sign"] == "169v":
        tiles.append(tile("row", cell["start"] - 1.0, cell["end"] + 1.0, f"row 10, copy {cell['quarter'] + 1}"))
aiin4 = wheel.RING4[5]
tiles.append(tile("ring4", aiin4["start"] - 1.5, aiin4["end"] + 1.5, "ring 4 aiin"))
aiin3 = wheel.RING3[27]
tiles.append(tile("ring3", aiin3["start"] - 1.0, aiin3["end"] + 1.0, "ring 3 aiin"))
vo = wheel.RING3[20]
tiles.append(tile("ring3", vo["start"] - 2.0, vo["end"] + 2.0, "ring 3 [vo]"))
ar4 = wheel.RING4[18]
tiles.append(tile("ring4", ar4["start"] - 1.5, ar4["end"] + 1.5, "ring 4 ar"))
width = sum(t.width for t in tiles) + 6 * len(tiles)
canvas = Image.new("RGB", (width, max(t.height for t in tiles)), "white")
x = 0
for t in tiles:
    canvas.paste(t, (x, 0))
    x += t.width + 6
canvas.save(f"{out}/sign_169_and_aiin.jpg", quality=93)
print(canvas.size)
