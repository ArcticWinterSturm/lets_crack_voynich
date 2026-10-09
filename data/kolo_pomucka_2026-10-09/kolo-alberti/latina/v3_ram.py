"""
Variant 3, the frame and the fill: the letters of the disc of variant 2 wrapped two by two as the two examples of
ring 3 are wrapped (o d -> o + kee + od, l o -> l + kee + ol).

Disc          as in variant 2 (v2_alberti): the row fixed, ring 4 turning, the index o, the line sign and after
              every written word its last sign under the index.
Frame         two letters of a Latin word make one written word: the sign of the first in front, then the fill,
              then o and the sign of the second (a sign that is itself an ending of the script, y o aiin ar dar or a
              word of ring 4, is written without the o).
Fill "one"    by the quarter in which the first sign was read, taken from the drawn wheel: what ring 3 carries at
              the end of that quarter (places 15 to 17 of the row), where the first quarter has the second example:
              lkeeol -> kee, k eeety -> keee, kedar -> ke, v -> nothing.
Fill "both"   the gallows tells the quarter of the first sign (none, k, t, p) and the number of e the quarter of
              the second (0 to 3). This is the fill of the direction "ram" (ram4_encrypt.py, G5 B); here only to
              see how much of the text reads back when both quarters are marked.
Letter        of the four copies of a place the one is taken whose turn it is (quarter 1, 2, 3, 4 round and
              round, the next one if nothing can be written there): the four copies as four ways to write a letter,
              and the fill tells which.
Back          the reader has the setting, the sign and the quarter: the letter is the place of the row above the
              sign in that quarter. Where the quarter is not told (the second sign with fill "one") he has to try
              all four.

Nothing is measured against the manuscript.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import sys
import latlib
import v2_alberti as disc
import f57v_virtual_wheel as virtual

FILL_ONE = {0: "kee", 1: "keee", 2: "ke", 3: ""}
GALLOWS = {0: "", 1: "k", 2: "t", 3: "p"}
WHOLE = ("y", "o", "aiin", "ar", "dar", "teodar", "otodal", "sheky", "oteeody")
LINE_SIGNS = ("y", "d", "s")


def main() -> None:
    home = latlib.new_wheel()
    print("## the fill by quarter, read from ring 3 at the end of each quarter: " + ", ".join(f"Q{quarter + 1} {fill or 'nothing'}" for quarter, fill in FILL_ONE.items()))
    print()

    print("## aqua step by step, line sign y")
    told(home, ["aqua"], "y", loud=True)
    print()

    for sign in LINE_SIGNS:
        print(f"## a few words, line sign {sign}")
        told(home, latlib.WORDS.split(), sign)
        print()

    print("## the paragraph of the herbal, a new line (sign y, d, s in turn) every ten words")
    words = latlib.herbal_paragraph()
    one_lines, both_lines = [], []
    totals = {"one": [0, 0, 0], "both": [0, 0, 0]}
    for number, at in enumerate(range(0, len(words), 10)):
        sign = LINE_SIGNS[number % len(LINE_SIGNS)]
        one, both, counts = told(home, words[at : at + 10], sign, quiet=True)
        one_lines.append(sign + " | " + " ".join(one))
        both_lines.append(sign + " | " + " ".join(both))
        for fill in totals:
            totals[fill] = [had + got for had, got in zip(totals[fill], counts[fill])]
    print("  fill one:")
    print("\n".join("    " + line for line in one_lines))
    print("  fill both:")
    print("\n".join("    " + line for line in both_lines))
    for fill, (right, unsure, dead) in totals.items():
        print(f"  read back, fill {fill}: {right} letters alone and right, {unsure} among several, {dead} could not be written ({right + unsure + dead} letters)")


def readers(wheel: virtual.Wheel, sign: str, quarter: int | None) -> list[str]:
    """
    The letters a reader can take a sign for: the places of the row above that sign, in one quarter or in all.
    """
    quarters = range(4) if quarter is None else [quarter]
    found = []
    for place, letter in enumerate(disc.ALPHABET):
        for one in quarters:
            under = disc.under(wheel, place, one)
            if under and under.text == sign and letter not in found:
                found.append(letter)
    return found


def wrapped(signs: list[str], quarters: list[int]) -> tuple[str, str]:
    first = signs[0]
    if len(signs) == 1:
        return first + FILL_ONE[quarters[0]], first + GALLOWS[quarters[0]]

    last = signs[1] if signs[1] in WHOLE else "o" + signs[1]
    return first + FILL_ONE[quarters[0]] + last, first + GALLOWS[quarters[0]] + "e" * quarters[1] + last


def told(home: virtual.Wheel, words: list[str], line_sign: str, loud: bool = False, quiet: bool = False) -> tuple[list[str], list[str], dict[str, list[int]]]:
    wheel = home.copy()
    by = disc.put_under_index(wheel, line_sign)
    if loud:
        print(f"  line sign {line_sign}: ring 4 turned by {by:+.1f} so that its nearest {line_sign} clockwise stands under the index o")
    out_one, out_both, turn = [], [], 0
    counts = {"one": [0, 0, 0], "both": [0, 0, 0]}
    for word in words:
        letters = [letter for letter in disc.folded(word) if letter in disc.ALPHABET]
        said_one, said_both, back_one, back_both = [], [], [], []
        for at in range(0, len(letters), 2):
            pair = letters[at : at + 2]
            signs, quarters = [], []
            for letter in pair:
                found = disc.choice(wheel, letter, "round", turn)
                turn += 1
                if found is None:
                    signs.append("?")
                    quarters.append(0)
                    continue
                signs.append(found[0])
                quarters.append(found[1])
            for where, (letter, sign, quarter) in enumerate(zip(pair, signs, quarters)):
                if sign == "?":
                    back_one.append("?")
                    back_both.append("?")
                    counts["one"][2] += 1
                    counts["both"][2] += 1
                    continue
                for fill, back, known in (("one", back_one, quarter if where == 0 else None), ("both", back_both, quarter)):
                    can = readers(wheel, sign, known)
                    back.append(letter if can == [letter] else "(" + "".join(can) + ")")
                    counts[fill][0 if can == [letter] else 1] += 1
            one, both = wrapped(signs, quarters)
            said_one.append(one)
            said_both.append(both)
            last = next((sign for sign in reversed(signs) if sign != "?"), None)
            moved = disc.put_under_index(wheel, last) if last else 0.0
            if loud:
                steps = "; ".join(f"{letter} is place {disc.ALPHABET.index(letter) + 1} of the row, read in quarter {quarter + 1}: {sign}" for letter, sign, quarter in zip(pair, signs, quarters))
                print(f"    {''.join(pair):<2} {steps}")
                print(f"       fill one: {one}    fill both: {both}    then the nearest {last} clockwise under the index (ring 4 by {moved:+.1f})")
        out_one += said_one
        out_both += said_both
        if not quiet:
            print(f"  {word:<8} {''.join(letters):<8} -> one: {' '.join(said_one):<30} back {''.join(back_one):<22} | both: {' '.join(said_both):<26} back {''.join(back_both)}")
    if not quiet:
        print("  as written, fill one:  " + line_sign + " | " + " ".join(out_one))
        print("  as written, fill both: " + line_sign + " | " + " ".join(out_both))
    return out_one, out_both, counts


if __name__ == "__main__":
    sys.exit(main())
