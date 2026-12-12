"""
The one place where the wheel and the leaf write the same thing: the first three words of ring 3 of f57v above
the first three words of the first line of f66r, with what differs between them framed.

The upper strip is cut from images/teorie/f57v_ctvrtina_1.jpg (the straightened first quarter with our reading),
the lower from a cut of the scan of f66r made earlier in this session (scratchpad/f66r_radek1.jpg). The frames
are placed by eye.

Run from the root of the repository: uv run python <this folder>/obr_t3.py <this folder>
"""

from __future__ import annotations

import sys
from pathlib import Path
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

QUARTER = Path("images/teorie/f57v_ctvrtina_1.jpg")
WIDTH = 1260
ADDED = "#b00000"
SWAPPED = "#1565c0"
INK = "#202020"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def main() -> None:
    folder = Path(sys.argv[1])
    line = folder.parent.parent / "f66r_radek1.jpg"
    wheel = Image.open(QUARTER).crop((110, 520, 740, 700)).resize((WIDTH, 360), Image.LANCZOS)
    leaf = Image.open(line).crop((0, 60, 1900, 400)).resize((WIDTH, 225), Image.LANCZOS)
    title, text, mono = ImageFont.truetype(BOLD, 26), ImageFont.truetype(SANS, 22), ImageFont.truetype(MONO, 30)

    sheet = Image.new("RGB", (WIDTH, 40 + 360 + 46 + 225 + 250), "white")
    draw = ImageDraw.Draw(sheet)
    draw.text((12, 6), "Wheel f57v, third ring from the start", font=title, fill=INK)
    sheet.paste(wheel, (0, 40))
    top = 40 + 360
    draw.text((12, top + 8), "Folio f66r, first line, first three words", font=title, fill=INK)
    sheet.paste(leaf, (0, top + 46))

    def framed(box: tuple[int, int, int, int], colour: str, offset: int) -> None:
        left, upper, right, lower = box
        draw.rectangle((left, upper + offset, right, lower + offset), outline=colour, width=4)

    framed((870, 110, 1000, 200), SWAPPED, 40)
    framed((4, 8, 132, 196), ADDED, top + 46)
    framed((366, 104, 424, 160), ADDED, top + 46)
    framed((424, 100, 458, 172), ADDED, top + 46)
    framed((728, 100, 766, 172), ADDED, top + 46)
    framed((552, 56, 668, 150), SWAPPED, top + 46)

    low = top + 46 + 225 + 14
    draw.text((12, low), "wheel: daiin     ot e y        o f ch e y", font=mono, fill=INK)
    draw.text((12, low + 40), "folio: p daiin    ot ee d y     o p ch e d y", font=mono, fill=INK)
    draw.rectangle((12, low + 92, 36, low + 116), outline=ADDED, width=4)
    draw.text((48, low + 90), "extra on the folio: a sign before the first word, the second e, d before the final y", font=text, fill=INK)
    draw.rectangle((12, low + 128, 36, low + 152), outline=SWAPPED, width=4)
    draw.text((48, low + 126), "swapped: f on the wheel, p on the folio", font=text, fill=INK)
    draw.text((12, low + 168), "Unchanged: the first sign, the gallows (f as p), the bench ch and the ending (aiin, y).", font=text, fill=INK)
    sheet.save(folder / "obr_t3_kolo_a_list.jpg", quality=92)
    print(f"wrote {folder / 'obr_t3_kolo_a_list.jpg'}, {sheet.size}")


if __name__ == "__main__":
    main()
