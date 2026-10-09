"""
The wheel of f57v as a table for the play with Latin (direction "latina", night to 9 Oct 2026).

Nothing is measured here. The wheel as drawn is read from scripts/f57v_virtual_wheel.py; a cell is one place of
the row (ring 2) in one quarter, and under a cell stands on every other ring the item whose ink the ray of the
cell crosses, or, if the ray falls into a gap, the nearest item no farther than HALF a place of the row
(marked near).

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from dataclasses import dataclass

ROW, OUTER, THIRD, INNER = "prstenec2", "prstenec1", "prstenec3", "prstenec4"
PLACE = 360 / 68
HALF = PLACE / 2
UNWRITTEN = ("v", "x", "c", "g", "169v", "170", "171", "172")
SERVED: dict[tuple[str, float, float], list] = {}


@dataclass(frozen=True)
class Under:
    text: str
    near: bool
    doubted: bool = False

    @property
    def shown(self) -> str:
        return self.text + ("?" if self.doubted else "") + ("~" if self.near else "")


def new_wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def row_cells(wheel: virtual.Wheel) -> list[tuple[int, int, virtual.Standing]]:
    """
    The 68 signs of the row as (quarter, place, sign), quarters and places from 1, clockwise from the drawn start.
    """
    row = wheel.standing(ROW)
    if len(row) != 68:
        raise ValueError(f"row has {len(row)} signs")

    return [(index // 17 + 1, index % 17 + 1, sign) for index, sign in enumerate(row)]


def under(wheel: virtual.Wheel, name: str, angle: float, reach: float = HALF) -> Under | None:
    """
    What stands on a ring on the ray of an angle: the item the ray crosses, else the nearest within reach.
    """
    ring = wheel.standing(name)
    for item in ring:
        if item.covers(angle):
            return Under(item.text, False, item.doubted)

    nearest = min(ring, key=lambda item: min(virtual.apart(item.start, angle), virtual.apart(item.end, angle)))
    gap = min(virtual.apart(nearest.start, angle), virtual.apart(nearest.end, angle))
    return Under(nearest.text, True, nearest.doubted) if gap <= reach else None


def table(wheel: virtual.Wheel, reach: float = HALF) -> dict[tuple[int, int], dict[str, Under | None]]:
    """
    The wheel as a table: (quarter, place) -> what stands under the cell on rings 1, 3 and 4, and the sign itself.
    """
    out = {}
    for quarter, place, sign in row_cells(wheel):
        out[quarter, place] = {name: under(wheel, name, sign.middle, reach) for name in (OUTER, THIRD, INNER)}
        out[quarter, place][ROW] = Under(sign.text, False, sign.doubted)
    return out


def writable(text: str | None) -> bool:
    return text is not None and text not in UNWRITTEN


def served(wheel: virtual.Wheel, name: str = INNER) -> list[Under | None]:
    """
    A turning ring laid on the 68 places of the row as the wheel stands: for every place the item of the ring
    that belongs to it. An item belongs to the places whose ray it crosses; an item that crosses no ray (it
    stands between two signs of the row) belongs only to the place nearest to its middle, if that is no
    farther than half a place. Where two items claim a place, the one with the nearer middle keeps it.
    """
    key = (name, round(wheel.turned[name], 3), round(wheel.turned[ROW], 3))
    if key in SERVED:
        return SERVED[key]

    row = wheel.standing(ROW)
    claims: list[list[tuple[float, Under]]] = [[] for _ in row]
    for item in wheel.standing(name):
        crossed = [place for place, sign in enumerate(row) if item.covers(sign.middle)]
        if crossed:
            for place in crossed:
                claims[place].append((virtual.apart(item.middle, row[place].middle), Under(item.text, False, item.doubted)))
            continue

        nearest = min(range(len(row)), key=lambda place: virtual.apart(item.middle, row[place].middle))
        gap = virtual.apart(item.middle, row[nearest].middle)
        if gap <= HALF:
            claims[nearest].append((gap, Under(item.text, True, item.doubted)))
    SERVED[key] = [min(found, key=lambda claim: claim[0])[1] if found else None for found in claims]
    return SERVED[key]


CONSONANTS = "bcdfghklmnpqrstxz"
VOWELS = "aeiou"
AQUA = "aqua"
WORDS = "aqua rosa herba radix folia vinum oleum calida sicca"
HERBAL = (
    "appium raninum nascitur iuxta aquas et in aqua alii vocant apium silvestre de sua virtute diximus cum appio commune "
    "aloen calide et sicce complexionis est in secundo gradu aloen ex suco herbe fit que modo eodem appellatur nos autem vocamus eam zimbas "
    "hec autem herba non solum in india persia grecia reperitur verum etiam in apulia aloe tria genera sunt cicotrinum epaticum et caballinum"
)


def letters(word: str) -> str:
    """
    A Latin word as the scribe would spell it for the wheel: lower case, j as i, v and w as u, y as i, u after q
    left out (Alberti: do not write u after q), h after a consonant left out (ph, th, ch).
    """
    out = ""
    for letter in word.lower():
        letter = {"j": "i", "v": "u", "w": "u", "y": "i"}.get(letter, letter)
        if not letter.isalpha() or letter not in CONSONANTS + VOWELS:
            continue
        if letter == "u" and out.endswith("q"):
            continue
        if letter == "h" and out and out[-1] in CONSONANTS:
            continue
        out += letter
    return out


def syllables(word: str) -> list[tuple[str, str, str]]:
    """
    A word as cells of a syllabary: (consonant, vowel, how). A consonant takes the vowel right after it; a bare
    vowel takes h, the letter that is not sounded (how = "bare"); a consonant with no vowel of its own borrows
    the next vowel of the word, and at the end of the word the one before it (how = "echo").
    """
    spelled = letters(word)
    out = []
    at = 0
    while at < len(spelled):
        letter = spelled[at]
        if letter in VOWELS:
            out.append(("h", letter, "bare"))
            at += 1
            continue

        if at + 1 < len(spelled) and spelled[at + 1] in VOWELS:
            out.append((letter, spelled[at + 1], "own"))
            at += 2
            continue

        after = next((other for other in spelled[at + 1 :] if other in VOWELS), None)
        before = next((other for other in reversed(spelled[:at]) if other in VOWELS), None)
        out.append((letter, after or before or "a", "echo"))
        at += 1
    return out


def herbal_paragraph() -> list[str]:
    return HERBAL.split()
