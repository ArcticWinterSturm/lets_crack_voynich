"""
Whether an item of a ring of f57v reads as a word (is_word: not a single sign, not one of f57v_reading.RED,
the items of two glyphs read as marks). Taken verbatim from
f57v_ring_order.py (archived) in phase 1b of the refactor.
"""

from __future__ import annotations

from f57v_reading import RED
from figures.theory_page_figures import single

Item = tuple[str, float, float]


def is_word(name: str, item: Item) -> bool:
    return not single(item[0]) and (name, item[0]) not in RED
