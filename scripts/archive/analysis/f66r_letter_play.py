"""
A crib for playing with the letters of f66r on the wheel of f57v (the chapter "Hra s písmenky" of
remotefox_analyza_spojeni_dokumentu.md; RemoteFox, 8. 10. 2026: "just try to take the words, the letters,
and encode and decode it ... when I take this here, do I find this letter or something akin to it on this
wheel? is there a word with rules by it? are the same two signs around? ... only look whether something
fits somewhere")

For every word of the column of f66r and every sign standing beside it: every place of the wheel where the
sign stands by itself (rings 1, 3 and 4, and the row of seventeen four times round), with the item to its
left and to its right on its ring and what stands on the same ray on the other three rings (an item whose
middle is within REACH degrees, or that covers the ray).

Nothing is counted and nothing is tested: this is a sheet to look at.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_letter_play.py > f66r_letter_play_run.txt
"""

from __future__ import annotations

import f66r_figure as leaf
import f57v_turntable as wheel
import f66r_wheel_match as match
from f57v_reading import joined

REACH = 4.0
ROW = "prstenec2"
NAMES = {"prstenec1": "1. prstenec", "prstenec2": "řada", "prstenec3": "3. prstenec", "prstenec4": "4. prstenec"}


def main() -> None:
    items = joined(wheel.ring_items())
    rows = leaf.read_rows()
    for word, group in zip(rows["slovo"], match.groups_of_signs(rows)):
        print(f"### `{word.text}`, znaky {' '.join('`' + sign + '`' for sign in group)}\n")
        print("| znak | kde | úhel | vlevo | vpravo | " + " | ".join(NAMES.values()) + " |")
        print("|---|---|---|---|---|" + "---|" * len(NAMES))
        for sign in dict.fromkeys(group):
            for name, ring in items.items():
                for place, item in enumerate(ring):
                    if not stands(item[0], sign, name):
                        continue

                    angle = match.middle(item)
                    others = [on_ray(items[other], angle) if other != name else "" for other in NAMES]
                    print(f"| `{sign}` | {NAMES[name]} | {angle:.0f}° | `{match.shown(ring[place - 1][0])}` | `{match.shown(ring[(place + 1) % len(ring)][0])}` | " + " | ".join(others) + " |")
        print()


def stands(text: str, sign: str, name: str) -> bool:
    """
    Whether the item is the sign standing by itself; in the row 169v is the sign 169 with its v.
    """
    shown = match.shown(text)
    return shown == sign or (name == ROW and shown == sign + "v")


def on_ray(ring: list, angle: float) -> str:
    found = [match.shown(item[0]) for item in ring if abs((match.middle(item) - angle + 180) % 360 - 180) <= REACH or (angle - item[1]) % 360 <= (item[2] - item[1]) % 360]
    return " ".join(f"`{text}`" for text in dict.fromkeys(found)) or "·"


if __name__ == "__main__":
    main()
