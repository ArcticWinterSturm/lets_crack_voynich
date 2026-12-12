"""
The sign 195 of the column of f66r cut large from the scan, beside the signs it might be: the beaks (v) at
the drawn start of the wheel of f57v, the 172 of the row and of ring 3, and the 172 of the leaf.

Sheet     The margin of the leaf round the three signs of the word saiin (o, 195, l) and round the 172 of
          the word ykaly; rings 2, 3 and 4 of the wheel straightened round the drawn start, where ring 4
          reads o v l and ring 3 ends in v; the 172 of ring 3.

Nothing is measured: a sheet to look at. Run from data/ (written beside this script):
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/cut_195.py
"""

from __future__ import annotations

import numpy as np
import f66r_figure as leaf
import f57v_turntable as turntable
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path

HERE = Path(__file__).parent
PICTURE = HERE / "znak_195.jpg"
ZOOM = 4
HEAD = 40


def main() -> None:
    page = Image.open(leaf.SCAN).convert("RGB")
    rows = leaf.read_rows()["radek"]
    wheel = np.asarray(Image.open(turntable.SCAN).convert("RGB"))
    tiles = [
        ("folio: o, 195, l (word saiin, lines 24 to 26)", enlarged(page.crop((215, rows[23].top - 40, 420, rows[25].bottom + 30)), 3)),
        ("folio: c, 172 (word ykaly, lines 21 and 22)", enlarged(page.crop((215, rows[20].top - 30, 420, rows[21].bottom + 30)), 3)),
        ("wheel: row, 3rd and 4th ring at the start line (288° to 322°)", unrolled(wheel, ("prstenec2", "prstenec3", "prstenec4"), 305, 17, 2)),
        ("wheel: 172 of the 3rd ring (235°)", unrolled(wheel, ("prstenec3",), 235, 7, 3)),
    ]
    letters = ImageFont.truetype(figures.MONO, 24)
    sheet = Image.new("RGB", (sum(tile.width for _, tile in tiles) + 20 * len(tiles), max(tile.height for _, tile in tiles) + HEAD), "white")
    pen = ImageDraw.Draw(sheet)
    left = 0
    for said, tile in tiles:
        pen.text((left + 4, 6), said[: tile.width // 14], font=letters, fill="black")
        sheet.paste(tile, (left, HEAD))
        left += tile.width + 20
    sheet.save(PICTURE, quality=92)
    print(PICTURE, sheet.size)
    for said, tile in tiles:
        print(said, tile.size)


def enlarged(cut: Image.Image, zoom: int) -> Image.Image:
    return cut.resize((cut.width * zoom, cut.height * zoom), Image.LANCZOS)


def unrolled(scan: np.ndarray, names: tuple[str, ...], middle: float, span: float, zoom: int) -> Image.Image:
    cx, cy = turntable.CENTRE
    outer = max(turntable.CUTS[name][1] for name in names)
    inner = min(turntable.CUTS[name][0] for name in names)
    angles = np.deg2rad(np.arange(middle - span, middle + span, 0.02))
    radii = np.arange(outer + 12, inner - 12, -0.5)
    across = np.rint(cx + radii[:, None] * np.sin(angles)[None, :]).astype(int)
    down = np.rint(cy - radii[:, None] * np.cos(angles)[None, :]).astype(int)
    cut = Image.fromarray(scan[down.clip(0, scan.shape[0] - 1), across.clip(0, scan.shape[1] - 1)])
    wide = int(2 * span * np.pi / 180 * (inner + outer) / 2)
    return cut.resize((wide * zoom, (outer - inner + 24) * zoom), Image.LANCZOS)


if __name__ == "__main__":
    main()
