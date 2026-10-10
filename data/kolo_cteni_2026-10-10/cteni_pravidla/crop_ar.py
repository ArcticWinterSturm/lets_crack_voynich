import sys

from PIL import Image, ImageDraw

sys.path.insert(0, sys.argv[1])
import wheel
from unwrap import unwrap

out = sys.argv[1]
scan = Image.open("scans/f57v.jpg").convert("RGB")
RADII = {"ring1": (1050, 1170), "row": (860, 970), "ring3": (650, 770), "ring4": (495, 605)}


def tile(ring, start, end, label, zoom=4):
    r0, r1 = RADII[ring]
    strip = unwrap(scan, start, end, r0, r1, (r0 + r1) / 2 * 3.14159 / 180)
    strip = strip.resize((strip.width * zoom, strip.height * zoom), Image.LANCZOS)
    canvas = Image.new("RGB", (strip.width, strip.height + 22), "white")
    canvas.paste(strip, (0, 22))
    ImageDraw.Draw(canvas).text((3, 4), label, fill="black")
    return canvas


def sheet(name, tiles):
    canvas = Image.new("RGB", (sum(t.width for t in tiles) + 6 * len(tiles), max(t.height for t in tiles)), "white")
    x = 0
    for t in tiles:
        canvas.paste(t, (x, 0))
        x += t.width + 6
    canvas.save(f"{out}/{name}.jpg", quality=93)
    print(name, canvas.size)


sheet("ar_marks", [
    tile("ring1", 157.5, 165.5, "ring 1 [a][r] 159-163"),
    tile("ring1", 194.5, 201.5, "ring 1 [v][r] 196-199"),
    tile("ring1", 332.0, 342.0, "ring 1 [vs][ar] 334-340"),
])
sheet("r_row", [
    tile("row", wheel.ROW[34 + 3]["start"] - 1, wheel.ROW[34 + 3]["end"] + 1, "row 4 (r), copy 3"),
    tile("row", wheel.ROW[34 + 11]["start"] - 1.2, wheel.ROW[34 + 11]["end"] + 1.2, "row 12 (r?), copy 3"),
    tile("row", wheel.ROW[17 + 3]["start"] - 1, wheel.ROW[17 + 3]["end"] + 1, "row 4 (r), copy 2"),
    tile("row", wheel.ROW[17 + 11]["start"] - 1.2, wheel.ROW[17 + 11]["end"] + 1.2, "row 12 (r?), copy 2"),
    tile("ring4", wheel.RING4[3]["start"] - 1, wheel.RING4[3]["end"] + 1, "ring 4 r (323)"),
    tile("ring4", wheel.RING4[20]["start"] - 1, wheel.RING4[20]["end"] + 1, "ring 4 r? (106)"),
    tile("ring3", wheel.RING3[13]["start"] - 1.5, wheel.RING3[14]["end"] + 1.5, "ring 3 [s][y]"),
])
