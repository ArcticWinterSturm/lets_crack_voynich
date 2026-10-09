"""
Opponent's look at f66r: the whole leaf small, to see whether the lines that write f (14 to 21) differ from
the rest at a glance (ink, pen, size of the writing).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
from PIL import Image
from pathlib import Path

HERE = Path(__file__).parent


def main() -> None:
    scan = Image.open("scans/f66r.jpg").convert("RGB")
    print(scan.size)
    scan.resize((scan.width * 2 // 5, scan.height * 2 // 5), Image.LANCZOS).save(HERE / "f66r_cely.jpg", quality=88)
    for name, box in (("horni", (250, 250, 2700, 1650)), ("dolni", (250, 1550, 2700, 3000))):
        cut = scan.crop(box)
        cut.resize((cut.width * 3 // 4, cut.height * 3 // 4), Image.LANCZOS).save(HERE / f"f66r_{name}.jpg", quality=90)


if __name__ == "__main__":
    main()
