"""
Signs of the wheel of f57v that the transliteration reads r, s or a and RemoteFox does not, cut large from
the scans for the eye (the chapter "Hra s písmenky" of remotefox_analyza_spojeni_dokumentu.md, section
"Geometrie kola"; RemoteFox, 8. 10. 2026, of the quarter of the wheel straightened: "at the bottom right
there is o r a t l and that r is certainly not r ... it is almost like c, and the one beside it looks like
y ... you see 171 ar there, there is a beautiful r, then o, and then something that under no circumstances
is r, and it is not s either")

Strip     Ring 4 between FIRST and LAST degrees unrolled (the outer edge at the top, the angle running to
          the right) and enlarged ZOOM times, with our reading of every item written over it (a reading
          that is doubted in green with a question mark; the r after `ar` `o` of the file name is read s? since
          2 Nov 2026).
Leaf      The signs of the second column of f66r read s, r or sh, cut from the scan of the leaf and
          enlarged, each with its place in the column and its reading.

Places    Where else to look by eye, counted in the transliteration: the places where it wavers between s
          and r ([s:r] or [r:s]), by page, and the words that are r or s alone outside the paragraphs
          (labels, circles, rays), by page.

Nothing is measured: two sheets to look at and a list of places.

Run from data/ (written to images/teorie/f57v_prstenec4_ar_o_r_a_t_l.jpg and f66r_znaky_s_r.jpg):
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f57v_odd_signs_figure.py > f57v_odd_signs_figure_run.txt
"""

from __future__ import annotations

import re
import numpy as np
import f57v_reading as reading
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from figures import f66r_signs
from collections import Counter
from figures import f66r_figure as leaf
from figures import f57v_turntable as turntable
from figures import f57v_virtual_wheel as virtual
from figures import theory_page_figures as figures

RING = "prstenec4"
FIRST, LAST = 84.0, 133.0
STEP = 0.02
ZOOM = 4
HEAD = 70
READ = ("s", "r", "sh")
HIGH = 110
BESIDE = 20
LEAF_ZOOM = 3
LOCUS = re.compile(r"^<(f\w+)\.(\w+),[^A-Za-z]*([A-Za-z])")
WAVERING = re.compile(r"\[(?:s:r|r:s)\]")
ALONE = ("r", "s", "[s:r]", "[r:s]")
SHOWN = 12


def main() -> None:
    letters = ImageFont.truetype(figures.MONO, 34)
    small = ImageFont.truetype(figures.MONO, 24)

    scan = np.asarray(Image.open(turntable.SCAN).convert("RGB"))
    cx, cy = turntable.CENTRE
    inner, outer = turntable.CUTS[RING]
    angles = np.deg2rad(np.arange(FIRST, LAST, STEP))
    radii = np.arange(outer, inner, -0.5)
    across = np.rint(cx + radii[:, None] * np.sin(angles)[None, :]).astype(int)
    down = np.rint(cy - radii[:, None] * np.cos(angles)[None, :]).astype(int)
    unrolled = Image.fromarray(scan[down.clip(0, scan.shape[0] - 1), across.clip(0, scan.shape[1] - 1)])
    per_degree = np.pi / 180 * (inner + outer) / 2 * ZOOM
    wide = int((LAST - FIRST) * per_degree)
    strip = Image.new("RGB", (wide, HEAD + (outer - inner) * ZOOM), "white")
    strip.paste(unrolled.resize((wide, (outer - inner) * ZOOM), Image.LANCZOS), (0, HEAD))
    pen = ImageDraw.Draw(strip)
    print("| položka čtvrtého prstence | čtení | úhel |")
    print("|---|---|---|")
    for item in virtual.Wheel(reading.joined(turntable.ring_items())).standing(RING):
        if FIRST <= item.middle <= LAST:
            pen.text(((item.middle - FIRST) * per_degree, HEAD // 2), item.shown, font=letters, fill=reading.DOUBT if item.doubted else "#b00000", anchor="mm")
            print(f"| {figures.code(item.shown)} | naše čtení | {item.start:.0f}° až {item.end:.0f}° |")
    strip.save(figures.FOLDER / "f57v_prstenec4_ar_o_r_a_t_l.jpg", quality=92)

    rows = leaf.read_rows()["znak"]
    page = Image.open(leaf.SCAN).convert("RGB")
    left, right = leaf.SIGNS_COLUMN
    chosen = [(place, row) for place, row in enumerate(rows) if f66r_signs.shown(row.text) in READ]
    tile = ((right - left + 2 * BESIDE) * LEAF_ZOOM, HIGH * LEAF_ZOOM)
    sheet = Image.new("RGB", (len(chosen) * (tile[0] + 8), tile[1] + 44), "white")
    pen = ImageDraw.Draw(sheet)
    print("\n| znak sloupce f66r | čtení |")
    print("|---|---|")
    for number, (place, row) in enumerate(chosen):
        piece = page.crop((left - BESIDE, row.middle - HIGH // 2, right + BESIDE, row.middle + HIGH // 2)).resize(tile, Image.LANCZOS)
        sheet.paste(piece, (number * (tile[0] + 8), 44))
        pen.text((number * (tile[0] + 8) + 8, 8), f"{place + 1}. znak, čteno {f66r_signs.shown(row.text)}", font=small, fill="black")
        print(f"| {place + 1}. | {figures.code(row.text)} |")
    sheet.save(figures.FOLDER / "f66r_znaky_s_r.jpg", quality=92)

    wavering: Counter[str] = Counter()
    alone: Counter[str] = Counter()
    for line in leaf.TRANSLITERATION.read_text(encoding="latin-1").splitlines():
        found = LOCUS.match(line)
        if not found:
            continue

        said = re.sub(r"<[^>]*>", "", line.split(">", 1)[1])
        wavering[found.group(1)] += len(WAVERING.findall(said))
        if found.group(3) != "P":
            alone[found.group(1)] += sum(1 for word in re.split(r"[.,\s]+", said) if word in ALONE)
    wavering, alone = +wavering, +alone
    print("\n### Kde se dívat jinde\n")
    print(f"Přepis váhá mezi `s` a `r` na {sum(wavering.values())} místech na {len(wavering)} stránkách; nejvíc: " + ", ".join(f"{page} {count}" for page, count in wavering.most_common(SHOWN)) + ".")
    print(f"Samostatné `r` nebo `s` mimo odstavce (popisky, kruhy, paprsky): {sum(alone.values())} na {len(alone)} stránkách; nejvíc: " + ", ".join(f"{page} {count}" for page, count in alone.most_common(SHOWN)) + ".")


if __name__ == "__main__":
    main()
