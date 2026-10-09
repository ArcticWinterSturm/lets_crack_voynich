"""
Opponent's sheet for the reading of `pchchy`: the gallows of f57v with one loop and with two, cut straight
from the scan at one zoom and with the contrast pulled, side by side: row Q2 (f), ofol (f), soefchees (f),
pchchy (read p), opaiin (p), row Q3 (p).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import o2_vyrezy as cuts
import o2d_primo as straight
import f57v_turntable as turntable
from PIL import Image
from PIL import ImageOps

WANTED = (
    ("row, 9th place Q2: f (one loop)", 85.0, 925),
    ("ring 1 ofol: f (one loop)", 63.8, 1150),
    ("ring 1 soefchees: f (one loop)", 2.5, 1150),
    ("ring 1 pchchy: read p; left loop only a pale trace", 149.8, 1150),
    ("ring 1 opaiin: p (two loops)", 168.2, 1150),
    ("row, 9th place Q3: p (two loops)", 175.2, 925),
)


def main() -> None:
    scan = Image.open(turntable.SCAN).convert("RGB")
    found = []
    for said, angle, radius in WANTED:
        colour = straight.cut(scan, angle, radius, 48, zoom=6)
        pulled = ImageOps.autocontrast(colour.convert("L"), cutoff=1).convert("RGB")
        both = Image.new("RGB", (colour.width, colour.height * 2 + 6), "white")
        both.paste(colour, (0, 0))
        both.paste(pulled, (0, colour.height + 6))
        found.append((said, both))
    cuts.sheet(found, cuts.HERE / "arch_pchchy.jpg", columns=6)


if __name__ == "__main__":
    main()
