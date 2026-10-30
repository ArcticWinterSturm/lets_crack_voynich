"""
The edit distance of two words (units or letters). Taken verbatim from burst_structure.py (archived) in phase 1b of
the refactor.
"""

from __future__ import annotations



Word = tuple[str, ...]


def edit_distance(a: Word, b: Word) -> int:
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        previous, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            previous, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, previous + (x != y))
    return row[-1]
