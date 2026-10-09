"""
Point 3 of the opponent: the places under the four 171 of the row cut from the scan of f57v.

Strips    For every quarter the scan turned so that the ray through the middle of its 171 points straight
          up, cut from the inner edge of ring 4 to the outer edge of ring 1: true shapes, nothing unrolled.
          Twice side by side: clean, and with the ray of the middle of 171 (red) and the rays of the two
          ends of its ink (blue) drawn from the centre, and the measured ink of every single sign that
          trial 7 counts under it boxed by its two rays (green).
Tiles     Single signs cut upright (each turned by its own angle) and enlarged, laid in rows to compare
          shapes: the four 171; every sign read s or r; every y and the one a; the two sh; every l, o and k
          of the places in question beside others of the same reading.

Run from data/ (written to the folder of the opponent):
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/cuts.py
"""

from __future__ import annotations

import kolo
import math
import f57v_turntable as turntable
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path

FOLDER = Path(__file__).parent / "vyrezy"
NUMBER = "171"
INNER_EDGE = 470
OUTER_EDGE = 1250
HALF_WIDE = 300
STRIP_ZOOM = 2
TILE_ZOOM = 5
TILE_MARGIN = 26
TILE_HEAD = 34
BETWEEN = 10
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
RAY_OF_MIDDLE = (220, 0, 0)
RAY_OF_END = (0, 90, 220)
INK_OF_SIGN = (0, 150, 60)
SHEETS = {
    "tvary_171": (("prstenec2", "171"),),
    "tvary_s_r": (("prstenec4", "s"), ("prstenec4", "r"), ("prstenec1", "s"), ("prstenec3", "s"), ("prstenec1", "r"), ("prstenec2", "r")),
    "tvary_y_a": (("prstenec4", "y"), ("prstenec1", "y"), ("prstenec3", "y"), ("prstenec2", "y"), ("prstenec1", "a")),
    "tvary_sh": (("prstenec3", "sh"), ("prstenec1", "sh")),
    "tvary_l": (("prstenec3", "l"), ("prstenec4", "l"), ("prstenec1", "l"), ("prstenec2", "l")),
    "tvary_o_k": (("prstenec1", "o"), ("prstenec1", "k"), ("prstenec3", "o"), ("prstenec3", "k"), ("prstenec4", "o"), ("prstenec4", "k"), ("prstenec2", "k")),
}


def main() -> None:
    FOLDER.mkdir(exist_ok=True)
    scan = Image.open(turntable.SCAN).convert("RGB")
    wheel = kolo.drawn_wheel()
    signs = kolo.single_signs(wheel)

    for quarter, window in kolo.places_of(wheel, NUMBER):
        under = [item for item in signs if kolo.either_middle(item, window)]
        near = [item for item in signs if not kolo.either_middle(item, window) and kolo.gap_between(item, window) <= 3]
        strip = strip_of(scan, window, under, near)
        strip.save(FOLDER / f"pod_171_ctvrtina_{quarter}.png")
        print(f"pod_171_ctvrtina_{quarter}.png  171 at {window.start:.2f} to {window.end:.2f}; under it {' '.join(f'{item.ring[-1]}:{item.text}' for item in under)}; near {' '.join(f'{item.ring[-1]}:{item.text}' for item in near) or '-'}")

    marked = {(item.ring, item.start) for _, window in kolo.places_of(wheel, NUMBER) for item in signs if kolo.either_middle(item, window)}
    for name, wanted in SHEETS.items():
        tiles = []
        for ring, text in wanted:
            for item in kolo.placed_items(wheel, ring):
                if item.text == text:
                    star = " *" if (item.ring, item.start) in marked else ""
                    tiles.append((f"{ring[-1]}:{text} {item.middle:.0f}°{star}", upright(scan, item)))
        sheet_of(tiles).save(FOLDER / f"{name}.png")
        print(f"{name}.png  {len(tiles)} tiles: {'  '.join(said for said, _ in tiles)}")


