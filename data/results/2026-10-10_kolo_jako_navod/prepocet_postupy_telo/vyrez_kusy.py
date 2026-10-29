"""
A line of a leaf cut by its line box into pieces side by side, enlarged, to count arcs by eye.

Run from data/: uv run --project .. python <this file> OUT_FOLDER SCAN LOCUS PIECES [SCAN LOCUS PIECES ...]
"""

from __future__ import annotations

import sys
import json
from PIL import Image
from pathlib import Path

ZOOM = 3.2


def main() -> None:
    out = Path(sys.argv[1])
    given = sys.argv[2:]
    while given:
        scan, locus, pieces = given[0], given[1], int(given[2])
        given = given[3:]
        boxes = json.loads((Path("line_boxes") / f"{scan}.json").read_text())
        picture = Image.open(Path("scans") / boxes["scan"]).convert("RGB")
        found = {line["locus"]: line["polygons"] for page in boxes["pages"] for line in page.get("lines", [])}
        points = [point for polygon in found[locus] for point in polygon]
        left, right = min(x for x, _ in points) - 120, max(x for x, _ in points) + 20
        top, bottom = min(y for _, y in points) - 6, max(y for _, y in points) + 6
        width = (right - left) / pieces
        for piece in range(pieces):
            cut = picture.crop((int(left + piece * width - 15), top, int(left + (piece + 1) * width + 15), bottom))
            cut = cut.resize((int(cut.width * ZOOM), int(cut.height * ZOOM)), Image.LANCZOS)
            name = out / f"kus_{locus.replace('.', '_')}_{piece + 1}.jpg"
            cut.save(name, quality=92)
            print(name.name, cut.size)


if __name__ == "__main__":
    main()
