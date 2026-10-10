"""
sh against ch: share of sh among the words that begin with a bench, and among all benches, by the number of the
line in its paragraph and by hand; first word of every line left out. Then the same split by whether a tall sign
stands in front of the bench. Raw EVA. Run from data/ with PYTHONPATH=../scripts.
"""

from __future__ import annotations

import corpus
from lines import GLYPHS
from collections import Counter
from collections import defaultdict


def main() -> None:
    paragraphs = [p for p in corpus.paragraph_tokens() if p[0][0].opens]
    start: dict[tuple[str, int], Counter] = defaultdict(Counter)
    anywhere: dict[tuple[str, int], Counter] = defaultdict(Counter)
    behind: dict[tuple[bool, str], Counter] = defaultdict(Counter)
    for paragraph in paragraphs:
        for number, line in enumerate(paragraph):
            for token in line[1:]:
                word = GLYPHS.findall(token.written)
                for hand in ("all", token.hand):
                    key = (hand, min(number + 1, 5))
                    if word[0] in ("ch", "sh"):
                        start[key][word[0]] += 1
                    for g in word:
                        if g in ("ch", "sh"):
                            anywhere[key][g] += 1
                for i, g in enumerate(word):
                    if g in ("ch", "sh"):
                        before = word[i - 1] if i else "^"
                        group = "tall p f" if before in ("p", "f") else "tall k t" if before in ("k", "t") else "word start" if before == "^" else "other"
                        behind[(number == 0, group)][g] += 1
    for title, table in (("words that begin with a bench: share of sh", start), ("all benches: share of sh", anywhere)):
        print(title)
        print("   hand   " + "  ".join(f"line {n}{'+' if n == 5 else ' '}      " for n in range(1, 6)))
        for hand in ("all", "1", "2", "3"):
            cells = []
            for n in range(1, 6):
                c = table[(hand, n)]
                total = c["ch"] + c["sh"]
                cells.append(f"{c['sh']:>4}/{total:<5} {c['sh'] / max(1, total):.2f}")
            print(f"   {hand:>4}   " + "  ".join(cells))
    print("share of sh by what stands in front of the bench: first lines / other lines")
    for group in ("word start", "tall p f", "tall k t", "other"):
        a, b = behind[(True, group)], behind[(False, group)]
        print(f"   {group:<11} {a['sh']:>4}/{a['ch'] + a['sh']:<5} {a['sh'] / max(1, a['ch'] + a['sh']):.2f}     {b['sh']:>4}/{b['ch'] + b['sh']:<5} {b['sh'] / max(1, b['ch'] + b['sh']):.2f}")


if __name__ == "__main__":
    main()
