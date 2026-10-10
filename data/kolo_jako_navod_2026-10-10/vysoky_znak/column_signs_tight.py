"""
The tall signs of the column of f66r, each cut tightly and enlarged, side by side.

Run from data/.
"""

from __future__ import annotations

import csv
import cuts
from PIL import Image
from pathlib import Path

SCAN = Path("scans/f66r.jpg")
ROWS = Path("f66r_sloupce.tsv")
WANTED = ("f", "t", "p")
LEFT, RIGHT = 225, 395
ZOOM = 4.0


def main() -> None:
    scan = Image.open(SCAN).convert("RGB")
    pictures = []
    with ROWS.open() as table:
        for row in csv.DictReader(table, delimiter="\t"):
            if row["druh"] != "znak" or row["text"] not in WANTED:
                continue

            top, bottom = int(row["y_horni"]) - 22, int(row["y_dolni"]) + 16
            cut = scan.crop((LEFT, top, RIGHT, bottom))
            cut = cut.resize((round(cut.width * ZOOM), round(cut.height * ZOOM)), Image.LANCZOS)
            pictures.append(cuts.labelled(cut, f"{row['poradi']}:{row['text']} y{row['y_stred']} row{row['nejblizsi_radek']}"))
    cuts.sheet(pictures, width=1450).save(cuts.HERE / "f66r_column_tall_tight.jpg", quality=92)


if __name__ == "__main__":
    main()
