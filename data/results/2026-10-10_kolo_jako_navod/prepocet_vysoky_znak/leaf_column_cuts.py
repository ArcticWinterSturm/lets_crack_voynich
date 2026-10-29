"""
Second count, key vysoky_znak: the tall signs of the column of single signs of f66r cut from the scan (the
left margin beside the lines the project pairs them with), and the lines 73 to 77. Run from data/.
"""

from __future__ import annotations

from pathlib import Path
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

SCAN = Path("scans/f66r.jpg")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
HERE = Path(__file__).parent
MARGIN = (("f before line 57", 760, 900), ("f f before lines 64 and 65", 1260, 1480), ("f before line 69", 1680, 1800), ("x, lone t, o: lines 72 and 73", 1900, 2090), ("r, t before lines 76 and 77", 2230, 2400), ("x, p, d before lines 79 to 81", 2420, 2660))


def main() -> None:
    scan = Image.open(SCAN).convert("RGB")
    font = ImageFont.truetype(FONT, 20)
    tiles = []
    for name, top, bottom in MARGIN:
        tile = scan.crop((120, top, 620, bottom))
        tile = tile.resize((tile.width * 2, tile.height * 2), Image.BICUBIC)
        labelled = Image.new("RGB", (tile.width, tile.height + 28), "white")
        labelled.paste(tile, (0, 28))
        ImageDraw.Draw(labelled).text((4, 2), f"{name} (y {top} to {bottom}, x 120 to 620)", fill="black", font=font)
        tiles.append(labelled)
    sheet = Image.new("RGB", (tiles[0].width, sum(tile.height + 6 for tile in tiles)), "white")
    y = 0
    for tile in tiles:
        sheet.paste(tile, (0, y))
        y += tile.height + 6
    sheet.save(HERE / "leaf_column_cuts.jpg", quality=90)
    print(sheet.size)
    lines = scan.crop((280, 1990, 2260, 2400))
    lines.save(HERE / "leaf_lines_73_77.jpg", quality=90)
    left = scan.crop((280, 1990, 1300, 2400)).resize((1530, 615), Image.BICUBIC)
    left.save(HERE / "leaf_lines_73_77_left.jpg", quality=90)
    right = scan.crop((1240, 1990, 2260, 2400)).resize((1530, 615), Image.BICUBIC)
    right.save(HERE / "leaf_lines_73_77_right.jpg", quality=90)
    print(lines.size)


if __name__ == "__main__":
    main()
