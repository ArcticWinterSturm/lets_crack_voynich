"""
Which line carries a stretch of which ring, and in which quarter of the table it lies.

For every line of the leaf and every word ring: the best local alignment of the line with the words of the ring read
clockwise or anticlockwise (around the start bar too). Null: the words of the ring dealt anew among the word places.
"""

from __future__ import annotations

import sys
import random
import tab_common as tc

DRAWS = int(sys.argv[1]) if len(sys.argv) > 1 else 600
RNG = random.Random(50)
GAP = 0.1
ZERO = 0.55


def local(gain: list[list[float]], order: list[int]) -> tuple[float, int, int]:
    """
    Best local alignment of the line (rows of 'gain') with the ring words in 'order' (given twice, to pass the start bar).
    Returns the score, the place in 'order' where the best run ends and its length in ring words.
    """
    width = len(order)
    best, best_end, best_len = 0.0, -1, 0
    previous = [0.0] * (width + 1)
    previous_start = list(range(width + 1))
    for row in gain:
        current = [0.0] * (width + 1)
        current_start = list(range(width + 1))
        for at in range(1, width + 1):
            value = previous[at - 1] + row[order[at - 1]]
            start = previous_start[at - 1] if previous[at - 1] > 0 else at - 1
            if previous[at] - GAP > value:
                value, start = previous[at] - GAP, previous_start[at]
            if current[at - 1] - GAP > value:
                value, start = current[at - 1] - GAP, current_start[at - 1]
            if value <= 0:
                value, start = 0.0, at
            current[at], current_start[at] = value, start
            if value > best:
                best, best_end, best_len = value, at - 1, at - start
        previous, previous_start = current, current_start
    return best, best_end, best_len


def best_of(gain: list[list[float]], count: int, perm: list[int] | None = None) -> tuple[float, str, int, int]:
    base = list(range(count)) if perm is None else perm
    out = (0.0, "", -1, 0)
    for label, order in (("clockwise", base + base), ("anticlockwise", base[::-1] + base[::-1])):
        value, end, length = local(gain, order)
        if value > out[0]:
            out = (value, label, order[end] if end >= 0 else -1, length)
    return out


def lines() -> list[tuple[str, str, str, list[str]]]:
    out = []
    for block in tc.PACK["leaf_project"]:
        for line in block["lines"]:
            if line["words"]:
                out.append((block["column_word"], line["sign"], line["locus"], line["words"]))
    return out


def main() -> None:
    print(f"local alignment, a pair of words gives its likeness minus {ZERO}, a skipped word costs {GAP}; {DRAWS} deals of the ring per line")
    rows = []
    for name in ("ring1", "ring3", "ring4"):
        words = [item for item in tc.ring(name) if item["kind"] == "word"]
        count = len(words)
        places = {}
        for how in ("N", "B"):
            for quarter, cells in enumerate(tc.cut(name, how)):
                for cell, item in enumerate(cells):
                    if item is not None:
                        places[(how, item["index"])] = f"Q{quarter + 1}c{cell}"
        for block, sign, locus, written in lines():
            gain = [[tc.likeness(word, item["text"]) - ZERO for item in words] for word in written]
            real, way, end, length = best_of(gain, count)
            null = []
            for _ in range(DRAWS):
                perm = list(range(count))
                RNG.shuffle(perm)
                null.append(best_of(gain, count, perm)[0])
            last = words[end]["index"] if end >= 0 else -1
            rows.append((tc.share(null, real), real, name, block, sign, locus, way, last, length, places.get(("N", last), "-"), places.get(("B", last), "-"), words[end]["text"] if end >= 0 else "-"))
    rows.sort()
    print(f"{len(rows)} tests (lines x rings). The 30 lowest shares:")
    for share, real, name, block, sign, locus, way, last, length, at_n, at_b, text in rows[:30]:
        print(f"  share {share:.4f} (x{len(rows)} = {min(1.0, share * len(rows)):.2f})  score {real:.2f}  {locus} block {block:6} sign {sign:4} {name} {way:13} run of {length} ring words ending at item {last} '{text}' (cut N {at_n}, cut B {at_b})")
    print("lowest share per ring: " + ", ".join(f"{name} {min(row[0] for row in rows if row[2] == name):.4f}" for name in ("ring1", "ring3", "ring4")))
    small = sum(row[0] <= 0.05 for row in rows)
    print(f"tests with share at most 0.05: {small} of {len(rows)} (chance gives {0.05 * len(rows):.1f})")


if __name__ == "__main__":
    main()
