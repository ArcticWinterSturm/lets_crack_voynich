"""
Opponent's cuts of f49v: the whole page small, and the left margin with the column of signs enlarged in
three pieces, to look at the first and the third sign of each group (f or p, r or the turned 2).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
from PIL import Image
from pathlib import Path

HERE = Path(__file__).parent


def main() -> None:
    scan = Image.open("scans/f49v.jpg").convert("RGB")
    print(scan.size)
    scan.resize((scan.width * 2 // 3, scan.height * 2 // 3), Image.LANCZOS).save(HERE / "f49v_cely.jpg", quality=90)
    left, right = 330, 600
    for number, (top, bottom) in enumerate(((215, 520), (500, 810), (790, 1100), (1080, 1410)), 1):
        cut = scan.crop((left, top, right, bottom))
        cut.resize((cut.width * 4, cut.height * 4), Image.LANCZOS).save(HERE / f"f49v_sloupec_{number}.jpg", quality=93)


if __name__ == "__main__":
    main()
