"""
One stretch of lines of f66r cut from the scan and enlarged, the width split into parts stacked under each
other: python leaf_line_zoom.py NAME TOP BOTTOM PARTS ZOOM [LEFT RIGHT]

Run from data/.
"""

from __future__ import annotations

import sys
import cuts
from PIL import Image
from pathlib import Path

SCAN = Path("scans/f66r.jpg")


def main() -> None:
    name, top, bottom, parts, zoom = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
    left, right = (int(sys.argv[6]), int(sys.argv[7])) if len(sys.argv) > 7 else (330, 2360)
    scan = Image.open(SCAN).convert("RGB")
    width = (right - left) // parts
    pictures = []
    for part in range(parts):
        cut = scan.crop((left + part * width - 20, top, left + (part + 1) * width + 20, bottom))
        pictures.append(cut.resize((round(cut.width * zoom), round(cut.height * zoom)), Image.LANCZOS))
    out = Image.new("RGB", (max(p.width for p in pictures), sum(p.height + 8 for p in pictures)), "white")
    down = 0
    for picture in pictures:
        out.paste(picture, (0, down))
        down += picture.height + 8
    out.save(cuts.HERE / f"{name}.jpg", quality=92)


if __name__ == "__main__":
    main()
