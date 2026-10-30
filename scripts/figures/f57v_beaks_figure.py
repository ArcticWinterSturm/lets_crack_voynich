"""
Every v of the wheel of f57v cut large from the scan, to see which way the beak points (the chapter "Kolo je
dešifrovací pomůcka" of remotefox_analyza_spojeni_dokumentu.md; RemoteFox, 9. 10. 2026: "the v may really
be beaks that point at something, maybe that is why they stand differently in different rings").

Sheet     One tile for every item of rings 1 to 4 read v, vs, vo or 169v: the ring unrolled SPAN degrees to
          each side of the item (the outer edge at the top, the angle running to the right, so a sign written
          the way the text is written stands upright), enlarged ZOOM times, with the ring, the angle and our
          reading over it.

Nothing is measured: a sheet to look at.

Run from data/ (written to images/teorie/f57v_zobacky.jpg):
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f57v_beaks_figure.py > f57v_beaks_figure_run.txt
"""

from __future__ import annotations

import numpy as np
import f57v_reading as reading
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from figures import f57v_turntable as turntable
from figures import f57v_virtual_wheel as virtual
from figures import theory_page_figures as figures

RINGS = ("prstenec1", "prstenec2", "prstenec3", "prstenec4")
BEAKS = ("v", "vs", "vo", "169v")
PICTURE = "f57v_zobacky.jpg"
SPAN = 5
STEP = 0.02
ZOOM = 5
MARGIN = 12
HEAD = 40
ACROSS = 4
BETWEEN = 16


def main() -> None:
    scan = np.asarray(Image.open(turntable.SCAN).convert("RGB"))
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    tiles = []
    for name in RINGS:
        for item in wheel.standing(name):
            if item.text not in BEAKS:
                continue

            tiles.append((f"{virtual.SAID[name]}, {item.middle:.0f}°: {item.shown}", unrolled(scan, name, item.middle)))
            print(f"{virtual.SAID[name]}\t{item.shown}\t{item.start:.0f}° až {item.end:.0f}°")

    sheet(tiles).save(figures.FOLDER / PICTURE, quality=92)


def unrolled(scan: np.ndarray, name: str, middle: float) -> Image.Image:
    """
    A ring around one angle straightened: the outer edge at the top, the angle running to the right.
    """
    cx, cy = turntable.CENTRE
    inner, outer = turntable.CUTS[name]
    angles = np.deg2rad(np.arange(middle - SPAN, middle + SPAN, STEP))
    radii = np.arange(outer + MARGIN, inner - MARGIN, -0.5)
    across = np.rint(cx + radii[:, None] * np.sin(angles)[None, :]).astype(int)
    down = np.rint(cy - radii[:, None] * np.cos(angles)[None, :]).astype(int)
    cut = Image.fromarray(scan[down.clip(0, scan.shape[0] - 1), across.clip(0, scan.shape[1] - 1)])
    wide = int(2 * SPAN * np.pi / 180 * (inner + outer) / 2 * ZOOM)
    return cut.resize((wide, (outer - inner + 2 * MARGIN) * ZOOM), Image.LANCZOS)


def sheet(tiles: list[tuple[str, Image.Image]]) -> Image.Image:
    letters = ImageFont.truetype(figures.MONO, 26)
    wide = max(tile.width for _, tile in tiles) + BETWEEN
    high = max(tile.height for _, tile in tiles) + HEAD + BETWEEN
    page = Image.new("RGB", (ACROSS * wide, -(-len(tiles) // ACROSS) * high), "white")
    pen = ImageDraw.Draw(page)
    for place, (said, tile) in enumerate(tiles):
        left, top = place % ACROSS * wide, place // ACROSS * high
        pen.text((left + BETWEEN // 2, top + 6), said, font=letters, fill="black")
        page.paste(tile, (left + BETWEEN // 2, top + HEAD))

    return page


if __name__ == "__main__":
    main()
