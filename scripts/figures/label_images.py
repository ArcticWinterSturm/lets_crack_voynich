"""
Pictures for the label pages: the map of a page with its labels circled and numbered, and a close-up of every label.

Reads data/labels/<page>.json: {"scan": file in data/scans, "labels": [{"n": number of the label as in
docs/popisky/<page>.md, "boxes": [[x0, y0, x1, y1], ...] in pixels of the scan}]}; a label written in two
pieces has two boxes; a label that lies on another scan than the rest of its page carries its own "scan" and is
left out of the map. Writes ../images/popisky/<page>.jpg (the whole scan, WIDTH pixels wide) and
../images/popisky/<page>_<n>.jpg (the label with its surroundings).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/figures/label_images.py [page ...]
"""

from __future__ import annotations

import sys
import json
from pathlib import Path
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

WIDTH = 1800
CLOSE = 900
RED = (215, 0, 0)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OUTPUT = Path("../images/popisky")


def main() -> None:
    Image.MAX_IMAGE_PIXELS = None
    OUTPUT.mkdir(parents=True, exist_ok=True)
    wanted = set(sys.argv[1:])
    for path in sorted(Path("labels").glob("*.json")):
        if wanted and path.stem not in wanted:
            continue
        data = json.loads(path.read_text())
        opened = {}
        for label in data["labels"]:
            name = label.get("scan", data["scan"])
            if name not in opened:
                with Image.open(Path("scans") / name) as scan:
                    opened[name] = scan.convert("RGB")
            close_up(path.stem, opened[name], label)
        overview(path.stem, opened[data["scan"]], [label for label in data["labels"] if "scan" not in label])
        print(path.stem, len(data["labels"]))


def overview(page: str, scan: Image.Image, labels: list[dict]) -> None:
    scale = WIDTH / scan.width
    picture = scan.resize((WIDTH, round(scan.height * scale)))
    draw = ImageDraw.Draw(picture)
    font = ImageFont.truetype(FONT, 30)
    for label in labels:
        boxes = [[v * scale for v in box] for box in label["boxes"]]
        for x0, y0, x1, y1 in boxes:
            draw.ellipse((x0 - 8, y0 - 8, x1 + 8, y1 + 8), outline=RED, width=4)
        x0, y0, x1, y1 = boxes[0]
        text = str(label["n"])
        radius = 21 if len(text) < 3 else 27
        cx = x0 - radius - 10 if x0 > 2 * radius + 16 else x1 + radius + 10
        cy = min(max((y0 + y1) / 2, radius + 2), picture.height - radius - 2)
        draw.ellipse((cx - radius, cy - radius, cx + radius, cy + radius), fill="white", outline=RED, width=3)
        draw.text((cx, cy), text, fill=RED, font=font, anchor="mm")
    picture.save(OUTPUT / f"{page}.jpg", quality=85)


def close_up(page: str, scan: Image.Image, label: dict) -> None:
    x0 = min(b[0] for b in label["boxes"])
    y0 = min(b[1] for b in label["boxes"])
    x1 = max(b[2] for b in label["boxes"])
    y1 = max(b[3] for b in label["boxes"])
    wide = max(2.2 * (x1 - x0), 520)
    tall = max(4.0 * (y1 - y0), 400)
    left = max(0, round(x0 - wide / 2))
    top = max(0, round(y0 - tall / 2))
    right = min(scan.width, round(x1 + wide / 2))
    bottom = min(scan.height, round(y1 + tall / 2))
    picture = scan.crop((left, top, right, bottom))
    draw = ImageDraw.Draw(picture)
    for bx0, by0, bx1, by1 in label["boxes"]:
        draw.ellipse((bx0 - left - 12, by0 - top - 12, bx1 - left + 12, by1 - top + 12), outline=RED, width=4)
    if picture.width > CLOSE:
        picture = picture.resize((CLOSE, round(picture.height * CLOSE / picture.width)))
    picture.save(OUTPUT / f"{page}_{label['n']}.jpg", quality=85)


if __name__ == "__main__":
    main()
