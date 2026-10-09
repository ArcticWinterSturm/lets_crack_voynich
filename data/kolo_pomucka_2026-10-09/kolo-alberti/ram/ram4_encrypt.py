"""
Frame and fill, step 3: a piece of Latin taken through the wheel of f57v and wrapped as the two examples of
ring 3 are (o d -> o + kee + od, l o -> l + kee + ol), every step printed.

What is taken from the wheel: the row (ring 2) is the fixed disc, ring 4 the disc that turns, the place
where the rings start is the index, and after a word its last sign goes under the index (Alberti, second
method). What is guessed, and said so in the print:
  G1  the entry: seventeen Latin letters a b c d e f g i l m n o p r s t u on the seventeen places of the
      row in their order (h dropped, q and k as c, x as cs, y and j as i, z as s, v as u)
  G2  the index is the first place of the row at the drawn start
  G3  of the four places of a letter the first one clockwise from the index is taken under which ring 4
      carries a sign the book writes (l r m d f s y k o t, aiin, ar, dar)
  G4  two letters make one word
  G5  the fill: A always kee, as in both examples; B the gallows tells the quarter of the first letter
      (none, k, t, p) and the number of e the quarter of the second (0 to 3)

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import ramlib
import f57v_virtual_wheel as virtual

ALPHABET = "abcdefgilmnoprstu"
FOLDED = {"h": "", "q": "c", "k": "c", "x": "cs", "y": "i", "j": "i", "z": "s", "v": "u"}
WRITTEN = {"l", "r", "m", "d", "f", "s", "y", "k", "o", "t", "aiin", "ar", "dar"}
WHOLE_ENDING = {"y", "o", "aiin", "ar", "dar"}
GALLOWS = {1: "", 2: "k", 3: "t", 4: "p"}
TEXTS = ["aqua", "aqua rosacea et in vino"]


def main() -> None:
    home = ramlib.new_wheel()
    row = home.standing(ramlib.ROW)
    print("G1, the entry (place of the row, its sign, the Latin letter put on it):")
    print("  " + "  ".join(f"{place + 1}:{ramlib.plain(row[place].text)}={letter}" for place, letter in enumerate(ALPHABET)))
    print()
    for text in TEXTS:
        for start in ("as drawn", "y", "d"):
            wheel = home.copy()
            said = "the wheel as drawn"
            if start != "as drawn":
                by = put_under_index(wheel, start, None)
                said = f"line sign {start}: ring 4 turned by {by:+.1f} so that its {start} stands under the index"
            print(f"== {text!r}, {said} ==")
            words_a, words_b = [], []
            for plain in text.split():
                letters = folded(plain)
                for at in range(0, len(letters), 2):
                    pair = letters[at : at + 2]
                    found = [look_up(wheel, letter) for letter in pair]
                    signs = [sign for sign, _, _ in found]
                    quarters = [quarter for _, quarter, _ in found]
                    one, other = wrapped(signs, quarters)
                    words_a.append(one)
                    words_b.append(other)
                    steps = "; ".join(f"{letter} is place {ALPHABET.index(letter) + 1} of the row, quarter {quarter} from the index: under it {sign}" for letter, (sign, quarter, _) in zip(pair, found))
                    if signs[-1] == "?":
                        print(f"  {pair:<2} {steps}  ->  A {one:<9} B {other:<9} nothing to turn: under none of the four places of {pair[-1]} stands a sign the book writes")
                        continue

                    by = put_under_index(wheel, signs[-1], found[-1][2])
                    print(f"  {pair:<2} {steps}  ->  A {one:<9} B {other:<9} then {signs[-1]} under the index (ring 4 by {by:+.1f})")
            print(f"  A: {' '.join(words_a)}")
            print(f"  B: {' '.join(words_b)}")
            print()


def folded(word: str) -> str:
    return "".join(FOLDED.get(letter, letter) for letter in word.lower() if FOLDED.get(letter, letter) != "" and (FOLDED.get(letter, letter)[0] in ALPHABET))


def look_up(wheel: virtual.Wheel, letter: str) -> tuple[str, int, float]:
    """
    The sign of ring 4 under the first of the four places of a letter, clockwise from the index, that carries
    a sign the book writes; the number of the quarter counted from the index; the angle of the middle of the
    sign.
    """
    row = wheel.standing(ramlib.ROW)
    place = ALPHABET.index(letter)
    for quarter in range(4):
        angle = row[place + 17 * quarter].middle
        for item in wheel.standing(ramlib.INNER):
            if item.text in WRITTEN and (item.covers(angle) or virtual.apart(item.middle, angle) <= ramlib.REACH):
                return item.text, quarter + 1, item.middle
    return "?", 0, row[place].middle


def wrapped(signs: list[str], quarters: list[int]) -> tuple[str, str]:
    first = signs[0]
    last = signs[1] if len(signs) > 1 else ""
    ending = last if last in WHOLE_ENDING or not last else "o" + last
    fill = GALLOWS.get(quarters[0], "") + "e" * max(quarters[-1] - 1, 0) if last else GALLOWS.get(quarters[0], "")
    return first + "kee" + ending, first + fill + ending


def put_under_index(wheel: virtual.Wheel, sign: str, angle: float | None) -> float:
    """
    Turns ring 4 so that a sign stands under the index: the very sign just used (by its angle), or, at the
    start of a line, the first such sign clockwise from the index.
    """
    index = wheel.standing(ramlib.ROW)[0].middle
    inner = wheel.standing(ramlib.INNER)
    places = [place for place, item in enumerate(inner) if item.text == sign]
    if angle is None:
        chosen = min(places, key=lambda place: (inner[place].middle - index) % 360)
    else:
        chosen = min(places, key=lambda place: virtual.apart(inner[place].middle, angle))
    by = (index - inner[chosen].middle + 180) % 360 - 180
    wheel.turn(ramlib.INNER, by)
    return by


if __name__ == "__main__":
    main()
