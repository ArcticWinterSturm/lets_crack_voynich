"""
Shared helpers of the cracker 'uzivatel': the pack, glyphs, word pieces, the blocks of the leaf.

Nothing is merged here unless a function says so. Glyphs follow the regex of the task:
c[ktpf]h | ch | sh | i+ | single character; 169v 170 171 172 195 r? are single signs.
"""

from __future__ import annotations

import re
import json
from pathlib import Path

HERE = Path(__file__).parent
PACK = json.loads((HERE.parent / "pack.json").read_text())
GLYPH = re.compile(r"c[ktpf]h|ch|sh|i+|.")
RARE = {"169v", "169", "170", "171", "172", "195", "r?"}
GALLOWS = {"k", "t", "p", "f", "ckh", "cth", "cph", "cfh"}
BENCH = {"ch", "sh"}
STARTS = ("qo", "o", "d", "y", "s", "q")
DESIGN = ("rary", "qor")
HELD_TRANSCRIPT = ("sals", "dary", "ykeol", "saly")


def glyphs(word: str) -> list[str]:
    if word in RARE:
        return [word]
    return GLYPH.findall(word)


def merged(glyph: str) -> str:
    """
    The variants that carry nothing: k~t, p~f, ch~sh, cth~ckh, cfh~cph, ain~aiin.
    """
    table = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph", "cph": "ckh"}
    if set(glyph) == {"i"}:
        return "i"
    return table.get(glyph, glyph)


def pieces(word: str) -> dict:
    """
    Front piece (everything before the first run of e), number of e in that run, back piece
    (everything after it). A word without e has the front up to and including its last gallows
    or bench, the rest is the back.
    """
    signs = glyphs(word)
    if "e" in signs:
        first = signs.index("e")
        last = first
        while last + 1 < len(signs) and signs[last + 1] == "e":
            last += 1
        return {"front": signs[:first], "e": last - first + 1, "back": signs[last + 1:]}

    cut = 0
    for at, sign in enumerate(signs):
        if sign in GALLOWS or sign in BENCH:
            cut = at + 1
    return {"front": signs[:cut], "e": 0, "back": signs[cut:]}


def stripped(word: str) -> str:
    """
    The word without its optional start (qo, o, d, y, s), kept only when something is left.
    """
    for start in STARTS:
        if word.startswith(start) and len(glyphs(word[len(start):])) >= 2:
            return word[len(start):]
    return word


def transcript_blocks() -> list[dict]:
    """
    The six blocks of the transcript of RemoteFox: lines as lists of columns, a column is a list of words.
    """
    return PACK["leaf_remotefox"]


def project_blocks() -> list[dict]:
    return PACK["leaf_project"]


def all_blocks() -> list[dict]:
    """
    Every block once: the transcript of RemoteFox where it exists, the project reading elsewhere.
    Each block: {word, source, lines: [{sign, columns}]}; in the project reading a column is one word.
    """
    blocks = []
    seen = set()
    for block in PACK["leaf_remotefox"]:
        seen.add(block["column_word"])
        blocks.append({"word": block["column_word"], "source": "transcript", "lines": [{"sign": line["sign"], "columns": line["columns"]} for line in block["lines"]]})
    for block in PACK["leaf_project"]:
        if block["column_word"] in seen:
            continue

        lines = [{"sign": line["sign"], "columns": [[word] for word in line["words"]], "locus": line["locus"]} for line in block["lines"] if line["words"]]
        blocks.append({"word": block["column_word"], "source": "project", "lines": lines})
    return blocks


def flat(line: dict) -> list[str]:
    return [word for column in line["columns"] for word in column]
