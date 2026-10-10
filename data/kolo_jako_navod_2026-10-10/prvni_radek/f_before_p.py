"""
In a first line of a paragraph, does f stand before p? All pairs (f, p) of one line, the first word left out
and kept; plain and benched signs. Next to it: the same lines with their words in another order.
Raw EVA. Run from data/ with PYTHONPATH=../scripts.
"""

import random
import corpus
from lines import GLYPHS

paragraphs = [p for p in corpus.paragraph_tokens() if p[0][0].opens]
rng = random.Random(11)


def count(lines, skip):
    before = after = 0
    for line in lines:
        signs = [("f" if g in ("f", "cfh") else "p") for word in line[skip:] for g in GLYPHS.findall(word) if g in ("p", "f", "cph", "cfh")]
        for i, a in enumerate(signs):
            for b in signs[i + 1 :]:
                if a == "f" and b == "p":
                    before += 1
                elif a == "p" and b == "f":
                    after += 1
    return before, after


for skip in (1, 0):
    lines = [[t.written for t in p[0]] for p in paragraphs]
    before, after = count(lines, skip)
    dealt = []
    for _ in range(500):
        shuffled = [line[:skip] + rng.sample(line[skip:], len(line) - skip) for line in lines]
        b, a = count(shuffled, skip)
        dealt.append(b - a)
    print(f"first word {'left out' if skip else 'kept'}: f before p {before}, p before f {after} ({before / (before + after):.3f}); words in another order give a difference as large or larger in {sum(d >= before - after for d in dealt)} of 500")
    for hand in "123":
        b, a = count([[t.written for t in p[0]] for p in paragraphs if p[0][0].hand == hand], skip)
        print(f"   hand {hand}: f before p {b}, p before f {a} ({b / max(1, a + b):.3f})")
