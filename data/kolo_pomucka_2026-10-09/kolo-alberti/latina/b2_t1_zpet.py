"""
Play, nothing measured: the words of the column of f66r read BACK through variant 2 (Alberti's second method on
the drawn wheel, seventeen Latin letters a b c d e f g i l m n o p r s t u on the places of the row in order).

A word of the column is taken as a run of items of ring 4 (only five of the fifteen can be: rary, dary, fary,
doly, saiin). Each sign standing beside the word is taken as the setting: every place where ring 4 carries it is
turned under the index (the first o of the row). Then for every item of the word the letters are listed under
whose place (in any quarter) the item then stands. Printed are all readings; whether a Latin word is among them
is for the eye. Beside it the same for the signs of the OTHER words (a wrong setting on purpose), to see how
cheap a Latin-looking reading is.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import latlib
from itertools import product

ALPHABET = "abcdefgilmnoprstu"
WORDS = {
    "rary": (("r", "ar", "y"), ("y", "o")),
    "dary": (("d", "ar", "y"), ("f", "169v")),
    "fary": (("f", "ar", "y"), ("y", "o")),
    "doly": (("d", "o", "l", "y"), ("x", "t")),
    "saiin": (("s", "aiin"), ("o", "172", "l")),
}
SETTINGS = ("y", "o", "f", "x", "t", "l", "s", "d", "r", "k", "m")


def readings(home, sign: str, pieces: tuple[str, ...]) -> list[tuple[float, list[str]]]:
    """
    For every place of the sign on ring 4: the turn that brings it under the index, and for every piece of the
    word the letters above its places.
    """
    index = home.standing(latlib.ROW)[0].middle
    out = []
    for item in home.standing(latlib.INNER):
        if item.text != sign:
            continue
        wheel = home.copy()
        by = (index - item.middle + 180) % 360 - 180
        wheel.turn(latlib.INNER, by)
        laid = latlib.served(wheel)
        letters = ["".join(sorted({ALPHABET[place % 17] for place in range(68) if laid[place] and laid[place].text == piece})) for piece in pieces]
        out.append((by, letters))
    return out


def spelled(letters: list[str]) -> str:
    if not all(letters):
        return "(a piece stands under no place)"
    count = 1
    for one in letters:
        count *= len(one)
    words = ["".join(word) for word in product(*letters)]
    return f"{count} readings: " + " ".join(words[:36]) + (" ..." if count > 36 else "")


def main() -> None:
    home = latlib.new_wheel()
    stock = {item.text for item in home.standing(latlib.INNER)}
    for word, (pieces, signs) in WORDS.items():
        print(f"## {word} = {' '.join(pieces)}; the signs beside it on the leaf: {' '.join(signs)}")
        for sign in signs:
            if sign not in stock:
                print(f"  setting {sign}: ring 4 does not carry this sign")
                continue
            for by, letters in readings(home, sign, pieces):
                print(f"  setting {sign} (ring 4 by {by:+6.1f}): " + " ".join(f"[{one or '-'}]" for one in letters) + "   " + spelled(letters))
        print("  wrong settings on purpose (signs of other words):")
        for sign in SETTINGS:
            if sign in signs or sign not in stock:
                continue
            for by, letters in readings(home, sign, pieces)[:1]:
                print(f"    setting {sign} (ring 4 by {by:+6.1f}): " + " ".join(f"[{one or '-'}]" for one in letters))
        print()


if __name__ == "__main__":
    main()
