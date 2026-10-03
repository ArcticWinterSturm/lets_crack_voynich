"""
A text made of numbers written as Roman numerals: how many Voynich facts does it pass?

Numbers in an additive notation have a fixed order of signs, a few "endings" (units) that go on any "stem"
(tens, hundreds), and in a table they do not depend on their neighbours. Three kinds of number stream:
any numbers (log-uniform up to 3000), numbers whose typical size changes every 300 words, days and degrees.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/numerals.py
"""

import math
import random
from facts import score
from sieve_scan import GENERAL
from ending_typology import features
from lines import voynich_paragraphs

ROMAN = ((1000, "m"), (900, "cm"), (500, "d"), (400, "cd"), (100, "c"), (90, "xc"), (50, "l"), (40, "xl"), (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i"))


def roman(n):
    out = ""
    for value, letters in ROMAN:
        while n >= value:
            out += letters
            n -= value
    return tuple(out)


def text(kind, rng):
    words = []
    centre = 50
    for i in range(23_000):
        if i % 300 == 0:
            centre = math.exp(rng.uniform(math.log(5), math.log(1500)))
        if kind == "any numbers":
            n = int(math.exp(rng.uniform(0, math.log(3000))))
        elif kind == "numbers, page ranges":
            n = max(1, int(rng.lognormvariate(math.log(centre), 0.8)))
        else:
            n = rng.randint(1, 30) if rng.random() < 0.6 else rng.randint(1, 360)
        words.append(roman(min(max(n, 1), 3999)))
    lines = [words[i : i + 9] for i in range(0, len(words), 9)]
    return [lines[i : i + 8] for i in range(0, len(lines), 8)]


def main():
    rng = random.Random(3)
    reference = score(voynich_paragraphs("B"))
    shown = ("bits per glyph", "positional rigidity", "word length spread", "hapax share", "word entropy (bits)", "word boundary coupling", "word-bigram gain (bits)")
    print(f"{'':<26}{'passed':>8}" + "".join(f"{s[:14]:>16}" for s in shown) + f"{'end. 90 %':>11}{'end./stem':>11}")
    rows = {"Voynich B": voynich_paragraphs("B")}
    for kind in ("any numbers", "numbers, page ranges", "days and degrees"):
        rows[kind] = text(kind, rng)
    for name, paragraphs in rows.items():
        r = score(paragraphs)
        t = features([w for p in paragraphs for line in p for w in line][:10_000])
        print(f"{name:<26}{sum(r[f][1] for f in GENERAL):>5}/18" + "".join(f"{r[s][0]:>16.3f}" for s in shown) + f"{t[0]:>11.0f}{t[3]:>11.2f}")
        if name != "Voynich B":
            print("   fails: " + ", ".join(f for f in GENERAL if not r[f][1]))


if __name__ == "__main__":
    main()
