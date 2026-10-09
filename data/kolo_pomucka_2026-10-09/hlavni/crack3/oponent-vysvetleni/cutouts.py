"""
The places of the wheel of f57v that trial 7 stands on, cut from the scan to be looked at (the opponent's
check: the count of six words needs the y of ring 4 under 171 of the second quarter, the sh of ring 3 under
171 of the third and the s of ring 4 under 171 of the first and fourth; the transliteration reads them
[a:?], {ch'} and [s:r]).

Strips    For each of the four 171 of the row the wheel from the inner edge of ring 4 to the outer edge of
          ring 1, SPAN degrees to each side, unrolled (the outer edge at the top, the angle running to the
          right), with a line at the middle of the 171 and at its two ends.
Signs     Tiles of single items unrolled and enlarged, each with its ring, its angles and our reading:
          the doubted sign and the signs it is to be compared with.

Nothing is measured. Written into this folder.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/cutouts.py
"""

from __future__ import annotations

import core
import numpy as np
import f57v_turntable as turntable
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path

FOLDER = Path(__file__).parent
INDEX = 13
SPAN = 11
STEP = 0.02
ZOOM = 2
SIGN_ZOOM = 6
AROUND = 2.5
MARGIN = 14
HEAD = 34
BETWEEN = 14
INK_ROOM = 34
COLUMNS = 4
INNER =turntable.CUTS["prstenec4"][0]
OUTER = turntable.CUTS["prstenec1"][1]
SHEETS = {
    "znak_y_nebo_a": (
        ("prstenec4", 111.40, "ring 4, read y (transliteration [a:?])"),
        ("prstenec4", 30.20, "ring 4, y"),
        ("prstenec4", 151.90, "ring 4, y"),
        ("prstenec3", 96.35, "ring 3, y"),
        ("prstenec1", 100.25, "ring 1, y"),
        ("prstenec1", 158.55, "ring 1, a"),
        ("prstenec4", 85.90, "ring 4, ar"),
        ("prstenec4", 337.15, "ring 4, aiin"),
    ),
    "znak_sh_nebo_ch": (
        ("prstenec3", 198.90, "ring 3, read sh (transliteration {ch'})"),
        ("prstenec1", 55.40, "ring 1, sh"),
        ("prstenec3", 344.15, "ring 3, shes"),
        ("prstenec4", 228.85, "ring 4, sheky"),
        ("prstenec1", 289.00, "ring 1, sher"),
        ("prstenec3", 102.40, "ring 3, chedaiin"),
        ("prstenec3", 181.95, "ring 3, tchor"),
        ("prstenec1", 148.35, "ring 1, pchchy"),
    ),
    "hacky_s_nebo_r": (
        ("prstenec4", 22.45, "ring 4, read s ([s:r]), under 171 q1"),
        ("prstenec4", 280.05, "ring 4, read s ([s:r]), under 171 q4"),
        ("prstenec4", 135.30, "ring 4, read s ([s:r])"),
        ("prstenec4", 321.15, "ring 4, r"),
        ("prstenec4", 67.30, "ring 4, r"),
        ("prstenec4", 103.95, "ring 4, r?"),
        ("prstenec3", 90.85, "ring 3, s"),
        ("prstenec1", 96.25, "ring 1, s"),
        ("prstenec1", 198.45, "ring 1, r, under 171 q3"),
        ("prstenec1", 162.65, "ring 1, r"),
    ),
    "pod_171_ostatni": (
        ("prstenec3", 21.70, "ring 3, l, under 171 q1"),
        ("prstenec4", 283.90, "ring 4, l, under 171 q4"),
        ("prstenec1", 281.60, "ring 1, o, under 171 q4"),
        ("prstenec1", 284.60, "ring 1, k, under 171 q4"),
    ),
}


