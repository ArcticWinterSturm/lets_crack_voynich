"""
Play, nothing measured against chance by a test: is the order of the signs in the row of f57v the order in which
they stand inside a word? (A word as one pass of the finger along a quarter of the row: it would be the reason
why the alphabet stands four times, every pass a new copy.)

For every word the signs of the row it contains are taken in their order (o l d r k m f/p t r y; r stands in the
row twice, on places 4 and 12, and may be either; a gallows on a bench counts as its gallows; the other glyphs
are skipped) and the least number of passes along the row that writes them is counted: one more than the number
of steps back.

Beside the count for the row stands the same count for wrong orders on purpose: the row backwards and 300 orders
drawn at random (ten places for the ten signs, r twice). Words: the words of rings 1, 3 and 4 of the wheel, the
fifteen words of the column of f66r, the words of the 32 lines of f66r.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import random
import latlib
from pathlib import Path
from lines import GLYPHS
from q_marker import read_lines

ROW_ORDER = {"o": (1,), "l": (2,), "d": (3,), "r": (4, 12), "k": (7,), "m": (8,), "f": (9,), "p": (9,), "t": (11,), "y": (15,)}
BENCHED = {"ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}
COLUMN = ["rary", "sals", "qor", "dary", "ykeol", "saly", "salf", "fary", "qotesy", "ykaly", "doly", "saiin", "qokal", "qolsa", "raral"]
DRAWN = 300


def main() -> None:
    wheel = latlib.new_wheel()
    of_wheel = [item.text for name in (latlib.OUTER, latlib.THIRD, latlib.INNER) for item in wheel.standing(name) if len(GLYPHS.findall(item.text)) > 1 and not any(sign.isdigit() for sign in item.text) and item.text not in ("vs", "ar", "yf", "vo")]
    lines = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type.startswith("P")]
    of_leaf = [word.replace(",", "") for line in lines for word in line.words if "?" not in word]
    backwards = {sign: tuple(16 - place for place in places) for sign, places in ROW_ORDER.items()}
    rng = random.Random(57)
    wrong = [drawn(rng) for _ in range(DRAWN)]

    for title, words in (("the words of rings 1, 3 and 4", of_wheel), ("the column of f66r", COLUMN), ("the lines of f66r", of_leaf)):
        counted = [word for word in words if len(signs_of(word)) >= 2]
        print(f"## {title}: {len(words)} words, {len(counted)} with two and more signs of the row")
        mine = told(counted, ROW_ORDER)
        print(f"  the row as drawn:     one pass {mine[0]} of {len(counted)}, two passes {mine[1]}, three and more {mine[2]}")
        other = told(counted, backwards)
        print(f"  the row backwards:    one pass {other[0]} of {len(counted)}, two passes {other[1]}, three and more {other[2]}")
        ones = sorted(told(counted, order)[0] for order in wrong)
        better = sum(1 for one in ones if one >= mine[0])
        print(f"  {DRAWN} orders at random: one pass from {ones[0]} to {ones[-1]} of {len(counted)}, the middle one {ones[len(ones) // 2]}; as many as the row or more in {better} of {DRAWN}")
        twos = sorted(sum(told(counted, order)[:2]) for order in wrong)
        print(f"  two passes at most: the row {sum(mine[:2])} of {len(counted)}, backwards {sum(other[:2])}, at random from {twos[0]} to {twos[-1]}, the middle one {twos[len(twos) // 2]}; as many as the row or more in {sum(1 for two in twos if two >= sum(mine[:2]))} of {DRAWN}")
        broken = [word for word in counted if passes(word, ROW_ORDER) > 1]
        print("  words that need more than one pass along the row: " + " ".join(dict.fromkeys(broken))[:420])
        with_e = [word for word in counted if passes(word, ROW_ORDER) == 2 and "e" in GLYPHS.findall(word)]
        at_e = [word for word in with_e if back_at_e(word)]
        print(f"  of the words of two passes that have e, the step back falls where the e stand (the last sign of the row before the e, the first after them) in {len(at_e)} of {len(with_e)}: " + " ".join(dict.fromkeys(at_e))[:300])
        print("    not there: " + " ".join(dict.fromkeys(word for word in with_e if word not in at_e))[:300])
        print()

    print("## where the step back falls in the words of the wheel that need two passes (the sign before | the sign after)")
    seen: dict[str, int] = {}
    for word in of_wheel:
        signs = signs_of(word)
        if passes(word, ROW_ORDER) != 2:
            continue
        for one, other in zip(signs, signs[1:]):
            if min(ROW_ORDER[other]) < max(ROW_ORDER[one]) and not any(low < high for low in ROW_ORDER[one] for high in ROW_ORDER[other]):
                seen[f"{one}|{other}"] = seen.get(f"{one}|{other}", 0) + 1
    print("  " + ", ".join(f"{pair} {count}" for pair, count in sorted(seen.items(), key=lambda pair: -pair[1])))


def signs_of(word: str) -> list[str]:
    return [BENCHED.get(glyph, glyph) for glyph in GLYPHS.findall(word) if BENCHED.get(glyph, glyph) in ROW_ORDER]


def passes(word: str, order: dict[str, tuple[int, ...]]) -> int:
    """
    The least number of passes along the order that writes the signs of a word (a sign with two places may
    stand on either).
    """
    best = {0: 1}
    for sign in signs_of(word):
        new: dict[int, int] = {}
        for place in order[sign]:
            cost = min(count + (place <= last) for last, count in best.items())
            new[place] = min(new.get(place, 99), cost)
        best = new
    return min(best.values())


def back_at_e(word: str) -> bool:
    """
    Whether a word of two passes can be cut into its two passes right at its first run of e: every sign of the
    row before the run in one pass, every sign after it in the other.
    """
    glyphs = [BENCHED.get(glyph, glyph) for glyph in GLYPHS.findall(word)]
    at = glyphs.index("e")
    head = "".join(glyph for glyph in glyphs[:at] if glyph in ROW_ORDER)
    rest = glyphs[at:]
    while rest and rest[0] == "e":
        rest = rest[1:]
    tail = "".join(glyph for glyph in rest if glyph in ROW_ORDER)
    return bool(head) and bool(tail) and passes(head, ROW_ORDER) == 1 and passes(tail, ROW_ORDER) == 1


def told(words: list[str], order: dict[str, tuple[int, ...]]) -> tuple[int, int, int]:
    counts = [passes(word, order) for word in words]
    return sum(1 for count in counts if count == 1), sum(1 for count in counts if count == 2), sum(1 for count in counts if count > 2)


def drawn(rng: random.Random) -> dict[str, tuple[int, ...]]:
    places = rng.sample(range(1, 18), 10)
    return {"o": (places[0],), "l": (places[1],), "d": (places[2],), "r": (places[3], places[4]), "k": (places[5],), "m": (places[6],), "f": (places[7],), "p": (places[7],), "t": (places[8],), "y": (places[9],)}


if __name__ == "__main__":
    main()
