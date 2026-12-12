"""
The leaf f66r with the half of the wheel every sign names, beside the f or p its line and its paragraph
write (procedure (e) of the seeker, the count "Halves" of proc_e.py).

Picture   The scan of the leaf with our readings (images/teorie/f66r_sken_s_prepisem.jpg, read only). Over
          the sign of every line a band in the colour of its half: the half of the quarter the hypothesis of
          trial 7 gives the sign (quarters 1 and 2 write f on the ninth place of the row, 3 and 4 write p),
          paler where the quarter was given otherwise (c, 172, r, t: proc_e.OTHERWISE). Beside the line the
          sign, the quarter, the half, the f or p the line writes and whether they agree; a bar down the
          side in the colour of what the paragraph writes (trial 9).

Run from data/ (written beside this script):
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/halves_figure.py
"""

from __future__ import annotations

import common
import proc_e
import f66r_figure as leaf
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path

HERE = Path(__file__).parent
BASE = Path("../images/teorie/f66r_sken_s_prepisem.jpg")
PICTURE = HERE / "f66r_pulky_f_p.jpg"
INK = {"f": (230, 81, 0), "p": (21, 101, 192)}
GREY = (120, 120, 120)
PANEL = 1150
BAR = 26
SHOWN_TO = 2820


def main() -> None:
    base = Image.open(BASE).convert("RGB")
    left, top = leaf.SHOWN[0], leaf.SHOWN[1]
    base = base.crop((0, 0, base.width, SHOWN_TO))
    sheet = Image.new("RGB", (base.width + PANEL, base.height), "white")
    sheet.paste(base, (0, 0))
    pen = ImageDraw.Draw(sheet, "RGBA")
    letters = ImageFont.truetype(figures.MONO, 30)
    rows = leaf.read_rows()["radek"]
    given = common.QUARTER_OF_SIGN | proc_e.OTHERWISE

    pen.text((base.width + 70, 40), "sign  quadrant  half   line writes   paragraph writes", font=letters, fill="black")
    lines = [line for line in common.lines_of_leaf() if line.number]
    for line in lines:
        row = rows[line.number - 1]
        middle = row.middle - top
        side = half(line.sign, given)
        if side:
            pale = line.sign in proc_e.OTHERWISE
            pen.rectangle((leaf.SIGNS_COLUMN[0] - left, row.top - top - 6, leaf.SIGNS_COLUMN[1] - left - 40, row.bottom - top + 6), fill=INK[side] + (60 if pale else 110,), outline=INK[side] + (255,), width=3)

        of_paragraph = proc_e.letter_of_paragraph(line)
        pen.rectangle((base.width + 16, row.top - top - 16, base.width + 16 + BAR, row.bottom - top + 16), fill=INK[of_paragraph] + (255,))
        quarter = given.get(line.sign, ("?",))[0]
        of_line = proc_e.letter_of_line(line)
        pen.text((base.width + 70, middle - 18), f"{line.sign:<5}", font=letters, fill="black")
        pen.text((base.width + 190, middle - 18), f"{quarter}{'*' if line.sign in proc_e.OTHERWISE else ' '}", font=letters, fill="black")
        pen.text((base.width + 340, middle - 18), side or "?", font=letters, fill=INK.get(side, GREY))
        pen.text((base.width + 500, middle - 18), of_line or "-", font=letters, fill=INK.get(of_line, GREY))
        if side and of_line:
            pen.text((base.width + 560, middle - 18), "fits" if side == of_line else "NO", font=letters, fill="black")
        pen.text((base.width + 760, middle - 18), of_paragraph, font=letters, fill=INK[of_paragraph])
        if side:
            pen.text((base.width + 820, middle - 18), "fits" if side == of_paragraph else "NO", font=letters, fill="black")

    foot = sheet.height - 215
    for step, (said, ink) in enumerate((("orange: half of the wheel with f (quadrants 1 and 2)", INK["f"]), ("blue: half of the wheel with p (quadrants 3 and 4)", INK["p"]), ("* quadrant given otherwise than via 171 (c, 172, r, t)", GREY), ("strip at the edge: what the paragraph writes (trial 9)", GREY))):
        pen.text((base.width + 70, foot + step * 46), said, font=letters, fill=ink)
    sheet.save(PICTURE, quality=88)
    print(PICTURE, sheet.size)


def half(sign: str, given: dict[str, tuple[int, ...]]) -> str:
    if sign in proc_e.HALF.values():
        return sign

    if sign not in given:
        return ""

    return proc_e.HALF[given[sign][0]]


if __name__ == "__main__":
    main()
