"""
The margin of f76r with the reading of its nine signs written beside them, for remotefox_analyza_kola.md
(RemoteFox, 12 Oct 2026: f76r under the other leaves of the wheel page).

Pictures images/teorie/f76r_sken.jpg is the whole leaf at the width of the f49v scan picture;
         images/teorie/f76r_okraj_s_prepisem.jpg: the crop images/znacky/f76r_sloupec_pred_radky.jpg (the left
         margin of f76r beside the first long paragraph) with the reading of every sign of the column in red to
         its left, in the ink and font of the f49v and f66r figures.
Where    The nine signs are found from the ink: rows of the strip left of the text (x < STRIP) are summed,
         runs of inked rows separated by at least GAP blank rows are the signs, top to bottom; there must be
         nine, as many as the loci of kind L on f76r (f76r.4 .7 .10 .14 .18 .22 .27 .31 .37).
Reading  label_pages (ZL3b-n): the loci of kind L of f76r in order.

No null: a picture for the eye.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/f76r_figure.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from label_pages import read as read_pages  # noqa: E402

CROP = Path("../images/znacky/f76r_sloupec_pred_radky.jpg")
PICTURE = Path("../images/teorie/f76r_okraj_s_prepisem.jpg")
SCAN = Path("scans/f76r.jpg")
WHOLE = Path("../images/teorie/f76r_sken.jpg")
WHOLE_WIDE = 1800
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
INK = "#c00000"  # MARKED_INK of f57v_turntable, the red of sign readings on the leaf figures
STRIP = 230
GAP = 25
DARK = 110
SIZE = 44


def sign_rows(image: Image.Image) -> list[tuple[int, int]]:
    grey = np.asarray(image.convert("L"), dtype=np.int16)[:, :STRIP]
    inked = (grey < DARK).sum(axis=1) >= 2
    runs, start, blank = [], None, 0
    for y, on in enumerate(inked):
        if on:
            if start is None:
                start = y
            last = y
            blank = 0
        elif start is not None:
            blank += 1
            if blank >= GAP:
                runs.append((start, last))
                start = None
    if start is not None:
        runs.append((start, last))
    return [(a, b) for a, b in runs if b - a >= 12]


def main() -> None:
    signs = ["".join("".join(w) for w in l.words) for l in read_pages()["f76r"].lines if l.kind.startswith("L")]
    image = Image.open(CROP).convert("RGB")
    rows = sign_rows(image)
    print(f"signs in the transliteration: {signs}; inked runs in the margin: {len(rows)} {rows}")
    if len(rows) != len(signs):
        raise SystemExit("the runs do not match the signs; adjust STRIP, GAP or DARK")
    pen = ImageDraw.Draw(image)
    font = ImageFont.truetype(MONO, SIZE)
    for sign, (top, bottom) in zip(signs, rows):
        pen.text((STRIP - 160, (top + bottom) / 2), sign, font=font, fill=INK, anchor="rm", stroke_width=4, stroke_fill="#ffffff")
    image.save(PICTURE, quality=88)
    scan = Image.open(SCAN).convert("RGB")
    scan.resize((WHOLE_WIDE, round(scan.size[1] * WHOLE_WIDE / scan.size[0])), Image.LANCZOS).save(WHOLE, quality=85)
    print(f"written {PICTURE} and {WHOLE}")


if __name__ == "__main__":
    main()
