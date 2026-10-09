"""
Does the text of f66r run along the text of the rings of f57v? (the chapter "Kolo je dešifrovací pomůcka"
of remotefox_analyza_spojeni_dokumentu.md, trial 1)

A look, not a test. The first three words of ring 3 (daiin otey ofchey) stand as the first three words of
f66r (pdaiin oteedy opchedy).

Opening   Every place in the paragraph text of the book where OPENING words in a row are the first OPENING
          words of ring 3.
Words     Every word of f66r with the item of the wheel most like it (likeness at least LIKE; items of
          three glyphs and more).
Run       The longest run of the leaf along rings 3 and 1 (words in order, local alignment with gaps), and
          the place of f66r among the pages of at least PAGE words read the same way.

Two words are compared merged: k/t, p/f, ch/sh, runs of e, runs of i, and edy as ey; a gallows at the start
of a word of the text may be dropped. The rings are read as f57v_reading.joined gives them, clockwise from
the drawn start.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_along_rings.py > f66r_along_rings_run.txt
"""

from __future__ import annotations

import re
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from lines import GLYPHS
from pathlib import Path
from q_marker import read_lines

TRANSLITERATION = Path("ZL3b-n.txt")
LEAF = "f66r"
RINGS = {"ring 1": "prstenec1", "ring 3": "prstenec3", "ring 4": "prstenec4"}
RUN_ALONG = ("ring 3", "ring 1")
DRAWN_START = 304
OPENING = 3
LIKE = 0.6
WORD = 3
PAGE = 60
GAP = 0.35
FLOOR = 0.45
BEST = 5
SWAP = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}
DROPPED = ("p", "k")


def main() -> None:
    rings = ring_words()
    pages = paragraph_text()
    leaf = pages[LEAF]
    print(f"{LEAF}: {len(leaf)} lines, {sum(len(line) for line in leaf)} words\n")

    opening = rings["ring 3"][:OPENING]
    print(f"== {OPENING} words in a row that are {' '.join(opening)}, the first words of ring 3 ==")
    for name, text in pages.items():
        for number, line in enumerate(text, 1):
            for at in range(len(line) - OPENING + 1):
                if all(likeness(word, item) == 1 for word, item in zip(line[at:], opening)):
                    print(f"  {name} line {number} word {at + 1}: {' '.join(line[at:at + OPENING])}")
    print()

    print(f"== every word of {LEAF} and the item of the wheel most like it (likeness >= {LIKE}) ==")
    for number, line in enumerate(leaf, 1):
        print(f"  {number:>2}: {' '.join(beside_item(word, rings) for word in line)}")
    print()

    print(f"== the run of the leaf along a ring, and where {LEAF} stands among the pages ==")
    for said in RUN_ALONG:
        scored = sorted(((run_along(rings[said], flat(text))[0], name) for name, text in pages.items() if len(flat(text)) >= PAGE), reverse=True)
        place = [name for _, name in scored].index(LEAF) + 1
        score, pairs = run_along(rings[said], flat(leaf))
        print(f"  {said}: {LEAF} scores {score:.2f}, place {place} of {len(scored)}; the best {BEST}: {', '.join(f'{name} {value:.2f}' for value, name in scored[:BEST])}")
        print("    " + "  ".join(f"{item}={word}" for item, word in pairs))


def ring_words() -> dict[str, list[str]]:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    return {said: [item.text for item in from_start(wheel.standing(name))] for said, name in RINGS.items()}


def from_start(items: list[virtual.Standing]) -> list[virtual.Standing]:
    return sorted(items, key=lambda item: (item.middle - DRAWN_START) % 360)


def paragraph_text() -> dict[str, list[list[str]]]:
    pages: dict[str, list[list[str]]] = {}
    for line in read_lines(TRANSLITERATION):
        if line.locus_type.startswith("P") and line.words:
            pages.setdefault(line.page, []).append([word.replace(",", "") for word in line.words if "?" not in word])

    return pages


def flat(text: list[list[str]]) -> list[str]:
    return [word for line in text for word in line]


def beside_item(word: str, rings: dict[str, list[str]]) -> str:
    scored = [(likeness(word, item), item, said) for said, items in rings.items() for item in items if len(GLYPHS.findall(item)) >= WORD]
    best, item, said = max(scored)
    if best < LIKE:
        return word

    return f"{word}~{item}({said[-1]},{best:.2f})"


def likeness(word: str, item: str) -> float:
    """
    How alike a word of the text and an item of the wheel are, 1 for the same after merging.
    """
    left, right = merged(word), merged(item)
    if not left or not right:
        return 0.0

    best = max(1 - distance(left, right) / max(len(left), len(right)), 0.0)
    if len(left) > 1 and left[0] in DROPPED:
        best = max(best, 1 - distance(left[1:], right) / max(len(left) - 1, len(right)))

    return best


def merged(word: str) -> tuple[str, ...]:
    word = re.sub(r"e+", "e", word.replace(",", ""))
    word = re.sub(r"i+", "i", word)
    word = re.sub(r"edy$", "ey", word)
    return tuple(SWAP.get(glyph, glyph) for glyph in GLYPHS.findall(word))


def distance(left: tuple[str, ...], right: tuple[str, ...]) -> int:
    row = list(range(len(right) + 1))
    for i, one in enumerate(left, 1):
        new = [i]
        for j, other in enumerate(right, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (one != other)))
        row = new

    return row[-1]


def run_along(ring: list[str], text: list[str]) -> tuple[float, list[tuple[str, str]]]:
    """
    The best local alignment of the words of a text with the items of a ring, both in order: its score and
    the pairs it is made of ("-" where one side skips).
    """
    best, end = 0.0, (0, 0)
    table = [[0.0] * (len(text) + 1) for _ in range(len(ring) + 1)]
    for i, item in enumerate(ring, 1):
        for j, word in enumerate(text, 1):
            table[i][j] = max(0.0, table[i - 1][j - 1] + gain(item, word), table[i - 1][j] - GAP, table[i][j - 1] - GAP)
            if table[i][j] > best:
                best, end = table[i][j], (i, j)

    pairs = []
    i, j = end
    while i > 0 and j > 0 and table[i][j] > 0:
        if abs(table[i][j] - (table[i - 1][j - 1] + gain(ring[i - 1], text[j - 1]))) < 1e-9:
            pairs.append((ring[i - 1], text[j - 1]))
            i, j = i - 1, j - 1
        elif abs(table[i][j] - (table[i - 1][j] - GAP)) < 1e-9:
            pairs.append((ring[i - 1], "-"))
            i -= 1
        else:
            pairs.append(("-", text[j - 1]))
            j -= 1

    return best, pairs[::-1]


def gain(item: str, word: str) -> float:
    if len(GLYPHS.findall(item)) < WORD:
        return -FLOOR

    return likeness(word, item) - FLOOR


if __name__ == "__main__":
    main()
