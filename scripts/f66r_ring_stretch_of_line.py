"""
Is a line of f66r a stretch of a ring of the wheel of f57v written again with changes? (the chapter "Kolo je
dešifrovací pomůcka" of remotefox_analyza_spojeni_dokumentu.md, trial 22; RemoteFox, 10. 10. 2026: "split it
into tables and crack, count off by signs, various hypotheses of normalisation, is aiin one sign or one
word").

Lines     The lines of the leaf with the sign before each: the first lines from the transcript of RemoteFox
          (papir_prepis.txt, his own file in the root, not in the repository), the rest as the project reads
          the leaf (f66r_line_decoding.blocks_of_leaf).
Likeness  A word of a ring is found in a word of a line when it lies in it whole with at most one glyph in
          SLACK changed (the word of the line may have more at its start and end). It weighs its length
          times KEPT less the changes. Words of a ring shorter than WORD glyphs are not looked for.
Stretch   For every line and every ring the best run: words of the line in order against items of the ring
          in order, clockwise or anticlockwise, the ring taken as a circle, a skipped word costing SKIP
          (a skipped mark nothing).
Forms     Three ways of reading the words, each a table of its own: as written; merged (k and t, p and f, ch
          and sh, runs of e, runs of i, edy as ey); merged with a and its strokes and closing sign as one
          sign (aiin, ain, air, ar, al, am).
Null      The words of the ring dealt anew over the places of its words, DEALS times: how often a dealt ring
          gives the line a run at least as good. Printed for every line: the run, that share, and for runs
          with a share of at most SHOWN the pairs "word of the ring > word of the line".
Signs     For the lines with such a run: where the run starts on the ring as drawn, and how far that is from
          the nearest place of the sign of the line in the row.

A look with a null, not a finished test: the null keeps the vocabulary of the ring and its places, so it
answers "is the order the order of this line", not "is the vocabulary that of the leaf".

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_ring_stretch_of_line.py > f66r_ring_stretch_of_line_run.txt
"""

from __future__ import annotations

import re
import random
import f57v_reading as reading
import f66r_along_rings as along
import f57v_aligned_pair as aligned
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import f66r_line_decoding as decoding
from lines import GLYPHS

RINGS = ("prstenec1", "prstenec3", "prstenec4")
FORMS = ("as written", "merged", "merged, a with its strokes as one sign")
A_SIGN = re.compile(r"ai*[nrlm]")
WORD = 3
SLACK = 4
KEPT = 0.4
SKIP = 0.25
DEALS = 200
SEED = 20261010
SHOWN = 0.02


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    lines = lines_of_leaf()
    print(f"{len(lines)} lines; the first {len(his_lines())} from the transcript of RemoteFox\n")
    for form in FORMS:
        print(f"===== {form} =====")
        found = []
        for name in RINGS:
            items = wheel.standing(name)
            ring = [units(item.text, form) if len(GLYPHS.findall(item.text)) >= WORD and not item.text[0].isdigit() else None for item in items]
            words = [place for place, item in enumerate(ring) if item is not None]
            orders = []
            for number in range(DEALS):
                order = words[:]
                random.Random(SEED + number).shuffle(order)
                orders.append(dict(zip(words, order)))

            for number, (sign, written) in enumerate(lines, 1):
                line = [units(word, form) for word in written]
                gains = [[weight(item, word) for word in line] if item is not None else None for item in ring]
                score = run_score(gains, len(line))
                if score <= 0:
                    continue

                share = sum(run_score([gains[order[place]] if place in order else None for place in range(len(ring))], len(line)) >= score for order in orders) / DEALS
                found.append((share, -score, number, sign, name, pairs_of(gains, len(line)), items))

        for share, score, number, sign, name, pairs, items in sorted(found):
            if share > SHOWN:
                continue

            start = items[pairs[0][0]]
            away = min(virtual.apart(start.middle, place.middle) for place in wheel.standing(virtual.ROW) if aligned.place_of(place.text) == aligned.place_of(sign)) if any(aligned.place_of(place.text) == aligned.place_of(sign) for place in wheel.standing(virtual.ROW)) else None
            print(f"  line {number:>2}  sign {sign:<4} {virtual.SAID[name]}  run {-score:4.1f}  dealt rings as good {share:5.1%}   starts at {start.middle:5.1f}°" + (f", {away:4.1f}° from the sign in the row" if away is not None else ", the sign is not in the row"))
            print("        " + ";  ".join(f"{items[place].shown} > {''.join(lines[number - 1][1][at])}" for place, at in pairs))
        print(f"  lines with a run that a dealt ring gives in at most {SHOWN:.0%}: {len({number for share, _, number, *_ in found if share <= SHOWN})} of {len(lines)}; chance alone gives about {SHOWN * len(lines) * len(RINGS):.1f} such runs over the three rings\n")


