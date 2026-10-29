"""
The tall signs of the one-leg kind on rings 1 and 3, each cut at the same zoom, once as scanned and once
with the contrast stretched, side by side: to count the loops.
"""

from __future__ import annotations

from cut import OUT
from cut import BANDS
from cut import strip
from PIL import Image
from PIL import ImageOps
from PIL import ImageDraw

SIGNS = (
    ("ring 3 ofchey: f", 330.5, 335.5, 3),
    ("ring 1 soefchees: f", 0.2, 4.6, 1),
    ("ring 1 defo: f", 31.8, 35.0, 1),
    ("ring 1 single f", 36.6, 40.4, 1),
    ("ring 1 ofol: f", 61.5, 65.5, 1),
    ("ring 3 yf: f", 70.0, 75.5, 3),
    ("ring 1 pchchy: read p", 148.0, 152.8, 1),
    ("ring 1 opaiin: p", 166.2, 170.6, 1),
)


def main() -> None:
    pieces = []
    for caption, start, end, ring in SIGNS:
        inner, outer = BANDS[ring]
        plain = strip(start, end, inner - 5, outer + 35, zoom=9.0, ticks=False)
        strong = ImageOps.autocontrast(ImageOps.grayscale(plain), cutoff=2).convert("RGB")
        pieces.append((caption, plain, strong))
    width = sum(max(p.width, 150) + 12 for _, p, _ in pieces) + 12
    height = max(p.height for _, p, _ in pieces) * 2 + 60
    sheet = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(sheet)
    x = 8
    top = max(p.height for _, p, _ in pieces)
    for caption, plain, strong in pieces:
        draw.text((x, 4), caption, fill="black")
        sheet.paste(plain, (x, 20))
        sheet.paste(strong, (x, 30 + top))
        x += max(plain.width, 150) + 12
    sheet.save(OUT / "loops.jpg", quality=92)
    print(sheet.size)


if __name__ == "__main__":
    main()
