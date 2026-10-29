"""
The single signs of the f57v wheel and of the f66r column as five rows of letters, and the wheel as angles.

Every sign is one string: an EVA glyph, a numbered sign ("169" ... "172", "195"), or one of the items RemoteFox
takes as one sign ("aiin", "ar", "air"). "r?" is the doubted sign of row place 12 and of ring 4 at 104 to 108
degrees. Groups keep the marks that stand together between two words.
"""

from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).parent
PACK = json.loads((HERE.parent / "pack.json").read_text())

ROW = ["o", "l", "d", "r", "v", "x", "k", "m", "f", "169", "t", "r?", "170", "171", "y", "c", "172"]
PLACE = {sign: at + 1 for at, sign in enumerate(ROW)}
PLACE["p"] = PLACE["f"]
RING1_GROUPS = [["v"], ["v", "s", "ar"], ["o", "d"], ["l", "m"], ["f", "o"], ["sh"], ["s", "y"], ["a", "r"], ["v", "r"], ["d", "o", "l"], ["o", "k"]]
RING3_GROUPS = [["o", "d"], ["l", "o"], ["y", "f"], ["s", "y"], ["k"], ["x"], ["v", "o"], ["sh"], ["172"], ["v"]]
RING4_SINGLES = ["o", "v", "l", "r", "m", "aiin", "d", "170", "c", "f", "s", "y", "l", "k", "x", "l", "r", "171", "ar", "o", "r?", "y", "t", "l", "s", "d", "y", "x", "s", "l"]
RING4_WORDS_AFTER = 27
COLUMN_GROUPS = [
    ("rary", ["y", "o"]), ("sals", ["s", "sh"]), ("qor", ["y", "d", "o"]), ("dary", ["f", "169"]), ("ykeol", ["x", "air", "d"]),
    ("saly", ["sh", "y"]), ("salf", ["f", "f"]), ("fary", ["y", "o"]), ("qotesy", ["d", "s", "f"]), ("ykaly", ["c", "172"]),
    ("doly", ["x", "t"]), ("saiin", ["o", "195", "l"]), ("qokal", ["r", "t"]), ("qolsa", ["o", "x", "p"]), ("raral", ["d"]),
]


def flat(groups: list[list[str]]) -> list[str]:
    return [sign for group in groups for sign in group]


RING1 = flat(RING1_GROUPS)
RING3 = flat(RING3_GROUPS)
COLUMN = flat([signs for _, signs in COLUMN_GROUPS])
LOOP = RING3 + RING1
ROWS = {"row": ROW, "ring 3 marks": RING3, "ring 1 marks": RING1, "ring 4 singles": RING4_SINGLES, "leaf column": COLUMN}


def ring4_items() -> list[dict]:
    return PACK["ring4"]


def row_cells() -> list[dict]:
    return PACK["row"]
