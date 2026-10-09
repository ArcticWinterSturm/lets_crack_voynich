"""
The kill test of "the row is the order of the signs in a word": how many words of the lines of f66r and of the
wheel can be written in one pass along (a) the row as drawn, (b) an order copied from the build of the word
(o, gallows, d, l, r, m, y), (c) the best order a short search finds (swaps of two signs, kept when the count of
one-pass words does not fall; 40 starts at random). If (b) and (c) write far more words in one pass than the
row, the row is not that order.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import random
import latlib
import b2_pruchod as play
from pathlib import Path
from lines import GLYPHS
from q_marker import read_lines

SIGNS = ("o", "l", "d", "r", "k", "m", "fp", "t", "y")


def order_of(sequence: tuple[str, ...]) -> dict[str, tuple[int, ...]]:
    out = {}
    for place, sign in enumerate(sequence, 1):
        for one in ("f", "p") if sign == "fp" else (sign,):
            out[one] = (place,)
    return out


def main() -> None:
    wheel = latlib.new_wheel()
    of_wheel = [item.text for name in (latlib.OUTER, latlib.THIRD, latlib.INNER) for item in wheel.standing(name) if len(GLYPHS.findall(item.text)) > 1 and not any(sign.isdigit() for sign in item.text) and item.text not in ("vs", "ar", "yf", "vo")]
    lines = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type.startswith("P")]
    of_leaf = [word.replace(",", "") for line in lines for word in line.words if "?" not in word]
    for title, words in (("the words of the wheel", of_wheel), ("the lines of f66r", of_leaf)):
        counted = [word for word in words if len(play.signs_of(word)) >= 2]
        row_single = order_of(("o", "l", "d", "r", "k", "m", "fp", "t", "y"))
        print(f"## {title}: {len(counted)} words with two and more signs of the row")
        print(f"  the row as drawn, r on places 4 and 12:   one pass {play.told(counted, play.ROW_ORDER)[0]}")
        print(f"  the row as drawn, r on place 4 only:      one pass {play.told(counted, row_single)[0]}")
        built = order_of(("o", "k", "t", "fp", "d", "l", "r", "m", "y"))
        print(f"  the build of the word (o k t f/p d l r m y): one pass {play.told(counted, built)[0]}")
        rng = random.Random(66)
        best, best_count = None, -1
        for _ in range(40):
            sequence = list(SIGNS)
            rng.shuffle(sequence)
            count = play.told(counted, order_of(tuple(sequence)))[0]
            improved = True
            while improved:
                improved = False
                for one in range(len(sequence)):
                    for other in range(one + 1, len(sequence)):
                        sequence[one], sequence[other] = sequence[other], sequence[one]
                        tried = play.told(counted, order_of(tuple(sequence)))[0]
                        if tried > count:
                            count, improved = tried, True
                        else:
                            sequence[one], sequence[other] = sequence[other], sequence[one]
            if count > best_count:
                best, best_count = tuple(sequence), count
        print(f"  the best order found ({' '.join(best)}): one pass {best_count}")
        print()


if __name__ == "__main__":
    main()
