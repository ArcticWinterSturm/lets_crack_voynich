"""
A text folded into the letters of the wheel's row as f57v read as discs did it (fold, FOLD, LETTERS). Taken verbatim
from f57v_device.py (archived) in phase 1b of the refactor.
"""

from __future__ import annotations



LETTERS = "ABCDEFGILMNOPRSTU"
FOLD = {"q": "c", "k": "c", "x": "s", "y": "i", "z": "s", "j": "i", "v": "u", "w": "u"}


def fold(words: list[str]) -> list[str]:
    out = []
    for w in words:
        w = "".join(FOLD.get(c, c) for c in w).upper()
        w = "".join(c for c in w if c in LETTERS)
        if w:
            out.append(w)
    return out
