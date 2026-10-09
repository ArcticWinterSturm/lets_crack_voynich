"""
Play 5: the fifteen words of the left column of f66r and the signs beside them. For every sign the row has:
what stands on its ray (all four copies) in rings 1, 3 and 4, as the wheel is drawn and with ring 3 turned a
quarter back (its beak under the y of the third quarter). Glyphs of the word found among the single signs and
in the words on the ray are marked. Nothing is measured.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import kvlib
from hra1_soucastky import glyphs

COLUMN = [("rary", ["y", "o"]), ("sals", ["s", "sh"]), ("qor", ["y", "d", "o"]), ("dary", ["f", "169"]), ("ykeol", ["x", "air", "d"]), ("saly", ["sh", "y"]), ("salf", ["f", "f"]), ("fary", ["y", "o"]), ("qotesy", ["d", "s", "f"]), ("ykaly", ["c", "172"]), ("doly", ["x", "t"]), ("saiin", ["o", "172", "l"]), ("qokal", ["r", "t"]), ("qolsa", ["o", "x", "p"]), ("raral", ["d"])]
SAME = {"169": ("169v",), "f": ("f", "p"), "p": ("f", "p")}
TEXT_RINGS = ("prstenec1", "prstenec3", "prstenec4")
REACH = 1.0


def on_ray(made, low: float, high: float) -> dict[str, list[str]]:
    out = {}
    for name in TEXT_RINGS:
        out[name] = [item.shown for item in made.standing(name) if kvlib.overlap(item.start, item.end, (low - REACH) % 360, (high + REACH) % 360) > 0]
    return out


def main() -> None:
    drawn = kvlib.wheel()
    beak = [item for item in drawn.standing("prstenec3") if item.text == "v"][0].middle
    third_y = [place for place in kvlib.row(drawn) if place.sign == "y" and place.quarter == 3][0]
    turn = (third_y.middle - beak + 180) % 360 - 180
    turned = kvlib.wheel()
    turned.turn("prstenec3", turn)
    print(f"ring 3 turned by {turn:+.2f}")
    for word, signs in COLUMN:
        print(f"== {word}: {' '.join(signs)}")
        for said, made in (("drawn ", drawn), ("turned", turned)):
            for quarter in (1, 2, 3, 4):
                places = [place for place in kvlib.row(made) if place.quarter == quarter and place.sign in {name for sign in signs for name in SAME.get(sign, (sign,))}]
                if not places:
                    continue
                shown = []
                everything: list[str] = []
                for place in places:
                    found = on_ray(made, place.start, place.end)
                    shown.append(f"{place.sign}: " + " / ".join(" ".join(found[name]) or "-" for name in TEXT_RINGS))
                    everything += [item for name in TEXT_RINGS for item in found[name]]
                letters = {glyph for item in everything for glyph in glyphs(item)}
                marks = "".join(glyph.upper() if glyph in letters else glyph for glyph in glyphs(word))
                whole = [item for item in everything if item.rstrip("?") == word]
                print(f"   {said} Q{quarter}  {marks:8s} {'WHOLE ' if whole else ''} {'  |  '.join(shown)}")


if __name__ == "__main__":
    main()
