"""
A word cut into the slots of the word as a row of small rings (cut, PATTERN; RemoteFox, 2 Oct 2026). Taken verbatim
from slot_rings.py (archived) in phase 1b of the refactor.
"""

from __future__ import annotations

import re

PATTERN = re.compile(r"^(qo|o|q|d|y|s)?(ch|sh)?(ckh|cth|cph|cfh|k|t|p|f)?(ch|sh)?(e{1,3})?(o|a)?(i{1,3})?(d)?(n|r|l|m|s)?(y)?$")


def cut(word: tuple[str, ...]) -> tuple[str, ...] | None:
    found = PATTERN.match("".join(word))
    return tuple(g or "-" for g in found.groups()) if found else None