def strip_of(scan: Image.Image, window: kolo.Placed, under: list[kolo.Placed], near: list[kolo.Placed]) -> Image.Image:
    cx, cy = turntable.CENTRE
    turned = scan.rotate(window.middle, resample=Image.BICUBIC, center=(cx, cy))
    box = (cx - HALF_WIDE, cy - OUTER_EDGE, cx + HALF_WIDE, cy - INNER_EDGE)
    clean = turned.crop(box)
    lined = clean.copy()
    pen = ImageDraw.Draw(lined)
    for angle, ink in ((window.start, RAY_OF_END), (window.end, RAY_OF_END), (window.middle, RAY_OF_MIDDLE)):
        ray(pen, angle - window.middle, INNER_EDGE, OUTER_EDGE, ink, box)
    for item, ink in [(item, INK_OF_SIGN) for item in under] + [(item, (150, 150, 150)) for item in near]:
        inner, outer = turntable.CUTS[item.ring]
        for angle in (item.start, item.end):
            ray(pen, angle - window.middle, inner + 10, outer - 10, ink, box)

    wide, high = clean.size
    sheet = Image.new("RGB", (2 * wide * STRIP_ZOOM + BETWEEN, high * STRIP_ZOOM), "white")
    sheet.paste(clean.resize((wide * STRIP_ZOOM, high * STRIP_ZOOM), Image.LANCZOS), (0, 0))
    sheet.paste(lined.resize((wide * STRIP_ZOOM, high * STRIP_ZOOM), Image.LANCZOS), (wide * STRIP_ZOOM + BETWEEN, 0))
    return sheet


def ray(pen: ImageDraw.ImageDraw, angle: float, inner: float, outer: float, ink: tuple[int, int, int], box: tuple[int, int, int, int]) -> None:
    cx, cy = turntable.CENTRE
    points = [(cx + radius * math.sin(math.radians(angle)) - box[0], cy - radius * math.cos(math.radians(angle)) - box[1]) for radius in (inner, outer)]
    pen.line(points, fill=ink, width=1)


def upright(scan: Image.Image, item: kolo.Placed) -> Image.Image:
    """
    One item of a ring cut with the ray of its middle pointing straight up, enlarged.
    """
    cx, cy = turntable.CENTRE
    inner, outer = turntable.CUTS[item.ring]
    radius = (inner + outer) / 2
    half_wide = math.radians(item.wide / 2) * outer + TILE_MARGIN
    half_high = (outer - inner) / 2 + 4
    reach = int(math.hypot(half_wide, half_high)) + 4
    px = cx + radius * math.sin(math.radians(item.middle))
    py = cy - radius * math.cos(math.radians(item.middle))
    around = scan.crop((int(px) - reach, int(py) - reach, int(px) + reach, int(py) + reach)).rotate(item.middle, resample=Image.BICUBIC)
    cut = around.crop((reach - int(half_wide), reach - int(half_high), reach + int(half_wide), reach + int(half_high)))
    return cut.resize((cut.width * TILE_ZOOM, cut.height * TILE_ZOOM), Image.LANCZOS)


def sheet_of(tiles: list[tuple[str, Image.Image]], across: int = 6) -> Image.Image:
    letters = ImageFont.truetype(FONT, 22)
    wide = max(tile.width for _, tile in tiles) + BETWEEN
    high = max(tile.height for _, tile in tiles) + TILE_HEAD + BETWEEN
    page = Image.new("RGB", (min(across, len(tiles)) * wide, -(-len(tiles) // across) * high), "white")
    pen = ImageDraw.Draw(page)
    for place, (said, tile) in enumerate(tiles):
        left, top = place % across * wide, place // across * high
        pen.text((left + BETWEEN // 2, top + 4), said, font=letters, fill="black")
        page.paste(tile, (left + BETWEEN // 2, top + TILE_HEAD))

    return page


if __name__ == "__main__":
    main()
