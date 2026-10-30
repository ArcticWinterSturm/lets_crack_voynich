"""
The tables of the wheel device with step 2 (start_table, rest_of; RemoteFox, 6 Oct 2026). Taken verbatim from
wheel_device_step2.py (archived) in phase 1b of the refactor.
"""

from __future__ import annotations

import word_parts
from collections import Counter

Word = tuple[str, ...]
Table = dict[tuple[str, str], Counter]


def rest_of(word: Word) -> Word:
    _, middle, ending = word_parts.split(word)
    return (*middle, *ending)


def start_of(word: Word) -> Word:
    return tuple(word_parts.split(word)[0])


def start_table(text: list[list[list[Word]]]) -> Table:
    table: Table = {}
    for paragraph in text:
        for line in paragraph:
            for before, word in zip(line, line[1:]):
                rest = rest_of(word)
                if rest:
                    table.setdefault((before[-1], rest[0]), Counter())[start_of(word)] += 1
    return table
