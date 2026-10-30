"""
The children's la/ma padding code (la_ma: la or ma before every vowel, alternating). Taken verbatim from padding.py
(archived) in phase 1b of the refactor.
"""

from __future__ import annotations

import itertools

VOWELS = set("aeiouyáéíóúůýě")


def la_ma(word: str) -> str:
    """
    Children's la/ma code: before every vowel insert "la" or "ma", alternating (ahoj -> laahmaoj).
    """
    output, pads = [], itertools.cycle(("la", "ma"))
    for letter in word:
        if letter in VOWELS:
            output.append(next(pads))
        output.append(letter)
    return "".join(output)
