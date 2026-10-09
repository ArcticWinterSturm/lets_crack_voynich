"""
The four strips under 171 (the halves with the rays drawn) on one sheet, with what stands under each 171.

Run from anywhere with PIL at hand:
PYTHONPATH=../scripts:FOLDER uv run --project .. python FOLDER/composite.py
"""

from __future__ import annotations

from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path

FOLDER = Path(__file__).parent / "vyrezy"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SCALE = 0.62
HEAD = 150
BETWEEN = 14
SAID = (
    ("1. čtvrtina", "3. prstenec: l", "4. prstenec: s", "obojí na paprsku středem 171"),
    ("2. čtvrtina", "4. prstenec: y", "(v přepisu [a:?])", "pod levou půlkou 171"),
    ("3. čtvrtina", "1. prstenec: r (vně řady)", "3. prstenec: sh (v přepisu {ch'})", "r pod levým okrajem, sh pod středem"),
    ("4. čtvrtina", "1. prstenec: o k (vně řady)", "4. prstenec: s l", "o a s vlevo, k a l vpravo; paprsek mezi nimi"),
)


def main() -> None:
    letters = ImageFont.truetype(FONT, 26)
    strips = []
    for quarter in range(1, 5):
        strip = Image.open(FOLDER / f"pod_171_ctvrtina_{quarter}.png")
        lined = strip.crop((strip.width // 2 + 5, 0, strip.width, strip.height))
        strips.append(lined.resize((int(lined.width * SCALE), int(lined.height * SCALE)), Image.LANCZOS))

    wide = sum(strip.width for strip in strips) + BETWEEN * (len(strips) - 1)
    sheet = Image.new("RGB", (wide, strips[0].height + HEAD), "white")
    pen = ImageDraw.Draw(sheet)
    left = 0
    for strip, lines in zip(strips, SAID):
        for row, line in enumerate(lines):
            pen.text((left + 6, 6 + row * 34), line, font=letters, fill="black")
        sheet.paste(strip, (left, HEAD))
        left += strip.width + BETWEEN

    sheet.save(FOLDER / "pod_171_ctyri_ctvrtiny.png")
    sheet.convert("RGB").save(FOLDER / "pod_171_ctyri_ctvrtiny.jpg", quality=88)
    print(sheet.size)


if __name__ == "__main__":
    main()
