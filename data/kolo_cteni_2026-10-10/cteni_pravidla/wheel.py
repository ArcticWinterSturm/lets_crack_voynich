"""
The two discs of f57v as a thing to turn, and a word of the leaf cut into the signs the wheel has.

Outer disc: ring 1 and the row (ring 2). Inner disc: ring 3 and ring 4. Angles are degrees clockwise, taken
from pack.json. turn = how far the inner disc is turned clockwise; an inner item drawn at angle a then
stands at a + turn.
"""

from __future__ import annotations

import re
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PACK = json.loads((HERE.parent / "pack.json").read_text())
ROW = PACK["row"]
RING1 = PACK["ring1"]
RING3 = PACK["ring3"]
RING4 = PACK["ring4"]
LEAF = PACK["leaf_project"]
HALF_CELL = 2.65

BLOCK_TURN = {"rary": 107.8, "fary": 107.8, "qor": 351.6, "doly": 309.1, "qokal": 27.5, "qolsa": 32.5}

SIGNS = re.compile(r"c[ktpf]h|ch|sh|ai*n|ai*r|e+|i+|.")
ROW_NAME = {"169": "169v", "p": "f", "r?": "r?"}


def arc(a: float, b: float) -> float:
    return (b - a) % 360


def holds(item: dict, angle: float) -> bool:
    return arc(item["start"], angle) <= arc(item["start"], item["end"])


def distance(item: dict, angle: float) -> float:
    if holds(item, angle):
        return 0.0
    return min(arc(angle, item["start"]), arc(item["end"], angle))


def at(ring: list[dict], angle: float, reach: float = HALF_CELL) -> dict | None:
    angle %= 360
    best = min(ring, key=lambda item: distance(item, angle))
    return best if distance(best, angle) <= reach else None


def over_span(ring: list[dict], start: float, end: float) -> list[dict]:
    """
    Items of the ring that share at least a degree with the arc, in clockwise order from its start.
    """
    span = arc(start, end)
    found = []
    for item in ring:
        length = arc(item["start"], item["end"])
        if holds(item, start % 360):
            left, right = 0.0, min(span, arc(start, item["end"]))
        else:
            left = arc(start, item["start"])
            right = min(span, left + length)
        if right - left >= min(1.0, length / 2):
            found.append((left, item))
    return [item for _, item in sorted(found, key=lambda pair: pair[0])]


def row_over(inner: dict, turn: float) -> dict | None:
    return at(ROW, inner["middle"] + turn)


def ring4_under(cell: dict, turn: float) -> dict | None:
    return at(RING4, cell["middle"] - turn)


def ring3_under(cell: dict, turn: float) -> dict | None:
    return at(RING3, cell["middle"] - turn, reach=1.5)


def copies(ring: list[dict], sign: str) -> list[dict]:
    key = "sign" if ring is ROW else "text"
    return [item for item in ring if item[key] == sign]


def cut(word: str) -> list[str]:
    return SIGNS.findall(word)


def signs(word: str, bench: str = "c") -> list[tuple[str, int]]:
    """
    The word as the signs the wheel has, each with the number of e that follow it.

    Table: a gallows set in a bench is the gallows and the bench; the bench (ch) is the half-bench c of the
    row (bench="c") or a filler (bench=""); sh stays sh; a + strokes + n is aiin, a + strokes + r is ar;
    a alone, q, loose strokes and n are dropped; p is the f of the wheel; a run of e is not a sign, its
    length is kept with the sign before it.
    """
    out: list[tuple[str, int]] = []
    for piece in cut(word):
        if piece[0] == "e":
            if out:
                out[-1] = (out[-1][0], out[-1][1] + len(piece))
            else:
                out.append(("", len(piece)))
        elif re.fullmatch(r"c[ktpf]h", piece):
            if bench:
                out.append((bench, 0))
            out.append(("f" if piece[1] == "p" else piece[1], 0))
        elif piece == "ch":
            if bench:
                out.append((bench, 0))
        elif re.fullmatch(r"ai*n", piece):
            out.append(("aiin", 0))
        elif re.fullmatch(r"ai*r", piece):
            out.append(("ar", 0))
        elif piece in ("a", "q", "n") or piece[0] == "i":
            continue
        else:
            out.append(("f" if piece == "p" else piece, 0))
    return out


def leaf_lines() -> list[tuple[str, str, str, list[str]]]:
    """
    (column word, sign, locus, words) for every written line of the leaf, project reading.
    """
    return [(block["column_word"], line["sign"], line["locus"], line["words"]) for block in LEAF for line in block["lines"] if line["words"]]
