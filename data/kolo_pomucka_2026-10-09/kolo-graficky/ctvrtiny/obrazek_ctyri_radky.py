"""
Picture: rings 1 and 3 of f57v as four rows of one table (one quarter under another, a column for every place
of the row), with frames round the places where the four quarters hold forms of one thing.
"""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import kvlib
import tabulka

HEAD = 44
ROW_TALL = round((tabulka.BANDS["prstenec2"][1] - tabulka.BANDS["prstenec2"][0]) * 0.8)
LABEL = 26
LEFT = 60
FRAMES = {
    "prstenec1": [
        (1, 14.2, 15.0, "#00a651"), (2, 14.4, 15.3, "#00a651"), (3, 14.5, 16.2, "#00a651"), (4, 14.0, 14.9, "#00a651"),
        (1, 5.9, 7.8, "#ff8c00"), (2, 5.9, 7.0, "#ff8c00"), (3, 5.9, 7.8, "#ff8c00"),
        (1, 8.1, 9.5, "#1565c0"), (3, 7.6, 9.5, "#1565c0"),
        (2, 4.3, 5.9, "#7b1fa2"), (4, 4.9, 6.5, "#7b1fa2"),
        (2, 8.1, 9.7, "#00838f"), (4, 8.3, 9.9, "#00838f"),
    ],
    "prstenec3": [
        (1, 16.0, 18.4, "#00a651"), (2, 16.0, 17.0, "#00a651"), (2, 17.4, 18.95, "#00a651"), (3, 15.5, 18.4, "#00a651"),
        (1, 10.2, 11.6, "#ff8c00"), (2, 10.5, 12.3, "#ff8c00"), (3, 9.1, 10.5, "#ff8c00"),
    ],
}
SAID = {
    "prstenec1": "ring 1: green above 171 okey / otey / okeey / o k; orange above x and k vs ar / sar / a r; blue, violet and turquoise the opposite quadrants (okees and opaiin, ofol and okal, ddal and d o l)",
    "prstenec3": "ring 3: green below c and 172 lkeeol / k eeety / kedar (in the fourth quadrant the beak); orange below 169 the pairs o d / s y / vo",
}


def framed(name: str) -> Image.Image:
    sheet = tabulka.table(name)
    pen = ImageDraw.Draw(sheet)
    inner, outer = tabulka.BANDS[name]
    tall = outer - inner
    for quarter, low, high, colour in FRAMES[name]:
        top = HEAD + ROW_TALL + (quarter - 1) * (tall + LABEL) + LABEL
        pen.rectangle((LEFT + low * tabulka.WIDE, top + 4, LEFT + high * tabulka.WIDE, top + tall - 4), outline=colour, width=4)
    return sheet


if __name__ == "__main__":
    sheets = [(name, framed(name)) for name in ("prstenec1", "prstenec3")]
    font = ImageFont.truetype(tabulka.MONO, 17)
    wide = max(sheet.width for _, sheet in sheets)
    out = Image.new("RGB", (wide, sum(sheet.height + 34 for _, sheet in sheets)), "#ffffff")
    pen = ImageDraw.Draw(out)
    y = 0
    for name, sheet in sheets:
        pen.text((10, y + 8), SAID[name], fill="#000000", font=font)
        out.paste(sheet, (0, y + 34))
        y += sheet.height + 34
    out.save(kvlib.HERE / "obr_ctyri_radky.jpg", quality=88)
    print(out.size)
