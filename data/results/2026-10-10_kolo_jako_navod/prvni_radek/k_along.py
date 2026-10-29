"""
Share of k among k+t (plain tall signs) by the place of the word in its line, counted from the start and from
the end; other lines and first lines of paragraphs; by hand. Then the same for the tall sign that is the FIRST
tall sign of its word only when the word begins o/qo (ok-/ot-, qok-/qot-), to see that it is not the first word
rule. Raw EVA. Run from data/ with PYTHONPATH=../scripts.
"""

from __future__ import annotations

import corpus
from lines import GLYPHS
from collections import Counter
from collections import defaultdict


def main() -> None:
    paragraphs = [p for p in corpus.paragraph_tokens() if p[0][0].opens]
    for label, first in (("other lines", False), ("first lines", True)):
        for hand in ("all", "1", "2", "3"):
            start: dict[int, Counter] = defaultdict(Counter)
            end: dict[int, Counter] = defaultdict(Counter)
            for p in paragraphs:
                for number, line in enumerate(p):
                    if (number == 0) != first or len(line) < 8 or (hand != "all" and line[0].hand != hand):
                        continue
                    for index, token in enumerate(line):
                        for g in GLYPHS.findall(token.written):
                            if g in ("k", "t"):
                                start[min(index, 9)][g] += 1
                                end[min(len(line) - 1 - index, 9)][g] += 1
            print(f"{label}, hand {hand:>3}, lines of 8 words and more")
            print("   from the start: " + " ".join(f"{start[i]['k'] / max(1, start[i]['k'] + start[i]['t']):.2f}" for i in range(10)) + f"   (n at place 2: {start[1]['k'] + start[1]['t']})")
            print("   from the end:   " + " ".join(f"{end[i]['k'] / max(1, end[i]['k'] + end[i]['t']):.2f}" for i in range(10)))
    print("\nwords okX / otX and qokX / qotX only (the same word frame), other lines, all hands, lines of 8 words and more: share of k by place from the start")
    for frame in ("o", "qo"):
        c: dict[int, Counter] = defaultdict(Counter)
        for p in paragraphs:
            for line in p[1:]:
                if len(line) < 8:
                    continue
                for index, token in enumerate(line):
                    g = GLYPHS.findall(token.written)
                    lead = len(frame)
                    if "".join(g[:lead]) == frame and len(g) > lead and g[lead] in ("k", "t"):
                        c[min(index, 9)][g[lead]] += 1
        print(f"   {frame}k/{frame}t: " + " ".join(f"{c[i]['k'] / max(1, c[i]['k'] + c[i]['t']):.2f}" for i in range(10)) + "   n " + " ".join(str(c[i]['k'] + c[i]['t']) for i in range(10)))


if __name__ == "__main__":
    main()
