"""
The opponent's measuring of where the glyphs of an arc of the centre of f57v and the glyphs of ring 4 above it stand:
the band is unrolled from the scan (the angle to the right), the dark points are counted in columns a quarter of a
degree wide, and the runs of ink between empty columns are printed with their start, end and middle in degrees. A
run is one glyph or several that touch; which is which is then read by eye off the strip (pas_*.jpg).

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""
from __future__ import annotations
import numpy
from pathlib import Path
from PIL import Image

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
BIN = 0.25
PER_DEGREE = 40
DARK = 38
BANDS = {
    "otodaram": (36, 78, (428, 498), (524, 596)),
    "oparairdly": (112, 162, (428, 505), (524, 596)),
    "olkeedal": (190, 232, (358, 432), (524, 596)),
}
SHADES = " .:+#"


def unrolled(pixels: numpy.ndarray, start: float, end: float, inner: float, outer: float) -> numpy.ndarray:
    wide = int((end - start) * PER_DEGREE)
    tall = int(outer - inner)
    angle = numpy.radians(start + (end - start) * (numpy.arange(wide) + 0.5) / wide)[None, :]
    radius = (outer - (outer - inner) * (numpy.arange(tall) + 0.5) / tall)[:, None]
    across = numpy.clip(numpy.rint(CENTRE[0] + radius * numpy.sin(angle)).astype(int), 0, pixels.shape[1] - 1)
    down = numpy.clip(numpy.rint(CENTRE[1] - radius * numpy.cos(angle)).astype(int), 0, pixels.shape[0] - 1)
    return pixels[down, across]


def runs(strip: numpy.ndarray, start: float) -> list[tuple[float, float, int]]:
    grey = strip.astype(float).mean(axis=2)
    ground = numpy.median(grey)
    ink = grey < ground - DARK
    per_bin = int(PER_DEGREE * BIN)
    columns = ink.sum(axis=0)
    bins = [int(columns[place : place + per_bin].sum()) for place in range(0, len(columns), per_bin)]
    found = []
    begun = None
    for place, count in enumerate(bins + [0]):
        if count >= 3 and begun is None:
            begun = place
        if count < 3 and begun is not None:
            found.append((start + begun * BIN, start + place * BIN, sum(bins[begun:place])))
            begun = None
    return [given for given in found if given[2] >= 25]


def profile(strip: numpy.ndarray) -> str:
    grey = strip.astype(float).mean(axis=2)
    ink = grey < numpy.median(grey) - DARK
    per_bin = int(PER_DEGREE * BIN)
    columns = ink.sum(axis=0)
    bins = [int(columns[place : place + per_bin].sum()) for place in range(0, len(columns), per_bin)]
    top = max(bins) or 1
    return "".join(SHADES[min(len(SHADES) - 1, int(count / top * (len(SHADES) - 1) + 0.999))] if count >= 3 else " " for count in bins)


def main() -> None:
    pixels = numpy.asarray(Image.open(SCAN).convert("RGB"))
    for name, (start, end, arc, ring) in BANDS.items():
        print(f"\n== {name}  (a column is {BIN} of a degree; the ruler marks whole degrees, a number every five)")
        ruler = "".join("|" if place % 4 == 0 else " " for place in range(int((end - start) / BIN)))
        numbers = "".join(f"{start + place // 4:<20}" if place % 20 == 0 else "" for place in range(int((end - start) / BIN)))
        print(f"           {numbers}")
        print(f"           {ruler}")
        for said, band in (("ring 4", ring), ("arc   ", arc)):
            strip = unrolled(pixels, start, end, *band)
            print(f"   {said}  {profile(strip)}")
            print(f"   {said}  runs: " + "  ".join(f"{low:.2f}-{high:.2f}" for low, high, ink in runs(strip, start)))


if __name__ == "__main__":
    main()
