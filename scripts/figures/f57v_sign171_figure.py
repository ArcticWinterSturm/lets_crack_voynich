"""
The sign 171 of the wheel f57v in every place it stands: the four copies of the row (ring 2, one per quarter) and the
one in ring 4, each cut out of the scan around its middle angle and turned upright, side by side with ring, quarter
and angle. For the eye: the lower bowl of the row's 171 is filled with ink in quarters 1 and 2 and open in 3 and 4
(like f / p at place 9 of the row); the 171 of ring 4 has one closed loop more than those of the row (RemoteFox,
4 Nov 2026).

Writes images/teorie/f57v_znak_171_kopie.jpg.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/figures/f57v_sign171_figure.py
"""

from __future__ import annotations

import math
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

from box.sources import paths
from box.sources import wheel

SIGN = "@171;"
HALF = 60
TILE = 420
LABEL = 40
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
OUTPUT = paths.ROOT / "images" / "teorie" / "f57v_znak_171_kopie.jpg"


def main() -> None:
    scan = Image.open(paths.F57V_SCAN).convert("RGB")
    quarters = wheel.geometry().quarters
    places = [(ring, item) for ring in (2, 4) for item in wheel.rings()[ring] if item.text == SIGN]
    font = ImageFont.truetype(FONT, 22)
    figure = Image.new("RGB", (TILE * len(places), TILE + LABEL), "white")
    draw = ImageDraw.Draw(figure)
    for k, (ring, item) in enumerate(places):
        angle = middle_angle(item)
        figure.paste(upright_cut(scan, ring, angle), (k * TILE, LABEL))
        quarter = f", quarter {quarter_of(angle, quarters)}" if ring == 2 else ""
        draw.text((k * TILE + 10, 8), f"ring {ring}{quarter}, {angle:.0f}°", fill=(160, 0, 0), font=font)
        print(f"ring {ring} place {item.place} {item.start:.2f}-{item.end:.2f} middle {angle:.1f}{quarter}")
    figure.save(OUTPUT, quality=92)
    print(f"wrote {OUTPUT.relative_to(paths.ROOT)}")


def middle_angle(item: wheel.Item) -> float:
    end = item.end + 360 if item.end < item.start else item.end
    return ((item.start + end) / 2) % 360


def upright_cut(scan: Image.Image, ring: int, angle: float) -> Image.Image:
    """The scan around the sign at the middle radius of the ring's ink band, turned so the sign stands upright."""
    cx, cy = wheel.SCAN_CENTRE
    radius = sum(wheel.INK_BANDS[ring]) / 2
    x = cx + radius * math.sin(math.radians(angle))
    y = cy - radius * math.cos(math.radians(angle))
    around = scan.crop((int(x - 2 * HALF), int(y - 2 * HALF), int(x + 2 * HALF), int(y + 2 * HALF)))
    turned = around.rotate(angle, resample=Image.BICUBIC)
    return turned.crop((HALF, HALF, 3 * HALF, 3 * HALF)).resize((TILE, TILE), Image.LANCZOS)


def quarter_of(angle: float, starts: tuple[float, ...]) -> int:
    """1..4: the quarter of the row the angle lies in (the quarters start where the row repeats)."""
    for k in range(len(starts)):
        start, end = starts[k], starts[(k + 1) % len(starts)]
        if (angle - start) % 360 < (end - start) % 360:
            return k + 1
    raise ValueError(f"angle {angle} in no quarter of {starts}")


if __name__ == "__main__":
    main()
