"""
Variant 5, the finger goes round a wheel that does not turn (second run of the direction "latina", 9 Oct 2026).

The reason for four copies of the alphabet here: wherever the finger stands, the next letter is never farther
than one quarter ahead, and what is written for it depends on the quarter the finger has reached.

Fixed         the wheel as drawn, nothing turns.
Entry         seventeen Latin letters a b c d e f g i l m n o p r s t u on the seventeen places of the row in
              their order (as in variant 2).
Line          the scribe picks a sign, writes it and puts the finger on the first place clockwise from the drawn
              start under which ring 4 carries that sign.
Letter        the finger goes clockwise to the next copy of the place of the letter under which the read ring
              carries something that can be written, and that is written.
              flavour "4"   the sign or word of ring 4 (a letter is a sign)
              flavour "3"   the word of ring 3 (a letter is a word; the trial 11 of the main session: the
                            quarters are four ways to write the same)
              flavour "1"   the word of ring 1
Word          a space where the Latin word ends (flavour 4); in flavours 3 and 1 every letter is a word.
Back          the reader walks the same way: he looks for the written thing at the next place ahead of his
              finger and reads the letter of that place. Counted: letters read right, wrong, and lost after a
              wrong step (the reader's finger is then elsewhere).

Nothing is measured against the manuscript.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import sys
import latlib
from collections import Counter

ALPHABET = "abcdefgilmnoprstu"
FOLDED = {"h": "", "q": "c", "k": "c", "x": "cs", "y": "i", "j": "i", "z": "s", "v": "u", "w": "u"}
LINE_SIGNS = ("y", "d", "s")
RING = {"4": latlib.INNER, "3": latlib.THIRD, "1": latlib.OUTER}
MARKS = ("o", "d", "l", "g", "f", "s", "y", "a", "r", "k", "sh", "vs", "ar", "yf", "vo")


def main() -> None:
    home = latlib.new_wheel()
    laid = {flavour: latlib.served(home, name) for flavour, name in RING.items()}
    row = home.standing(latlib.ROW)

    print("## the entry: place of the row, its sign, the Latin letter put on it")
    print("  " + "  ".join(f"{place + 1}:{row[place].shown}={letter}" for place, letter in enumerate(ALPHABET)))
    print()
    for flavour in RING:
        usable = [place for place in range(68) if good(laid[flavour][place], flavour)]
        per_letter = Counter(place % 17 for place in usable)
        print(f"## flavour {flavour}: {len(usable)} of 68 places carry something that can be written; copies per letter: " + " ".join(f"{ALPHABET[place]}{per_letter[place]}" for place in range(17)))
        dead = [ALPHABET[place] for place in range(17) if not per_letter[place]]
        print("  letters that cannot be written at all: " + (" ".join(dead) or "none"))
    print()

    for flavour in RING:
        print(f"## aqua step by step, flavour {flavour}, line sign y")
        told(laid, ["aqua"], "y", flavour, loud=True)
        print()

    for flavour in RING:
        for sign in LINE_SIGNS:
            print(f"## a few words, flavour {flavour}, line sign {sign}")
            told(laid, latlib.WORDS.split(), sign, flavour)
            print()

    for flavour in RING:
        print(f"## the paragraph of the herbal, flavour {flavour}, a new line (sign y, d, s in turn) every ten words")
        lines, counts = paragraph(laid, flavour)
        print("\n".join("  " + line_sign + " | " + " ".join(out) for line_sign, out in lines))
        right, wrong, lost, dead = counts
        print(f"  read back: {right} letters right, {wrong} read as another letter, {lost} lost after a wrong step, {dead} could not be written ({sum(counts)} letters)")
        print()


def paragraph(laid: dict, flavour: str) -> tuple[list[tuple[str, list[str]]], tuple[int, int, int, int]]:
    words = latlib.herbal_paragraph()
    lines, total = [], [0, 0, 0, 0]
    for number, at in enumerate(range(0, len(words), 10)):
        sign = LINE_SIGNS[number % len(LINE_SIGNS)]
        out, counts = told(laid, words[at : at + 10], sign, flavour, quiet=True)
        lines.append((sign, out))
        total = [one + other for one, other in zip(total, counts)]
    return lines, (total[0], total[1], total[2], total[3])


def folded(word: str) -> str:
    return "".join(FOLDED.get(letter, letter) for letter in word.lower() if letter.isalpha())


def good(found: latlib.Under | None, flavour: str) -> bool:
    """
    Whether the thing under a place can be written: on ring 4 any sign the book writes, on rings 3 and 1 a word
    (marks are not words).
    """
    if found is None or not latlib.writable(found.text):
        return False
    return flavour == "4" or found.text not in MARKS


def start_of(laid: dict, sign: str) -> int:
    """
    The place where the finger is put at the start of a line: the first place clockwise from the drawn start
    under which ring 4 carries the sign of the line.
    """
    return next(place for place in range(68) if laid["4"][place] and laid["4"][place].text == sign)


def ahead(finger: int) -> list[int]:
    return [(finger + step) % 68 for step in range(1, 69)]


def told(laid: dict, words: list[str], line_sign: str, flavour: str, loud: bool = False, quiet: bool = False) -> tuple[list[str], tuple[int, int, int, int]]:
    ring = laid[flavour]
    finger = reader = start_of(laid, line_sign)
    if loud:
        print(f"  line sign {line_sign}: the finger on place {finger % 17 + 1} of quarter {finger // 17 + 1}")
    out: list[str] = []
    right = wrong = lost = dead = 0
    astray = False
    for word in words:
        signs, back = [], []
        for letter in folded(word):
            if letter not in ALPHABET:
                continue

            wanted = ALPHABET.index(letter)
            chosen = next((place for place in ahead(finger) if place % 17 == wanted and good(ring[place], flavour)), None)
            if chosen is None:
                signs.append("?")
                back.append("?")
                dead += 1
                continue

            written = ring[chosen].text
            seen = next(place for place in ahead(reader) if good(ring[place], flavour) and ring[place].text == written)
            read = ALPHABET[seen % 17]
            if astray:
                lost += 1
            elif seen == chosen:
                right += 1
            else:
                wrong += 1
                astray = True
            if loud:
                gone = (chosen - finger) % 68 or 68
                print(f"    {letter}: place {wanted + 1}; the finger goes {gone} places on, to quarter {chosen // 17 + 1}; there stands {written}   (the reader finds {written} first on place {seen % 17 + 1} of quarter {seen // 17 + 1}: reads {read})")
            signs.append(written)
            back.append(read)
            finger, reader = chosen, seen
        if not signs:
            continue

        if flavour == "4":
            out.append("".join(signs))
        else:
            out += signs
        if loud:
            print(f"  {word} -> {' '.join(signs)}   read back: {''.join(back)}")
        elif not quiet:
            print(f"  {word:<8} {folded(word):<8} -> {' '.join(signs):<40} read back: {''.join(back)}")
    if not quiet and not loud:
        print("  as written: " + line_sign + " | " + " ".join(out))
    return out, (right, wrong, lost, dead)


if __name__ == "__main__":
    sys.exit(main())
