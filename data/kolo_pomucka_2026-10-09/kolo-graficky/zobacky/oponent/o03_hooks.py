"""
Opponent, K2: the sign behind the beak in `vs` and in `v r` of ring 1 cut from the scan and laid side by side,
with hooks of ring 1 the transliteration reads s and r for comparison; and the start of the rings.
"""

from __future__ import annotations

import numpy
import opp
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CUTS = (
    ("ring 1, 331.5-342: soeos | ^ hook | ar | (okees)   [read: vs ar]", "prstenec1", 329.0, 13.5),
    ("ring 1, 193-202.5: (karody) | ^ hook | okeey        [read: v r]", "prstenec1", 191.5, 13.5),
    ("ring 1, 94-104: yty | s y | daiir                   [read: s y]", "prstenec1", 93.5, 13.5),
    ("ring 1, 156-167: pchchy | a r | opaiin              [read: a r]", "prstenec1", 155.5, 13.5),
    ("ring 1, 14-28: g | sos | okey                       [read: sos]", "prstenec1", 13.0, 13.5),
    ("row, 318-332: d r ^ (4th place r, 5th place beak)", "prstenec2", 317.0, 13.5),
)


def main() -> None:
    font = ImageFont.truetype(FONT, 26)
    rows = []
    for title, name, start, span in CUTS:
        inner, outer = opp.INK[name]
        band = opp.strip(start, span, inner - 6, outer + 6, per_degree=60)
        picture = Image.fromarray(numpy.clip(band, 0, 255).astype("uint8"))
        picture = picture.resize((picture.width, picture.height * 2), Image.LANCZOS)
        sheet = Image.new("RGB", (picture.width, picture.height + 44), "white")
        sheet.paste(picture, (0, 44))
        pen = ImageDraw.Draw(sheet)
        pen.text((8, 6), title, fill=(0, 0, 0), font=font)
        for degree in range(int(start) + 1, int(start + span) + 1):
            x = (degree - start) * 60
            pen.line([(x, 38), (x, 50)], fill=(0, 0, 0), width=2)
            pen.text((x + 3, 44), str(degree % 360), fill=(90, 90, 90), font=ImageFont.truetype(FONT, 14))
        rows.append(sheet)
    width = max(sheet.width for sheet in rows)
    out = Image.new("RGB", (width, sum(sheet.height for sheet in rows) + 10 * len(rows)), "white")
    at = 0
    for sheet in rows:
        out.paste(sheet, (0, at))
        at += sheet.height + 10
    out.save(opp.HERE / "o03_hooks.jpg", quality=88)
    print(out.size)


if __name__ == "__main__":
    main()