def his_lines() -> list[tuple[str, list[str]]]:
    return [(sign, line) for _, signs, lines in aligned.blocks() for sign, line in zip(signs, lines)]


def lines_of_leaf() -> list[tuple[str, list[str]]]:
    project = [(line.sign, ["".join(glyphs) for glyphs in line.written]) for block in decoding.blocks_of_leaf() for line in block.lines if line.locus]
    his = his_lines()
    return his + project[len(his) :]


def units(word: str, form: str) -> tuple[str, ...]:
    if form == "as written":
        return tuple(GLYPHS.findall(word.replace(",", "")))

    glyphs = along.merged(word)
    if form == "merged":
        return glyphs

    joined = "".join(glyphs)
    found: list[str] = []
    at = 0
    for match in A_SIGN.finditer(joined):
        found += GLYPHS.findall(joined[at : match.start()]) + [match.group()]
        at = match.end()
    return tuple(found + GLYPHS.findall(joined[at:]))


def weight(item: tuple[str, ...], word: tuple[str, ...]) -> float:
    """
    What an item of a ring found in a word of a line weighs; nothing when it does not lie in it.
    """
    changes = lying_in(item, word)
    return KEPT * len(item) - changes if changes <= len(item) // SLACK else 0.0


def lying_in(item: tuple[str, ...], word: tuple[str, ...]) -> int:
    """
    The fewest changes that make the item a run of glyphs of the word (the word may go on at both ends).
    """
    row = [0] * (len(word) + 1)
    for place, glyph in enumerate(item, 1):
        above = row
        row = [place] + [0] * len(word)
        for at, other in enumerate(word, 1):
            row[at] = min(above[at] + 1, row[at - 1] + 1, above[at - 1] + (glyph != other))
    return min(row)


def run_score(gains: list[list[float] | None], words: int) -> float:
    """
    The weight of the best run of the words of a line along the items of a ring, clockwise or anticlockwise;
    `gains` holds for every item of the ring what it weighs in every word of the line (None for a mark).
    """
    best = 0.0
    for order in (gains * 2, gains[::-1] * 2):
        above = [0.0] * (words + 1)
        for item in order:
            row = [0.0] * (words + 1)
            skip = SKIP if item is not None else 0.0
            for word in range(1, words + 1):
                value = max(0.0, above[word] - skip, row[word - 1] - SKIP)
                if item is not None and item[word - 1] > 0:
                    value = max(value, above[word - 1] + item[word - 1])
                row[word] = value
                if value > best:
                    best = value
            above = row
    return best


def pairs_of(gains: list[list[float] | None], words: int) -> list[tuple[int, int]]:
    """
    The pairs (place on the ring, word of the line) of the best run, found again with the path kept.
    """
    count = len(gains)
    best: tuple[float, list[tuple[int, int]]] = (0.0, [])
    for places in (list(range(count)) * 2, list(reversed(range(count))) * 2):
        above: list[tuple[float, list[tuple[int, int]]]] = [(0.0, [])] * (words + 1)
        for place in places:
            item = gains[place]
            row: list[tuple[float, list[tuple[int, int]]]] = [(0.0, [])] * (words + 1)
            for word in range(1, words + 1):
                options = [(0.0, []), (above[word][0] - (SKIP if item is not None else 0.0), above[word][1]), (row[word - 1][0] - SKIP, row[word - 1][1])]
                if item is not None and item[word - 1] > 0:
                    options.append((above[word - 1][0] + item[word - 1], above[word - 1][1] + [(place, word - 1)]))
                row[word] = max(options, key=lambda option: option[0])
                if row[word][0] > best[0]:
                    best = row[word]
            above = row
    return best[1]


if __name__ == "__main__":
    main()
