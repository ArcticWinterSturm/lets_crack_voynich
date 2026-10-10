"""
One loop first, two loops later? On the row of the wheel the tall signs with one loop (k, f) stand before the
ones with two loops (t, p): k before t inside a quarter, f in the first half and p in the second.
In the text: share of the one-loop signs among the plain tall signs
  (1) of the sign that opens a paragraph, by the place of the paragraph on its page;
  (2) of all tall signs, by the place of the line on its page (tenths), first word of the line left out;
  (3) by the place of the word in its line (tenths);
each by hand. Next to (1): the same signs dealt anew inside the page. Raw EVA.
Run from data/ with PYTHONPATH=../scripts.
"""

from __future__ import annotations

import random
import corpus
from lines import GLYPHS
from collections import Counter
from collections import defaultdict

ONE, TWO = ("k", "f"), ("t", "p")


def main() -> None:
    paragraphs = [p for p in corpus.paragraph_tokens() if p[0][0].opens]
    pages: dict[str, list] = defaultdict(list)
    for p in paragraphs:
        pages[p[0][0].page].append(p)

    print("== (1) the sign that opens a paragraph: mean place on the page (0 first paragraph, 1 last) of one-loop and two-loop openers; pages with 3 paragraphs and more")
    rng = random.Random(3)
    for hand in ("all", "1", "2", "3"):
        rows = []
        for page, ps in pages.items():
            if len(ps) < 3 or (hand != "all" and ps[0][0][0].hand != hand):
                continue
            signs = [GLYPHS.match(p[0][0].written).group() for p in ps]
            rows.append(signs)
        one, two, k, f, t, pp = places(rows)
        diff = mean(two) - mean(one)
        dealt = []
        for _ in range(1000):
            o, w, *_ = places([rng.sample(signs, len(signs)) for signs in rows])
            dealt.append(mean(w) - mean(o))
        print(f"   hand {hand:>3}: pages {len(rows):>3}; one loop n {len(one):>3} mean place {mean(one):.3f} (k {mean(k):.3f} n {len(k)}, f {mean(f):.3f} n {len(f)}); two loops n {len(two):>3} mean place {mean(two):.3f} (t {mean(t):.3f} n {len(t)}, p {mean(pp):.3f} n {len(pp)}); dealt anew inside the page the difference is as large in {sum(d >= diff for d in dealt)} of 1000")

    print("\n== (2) all plain tall signs by the place of the line on its page (tenths of the page), first word of the line left out: share of k among k+t / share of f among p+f")
    for hand in ("all", "1", "2", "3"):
        kt: dict[int, Counter] = defaultdict(Counter)
        for page, ps in pages.items():
            if hand != "all" and ps[0][0][0].hand != hand:
                continue
            lines = [line for p in ps for line in p]
            if len(lines) < 10:
                continue
            for number, line in enumerate(lines):
                tenth = min(9, int(10 * number / len(lines)))
                for token in line[1:]:
                    for g in GLYPHS.findall(token.written):
                        if g in "ktpf" and len(g) == 1:
                            kt[tenth][g] += 1
        print(f"   hand {hand:>3}  k/(k+t): " + " ".join(f"{kt[t]['k'] / max(1, kt[t]['k'] + kt[t]['t']):.2f}" for t in range(10)) + "   f/(p+f): " + " ".join(f"{kt[t]['f'] / max(1, kt[t]['p'] + kt[t]['f']):.2f}" for t in range(10)))

    print("\n== (3) by the place of the word in its line (fifths; first word left out; lines of 6 words and more): share of k among k+t, first lines / other lines")
    for label, first in (("first lines", True), ("other lines", False)):
        for hand in ("all", "1", "2", "3"):
            c: dict[int, Counter] = defaultdict(Counter)
            for p in paragraphs:
                for number, line in enumerate(p):
                    if (number == 0) != first or len(line) < 6 or (hand != "all" and line[0].hand != hand):
                        continue
                    for index, token in enumerate(line[1:]):
                        fifth = min(4, int(5 * index / (len(line) - 1)))
                        for g in GLYPHS.findall(token.written):
                            if g in "ktpf" and len(g) == 1:
                                c[fifth][g] += 1
            print(f"   {label} hand {hand:>3}  k/(k+t): " + " ".join(f"{c[i]['k'] / max(1, c[i]['k'] + c[i]['t']):.3f}" for i in range(5)) + "   f/(p+f): " + " ".join(f"{c[i]['f'] / max(1, c[i]['p'] + c[i]['f']):.2f}" for i in range(5)) + f"   (k+t {sum(c[i]['k'] + c[i]['t'] for i in range(5))})")


def places(rows):
    one, two, k, f, t, p = [], [], [], [], [], []
    for signs in rows:
        for number, sign in enumerate(signs):
            where = number / (len(signs) - 1)
            if sign in ONE:
                one.append(where)
                (k if sign == "k" else f).append(where)
            elif sign in TWO:
                two.append(where)
                (t if sign == "t" else p).append(where)
    return one, two, k, f, t, p


def mean(values) -> float:
    return sum(values) / len(values) if values else float("nan")


if __name__ == "__main__":
    main()
