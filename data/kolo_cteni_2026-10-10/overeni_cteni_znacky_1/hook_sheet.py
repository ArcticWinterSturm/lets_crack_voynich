"""
A blind sheet of the hooks of the f57v wheel: is the hook of the mark pairs one sign or two?

The proposal 'znacky' writes r and s of the mark groups as one hook ("on the wheel they are one shape"). Every
hook that stands alone on the wheel (marks of rings 1 and 3, single signs of ring 4, row places 4 and 12) and, as
calibration, r and s inside words of rings 1 and 3 (first or last glyph, reading fixed by the word) is cut from
the scan, the tiles are shuffled and numbered, and the key goes to a file of its own. The sheet is read before
the key is opened: for every tile the foot of the sign is called 'tail' (a stroke ending down to the left, the
foot of r) or 'bowl' (a curve open to the right, the foot of s).

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import json
import numpy
import random
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path
from scipy.ndimage import map_coordinates

HERE = Path(__file__).parent
PACK = json.loads((HERE.parent / "pack.json").read_text())
SCAN = Path("scans/f57v.jpg")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
CENTRE = (1728.0, 1459.0)
BANDS = {"ring1": (1060, 1195), "row": (860, 980), "ring3": (668, 792), "ring4": (500, 612)}
ENLARGE = 5.0
TILE_HEIGHT = 420
COLUMNS = 8
SEED = 5710
WIDE = {"ch": 2.0, "sh": 2.0, "ii": 1.6}
GLYPHS = ("ch", "sh", "ii")
WORD_HOOKS = {
    "ring1": {"first": ["saly", "soeos", "soefchees", "sos", "sar", "saiin"], "last": ["okees", "sos", "dkals", "dydas", "sar", "daiir", "qokar", "sher"]},
    "ring3": {"first": [], "last": ["shes", "aros", "dkedar", "tchor", "kedar"]},
}


def main() -> None:
    scan = numpy.asarray(Image.open(SCAN).convert("RGB")).astype(float)
    hooks = standing_hooks() + hooks_inside_words()
    random.Random(SEED).shuffle(hooks)
    tiles = [cut_tile(scan, hook) for hook in hooks]
    save_sheet(tiles)
    key = [{"tile": at + 1, **hook} for at, hook in enumerate(hooks)]
    (HERE / "hook_sheet_key.json").write_text(json.dumps(key, indent=1))
    print(f"{len(hooks)} tiles on {HERE / 'hook_sheet.png'}; key in hook_sheet_key.json")


def standing_hooks() -> list[dict]:
    hooks = []
    for ring in ("ring1", "ring3", "ring4"):
        for item in PACK[ring]:
            if item["kind"] != "mark":
                continue

            hooks += hooks_of_mark(ring, item)

    for cell in PACK["row"]:
        if cell["sign"] in ("r", "r?"):
            hooks.append({"where": "row", "reading": cell["sign"], "item": f"row place {cell['place'] + 1}", "start": cell["start"], "end": cell["end"]})

    return hooks


def hooks_of_mark(ring: str, item: dict) -> list[dict]:
    text = item["text"]
    if text in ("r", "s", "r?"):
        return [{"where": ring, "reading": text, "item": text, "start": item["start"], "end": item["end"]}]

    if text in ("vs", "ar"):
        half = (item["start"] + span(item) / 2) % 360

        return [{"where": ring, "reading": text[1], "item": text, "start": half, "end": item["end"]}]

    return []


def hooks_inside_words() -> list[dict]:
    hooks = []
    for ring, places in WORD_HOOKS.items():
        for item in PACK[ring]:
            if item["kind"] != "word":
                continue

            glyphs = glyphs_of(item["text"])
            unit = span(item) / sum(WIDE.get(glyph, 1.0) for glyph in glyphs)
            if item["text"] in places["first"]:
                hooks.append({"where": ring, "reading": glyphs[0], "item": item["text"] + " (first glyph)", "start": item["start"], "end": (item["start"] + 1.15 * unit) % 360})

            if item["text"] in places["last"]:
                hooks.append({"where": ring, "reading": glyphs[-1], "item": item["text"] + " (last glyph)", "start": (item["end"] - 1.15 * unit) % 360, "end": item["end"]})

    return hooks


def glyphs_of(word: str) -> list[str]:
    glyphs = []
    at = 0
    while at < len(word):
        step = 2 if word[at : at + 2] in GLYPHS else 1
        glyphs.append(word[at : at + step])
        at += step

    return glyphs


def span(item: dict) -> float:
    return (item["end"] - item["start"]) % 360


def cut_tile(scan: numpy.ndarray, hook: dict) -> Image.Image:
    inner, outer = BANDS[hook["where"]]
    middle = (inner + outer) / 2
    per_degree = ENLARGE * middle * numpy.pi / 180
    margin = 6.0 / (middle * numpy.pi / 180)
    start = hook["start"] - margin
    width = round(((hook["end"] - hook["start"]) % 360 + 2 * margin) * per_degree)
    height = round((outer - inner) * ENLARGE)
    angles = numpy.deg2rad(start + numpy.arange(width) / per_degree)
    radii = outer - numpy.arange(height) / ENLARGE
    angle_grid, radius_grid = numpy.meshgrid(angles, radii)
    x = CENTRE[0] + radius_grid * numpy.sin(angle_grid)
    y = CENTRE[1] - radius_grid * numpy.cos(angle_grid)
    channels = [map_coordinates(scan[:, :, channel], [y, x], order=1, mode="nearest") for channel in range(3)]
    tile = Image.fromarray(numpy.stack(channels, axis=2).clip(0, 255).astype(numpy.uint8))

    return tile.resize((round(tile.width * TILE_HEIGHT / tile.height), TILE_HEIGHT), Image.LANCZOS)


def save_sheet(tiles: list[Image.Image]) -> None:
    font = ImageFont.truetype(FONT, 30)
    rows = [tiles[at : at + COLUMNS] for at in range(0, len(tiles), COLUMNS)]
    width = max(sum(tile.width + 14 for tile in row) for row in rows)
    sheet = Image.new("RGB", (width, len(rows) * (TILE_HEIGHT + 50)), "white")
    draw = ImageDraw.Draw(sheet)
    number = 1
    for at, row in enumerate(rows):
        left = 0
        for tile in row:
            draw.text((left + 4, at * (TILE_HEIGHT + 50) + 6), str(number), fill=(170, 0, 0), font=font)
            sheet.paste(tile, (left, at * (TILE_HEIGHT + 50) + 44))
            left += tile.width + 14
            number += 1

    sheet.save(HERE / "hook_sheet.png")


if __name__ == "__main__":
    main()