def main() -> None:
    scan = np.asarray(Image.open(turntable.SCAN).convert("RGB"))
    row, rings = core.drawn_wheel()
    both = rings | {"prstenec2": row}

    for quarter in range(core.QUARTERS):
        sign = row[INDEX + quarter * core.QUARTER]
        strip(scan, sign).save(FOLDER / f"pod_171_ctvrtina_{quarter + 1}.png")
        print(f"strip of quarter {quarter + 1}: 171 from {sign[1]:.2f} to {sign[2]:.2f}")

    for name, wanted in SHEETS.items():
        tiles = []
        for ring, start, said in wanted:
            item = next(found for found in both[ring] if abs(found[1] - start) < 0.01)
            tiles.append((f"{said}  {item[1]:.1f}-{item[2]:.1f}", tile(scan, ring, item)))
        sheet(tiles).save(FOLDER / f"{name}.png")
        print(f"sheet {name}: {len(tiles)} tiles")


def strip(scan: np.ndarray, sign: core.Item) -> Image.Image:
    centre = core.middle(sign)
    cut = unrolled(scan, INNER, OUTER, centre - SPAN, centre + SPAN, ZOOM)
    pen = ImageDraw.Draw(cut)
    for angle, colour in ((sign[1], "#1e88e5"), (centre, "#d81b60"), (sign[1] + (sign[2] - sign[1]) % 360, "#1e88e5")):
        across = (angle - (centre - SPAN)) % 360 / (2 * SPAN) * cut.width
        pen.line((across, 0, across, cut.height), fill=colour, width=1)

    for ring, (inner, _) in turntable.CUTS.items():
        if ring == "stred":
            continue

        down = (OUTER + MARGIN - inner) / (OUTER - INNER + 2 * MARGIN) * cut.height
        pen.line((0, down, cut.width, down), fill="#00a651", width=1)

    return cut


def tile(scan: np.ndarray, ring: str, item: core.Item) -> Image.Image:
    inner, outer = figures.RING_INK[ring]
    end = item[1] + (item[2] - item[1]) % 360
    return unrolled(scan, inner - INK_ROOM, outer + INK_ROOM, item[1] - AROUND, end + AROUND, SIGN_ZOOM)


def unrolled(scan: np.ndarray, inner: float, outer: float, start: float, end: float, zoom: int) -> Image.Image:
    """
    A band of the wheel between two radii and two angles straightened: the outer edge at the top, the angle
    running to the right.
    """
    cx, cy = turntable.CENTRE
    angles = np.deg2rad(np.arange(start, end, STEP))
    radii = np.arange(outer + MARGIN, inner - MARGIN, -0.5)
    across = np.rint(cx + radii[:, None] * np.sin(angles)[None, :]).astype(int)
    down = np.rint(cy - radii[:, None] * np.cos(angles)[None, :]).astype(int)
    cut = Image.fromarray(scan[down.clip(0, scan.shape[0] - 1), across.clip(0, scan.shape[1] - 1)])
    wide = int((end - start) * np.pi / 180 * (inner + outer) / 2 * zoom)
    return cut.resize((wide, int((outer - inner + 2 * MARGIN) * zoom)), Image.LANCZOS)


def sheet(tiles: list[tuple[str, Image.Image]]) -> Image.Image:
    letters = ImageFont.truetype(figures.MONO, 18)
    wide = max(max(tile.width for _, tile in tiles), 470) + BETWEEN
    high = max(tile.height for _, tile in tiles) + 2 * HEAD + BETWEEN
    page = Image.new("RGB", (COLUMNS * wide, -(-len(tiles) // COLUMNS) * high), "white")
    pen = ImageDraw.Draw(page)
    for place, (said, cut) in enumerate(tiles):
        left, top = place % COLUMNS * wide, place // COLUMNS * high
        reading, _, angles = said.partition("  ")
        pen.text((left + BETWEEN // 2, top + 4), reading, font=letters, fill="black")
        pen.text((left + BETWEEN // 2, top + 4 + HEAD), angles, font=letters, fill="black")
        page.paste(cut, (left + BETWEEN // 2, top + 2 * HEAD))

    return page


if __name__ == "__main__":
    main()
