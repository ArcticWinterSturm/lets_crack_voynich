"""
Variant 2, Alberti's second method to the letter on the drawn wheel of f57v.

Fixed disc    the row (ring 2); the index is its first sign, o at the drawn start.
Entry         seventeen Latin letters a b c d e f g i l m n o p r s t u on the seventeen places of the row in
              their order (Alberti's twenty without q, x and z: q and k as c, x as cs, z as s, y and j as i, v as
              u, h not written).
Moving disc   ring 4 as drawn, turned as a whole.
Line          the scribe picks a sign of ring 4, writes it and turns it under the index.
Letter        its place of the row stands four times round the wheel; under each copy ring 4 carries something
              else. Rule "first": the first copy clockwise from the index under which stands a sign the book
              writes. Rule "round": the copies in turn, quarter 1, 2, 3, 4, and on to the next one if the
              sign there cannot be written. All four are printed for aqua.
Word          after every word the last sign written is turned under the index; where ring 4 has the sign
              several times, the nearest one clockwise from the index.
Back          the reader keeps the same setting (he sees the line sign and every last sign), makes the same
              table letter -> sign for the setting and reads it backwards; a sign that two letters give cannot
              be read.

Nothing is measured against the manuscript.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import sys
import latlib
import f57v_virtual_wheel as virtual

ALPHABET = "abcdefgilmnoprstu"
FOLDED = {"h": "", "q": "c", "k": "c", "x": "cs", "y": "i", "j": "i", "z": "s", "v": "u", "w": "u"}
LINE_SIGNS = ("y", "d", "s")


def main() -> None:
    home = latlib.new_wheel()
    row = home.standing(latlib.ROW)
    print("## the entry: place of the row, its sign, the Latin letter put on it")
    print("  " + "  ".join(f"{place + 1}:{row[place].shown}={letter}" for place, letter in enumerate(ALPHABET)))
    print()

    print("## aqua step by step, line sign y, rule first")
    told(home, ["aqua"], "y", "first", loud=True)
    print()

    for rule in ("first", "round"):
        for sign in LINE_SIGNS:
            print(f"## a few words, line sign {sign}, rule {rule}")
            told(home, latlib.WORDS.split(), sign, rule)
            print()

    for rule in ("first", "round"):
        print(f"## the paragraph of the herbal, line sign y, a new line (sign y, d, s in turn) every ten words, rule {rule}")
        words = latlib.herbal_paragraph()
        written, right, unsure, wrong, dead = [], 0, 0, 0, 0
        for number, at in enumerate(range(0, len(words), 10)):
            sign = LINE_SIGNS[number % len(LINE_SIGNS)]
            out, counts = told(home, words[at : at + 10], sign, rule, quiet=True)
            written.append(sign + " | " + " ".join(out))
            right, unsure, wrong, dead = right + counts[0], unsure + counts[1], wrong + counts[2], dead + counts[3]
        print("\n".join("  " + line for line in written))
        print(f"  read back: {right} letters alone and right, {unsure} letters among several, {wrong} wrong, {dead} could not be written ({right + unsure + wrong + dead} letters)")
        print()


def folded(word: str) -> str:
    return "".join(FOLDED.get(letter, letter) for letter in word.lower() if letter.isalpha())


def under(wheel: virtual.Wheel, place: int, quarter: int) -> latlib.Under | None:
    """
    What ring 4 carries under a place of the row (from 0) in a quarter (from 0), as the wheel stands
    (latlib.served: an item between two signs of the row belongs to the nearer one only).
    """
    return latlib.served(wheel)[place + 17 * quarter]


def choice(wheel: virtual.Wheel, letter: str, rule: str, turn: int) -> tuple[str, int] | None:
    """
    The sign written for a letter and the quarter it was read in; None if no copy carries a sign the book writes.
    """
    place = ALPHABET.index(letter)
    order = range(4) if rule == "first" else [(turn + step) % 4 for step in range(4)]
    for quarter in order:
        found = under(wheel, place, quarter)
        if found and latlib.writable(found.text):
            return found.text, quarter
    return None


def put_under_index(wheel: virtual.Wheel, sign: str) -> float:
    """
    Turns ring 4 so that the nearest such sign clockwise from the index stands under the index; the turn made.
    """
    index = wheel.standing(latlib.ROW)[0].middle
    inner = wheel.standing(latlib.INNER)
    places = [place for place, item in enumerate(inner) if item.text == sign]
    chosen = min(places, key=lambda place: (inner[place].middle - index) % 360)
    by = (index - inner[chosen].middle + 180) % 360 - 180
    wheel.turn(latlib.INNER, by)
    return by


def table(wheel: virtual.Wheel, rule: str, turn: int) -> dict[str, tuple[str, int] | None]:
    return {letter: choice(wheel, letter, rule, turn) for letter in ALPHABET}


def told(home: virtual.Wheel, words: list[str], line_sign: str, rule: str, loud: bool = False, quiet: bool = False) -> tuple[list[str], tuple[int, int, int, int]]:
    wheel = home.copy()
    by = put_under_index(wheel, line_sign)
    if loud:
        print(f"  line sign {line_sign}: ring 4 turned by {by:+.1f} so that its nearest {line_sign} clockwise stands under the index o")
    out, turn = [], 0
    right = unsure = wrong = dead = 0
    for word in words:
        signs, back = [], []
        for letter in folded(word):
            if letter not in ALPHABET:
                continue

            made = table(wheel, rule, turn)
            found = made[letter]
            if loud:
                copies = [under(wheel, ALPHABET.index(letter), quarter) for quarter in range(4)]
                shown = ", ".join(f"Q{quarter + 1} {copy.shown if copy else 'nothing'}" for quarter, copy in enumerate(copies))
                print(f"    {letter}: place {ALPHABET.index(letter) + 1} of the row; under its four copies: {shown}  ->  written {found[0] if found else '?'}")
            if found is None:
                signs.append("?")
                back.append("?")
                dead += 1
                continue

            readers = [other for other, given in made.items() if given and given[0] == found[0]]
            signs.append(found[0])
            back.append(letter if readers == [letter] else "(" + "".join(readers) + ")")
            right, unsure = right + (readers == [letter]), unsure + (readers != [letter])
            turn += 1
        if not signs:
            continue

        out.append("".join(signs))
        last = next((sign for sign in reversed(signs) if sign != "?"), None)
        by = put_under_index(wheel, last) if last else 0.0
        if loud:
            print(f"  {word} -> {' '.join(signs)}   read back: {''.join(back)}   then the nearest {last} clockwise under the index (ring 4 by {by:+.1f})")
        elif not quiet:
            print(f"  {word:<8} {folded(word):<8} -> {' '.join(signs):<28} read back: {''.join(back)}")
    if not quiet and not loud:
        print("  as written: " + line_sign + " | " + " ".join(out))
    return out, (right, unsure, wrong, dead)


if __name__ == "__main__":
    sys.exit(main())
