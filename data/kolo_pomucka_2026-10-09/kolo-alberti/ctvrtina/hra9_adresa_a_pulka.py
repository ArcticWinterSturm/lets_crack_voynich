"""
Play, nothing measured: a cross-check of two guesses on f66r.

Guess of the main session (scripts/f66r_sign_address.py, trial 7): the sign before a line is a place of the
row of f57v, and the line is read off rings 1, 3 and 4 from the ray of that place on, clockwise. A sign of
the row has four places, one in each quarter. Guess of this folder: f and p say the half of the wheel; on
f66r lines 14 to 21 write f (first half, quarters 1 and 2), the other lines p (second half, 3 and 4).

For every line whose sign is a sign of the row: from each of its four places the next AHEAD words (three
glyphs or more) of each ring, and the number of words of the line like one of them (the likeness of
f66r_along_rings, which merges p with f, k with t, ch with sh, runs of e and i, edy with ey). Then the
quarter that gives most, and whether it lies in the half the f or p of the line would say. A line where two
quarters of different halves tie is counted apart.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import re
import kolo
from lines import GLYPHS
from pathlib import Path
from q_marker import read_lines

SIGNS = "y o s sh y d o f 169 x air d sh y f f y d s f c 172 x o 172 l r t o x p d".split()
IN_ROW = {"169": ("169v",), "f": ("f", "p"), "p": ("f", "p"), "r": ("r",)}
F_LINES = range(14, 22)
RINGS = (kolo.OUTER, kolo.THIRD, kolo.INNER)
AHEAD = 5
SWAP = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}
DROPPED = ("p", "k")


def merged(word: str) -> tuple[str, ...]:
    word = re.sub(r"e+", "e", word.replace(",", ""))
    word = re.sub(r"i+", "i", word)
    word = re.sub(r"edy$", "ey", word)
    return tuple(SWAP.get(glyph, glyph) for glyph in GLYPHS.findall(word))


def distance(left: tuple[str, ...], right: tuple[str, ...]) -> int:
    row = list(range(len(right) + 1))
    for i, one in enumerate(left, 1):
        new = [i]
        for j, other in enumerate(right, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (one != other)))
        row = new
    return row[-1]


def likeness(word: str, item: str) -> float:
    left, right = merged(word), merged(item)
    if not left or not right:
        return 0.0

    best = max(1 - distance(left, right) / max(len(left), len(right)), 0.0)
    if len(left) > 1 and left[0] in DROPPED:
        best = max(best, 1 - distance(left[1:], right) / max(len(left) - 1, len(right)))
    return best


def ahead(wheel, ring: str, angle: float) -> list[str]:
    items = sorted(wheel.standing(ring), key=lambda item: (item.end - angle) % 360)
    return [item.text for item in items if len(GLYPHS.findall(item.text)) >= 3 and not item.text.isdigit()][:AHEAD]


def main() -> None:
    wheel = kolo.build()
    row = kolo.cells(wheel)
    text = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type.startswith("P")]
    for like in (0.6, 0.75):
        print(f"## likeness at least {like}")
        right = wrong = tied = none = 0
        for number, (sign, line) in enumerate(zip(SIGNS, text), 1):
            wanted = IN_ROW.get(sign, (sign,))
            places = [cell for cell in row if cell.text.rstrip("?") in wanted and not (sign == "r" and cell.place != 4)]
            if not places:
                continue

            words = [word.replace(",", "") for word in line.words]
            counts = {}
            for cell in places:
                read = [item for ring in RINGS for item in ahead(wheel, ring, cell.middle)]
                counts[cell.quarter] = sum(1 for word in words if max(likeness(word, item) for item in read) >= like)
            top = max(counts.values())
            best = [quarter for quarter, count in counts.items() if count == top]
            said = (1, 2) if number in F_LINES else (3, 4)
            halves = {quarter <= 2 for quarter in best}
            if top == 0:
                verdict = "nothing"
                none += 1
            elif len(halves) == 2:
                verdict = "tie"
                tied += 1
            elif (best[0] <= 2) == (said == (1, 2)):
                verdict = "RIGHT half"
                right += 1
            else:
                verdict = "wrong half"
                wrong += 1
            print(f"  line {number:>2} sign {sign:<4} {'f' if number in F_LINES else 'p'}-line  Q1..Q4 {[counts.get(quarter, 0) for quarter in (1, 2, 3, 4)]}  best {best}  {verdict}")
        print(f"  -> right half {right}, wrong half {wrong}, tie {tied}, nothing {none}\n")


if __name__ == "__main__":
    main()
