"""
Independent re-implementation of procedure A4/pair_own_inner/3/angle, written from the text of the claim alone.
"""

from __future__ import annotations

import re
import json
from pathlib import Path
from functools import lru_cache

PACK = json.loads((Path(__file__).parent.parent / "pack.json").read_text())
GLYPH = re.compile(r"c[ktpf]h|ch|sh|i+|.")
FOLD = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}
SIGN_FOLD = {"169": "169v", "p": "f"}
HALF_PITCH = 2.65
THRESHOLD = 0.6

DESIGN = ("rary", "qor")
HELD_TRANSCRIPT = ("sals", "dary", "ykeol", "saly")
PROJECT_ONLY_FIRST_LOCUS = 63


@lru_cache(maxsize=None)
def folded(word: str) -> tuple[str, ...]:
    return tuple(FOLD.get(glyph, "i" if glyph[0] == "i" else glyph) for glyph in GLYPH.findall(word))


@lru_cache(maxsize=None)
def likeness(one: str, other: str) -> float:
    a, b = folded(one), folded(other)
    if not a or not b:
        return 0.0

    previous = [0] * (len(b) + 1)
    for glyph in a:
        current = [0]
        for at, against in enumerate(b):
            current.append(previous[at] + 1 if glyph == against else max(previous[at + 1], current[at]))
        previous = current
    return 2 * previous[-1] / (len(a) + len(b))


class Wheel:
    """
    The measured wheel of the pack. ring3 and ring4 may be replaced by dealt copies for the nulls.
    """

    def __init__(self, ring3: list[dict] | None = None, ring4: list[dict] | None = None, row: list[dict] | None = None) -> None:
        self.row = row or PACK["row"]
        self.ring3 = ring3 or PACK["ring3"]
        self.ring4 = ring4 or PACK["ring4"]
        self.words = [item for item in self.ring3 if item["kind"] == "word"]
        self._best: dict[str, dict | None] = {}

    def sign_fold(self, sign: str) -> str:
        return SIGN_FOLD.get(sign, sign)

    def inner_place(self, sign: str) -> float | None:
        """
        Step 2a: the first copy of the sign on ring4 clockwise from its start bar.
        """
        sign = self.sign_fold(sign)
        for item in self.ring4:
            if item["text"] == sign:
                return item["middle"]
        return None

    def outer_place(self, sign: str) -> float | None:
        """
        Step 2b: the sign in the first quarter of the row.
        """
        sign = self.sign_fold(sign)
        for cell in self.row[:17]:
            if self.sign_fold(cell["sign"]) == sign:
                return cell["middle"]
        return None

    def turn(self, sign: str, next_sign: str) -> float | None:
        inner, outer = self.inner_place(sign), self.outer_place(next_sign)
        if inner is None or outer is None:
            return None
        return (outer - inner) % 360

    def best_word(self, word: str) -> dict | None:
        """
        Step 4: the word of ring3 most like the column; the first from the start bar wins ties.
        """
        if word not in self._best:
            best, top = None, 0.0
            for item in self.words:
                score = likeness(word, item["text"])
                if score > top + 1e-12:
                    best, top = item, score
            self._best[word] = best if top >= THRESHOLD - 1e-12 else None
        return self._best[word]

    def cell_at(self, angle: float) -> str | None:
        """
        Step 5: the cell whose span holds the angle, else the nearest middle within half a pitch.
        """
        angle %= 360
        for cell in self.row:
            if (angle - cell["start"]) % 360 <= (cell["end"] - cell["start"]) % 360:
                return self.sign_fold(cell["sign"])
        nearest = min(self.row, key=lambda cell: distance(cell["middle"], angle))
        if distance(nearest["middle"], angle) <= HALF_PITCH:
            return self.sign_fold(nearest["sign"])
        return None

    def read_column(self, column: str, turn: float) -> str | None:
        item = self.best_word(column)
        if item is None:
            return None
        return self.cell_at(item["middle"] + turn)

    def read_line(self, columns: list[str], turn: float | None) -> list[str | None] | None:
        if turn is None:
            return None
        return [self.read_column(column, turn) for column in columns]


