"""
Cut of the scan of f57v: the two runs of ring 4 one under the other, each with the row above it. The first
strip starts at START degrees, the second TURN degrees further; both are SPAN degrees wide, so an item of
the second run stands under the item of the first run it answers to.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg --with scipy python <this file>
"""
from __future__ import annotations
import numpy
import sevlib
import vyrezy
from PIL import Image

START = 302.0
TURN = 105.5
SPAN = 92.0


def main() -> None:
    pixels = numpy.asarray(Image.open(vyrezy.SCAN).convert("RGB"))
    made = sevlib.wheel()
    cuts = [vyrezy.labelled(pixels, made, START, START + SPAN), vyrezy.labelled(pixels, made, START + TURN, START + TURN + SPAN)]
    page = Image.new("RGB", (max(cut.width for cut in cuts), sum(cut.height for cut in cuts) + 30), "white")
    top = 0
    for cut in cuts:
        page.paste(cut, (0, top))
        top += cut.height + 30
    page.save(vyrezy.HERE / "dva_behy.jpg", quality=92)
    print("dva_behy.jpg", page.size)


if __name__ == "__main__":
    main()
