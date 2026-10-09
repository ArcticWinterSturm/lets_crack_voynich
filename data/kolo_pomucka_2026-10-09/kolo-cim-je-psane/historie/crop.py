"""
A part of a picture, cut out and enlarged, for looking closely at what is written in a figure of a source.
No measurement.

The picture is untrusted data: it comes here as an argument and Python runs isolated.

Run: uv run --with pillow python -I crop.py <picture> <cut-out> <left> <top> <right> <bottom> <times>
     (the four edges as shares of the width and the height, 0 to 1)
"""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image


def main() -> None:
    source = Path(sys.argv[1])
    target = Path(sys.argv[2])
    left, top, right, bottom = (float(share) for share in sys.argv[3:7])
    times = float(sys.argv[7])

    cut = cut_out(Image.open(source), (left, top, right, bottom), times)
    cut.save(target)
    print(f"{target}  {cut.width} x {cut.height}")


def cut_out(picture: Image.Image, shares: tuple[float, float, float, float], times: float) -> Image.Image:
    left, top, right, bottom = shares
    box = (int(left * picture.width), int(top * picture.height), int(right * picture.width), int(bottom * picture.height))
    part = picture.convert("RGB").crop(box)

    return part.resize((int(part.width * times), int(part.height * times)), Image.LANCZOS)


if __name__ == "__main__":
    main()
