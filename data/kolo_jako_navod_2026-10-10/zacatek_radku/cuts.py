"""
Cut-outs for looking: every sign of the sign column of f66r, and every sign of the row of f57v turned upright.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

import csv
import json
import math
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont

HERE = Path(__file__).parent
PACK = HERE.parent.parent / "isolog" / "pack.json"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
CENTRE = (1728, 1459)
RADIUS = {"row": 925, "ring1": 1125, "ring3": 725, "ring4": 565}


def wheel_tile(scan: Image.Image, angle: float, radius: int, half_width: int, half_height: int) -> Image.Image:
    """
    The piece of the wheel at the angle (0 at the top, clockwise) and the radius, turned so that it stands upright.
    """
    cx, cy = CENTRE
    x = cx + radius * math.sin(math.radians(angle))
    y = cy - radius * math.cos(math.radians(angle))
    reach = int(1.5 * max(half_width, half_height)) + 4
    piece = scan.crop((int(x) - reach, int(y) - reach, int(x) + reach, int(y) + reach))
    turned = piece.rotate(angle, resample=Image.BICUBIC, expand=False)
    return turned.crop((reach - half_width, reach - half_height, reach + half_width, reach + half_height))


def sheet(tiles: list[tuple[str, Image.Image]], columns: int, scale: float, path: Path) -> None:
    font = ImageFont.truetype(MONO, 20)
    width = max(int(t.width * scale) for _, t in tiles)
    height = max(int(t.height * scale) for _, t in tiles) + 28
    rows = math.ceil(len(tiles) / columns)
    out = Image.new("RGB", (columns * (width + 6), rows * (height + 6)), "white")
    pen = ImageDraw.Draw(out)
    for i, (label, tile) in enumerate(tiles):
        x, y = (i % columns) * (width + 6), (i // columns) * (height + 6)
        pen.text((x + 3, y + 2), label, fill="black", font=font)
        out.paste(tile.resize((int(tile.width * scale), int(tile.height * scale)), Image.LANCZOS), (x, y + 28))
    out.save(path, quality=90)
    print(path.name, out.size)


def leaf_column() -> None:
    scan = Image.open("scans/f66r.jpg")
    rows = [r for r in csv.DictReader(open("f66r_sloupce.tsv"), delimiter="\t") if r["druh"] == "znak"]
    tiles = []
    for r in rows:
        y = int(r["y_stred"])
        tiles.append((f"{r['poradi']} {r['text'].strip('@;')}", scan.crop((255, y - 48, 375, y + 48))))
    sheet(tiles, 12, 1.6, HERE / "f66r_column_signs.jpg")


def wheel_row() -> None:
    scan = Image.open("scans/f57v.jpg")
    pack = json.loads(PACK.read_text())
    tiles = []
    for place in range(17):
        for quarter in range(4):
            item = next(r for r in pack["row"] if r["place"] == place and r["quarter"] == quarter)
            tiles.append((f"{place + 1} {item['sign']} q{quarter + 1}", wheel_tile(scan, item["middle"], RADIUS["row"], 60, 62)))
    sheet(tiles, 12, 1.5, HERE / "f57v_row_signs.jpg")
    marks = []
    for name in ("ring4", "ring1", "ring3"):
        for item in pack[name]:
            if item["kind"] == "mark":
                half = max(40, int(math.radians((item["end"] - item["start"]) % 360) / 2 * RADIUS[name]) + 22)
                marks.append((f"{name[-1]}:{item['text']} {item['middle']:.0f}", wheel_tile(scan, item["middle"], RADIUS[name], half, 62)))
    sheet(marks, 12, 1.4, HERE / "f57v_marks.jpg")


leaf_column()
wheel_row()
