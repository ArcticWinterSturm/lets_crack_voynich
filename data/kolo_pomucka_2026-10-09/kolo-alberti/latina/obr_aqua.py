"""
Picture: aqua in the syllabary (variant 1) on the first quarter of the wheel straightened into rows
(images/teorie/f57v_ctvrtina_1.jpg of the repository, read only). The two cells of aqua are marked by bands: a
is the bare vowel spelled with h (place 6 of the row), qua is q with a (place 12); under each band stands what
is read on rings 1, 3 and 4. Written to the folder of this file.

The scale of the straightened picture: 300 degrees at x = 43, 16 points to a degree.

Run from data/: uv run --project .. python <this file>
"""

from __future__ import annotations

from pathlib import Path
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

HERE = Path(__file__).parent
SOURCE = Path("../images/teorie/f57v_ctvrtina_1.jpg")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
ZERO, PER_DEGREE, HALF_PLACE = 43, 16.0, 360 / 68 / 2
CELLS = [(335.5, "a  =  h + a", (200, 60, 0), "vs | ofchey | m"), (370.22, "qua  =  q + a", (0, 90, 200), "l | okeeod | c")]
STRIP = 150


def main() -> None:
    quarter = Image.open(SOURCE).convert("RGB")
    sheet = Image.new("RGB", (quarter.width, quarter.height + STRIP), "white")
    sheet.paste(quarter, (0, 0))
    veil = Image.new("RGBA", sheet.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(veil)
    font = ImageFont.truetype(FONT, 30)
    small = ImageFont.truetype(FONT, 24)
    for angle, said, colour, read in CELLS:
        middle = ZERO + PER_DEGREE * (angle - 300)
        left, right = middle - PER_DEGREE * HALF_PLACE, middle + PER_DEGREE * HALF_PLACE
        draw.rectangle((left, 150, right, quarter.height), fill=colour + (60,), outline=colour + (255,), width=3)
        draw.text((middle - 90, quarter.height + 12), said, fill=colour + (255,), font=font)
        draw.text((middle - 110, quarter.height + 54), read, fill=colour + (255,), font=small)
    draw.text((20, quarter.height + 100), "aqua ve slabikáři: 1. prstenec  vs l   |   3. prstenec  ofchey okeeod   |   4. prstenec  m c", fill=(0, 0, 0, 255), font=small)
    out = Image.alpha_composite(sheet.convert("RGBA"), veil).convert("RGB")
    out.save(HERE / "obr_aqua_slabikar.jpg", quality=88)
    print(out.size)


if __name__ == "__main__":
    main()
