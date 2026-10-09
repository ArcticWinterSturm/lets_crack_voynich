"""
Opponent's last look at the gallows of `pchchy` (ring 1 of f57v): the blue channel (where iron-gall ink
stands out most), smoothed a little and stretched, at a large zoom; beside it `opaiin` done the same way.
Is there a faded second loop left of the stem?

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import o2d_primo as straight
import f57v_turntable as turntable
from PIL import Image
from PIL import ImageOps
from PIL import ImageFilter


def main() -> None:
    scan = Image.open(turntable.SCAN).convert("RGB")
    cuts = []
    for name, angle, radius in (("pchchy", 149.6, 1150), ("opaiin", 168.2, 1150)):
        colour = straight.cut(scan, angle, radius, 55, zoom=10)
        blue = colour.split()[2].filter(ImageFilter.GaussianBlur(3))
        cuts.append(ImageOps.autocontrast(blue, cutoff=0.5))
        cuts.append(colour.convert("L"))
    page = Image.new("L", (sum(cut.width for cut in cuts) + 30, cuts[0].height), 255)
    left = 0
    for cut in cuts:
        page.paste(cut, (left, 0))
        left += cut.width + 10
    page.save(straight.HERE / "kanaly_pchchy_opaiin.jpg", quality=94)
    print(page.size)


if __name__ == "__main__":
    main()
