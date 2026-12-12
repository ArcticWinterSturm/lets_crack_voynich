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
    ("1st quadrant", "3rd ring: l", "4th ring: s", "both on the ray through the middle of 171"),
    ("2nd quadrant", "4th ring: y", "(in the transcription [a:?])", "under the left half of 171"),
    ("3rd quadrant", "1st ring: r (outside the row)", "3rd ring: sh (in the transcription {ch'})", "r under the left edge, sh under the middle"),
    ("4th quadrant", "1st ring: o k (outside the row)", "4th ring: s l", "o and s on the left, k and l on the right; ray between them"),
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
