"""
Do the signs that open the paragraphs of one page follow each other in the order of the row (k, f/p, t)?
Neighbouring paragraphs of a page; p and f as one sign P. Next to it the same signs dealt anew inside the page.
Also: how often two neighbouring paragraphs open with the same sign, and the sign by the number of the
paragraph on its page. Raw EVA; run from data/ with PYTHONPATH=../scripts.
"""

from __future__ import annotations

import random
import corpus
from lines import GLYPHS
from collections import Counter
from collections import defaultdict

SIGN = {"k": "k", "t": "t", "p": "P", "f": "P"}
CLOCKWISE = {("k", "P"), ("P", "t"), ("t", "k")}


def main() -> None:
    pages: dict[str, list[str]] = defaultdict(list)
    raw: dict[str, list[str]] = defaultdict(list)
    for paragraph in corpus.paragraph_tokens():
        token = paragraph[0][0]
        if token.opens:
            glyph = GLYPHS.match(token.written).group()
            pages[token.page].append(SIGN.get(glyph, "-"))
            raw[token.page].append(glyph)
    rng = random.Random(4)
    matrix = transitions(pages)
    clockwise = sum(n for pair, n in matrix.items() if pair in CLOCKWISE)
    different = sum(n for (a, b), n in matrix.items() if a != b and "-" not in (a, b))
    same = sum(n for (a, b), n in matrix.items() if a == b and a != "-")
    print("neighbouring paragraphs of a page, opening signs:")
    print("   " + "  ".join(f"{a}>{b} {matrix[(a, b)]}" for a in "kPt-" for b in "kPt-"))
    dealt_c, dealt_s = [], []
    for _ in range(1000):
        m = transitions({page: rng.sample(signs, len(signs)) for page, signs in pages.items()})
        dealt_c.append(sum(n for pair, n in m.items() if pair in CLOCKWISE) - sum(n for (a, b), n in m.items() if a != b and "-" not in (a, b) and (a, b) not in CLOCKWISE))
        dealt_s.append(sum(n for (a, b), n in m.items() if a == b and a != "-"))
    print(f"   clockwise along the row (k>P, P>t, t>k): {clockwise} of {different} pairs of different tall signs; dealt anew inside the page the difference is as large in {sum(abs(d) >= abs(2 * clockwise - different) for d in dealt_c)} of 1000")
    print(f"   same sign twice in a row: {same}; dealt anew mean {sum(dealt_s) / 1000:.1f}, as many or more in {sum(s >= same for s in dealt_s)} of 1000, as few or fewer in {sum(s <= same for s in dealt_s)} of 1000")

    print("\np against f in neighbouring paragraphs (raw):")
    pf = Counter()
    for signs in raw.values():
        for a, b in zip(signs, signs[1:]):
            if a in "pf" and b in "pf":
                pf[(a, b)] += 1
    print("   " + "  ".join(f"{a}>{b} {n}" for (a, b), n in sorted(pf.items())))

    print("\nopening sign by the number of the paragraph on its page:")
    by_number: dict[int, Counter] = defaultdict(Counter)
    last = Counter()
    for signs in raw.values():
        for number, glyph in enumerate(signs):
            by_number[min(number + 1, 6)][glyph if glyph in "ptkf" else "other"] += 1
        last[signs[-1] if signs[-1] in "ptkf" else "other"] += 1
    for number in sorted(by_number):
        c = by_number[number]
        n = sum(c.values())
        print(f"   paragraph {number}{'+' if number == 6 else ' '}: n {n:>3}  " + "  ".join(f"{g} {c[g]:>3} ({c[g] / n:.2f})" for g in ("p", "t", "k", "f", "other")))
    n = sum(last.values())
    print(f"   last on page: n {n:>3}  " + "  ".join(f"{g} {last[g]:>3} ({last[g] / n:.2f})" for g in ("p", "t", "k", "f", "other")))


def transitions(pages: dict[str, list[str]]) -> Counter:
    matrix = Counter()
    for signs in pages.values():
        matrix.update(zip(signs, signs[1:]))
    return matrix


if __name__ == "__main__":
    main()
