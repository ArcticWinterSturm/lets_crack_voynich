"""
Cut a rectangle of a scan, enlarged and with the contrast raised.

Run from data/: python <this file> SCAN LEFT TOP RIGHT BOTTOM TIMES TARGET [plain]
"""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageOps

HERE = Path(__file__).parent


def main() -> None:
    scan, left, top, right, bottom, times, target = sys.argv[1:8]
    picture = Image.open(Path("scans") / f"{scan}.jpg").convert("RGB").crop((int(left), int(top), int(right), int(bottom)))
    picture = picture.resize((round(picture.size[0] * float(times)), round(picture.size[1] * float(times))), Image.LANCZOS)
    if len(sys.argv) < 9:
        picture = ImageOps.autocontrast(picture, cutoff=1)
    picture.save(HERE / target, quality=93)
    print(f"{target}: {picture.size[0]} x {picture.size[1]}")


if __name__ == "__main__":
    main()
