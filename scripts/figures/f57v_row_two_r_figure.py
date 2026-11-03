"""
The two signs of the row of f57v that the transliteration both reads r, cut from the scan side by side (the
chapter "Hra s písmenky" of remotefox_analyza_spojeni_dokumentu.md, section "Geometrie kola"; RemoteFox,
8. 10. 2026: "where does r stand twice?")

Drawn     The fourth and the twelfth place of the row in each of the four quarters, each cut upright (the
          outer edge of the wheel at the top) and enlarged ZOOM times. Under them, to set them against,
          the signs of rings 4 and 3 that stand by themselves and are read s or r (BESIDE: the ring, the
          reading and the angle of the middle of the item).

Nothing is measured; a sheet to look at. Whether the two are one sign or two is for the eye to say. The sheet is
the history of that question and names the places, not their reading: since 2 Nov 2026 the twelfth place is tried
as s (f57v_reading.DOUBTED_AS), the table printed by the script shows that.

Run from data/ (the picture is written to images/teorie/f57v_rada_dve_r.jpg):
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f57v_row_two_r_figure.py > f57v_row_two_r_figure_run.txt
"""

from __future__ import annotations

import f57v_reading as reading
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from figures import f57v_turntable as turntable
from figures import f57v_virtual_wheel as virtual
from figures import theory_page_figures as figures

PLACES = (3, 11)
BESIDE = (("prstenec4", "s", 24), ("prstenec4", "s", 282), ("prstenec3", "s", 92), ("prstenec4", "r", 70))
QUARTER = 17
CELL = 150
ZOOM = 3
SIDE = 250
HEAD = 60


def main() -> None:
    row = virtual.Wheel(reading.joined(turntable.ring_items())).standing(virtual.ROW)
    scan = Image.open(turntable.SCAN).convert("RGB")
    cx, cy = turntable.CENTRE
    inner, outer = figures.RING_INK[virtual.ROW]
    radius = (inner + outer) // 2
    size = CELL * ZOOM
    sheet = Image.new("RGB", (SIDE + 4 * size, 2 * HEAD + (len(PLACES) + 1) * size), "white")
    pen = ImageDraw.Draw(sheet)
    letters = ImageFont.truetype(figures.MONO, 26)
    print("| místo | čtvrtina | čtení | úhel |")
    print("|---|---|---|---|")
    for line, place in enumerate(PLACES):
        pen.text((16, HEAD + line * size + size // 2 - 16), f"{place + 1}. místo", font=letters, fill="black")
        for quarter in range(4):
            item = row[quarter * QUARTER + place]
            turned = scan.rotate(item.middle, center=(cx, cy), resample=Image.BICUBIC)
            piece = turned.crop((cx - CELL // 2, cy - radius - CELL // 2, cx + CELL // 2, cy - radius + CELL // 2)).resize((size, size), Image.LANCZOS)
            sheet.paste(piece, (SIDE + quarter * size, HEAD + line * size))
            if not line:
                pen.text((SIDE + quarter * size + size // 2 - 90, 14), f"{quarter + 1}. čtvrtina", font=letters, fill="black")
            print(f"| {place + 1} | {quarter + 1} | {figures.code(item.text)} | {item.middle:.0f}° |")
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    top = HEAD + len(PLACES) * size
    pen.text((16, top + HEAD + size // 2 - 16), "jinde na kole", font=letters, fill="black")
    for number, (name, text, angle) in enumerate(BESIDE):
        item = min((found for found in wheel.standing(name) if found.text == text), key=lambda found: virtual.apart(found.middle, angle))
        low, high = figures.RING_INK[name]
        turned = scan.rotate(item.middle, center=(cx, cy), resample=Image.BICUBIC)
        piece = turned.crop((cx - CELL // 2, cy - (low + high) // 2 - CELL // 2, cx + CELL // 2, cy - (low + high) // 2 + CELL // 2)).resize((size, size), Image.LANCZOS)
        sheet.paste(piece, (SIDE + number * size, top + HEAD))
        pen.text((SIDE + number * size + 20, top + 14), f"{name[-1]}. prstenec, čteno {text}, {item.middle:.0f}°", font=letters, fill="black")
        print(f"| {name[-1]}. prstenec | – | {figures.code(text)} | {item.middle:.0f}° |")
    sheet.save(figures.FOLDER / "f57v_rada_dve_r.jpg", quality=90)


if __name__ == "__main__":
    main()
