"""
Cut a Voynich word (a tuple of glyphs) into prefix + core + ending.
"""

from __future__ import annotations

PREFIXES = (("q", "o"), ("o",), ("q",), ("d",), ("y",), ("s",))
ENDINGS = sorted([("e", "d", "y"), ("e", "e", "d", "y"), ("d", "y"), ("e", "y"), ("e", "e", "y"), ("y",), ("a", "i", "n"), ("a", "i", "i", "n"), ("a", "ii", "n"), ("a", "iii", "n"), ("o", "l"), ("a", "r"), ("o", "r"), ("a", "l"), ("a", "m"), ("n",), ("l",), ("r",)], key=len, reverse=True)

Word = tuple[str, ...]


def split(word: Word) -> tuple[Word, Word, Word]:
    prefix = next((p for p in PREFIXES if word[: len(p)] == p and len(word) > len(p)), ())
    rest = word[len(prefix) :]
    ending = next((e for e in ENDINGS if rest[-len(e) :] == e and len(rest) >= len(e)), ())
    return prefix, rest[: len(rest) - len(ending)], ending


def core(word: Word) -> Word:
    return split(word)[1] or ("∅",)


def parts(word: Word) -> tuple[str, str, str]:
    """
    Prefix, core and ending as strings; an empty part is "-".
    """
    prefix, middle, ending = split(word)
    return "".join(prefix) or "-", "".join(middle) or "-", "".join(ending) or "-"
