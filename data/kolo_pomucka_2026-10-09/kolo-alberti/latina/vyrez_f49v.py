"""
A cut of the scan of f49v: the left margin with the column of signs and the numerals beside its first signs.
Written to the folder of this file.

Run from data/: uv run --project .. python <this file>
"""

from __future__ import annotations

from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent


def main() -> None:
    scan = Image.open("scans/f49v.jpg")
    width, height = scan.size
    print(f"f49v scan {width} x {height}")
    cut = scan.crop((int(width * 0.36), int(height * 0.04), int(width * 0.70), int(height * 0.36)))
    cut = cut.resize((cut.width * 2, cut.height * 2), Image.LANCZOS) if cut.width < 900 else cut
    cut.thumbnail((1500, 1500))
    cut.save(HERE / "f49v_okraj.jpg", quality=90)
    print(f"  cut {cut.size}")


if __name__ == "__main__":
    main()
