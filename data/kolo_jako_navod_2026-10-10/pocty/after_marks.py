"""
Three looks at other material for what the wheel shows about counts.

1. On rings 1 and 3 every word with a loose run of two or three e stands right after a group of marks. Is the
   word after a mark the place of the doubled run elsewhere: the first word of a line of f66r (it follows the
   sign of the column), the word after a single sign standing alone inside a line of the book?
2. Ring 3 writes two curves after k loose (lkeeol, okeeod) and after t joined (tchor). How does the text write
   two curves after k and after t, by hand: k+ee against k+ch, t+ee against t+ch?
3. Where on f66r stand the forms ar, air, aiir, by paragraph.

Raw EVA, nothing merged. Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import sys
from collections import Counter

import label_pages
from curves import longest_e, strokes

SINGLE = re.compile(r"^(sh|ch|[a-z])$")


def main() -> None:
    pages = label_pages.read()
    after_signs(pages)
    two_curves(pages)
    strokes_on_leaf(pages)


def doubled(word: str) -> bool:
    return longest_e(word) >= 2


def after_signs(pages: dict) -> None:
    print("== 1. the doubled run of e (ee, eee) after a mark")
    leaf = [["".join(word) for word in line.words] for line in pages["f66r"].lines if line.kind.startswith("P")]
    first = [line[0] for line in leaf if line]
    inner = [word for line in leaf for word in line[1:]]
    print(f"f66r, first word of the line (after the sign of the column): {sum(map(doubled, first))} of {len(first)} with ee or eee: {' '.join(word for word in first if doubled(word))}")
    print(f"f66r, other words: {sum(map(doubled, inner))} of {len(inner)} ({100 * sum(map(doubled, inner)) / len(inner):.1f} %)")
    two = [word for word in first if strokes(word) >= 2]
    print(f"f66r, first word with ii: {len(two)} of {len(first)}; other words {sum(1 for word in inner if strokes(word) >= 2)} of {len(inner)}")

    for hands in (("1",), ("2",), ("3",), ("4",), ("5",)):
        after, other, firsts = Counter(), Counter(), Counter()
        examples = Counter()
        for page in pages.values():
            if page.hand not in hands:
                continue
            for line in page.lines:
                if not line.kind.startswith("P"):
                    continue
                words = ["".join(word) for word in line.words]
                for index, word in enumerate(words):
                    if SINGLE.match(word):
                        continue
                    if index == 0:
                        firsts[doubled(word)] += 1
                    elif SINGLE.match(words[index - 1]):
                        after[doubled(word)] += 1
                        examples[words[index - 1]] += 1
                    else:
                        other[doubled(word)] += 1
        print(f"hand {hands[0]}: after a single sign standing alone {after[True]} of {sum(after.values())} ({rate(after)}); after a word {other[True]} of {sum(other.values())} ({rate(other)}); first in the line {firsts[True]} of {sum(firsts.values())} ({rate(firsts)});  the signs: {' '.join(f'{sign} {n}' for sign, n in examples.most_common(8))}")


def rate(counts: Counter) -> str:
    total = sum(counts.values())
    return f"{100 * counts[True] / total:.1f} %" if total else "-"


def two_curves(pages: dict) -> None:
    print("\n== 2. two curves right after the tall sign: loose (ee, not eee) against joined (ch or sh), by hand")
    for hands in (("1",), ("2",), ("3",), ("4",), ("5",)):
        counts = Counter()
        for page in pages.values():
            if page.hand not in hands:
                continue
            for line in page.lines:
                for word in line.words:
                    text = "".join(word)
                    for tall in "ktpf":
                        counts[tall, "ee"] += len(re.findall(tall + r"ee(?!e)", text))
                        counts[tall, "e"] += len(re.findall(tall + r"e(?!e)", text))
                        counts[tall, "bench"] += len(re.findall(tall + r"(?:ch|sh)", text))
        row = []
        for tall in "ktpf":
            both = counts[tall, "ee"] + counts[tall, "bench"]
            row.append(f"{tall}: e {counts[tall, 'e']:4d}  ee {counts[tall, 'ee']:4d}  bench {counts[tall, 'bench']:4d}  joined of the two {100 * counts[tall, 'bench'] / both:5.1f} %" if both else f"{tall}: -")
        print(f"hand {hands[0]}:  " + "   |   ".join(row))


def strokes_on_leaf(pages: dict) -> None:
    print("\n== 3. f66r: forms of a + strokes + r in the lines, by paragraph (a paragraph starts at lines 50, 57, 63, 67, 70)")
    starts = {"f66r.50", "f66r.57", "f66r.63", "f66r.67", "f66r.70"}
    paragraph = 0
    for line in pages["f66r"].lines:
        if not line.kind.startswith("P"):
            continue
        if line.locus in starts:
            paragraph += 1
        found = []
        for word in line.words:
            text = "".join(word)
            for form in re.findall(r"ai*r", text):
                found.append(f"{form} ({text})")
            for form in re.findall(r"ai*n", text):
                found.append(f"{form} ({text})")
        print(f"paragraph {paragraph}  {line.locus}  " + ", ".join(found))


if __name__ == "__main__":
    sys.exit(main())
