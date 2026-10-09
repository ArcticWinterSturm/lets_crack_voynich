"""
Cuts of the scan of f66r: the two left columns (words and signs) in three bands, to look at the signs beside
sals, saly, salf and fary. Written to the folder of this file.

Run from data/: uv run --project .. python <this file>
"""

from __future__ import annotations

from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
BANDS = {"horni": (0.10, 0.36), "stredni": (0.34, 0.60), "dolni": (0.58, 0.86)}


def main() -> None:
    scan = Image.open("scans/f66r.jpg")
    width, height = scan.size
    print(f"f66r scan {width} x {height}")
    for name, (top, bottom) in BANDS.items():
        cut = scan.crop((int(width * 0.04), int(height * top), int(width * 0.42), int(height * bottom)))
        cut.thumbnail((1500, 1500))
        cut.save(HERE / f"f66r_sloupce_{name}.jpg", quality=88)
        print(f"  {name}: {cut.size}")


if __name__ == "__main__":
    main()
