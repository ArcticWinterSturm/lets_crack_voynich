"""
Variant 1 once more with another answer to "what about u" (second run of the direction "latina").

The Latin alphabet of twenty-one letters (a b c d e f g h i l m n o p q r s t u x z; k as c, y as i, v as u) has
four letters that are only vowels, a e i o, and seventeen others when u/v is counted with the consonants, as
the script of the time writes it: b c d f g h l m n p q r s t u x z. Those seventeen go on the seventeen places
of the row in their order, the four vowels pick the quarter. A bare vowel is spelled with h (place 6), a
consonant with no vowel after it borrows the next vowel of the word (at the end the one before); u before a
vowel is a consonant, u elsewhere is spelled as u with the vowel o (its nearest sound).

Printed: aqua step by step and the nine words, read from rings 3, 1 and 4, beside the first variant 1 (u with o
in quarter 4, k in the row).

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import latlib

OTHERS = "bcdfghlmnpqrstuxz"
VOWELS = "aeio"
FOLDED = {"k": "c", "y": "i", "j": "i", "v": "u", "w": "u"}
RINGS = (latlib.THIRD, latlib.OUTER, latlib.INNER)


def cells(word: str) -> list[tuple[str, str, str]]:
    spelled = "".join(FOLDED.get(letter, letter) for letter in word.lower() if letter.isalpha())
    out, at = [], 0
    while at < len(spelled):
        letter = spelled[at]
        after = spelled[at + 1] if at + 1 < len(spelled) else ""
        if letter in VOWELS:
            out.append(("h", letter, "bare"))
            at += 1
        elif letter == "u" and after not in VOWELS:
            out.append(("u", "o", "u as a vowel"))
            at += 1
        elif after in VOWELS and after:
            out.append((letter, after, "own"))
            at += 2
        else:
            later = next((other for other in spelled[at + 1 :] if other in VOWELS), None)
            before = next((other for other in reversed(spelled[:at]) if other in VOWELS), None)
            out.append((letter, later or before or "a", "echo"))
            at += 1
    return out


def main() -> None:
    wheel = latlib.new_wheel()
    table = latlib.table(wheel)
    row = wheel.standing(latlib.ROW)
    print("## the entry: place of the row, its sign, the letter put on it")
    print("  " + "  ".join(f"{place + 1}:{row[place].shown}={letter}" for place, letter in enumerate(OTHERS)))
    print("  vowel -> quarter: a 1, e 2, i 3, o 4")
    print()
    print("## aqua step by step")
    for consonant, vowel, how in cells("aqua"):
        place, quarter = OTHERS.index(consonant) + 1, VOWELS.index(vowel) + 1
        cell = table[quarter, place]
        print(f"  {consonant}{vowel} ({how}): place {place} (sign {cell[latlib.ROW].shown}), quarter {quarter}: ring 3 {shown(cell[latlib.THIRD])}, ring 1 {shown(cell[latlib.OUTER])}, ring 4 {shown(cell[latlib.INNER])}")
    print()
    print("## the nine words")
    for word in latlib.WORDS.split():
        found = cells(word)
        parts = []
        for name in RINGS:
            parts.append(" ".join(shown(table[VOWELS.index(vowel) + 1, OTHERS.index(consonant) + 1][name]) for consonant, vowel, _ in found))
        print(f"  {word:<7} {' '.join(consonant + vowel for consonant, vowel, _ in found):<14} ring 3: {parts[0]:<32} ring 1: {parts[1]:<30} ring 4: {parts[2]}")
    print()
    words = latlib.herbal_paragraph()
    out = [shown(table[VOWELS.index(vowel) + 1, OTHERS.index(consonant) + 1][latlib.THIRD]) for word in words for consonant, vowel, _ in cells(word)]
    print(f"## the paragraph of the herbal read from ring 3: {len(out)} cells, {len(set(out))} different things written")
    print("  " + " ".join(out[:40]))


def shown(found: latlib.Under | None) -> str:
    return found.text if found else "·"


if __name__ == "__main__":
    main()
