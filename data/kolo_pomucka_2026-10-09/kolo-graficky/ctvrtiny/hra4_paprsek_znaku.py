"""
Play 4: the sign before a line of f66r as a place of the row, with ring 3 turned by quarters. For every
line whose sign the row has: what stands on the ray of that sign (its four copies) in rings 1, 3 and 4, and
which of those items the line has as a word. Ring 3 is tried as drawn and with its beak under each y of the
row. The same count is printed for the other signs of the row, to see how cheap a hit is.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import kvlib
from hra1_soucastky import glyphs
from hra2_radky import BLOCKS
from hra2_radky import COMMON
from hra2_radky import normal
from q_marker import read_lines

TEXT_RINGS = ("prstenec1", "prstenec3", "prstenec4")
SAME = {"169": "169v", "f": "f", "p": "p", "195": "172"}
CLASS = {normal("okey")}
REACH = 2.0


def ring_words(made, name: str) -> list[tuple[str, float, float]]:
    """
    Words of a ring where they stand now, and the runs of three marks read as one word (d o l).
    """
    found = made.standing(name)
    out = [(item.text, item.start, item.end) for item in found if len(glyphs(item.text)) >= 2 and not item.text.rstrip("?").isdigit() and item.text not in ("vs", "ar", "yf", "vo")]
    for at in range(len(found)):
        run = [found[(at + step) % len(found)] for step in range(3)]
        if all(len(glyphs(item.text)) == 1 and not item.text.rstrip("?").isdigit() for item in run) and (run[2].start - run[0].end) % 360 < 8:
            out.append(("".join(item.text for item in run), run[0].start, run[2].end))
    for first, second in zip(found, found[1:] + found[:1]):
        if first.text == "sh" and len(glyphs(second.text)) >= 2:
            out.append((first.text + second.text, first.start, second.end))
    return out


def on_ray(words: list[tuple[str, float, float]], low: float, high: float) -> list[str]:
    return [text for text, start, end in words if kvlib.overlap(start, end, (low - REACH) % 360, (high + REACH) % 360) > 0]


def line_hits(words: list[str], items: list[str]) -> list[str]:
    keys = {normal(item): item for item in items}
    out = []
    for word in words:
        for form in (word, word[1:] if len(word) > 3 and word[0] in "ydsptkf" else word):
            key = normal(form)
            if key in keys and key not in CLASS and keys[key] not in COMMON:
                out.append(f"{word}={keys[key]}")
                break
    return out


def main() -> None:
    lines = {line.number: line.words for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type == "P"}
    made = kvlib.wheel()
    row = kvlib.row(made)
    beak = [item for item in made.standing("prstenec3") if item.text == "v"][0].middle
    turns = {"as drawn": 0.0}
    for place in row:
        if place.sign == "y":
            turns[f"beak of ring 3 under y of Q{place.quarter}"] = (place.middle - beak + 180) % 360 - 180
    signs = sorted({place.sign for place in row})
    for name, turn in turns.items():
        turned = kvlib.wheel()
        turned.turn("prstenec3", turn)
        words = {ring: ring_words(turned, ring) for ring in TEXT_RINGS}
        print(f"==== ring 3 {name} ({turn:+.1f})")
        fitting = 0
        counted = 0
        for block, rows in BLOCKS:
            for number, sign in rows:
                wanted = SAME.get(sign, sign)
                wanted = {"f": ("f", "p"), "p": ("f", "p")}.get(wanted, (wanted,))
                places = [place for place in row if place.sign in wanted]
                if not places:
                    continue
                counted += 1
                own = []
                for place in places:
                    items = [item for ring in TEXT_RINGS for item in on_ray(words[ring], place.start, place.end)]
                    found = line_hits(lines[number], items)
                    if found:
                        own.append(f"Q{place.quarter}: " + " ".join(found) + "  [ray: " + " ".join(items) + "]")
                most = max((len(line_hits(lines[number], [item for ring in TEXT_RINGS for item in on_ray(words[ring], place.start, place.end)])) for place in places), default=0)
                others = []
                for other in signs:
                    if other in wanted:
                        continue
                    best = max(len(line_hits(lines[number], [item for ring in TEXT_RINGS for item in on_ray(words[ring], place.start, place.end)])) for place in row if place.sign == other)
                    others.append(best)
                fitting += bool(own)
                print(f"  line {number - 49:2d} sign {sign:4s} own {most}  others at least as many: {sum(1 for o in others if o >= most)} of {len(others)}   {' | '.join(own)}")
        print(f"  lines with a rare item of the line on the ray of its own sign: {fitting} of {counted}")


if __name__ == "__main__":
    main()
