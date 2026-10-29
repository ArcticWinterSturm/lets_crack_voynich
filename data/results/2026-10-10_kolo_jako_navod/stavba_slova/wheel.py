"""
Shared helpers of the 'stavba_slova' look: the wheel of f57v item by item and the cut of a word into pieces.

Two cuts of one word are used side by side: start / core / ending (word_parts) and front piece / count of e /
back piece (the pattern of slot_rings). Nothing is merged; the glyphs are those of lines.GLYPHS.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from word_parts import parts

PACK = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/isolog/pack.json")
OUT = Path(__file__).parent
PATTERN = re.compile(r"^(qo|o|q|d|y|s)?(ch|sh)?(ckh|cth|cph|cfh|k|t|p|f)?(ch|sh)?(e{1,3})?(o|a)?(i{1,3})?(d)?(n|r|l|m|s)?(y)?$")
GLYPH = re.compile(r"ckh|cth|cph|cfh|ch|sh|i+|[a-z]|\d+|\?")
TALL = ("ckh", "cth", "cph", "cfh", "k", "t", "p", "f")
ROW = ("o", "l", "d", "r", "v", "x", "k", "m", "f", "169v", "t", "r?", "170", "171", "y", "c", "172")


def pack() -> dict:
    return json.loads(PACK.read_text())


def glyphs(word: str) -> tuple[str, ...]:
    return tuple(GLYPH.findall(word))


def three(word: str) -> tuple[str, str, str] | None:
    """
    Front piece, run of e, back piece; None when the word is not one setting of the ten places.
    """
    found = PATTERN.match(word)
    if not found:
        return None
    g = [x or "" for x in found.groups()]
    return "".join(g[:4]), g[4], "".join(g[5:])


def pieces(word: str) -> list[tuple[str, str, str]]:
    """
    The word as the fewest settings of the ten places, cut left to right (longest first setting wins).
    """
    if three(word):
        return [three(word)]
    best: list[tuple[str, str, str]] | None = None
    for cut in range(len(word) - 1, 0, -1):
        head = three(word[:cut])
        if head is None or word[:cut] == "":
            continue
        tail = pieces(word[cut:])
        if tail and (best is None or 1 + len(tail) < len(best)):
            best = [head, *tail]
    return best or []


def shown(word: str) -> str:
    return " + ".join("|".join(part or "-" for part in piece) for piece in pieces(word))


def tall(word: str) -> str:
    return next((g for g in glyphs(word) if g in TALL), "")


def run_of_e(word: str) -> int:
    return max((len(m) for m in re.findall(r"e+", word)), default=0)


def start_core_ending(word: str) -> tuple[str, str, str]:
    return parts(glyphs(word))


def between(angle: float, start: float, end: float) -> bool:
    """
    Is the angle inside the arc that runs clockwise from start to end?
    """
    return (angle - start) % 360 <= (end - start) % 360


def on_ray(items: list[dict], angle: float) -> dict | None:
    return next((item for item in items if between(angle, item["start"], item["end"])), None)


def table_by_count(items: list[dict], bar: bool = True) -> list[list[str]]:
    """
    The ring as four rows of equal count; with bar the drawn start bar is the first cell.
    """
    cells = (["|"] if bar else []) + [item["text"] for item in items]
    width = -(-len(cells) // 4)
    return [cells[row * width : (row + 1) * width] for row in range(4)]
