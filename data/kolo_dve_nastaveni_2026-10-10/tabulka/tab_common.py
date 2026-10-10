"""
Shared pieces of the 'tabulka' cracker: the pack, glyphs, the cuts of the rings into quarters and the likeness of two words.
"""

from __future__ import annotations

import re
import json
import random
from pathlib import Path
from functools import lru_cache

HERE = Path(__file__).parent
PACK = json.loads((HERE.parent / "pack.json").read_text())

RARE = ("169v", "169", "170", "171", "172", "195", "r?")
GLYPH = re.compile(r"169v|169|170|171|172|195|r\?|c[ktpf]h|ch|sh|i+|.")
RING_NAMES = ("ring1", "ring3", "ring4")
CELLS = {"row": 17, "ring1": 13, "ring3": 8, "ring4": 9}
CUTS = ("N", "B", "A")
ROW_SIGNS = [cell["sign"] for cell in PACK["row"][:17]]
EQUAL = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}


def glyphs(text: str) -> tuple[str, ...]:
    return tuple(GLYPH.findall(text))


@lru_cache(maxsize=None)
def folded(text: str) -> tuple[str, ...]:
    """
    Glyphs with the variants that carry nothing merged: k~t, p~f, ch~sh, a run of i of any length.
    """
    out = []
    for glyph in glyphs(text):
        if glyph[0] == "i":
            glyph = "i"
        out.append(EQUAL.get(glyph, glyph))
    return tuple(out)


@lru_cache(maxsize=None)
def lcs(left: tuple[str, ...], right: tuple[str, ...]) -> int:
    if not left or not right:
        return 0

    previous = [0] * (len(right) + 1)
    for a in left:
        current = [0]
        for at, b in enumerate(right):
            current.append(previous[at] + 1 if a == b else max(previous[at + 1], current[at]))
        previous = current
    return previous[-1]


@lru_cache(maxsize=None)
def likeness(left: str, right: str) -> float:
    """
    Dice over the longest common subsequence of folded glyphs: 1 for the same word, 0 for nothing shared.
    """
    a, b = folded(left), folded(right)
    if not a or not b:
        return 0.0
    return 2 * lcs(a, b) / (len(a) + len(b))


@lru_cache(maxsize=None)
def held(inner: str, outer: str) -> bool:
    """
    True when every folded glyph of 'inner' stands in 'outer' in the same order.
    """
    a, b = folded(inner), folded(outer)
    return bool(a) and lcs(a, b) == len(a)


def ring(name: str) -> list[dict]:
    return PACK[name]


def cut(name: str, how: str, items: list[dict] | None = None) -> list[list[dict | None]]:
    """
    The ring as four quarters. N: by count, the start bar is no cell (the last quarter is one short).
    B: by count with the start bar as the first cell of the first quarter (None stands for the bar).
    A: by the angle of the row quarters (unequal).
    """
    items = ring(name) if items is None else items
    count = len(items)
    quarters: list[list[dict | None]] = [[], [], [], []]
    if how == "N":
        for item in items:
            quarters[item["index"] * 4 // count].append(item)
    elif how == "B":
        quarters[0].append(None)
        for item in items:
            quarters[(item["index"] + 1) * 4 // (count + 1)].append(item)
    elif how == "A":
        for item in items:
            quarters[item["quarter_by_row_angle"]].append(item)
    else:
        raise ValueError(how)
    return quarters


def texts(quarters: list[list[dict | None]]) -> list[list[str]]:
    return [["|" if item is None else item["text"] for item in quarter] for quarter in quarters]


def dealt(name: str, rng: random.Random) -> list[dict]:
    """
    The ring with its items dealt anew: words among the places of words, marks among the places of marks.
    Places (index, angles, quarters) stay, text and kind move together.
    """
    items = ring(name)
    out = [dict(item) for item in items]
    for kind in ("word", "mark"):
        places = [at for at, item in enumerate(items) if item["kind"] == kind]
        moved = [items[at]["text"] for at in places]
        rng.shuffle(moved)
        for at, text in zip(places, moved):
            out[at]["text"] = text
    return out


def share(null: list[float], real: float) -> float:
    return sum(value >= real - 1e-12 for value in null) / len(null)
