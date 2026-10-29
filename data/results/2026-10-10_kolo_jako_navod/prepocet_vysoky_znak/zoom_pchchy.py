"""
Second count, key vysoky_znak: the tall sign of pchchy (ring 1) large, in colour and contrast stretched, with
the p of opaiin and the f of soefchees of the same ring beside it. Run from data/.
"""

from __future__ import annotations

import sys
from pathlib import Path
from PIL import Image
from PIL import ImageOps

sys.path.insert(0, str(Path(__file__).parent))
import strips

scan = Image.open(strips.SCAN).convert("RGB")
tiles = []
for start, end in ((147.3, 153.3), (165.3, 171.3), (359.3, 5.3)):
    tile = strips.unrolled(1130, 1262, start, end, 6.0, scan, ruler=True)
    stretched = ImageOps.autocontrast(tile.convert("L"), cutoff=0.5).convert("RGB")
    pair = Image.new("RGB", (tile.width, tile.height * 2 + 4), "white")
    pair.paste(tile, (0, 0))
    pair.paste(stretched, (0, tile.height + 4))
    tiles.append(pair)
sheet = Image.new("RGB", (sum(tile.width + 8 for tile in tiles), tiles[0].height), "white")
x = 0
for tile in tiles:
    sheet.paste(tile, (x, 0))
    x += tile.width + 8
sheet.save(Path(__file__).with_name("zoom_pchchy.jpg"), quality=93)
print(sheet.size)
