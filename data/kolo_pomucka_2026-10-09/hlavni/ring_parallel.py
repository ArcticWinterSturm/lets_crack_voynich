"""
Does the text of f66r run along the text of the rings of f57v?

A look, not a test: the first three words of ring 3 (daiin otey ofchey) stand as the first three words of
f66r (pdaiin oteedy opchedy). Two questions: how many lines of the whole book start like that, and how far
the run goes on, against every other page of the book read the same way.

Merged for the comparison: k/t, p/f, ch/sh, runs of e, runs of i, and d before a final y after e (edy as ey).

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import lines as glyph_lines
from pathlib import Path
from q_marker import read_lines
from collections import Counter
from collections import defaultdict

RING3 = "daiin otey ofchey shes o d okeeod l o lkeeol dkedar yf aros s y chedaiin k eeety x deeodal vo tchor sh kedar dal 172 daiin aiin otal daro v".split()
RING1 = "v saly soeos vs ar okees o d soefchees l g sos okey defo f o rkedam sh ofol sar ddal yty s y daiir otey dshdy dkals oty pchchy a r opaiin dal karody v r okeey daram qokar okal okal d o l shkeal dydas o k sher saiin".split()
RING4 = "v l r m aiin d 170 c f s y l k x l r 171 ar o r y t l s d y dar teodar otodal sheky oteeody x s l o".split()
CENTRE = "otodaram oparairdly olkeedal otardaly arkaldy aralarar okeely ocfhor okear dairal".split()
GAP = 0.35
FLOOR = 0.45


def main() -> None:
    pages = paragraph_text()
    leaf = pages["f66r"]
    print(f"f66r: {len(leaf)} lines, {sum(len(line) for line in leaf)} words\n")

    print("== lines of the whole book that start: (gallows)daiin, ot/ok + e + (d)y, o + p/f + ch + e + (d)y ==")
    first, anywhere, total = 0, 0, 0
    for name, text in pages.items():
        for number, line in enumerate(text):
            total += 1
            for at in range(len(line) - 2):
                if opens_like_ring3(line[at : at + 3]):
                    anywhere += 1
                    first += at == 0
                    print(f"  {name} line {number + 1} word {at + 1}: {' '.join(line[at:at + 3])}")
    print(f"  at the start of a line: {first} of {total} lines; anywhere in a line: {anywhere}\n")

    print("== every word of f66r and the item of the wheel nearest to it (likeness >= 0.6) ==")
    wheel = {"ring 1": RING1, "ring 3": RING3, "ring 4": RING4, "centre": CENTRE}
    counts = word_counts(pages)
    for number, line in enumerate(leaf):
        shown = []
        for word in line:
            best = max(((likeness(word, item), item, ring) for ring, items in wheel.items() for item in items if len(item) > 2), default=(0, "", ""))
            mark = f"{word}~{best[1]}({best[2][-1]},{best[0]:.2f},x{counts[word]})" if best[0] >= 0.6 else word
            shown.append(mark)
        print(f"  {number + 1:>2}: {' '.join(shown)}")
    print()

    print("== the run of the leaf along a ring (local alignment of the words in order), against every page ==")
    for label, ring in (("ring 3", RING3), ("ring 1", RING1), ("ring 3 then ring 1", RING3 + RING1), ("ring 1 then ring 3", RING1 + RING3)):
        scored = sorted(((run_along(ring, [word for line in text for word in line])[0], name) for name, text in pages.items() if sum(len(line) for line in text) >= 60), reverse=True)
        place = [name for _, name in scored].index("f66r") + 1
        score, pairs = run_along(ring, [word for line in leaf for word in line])
        print(f"  {label}: f66r score {score:.2f}, place {place} of {len(scored)}; best five: {', '.join(f'{name} {value:.2f}' for value, name in scored[:5])}")
        print("    " + "  ".join(f"{left}={right}" for left, right in pairs))
    print()

    print("== the same, the first line of every paragraph of f66r alone against each quarter of rings 1 and 3 ==")
    quarters = {"3.1": RING3[:10], "3.2": RING3[10:18], "3.3": RING3[18:24], "3.4": RING3[24:], "1.1": RING1[:16], "1.2": RING1[16:27], "1.3": RING1[27:39], "1.4": RING1[39:]}
    for number, line in enumerate(leaf):
        row = [f"{label} {run_along(items, line)[0]:.2f}" for label, items in quarters.items()]
        print(f"  {number + 1:>2}: {'  '.join(row)}   | {' '.join(line[:5])}")


def paragraph_text() -> dict[str, list[list[str]]]:
    pages: dict[str, list[list[str]]] = defaultdict(list)
    for line in read_lines(Path("ZL3b-n.txt")):
        if line.locus_type.startswith("P") and line.words:
            pages[line.page].append([word for word in line.words if "?" not in word])
    return dict(pages)


def word_counts(pages: dict[str, list[list[str]]]) -> Counter:
    return Counter(word for text in pages.values() for line in text for word in line)


def merged(word: str) -> tuple[str, ...]:
    word = word.replace(",", "")
    word = re.sub(r"e+", "e", word)
    word = re.sub(r"i+", "i", word)
    word = re.sub(r"edy$", "ey", word)
    glyphs = glyph_lines.GLYPHS.findall(word) if hasattr(glyph_lines.GLYPHS, "findall") else list(word)
    swap = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}
    return tuple(swap.get(glyph, glyph) for glyph in glyphs)


def likeness(one: str, other: str) -> float:
    left, right = merged(one), merged(other)
    if not left or not right:
        return 0.0
    best = max(1 - distance(left, right) / max(len(left), len(right)), 0.0)
    if len(left) > 1 and left[0] in ("p", "k"):
        best = max(best, 1 - distance(left[1:], right) / max(len(left) - 1, len(right)))
    return best


def distance(left: tuple[str, ...], right: tuple[str, ...]) -> int:
    row = list(range(len(right) + 1))
    for i, a in enumerate(left, 1):
        new = [i]
        for j, b in enumerate(right, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (a != b)))
        row = new
    return row[-1]


def run_along(ring: list[str], text: list[str]) -> tuple[float, list[tuple[str, str]]]:
    best, end = 0.0, (0, 0)
    table = [[0.0] * (len(text) + 1) for _ in range(len(ring) + 1)]
    for i, item in enumerate(ring, 1):
        for j, word in enumerate(text, 1):
            gain = likeness(word, item) - FLOOR if len(item) > 1 else -FLOOR
            table[i][j] = max(0.0, table[i - 1][j - 1] + gain, table[i - 1][j] - GAP, table[i][j - 1] - GAP)
            if table[i][j] > best:
                best, end = table[i][j], (i, j)
    pairs = []
    i, j = end
    while i > 0 and j > 0 and table[i][j] > 0:
        gain = likeness(text[j - 1], ring[i - 1]) - FLOOR if len(ring[i - 1]) > 1 else -FLOOR
        if abs(table[i][j] - (table[i - 1][j - 1] + gain)) < 1e-9:
            pairs.append((ring[i - 1], text[j - 1]))
            i, j = i - 1, j - 1
        elif abs(table[i][j] - (table[i - 1][j] - GAP)) < 1e-9:
            pairs.append((ring[i - 1], "-"))
            i -= 1
        else:
            pairs.append(("-", text[j - 1]))
            j -= 1
    return best, pairs[::-1]


def opens_like_ring3(words: list[str]) -> bool:
    one, two, three = (word.replace(",", "") for word in words)
    return bool(re.fullmatch(r"[ptkf]?daii?n", one) and re.fullmatch(r"o[tk]e+d?y", two) and re.fullmatch(r"o[pf]che+d?y", three))


if __name__ == "__main__":
    main()
