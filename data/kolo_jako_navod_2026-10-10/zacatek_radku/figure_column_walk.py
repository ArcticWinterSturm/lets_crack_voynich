"""
A picture: the sign column of f66r as a walk along the row of seventeen. One row of the picture for a sign of the
column (cut from the scan, with its reading, the line of text and the first word of the line), one column for
a place of the row. A dot where the sign stands on the row; a green stroke to the next sign when it stands 1 to
8 places on (through the end of the row to its start: the stroke leaves on the right and comes back on the
left), red otherwise. Signs that are not on the row (s, sh, air) stand in a column of their own on the right.
A thick grey line where a paragraph begins.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

import csv
import label_pages
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont

HERE = Path(__file__).parent
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
ROW = ["o", "l", "d", "r", "v", "x", "k", "m", "f/p", "169", "t", "r?", "170", "171", "y", "c", "172"]
PLACE = {"o": 1, "l": 2, "d": 3, "r": 4, "x": 6, "f": 9, "p": 9, "@169;": 10, "t": 11, "y": 15, "c": 16, "@172;": 17, "@195;": 17}
NO_LINE = (18, 25)
OPENS = (1, 8, 14, 19, 22)
TALL, WIDE, LEFT, TOP = 56, 62, 560, 70
GREEN, RED = "#1b9e3a", "#d0021b"


def main() -> None:
    signs = [r for r in csv.DictReader(open("f66r_sloupce.tsv"), delimiter="\t") if r["druh"] == "znak"]
    text = iter(line for line in label_pages.read()["f66r"].lines if line.kind.startswith("P"))
    scan = Image.open("scans/f66r.jpg")
    sheet = Image.new("RGB", (LEFT + 19 * WIDE + 40, TOP + len(signs) * TALL + 60), "white")
    pen = ImageDraw.Draw(sheet)
    big, small = ImageFont.truetype(MONO, 22), ImageFont.truetype(MONO, 17)
    pen.text((12, 8), "Sloupec znaků f66r jako chůze po řadě sedmnácti (zeleně: další znak stojí o 1 až 8 míst dál)", font=big, fill="black")
    for place, sign in enumerate(ROW):
        x = LEFT + place * WIDE
        pen.text((x + 6, TOP - 26), sign, font=small, fill="#1b7a2f" if place % 2 == 0 else "#1a4fa8")
        pen.line((x, TOP, x, TOP + len(signs) * TALL), fill="#dddddd")
    pen.text((LEFT + 17 * WIDE + 16, TOP - 26), "mimo řadu", font=small, fill="black")
    points, forward, pairs = [], 0, 0
    for i, row in enumerate(signs):
        number = int(row["poradi"])
        y = TOP + i * TALL
        if number in OPENS:
            pen.line((8, y, sheet.width - 8, y), fill="#888888", width=3)
        middle = int(row["y_stred"])
        tile = scan.crop((262, middle - 26, 372, middle + 26)).resize((110, 52), Image.LANCZOS)
        sheet.paste(tile, (8, y + 2))
        line = None if number in NO_LINE else next(text)
        said = row["text"].strip("@;")
        words = "bez řádku" if line is None else f"{line.locus.split('.')[1]}  {''.join(line.words[0])}"
        pen.text((128, y + 16), f"{number:>2} {said:<4} {words}", font=small, fill="black")
        place = PLACE.get(row["text"])
        cx = LEFT + (place - 1) * WIDE + WIDE // 2 if place else LEFT + 17 * WIDE + 50
        cy = y + TALL // 2
        points.append((place, cx, cy))
        if place is None:
            pen.text((cx - 12, cy - 10), said, font=small, fill="#555555")
    for (a, ax, ay), (b, bx, by) in zip(points, points[1:]):
        if a is None or b is None:
            continue
        pairs += 1
        step = (b - a) % 17
        good = 1 <= step <= 8
        forward += good
        ink = GREEN if good else RED
        if good and b < a:
            pen.line((ax, ay, LEFT + 17 * WIDE, (ay + by) // 2), fill=ink, width=4)
            pen.line((LEFT, (ay + by) // 2, bx, by), fill=ink, width=4)
        else:
            pen.line((ax, ay, bx, by), fill=ink, width=4)
        pen.text(((ax + bx) // 2 + 6 if not (good and b < a) else LEFT + 4, (ay + by) // 2 - 20), f"+{step}" if good else f"{step - 17 if step else 0}", font=small, fill=ink)
    for place, cx, cy in points:
        if place:
            pen.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill="black")
    pen.text((12, TOP + len(signs) * TALL + 16), f"dvojic se dvěma znaky řady: {pairs}; z nich dopředu o 1 až 8 míst: {forward}. Šedá čára: začátek odstavce.", font=small, fill="black")
    sheet.save(HERE / "f66r_sloupec_chuze_po_rade.jpg", quality=90)
    print(sheet.size, forward, pairs)


main()