def distance(one: float, other: float) -> float:
    return abs((one - other + 180) % 360 - 180)


def turns_of(wheel: Wheel, signs: list[str]) -> list[float | None]:
    """
    Step 1 to 3: each line is set by its own sign on ring4 under the next sign of the block on the row.
    """
    return [wheel.turn(sign, signs[(at + 1) % len(signs)]) for at, sign in enumerate(signs)]


def pair_counts(one: list[str | None], other: list[str | None]) -> tuple[int, float, int]:
    """
    Step 6 and 7 for one pair: agreeing columns, their average when the later line is dealt, columns compared.
    """
    width = min(len(one), len(other))
    agree = sum(1 for at in range(width) if one[at] is not None and one[at] == other[at])
    if not other:
        return 0, 0.0, 0
    expected = sum(1 for at in range(width) for sign in other if one[at] is not None and one[at] == sign) / len(other)
    return agree, expected, width


def score_blocks(wheel: Wheel, blocks: list[dict], turns: dict | None = None) -> dict:
    """
    blocks: [{"name", "lines": [{"sign", "columns": [str, ...], "locus"}]}].
    turns: optional override {block index: [turn per line]}.
    """
    total = {"agree": 0, "expected": 0.0, "columns": 0, "pairs": 0, "detail": []}
    for number, block in enumerate(blocks):
        lines = block["lines"]
        signs = [line["sign"] for line in lines]
        set_turns = turns[number] if turns is not None else turns_of(wheel, signs)
        read = [wheel.read_line(line["columns"], turn) if line["columns"] else None for line, turn in zip(lines, set_turns)]
        for first in range(len(lines)):
            for second in range(first + 1, len(lines)):
                if read[first] is None or read[second] is None:
                    continue
                agree, expected, width = pair_counts(read[first], read[second])
                total["agree"] += agree
                total["expected"] += expected
                total["columns"] += width
                total["pairs"] += 1
                total["detail"].append({"block": block["name"], "lines": (lines[first].get("locus"), lines[second].get("locus")), "turns": (set_turns[first], set_turns[second]), "read": (read[first], read[second]), "agree": agree, "expected": expected, "width": width})
    total["excess"] = total["agree"] - total["expected"]
    return total


def unit(column: list[str]) -> str:
    """
    A column of the transcript that holds two or three words is one unit. The claim does not say how it is compared; joined here.
    """
    return "".join(column)


def transcript_blocks(names: tuple[str, ...]) -> list[dict]:
    return [{"name": block["column_word"], "lines": [{"sign": line["sign"], "columns": [unit(column) for column in line["columns"]], "locus": f"t{at}"} for at, line in enumerate(block["lines"])]} for block in PACK["leaf_remotefox"] if block["column_word"] in names]


def project_lines() -> list[dict]:
    return [{"block": block["column_word"], "sign": line["sign"], "locus": line["locus"], "columns": list(line["words"])} for block in PACK["leaf_project"] for line in block["lines"]]


def project_only_blocks() -> list[dict]:
    """
    Lines f66r.63 to f66r.81 in the project reading, every word a column; f66r.63 is a block of its own.
    """
    blocks: list[dict] = []
    for block in PACK["leaf_project"]:
        kept = [line for line in block["lines"] if not line["locus"] or number_of(line["locus"]) >= PROJECT_ONLY_FIRST_LOCUS]
        if block["column_word"] in ("rary", "sals", "qor", "dary", "ykeol"):
            continue
        if block["column_word"] == "saly":
            kept = [line for line in block["lines"] if line["locus"] == "f66r.63"]
        blocks.append({"name": block["column_word"] if block["column_word"] != "saly" else "f66r.63", "lines": [{"sign": line["sign"], "columns": list(line["words"]), "locus": line["locus"]} for line in kept]})
    return blocks


def number_of(locus: str) -> int:
    return int(locus.split(".")[1])
