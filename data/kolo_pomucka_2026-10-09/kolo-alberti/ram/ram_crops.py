"""
Cuts of the gallows p and f of the wheel of f57v out of the straightened quarters (images/teorie/
f57v_ctvrtina_N.jpg), enlarged, to see by eye whether the words of rings 1 and 3 with f stand in quarters
1 and 2 and those with p in quarters 3 and 4, as the ninth place of the row does.

Run from the root of the repository: uv run python <this file> <folder to write to>
"""

from __future__ import annotations

import sys
from pathlib import Path
from PIL import Image

QUARTERS = {1: (300.0, 43.0), 2: (40.0, 37.0), 3: (130.0, 46.0), 4: (220.0, 126.0)}
PER_DEGREE = 16.0
BANDS = {1: (150, 300), 2: (350, 490), 3: (540, 700), 4: (720, 854)}
CUTS = [
    ("q1_ring1_soefchees", 1, 1, 356.0, 11.0),
    ("q1_ring1_defo_f_o", 1, 1, 27.0, 43.0),
    ("q1_ring3_ofchey", 1, 3, 328.0, 344.0),
    ("q1_row_f", 1, 2, 346.0, 354.0),
    ("q1_ring4_f", 1, 4, 13.0, 21.0),
    ("q2_ring1_ofol", 2, 1, 59.0, 69.0),
    ("q2_ring3_yf", 2, 3, 66.0, 76.0),
    ("q2_row_f", 2, 2, 81.0, 89.0),
    ("q3_ring1_pchchy", 3, 1, 147.0, 158.0),
    ("q3_ring1_opaiin", 3, 1, 164.0, 176.0),
    ("q3_row_p", 3, 2, 171.0, 179.0),
    ("q4_row_p", 4, 2, 251.0, 259.0),
]


def main() -> None:
    folder = Path(sys.argv[1])
    for name, quarter, ring, start, end in CUTS:
        picture = Image.open(f"images/teorie/f57v_ctvrtina_{quarter}.jpg")
        zero, at = QUARTERS[quarter]
        left = at + ((start - zero) % 360) * PER_DEGREE
        right = at + ((end - zero) % 360) * PER_DEGREE
        top, bottom = BANDS[ring]
        cut = picture.crop((int(left), top, int(right), bottom))
        cut = cut.resize((cut.width * 3, cut.height * 3), Image.LANCZOS)
        cut.save(folder / f"pf_{name}.png")
        print(name, cut.size)


if __name__ == "__main__":
    main()
