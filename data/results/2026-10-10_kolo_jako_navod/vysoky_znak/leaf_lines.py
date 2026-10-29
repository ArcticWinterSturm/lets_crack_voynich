"""
Lines of f66r cut from the scan, enlarged, in halves: python leaf_lines.py NAME TOP BOTTOM [ZOOM]

Run from data/.
"""

from __future__ import annotations

import sys
import cuts
from PIL import Image
from pathlib import Path

SCAN = Path("scans/f66r.jpg")
LEFT, RIGHT = 215, 2400


def main() -> None:
    name, top, bottom = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    zoom = float(sys.argv[4]) if len(sys.argv) > 4 else 1.7
    scan = Image.open(SCAN).convert("RGB")
    middle = (LEFT + RIGHT) // 2
    for half, (left, right) in enumerate(((LEFT, middle + 40), (middle - 40, RIGHT)), start=1):
        cut = scan.crop((left, top, right, bottom))
        cut.resize((round(cut.width * zoom), round(cut.height * zoom)), Image.LANCZOS).save(cuts.HERE / f"{name}_{half}.jpg", quality=92)


if __name__ == "__main__":
    main()
