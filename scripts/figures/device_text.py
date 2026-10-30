"""
The short text the wheel device was tried on (PLAIN, MADE_UP, LINE, ROW, units_of; RemoteFox, 6 Oct 2026). Taken
verbatim from wheel_device_trial.py (archived) in phase 1b of the refactor.
"""

from __future__ import annotations

from pathlib import Path

PLAIN = {"latin": Path("latin_caesar.txt"), "italian": Path("italian_boccaccio.txt")}
ROW = ("o", "l", "d", "r", "v", "x", "k", "m", "p", "@169;", "t", "r", "@170;", "@171;", "y", "c", "@172;")
MADE_UP = ("y", "d", "o", "t", "p")
LINE = 9
VOWELS = frozenset("aeiouy")


def units_of(plain: list[str], unit: str) -> list[str]:
    if unit == "word":
        return plain
    return [syllable for word in plain for syllable in syllables(word)]


def syllables(word: str) -> list[str]:
    parts = [""]
    for i, letter in enumerate(word):
        opens = letter not in VOWELS and word[i + 1 : i + 2] in VOWELS and VOWELS & set(parts[-1])
        if opens:
            parts.append("")
        parts[-1] += letter
    return parts
