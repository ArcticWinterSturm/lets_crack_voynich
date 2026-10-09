"""
Play on the examples of the wheel itself (T2): are the marks before a word a setting of the disc?

Each of the twenty items "marks and word" of rings 3 and 1 is taken as: turn ring 4 so that one of the marks
stands under the index (the first o of the row at the drawn start; every mark of the group that ring 4 carries,
every place where it carries it), then look what ring 4 carries under the word (under the places of the row whose
ray the word crosses). A hit: one of those items is the ending of the word, or its last sign (a word of ring 4
counts by its own ending).

The same with the marks moved on by one, two and three items (a pairing that means nothing), to see how cheap a hit
is. Nothing is measured against chance beyond that.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import latlib
import v4_telo_konec as fourth
import f57v_virtual_wheel as virtual
from lines import GLYPHS

ITEMS = [
    (latlib.THIRD, ("o", "d"), "okeeod"),
    (latlib.THIRD, ("l", "o"), "lkeeol"),
    (latlib.THIRD, ("yf",), "aros"),
    (latlib.THIRD, ("s", "y"), "chedaiin"),
    (latlib.THIRD, ("k",), "eeety"),
    (latlib.THIRD, ("x",), "deeodal"),
    (latlib.THIRD, ("vo",), "tchor"),
    (latlib.THIRD, ("sh",), "kedar"),
    (latlib.THIRD, ("172",), "daiin"),
    (latlib.OUTER, ("v",), "saly"),
    (latlib.OUTER, ("vs", "ar"), "okees"),
    (latlib.OUTER, ("o", "d"), "soefchees"),
    (latlib.OUTER, ("l", "g"), "sos"),
    (latlib.OUTER, ("f", "o"), "rkedam"),
    (latlib.OUTER, ("sh",), "ofol"),
    (latlib.OUTER, ("s", "y"), "daiir"),
    (latlib.OUTER, ("a", "r"), "opaiin"),
    (latlib.OUTER, ("v", "r"), "okeey"),
    (latlib.OUTER, ("d", "o", "l"), "shkeal"),
    (latlib.OUTER, ("o", "k"), "sher"),
]
SPLIT = {"yf": ("y", "f"), "vo": ("v", "o"), "vs": ("v", "s"), "ar": ("ar", "a", "r")}


def main() -> None:
    home = latlib.new_wheel()
    for moved in (0, 1, 2, 3):
        hits = 0
        print(f"## marks moved on by {moved}" if moved else "## the marks as they stand")
        for place, (name, _, word) in enumerate(ITEMS):
            marks = ITEMS[(place + moved) % len(ITEMS)][1]
            found = tried(home, name, marks, word)
            hits += bool(found)
            if not moved:
                print(f"  ({' '.join(marks)}) {word:<10} ending {fourth.cut(word)[1] or '-':<5} " + ("; ".join(found[:3]) or "nothing"))
        print(f"  hits: {hits} of {len(ITEMS)}")
        print()


def tried(home: virtual.Wheel, name: str, marks: tuple[str, ...], word: str) -> list[str]:
    """
    The settings (a mark under the index) in which ring 4 carries the end of the word under the word.
    """
    index = home.standing(latlib.ROW)[0].middle
    row = home.standing(latlib.ROW)
    target = next(item for item in home.standing(name) if item.text == word and not (name == latlib.OUTER and word == "otey"))
    places = [place for place, sign in enumerate(row) if target.covers(sign.middle)]
    ending = fourth.cut(word)[1]
    wanted = {ending, GLYPHS.findall(word)[-1]} - {""}
    found = []
    signs = [sign for mark in marks for sign in SPLIT.get(mark, (mark,))]
    for sign in dict.fromkeys(signs):
        for number, item in enumerate(home.standing(latlib.INNER)):
            if item.text != sign:
                continue

            wheel = home.copy()
            wheel.turn(latlib.INNER, (index - item.middle + 180) % 360 - 180)
            under = [latlib.served(wheel)[place] for place in places]
            ends = {fourth.end_of(one.text) for one in under if one and latlib.writable(one.text)}
            if ends & wanted:
                shown = " ".join(one.text if one else "·" for one in under)
                found.append(f"{sign} (ring 4 at {item.middle:.0f}) under the index: under the word {shown}")
    return found


if __name__ == "__main__":
    main()
