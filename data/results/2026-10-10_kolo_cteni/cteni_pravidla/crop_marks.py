import sys

from PIL import Image, ImageDraw

sys.path.insert(0, sys.argv[1])
import wheel
from unwrap import unwrap

out = sys.argv[1]
scan = Image.open("scans/f57v.jpg").convert("RGB")
RADII = {"ring1": (1050, 1170), "row": (860, 970), "ring3": (650, 770), "ring4": (495, 605)}


def tile(ring: str, middle: float, half: float, label: str) -> Image.Image:
    r0, r1 = RADII[ring]
    strip = unwrap(scan, middle - half, middle + half, r0, r1, (r0 + r1) / 2 * 3.14159 / 180)
    strip = strip.resize((strip.width * 3, strip.height * 3), Image.LANCZOS)
    canvas = Image.new("RGB", (strip.width, strip.height + 22), "white")
    canvas.paste(strip, (0, 22))
    ImageDraw.Draw(canvas).text((3, 4), label, fill="black")
    return canvas


def sheet(name: str, tiles: list[Image.Image]) -> None:
    width = sum(t.width for t in tiles) + 6 * len(tiles)
    height = max(t.height for t in tiles)
    canvas = Image.new("RGB", (width, height), "white")
    x = 0
    for t in tiles:
        canvas.paste(t, (x, 0))
        x += t.width + 6
    canvas.save(f"{out}/{name}.jpg", quality=93)
    print(name, canvas.size)


marks3 = [i for i in wheel.RING3 if i["kind"] == "mark"]
marks1 = [i for i in wheel.RING1 if i["kind"] == "mark"]
sheet("marks_ring1_a", [tile("ring1", i["middle"], 3.2, f"r1 [{i['text']}] {i['middle']}") for i in marks1[:11]])
sheet("marks_ring1_b", [tile("ring1", i["middle"], 3.2, f"r1 [{i['text']}] {i['middle']}") for i in marks1[11:]])
row = wheel.ROW[17:34]
sheet("row_copy2", [tile("row", c["middle"], 2.6, f"{c['place'] + 1} {c['sign']}") for c in row])
row = wheel.ROW[34:51]
sheet("row_copy3", [tile("row", c["middle"], 2.6, f"{c['place'] + 1} {c['sign']}") for c in row])
