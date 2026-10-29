"""
What else changes in the first line of a paragraph: glyphs per 1000, starts and endings of words (word_parts),
first lines against other lines, the first word of every line left out. Raw EVA for glyphs; word_parts on the
raw glyphs. Also the mean place in the line of the letters of the row. Run from data/ with PYTHONPATH=../scripts.
"""

from __future__ import annotations

import corpus
import word_parts
from lines import GLYPHS
from collections import Counter

ROW = ["o", "l", "d", "r", "k", "m", "p", "f", "t", "y"]


def main() -> None:
    paragraphs = [p for p in corpus.paragraph_tokens() if p[0][0].opens]
    glyphs = {True: Counter(), False: Counter()}
    starts = {True: Counter(), False: Counter()}
    endings = {True: Counter(), False: Counter()}
    firsts = {True: Counter(), False: Counter()}
    lasts = {True: Counter(), False: Counter()}
    place: dict[str, list[float]] = {g: [] for g in ROW}
    for paragraph in paragraphs:
        for number, line in enumerate(paragraph):
            first = number == 0
            for index, token in enumerate(line):
                word = tuple(GLYPHS.findall(token.written))
                if index and len(line) > 3:
                    for g in set(word) & set(ROW):
                        if not first:
                            place[g].append((index - 1) / (len(line) - 2))
                if index == 0:
                    continue
                glyphs[first].update(word)
                glyphs[first]["n"] += len(word)
                start, core, ending = word_parts.parts(word)
                starts[first][start] += 1
                endings[first][ending] += 1
                firsts[first][word[0]] += 1
                lasts[first][word[-1]] += 1
    show("glyphs per 1000 glyphs", glyphs, "n")
    show("first glyph of the word, per 1000 words", firsts, None)
    show("last glyph of the word, per 1000 words", lasts, None)
    show("start of the word (word_parts), per 1000 words", starts, None)
    show("ending of the word (word_parts), per 1000 words", endings, None)
    print("\nmean place in the line (0 = second word, 1 = last word) of the words that hold a letter of the row, other lines:")
    for g in ROW:
        values = place[g]
        print(f"   {g}: {sum(values) / len(values):.3f}  (n {len(values)})")


def show(title: str, table: dict[bool, Counter], total: str | None) -> None:
    a, b = table[True], table[False]
    na = a[total] if total else sum(a.values())
    nb = b[total] if total else sum(b.values())
    print(f"\n{title}: first lines ({na}) / other lines ({nb}) / ratio")
    keys = [k for k in a | b if k != total and (a[k] + b[k]) >= 60]
    for key in sorted(keys, key=lambda k: -(a[k] / na) / max(b[k] / nb, 1e-9)):
        ra, rb = 1000 * a[key] / na, 1000 * b[key] / nb
        print(f"   {key:>5} {ra:>7.1f} {rb:>7.1f}   {ra / rb if rb else float('inf'):.2f}")


if __name__ == "__main__":
    main()
