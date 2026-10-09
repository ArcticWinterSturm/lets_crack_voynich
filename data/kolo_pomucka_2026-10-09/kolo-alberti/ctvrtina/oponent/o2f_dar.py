"""
Opponent's close cut of the item of ring 4 read `dar` (160.6 to 172.4 degrees), beside the single `d` signs of
the same ring (Q1 at 353 to 357, Q3 at 144 to 148) and the `dar` inside `teodar` and `kedar`: is its first
sign a d?

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import numpy
import o2_vyrezy as cuts
import f57v_turntable as turntable
from PIL import Image

WANTED = (
    ("ring 4: dar 160.6-172.4", "prstenec4", 158.5, 174.0),
    ("ring 4: d 144-148 (Q3)", "prstenec4", 142.0, 150.0),
    ("ring 4: d 353-357 (Q1)", "prstenec4", 350.5, 359.0),
    ("ring 4: teodar 175-198", "prstenec4", 174.0, 199.0),
    ("ring 3: kedar 207-220", "prstenec3", 205.5, 221.5),
    ("ring 3: dkedar 49-64", "prstenec3", 47.5, 65.0),
)


def main() -> None:
    pixels = numpy.asarray(Image.open(turntable.SCAN).convert("RGB"))
    found = [(said, cuts.strip(pixels, *cuts.BANDS[ring], start, end, 4.0)) for said, ring, start, end in WANTED]
    cuts.sheet(found, cuts.HERE / "vyrez_dar.jpg", columns=2)


if __name__ == "__main__":
    main()
