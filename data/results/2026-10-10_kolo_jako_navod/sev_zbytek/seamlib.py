"""
Shared pieces for the play with the seam: the text cache, the seam table of the model (the last glyph of a word and
the first glyph of the rest of the next word give the start of the next word), the split of a word, the wheel.

Free variants are merged as in scripts/f57v_mark_readings.py: t as k, f as p, sh as ch (cth as ckh, cfh as cph).
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
REPO = Path("/home/bystrousak/media/syncthing/syncthing/public/tmp/voynich")
PACK = HERE.parent.parent / "isolog" / "pack.json"
sys.path.insert(0, str(REPO / "scripts"))

import word_parts  # noqa: E402

GLYPHS = re.compile(r"ckh|cth|cph|cfh|ch|sh|i+|.")
MERGE = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}
FLOOR = 5


def glyphs(text: str, merged: bool = True) -> tuple[str, ...]:
    """
    A word of the wheel or of the leaf as glyphs; a numbered sign stays one glyph.
    """
    if any(char.isdigit() for char in text):
        return (text,)
    found = GLYPHS.findall(text)
    return tuple(MERGE.get(glyph, glyph) for glyph in found) if merged else tuple(found)


def shape(word: tuple[str, ...]) -> tuple[str, str]:
    """
    The start of the word (nic when it has none) and the first glyph of what is left.
    """
    start, core, ending = word_parts.split(word)
    rest = core + ending
    return "".join(start) or "nic", rest[0] if rest else "-"


def rest_of(word: tuple[str, ...]) -> str:
    start, core, ending = word_parts.split(word)
    return "".join(core + ending)


def text_lines() -> list[dict]:
    return json.loads((HERE / "text_cache.json").read_text())


def seam_pairs(lines: list[dict], hands: str, form: str = "bucket"):
    """
    Every pair of neighbouring words inside a line, both longer than one glyph, with the line it stands in and
    the place of the second word in the line.
    """
    for line in lines:
        if line["hand"] not in hands:
            continue
        words = [tuple(word) for word in line[form]]
        for place in range(1, len(words)):
            before, word = words[place - 1], words[place]
            if len(before) > 1 and len(word) > 1:
                yield before, word, line, place


def starts_table(lines: list[dict], hands: str, form: str = "bucket") -> dict[tuple[str, str], Counter]:
    starts: dict[tuple[str, str], Counter] = {}
    for before, word, _, _ in seam_pairs(lines, hands, form):
        start, first = shape(word)
        starts.setdefault((before[-1], first), Counter())[start] += 1
    return starts


def top(found: Counter, many: int = 3) -> str:
    total = sum(found.values())
    return ", ".join(f"{name} {times / total:.0%}" for name, times in found.most_common(many)) if total else "-"


def fits(starts: dict, last: str, word: tuple[str, ...]):
    """
    None when the text has fewer than FLOOR pairs in that place; else whether the start of the word is the
    commonest one, the share of the written start, the commonest start and the number of pairs.
    """
    start, first = shape(word)
    found = starts.get((last, first), Counter())
    total = sum(found.values())
    if total < FLOOR:
        return None, 0.0, "-", total
    best = found.most_common(1)[0][0]
    return best == start, found[start] / total, best, total


def wheel() -> dict:
    return json.loads(PACK.read_text())
