"""
Procedure (h), a try of my own: a line of f66r is a walk through its quarter of the wheel of f57v, the finger
going round and taking words from all three rings as they come.

Walk      The words of rings 1, 3 and 4 in a quarter put in one row by the angle where each begins (marks
          and single signs left out), with REACH words of the neighbouring quarters at each end. The words
          of the line are laid along that row in order (local alignment with gaps,
          f66r_along_rings.run_along), clockwise and against the clock.
Fits      A line fits when its own quarter gives a better walk than each of the other three (the better of
          the two ways round) and the walk is at least THREE words long. Beside it the same for the quarter
          one, two and three further round.

Against it the quarters dealt again among the lines (common.dealt_again).

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/proc_h.py
"""

from __future__ import annotations

import common
import f66r_along_rings as along

REACH = 1
THREE = 3
QUARTERS = range(1, common.QUARTERS + 1)
WAYS = {"clockwise": 1, "against the clock": -1}
FURTHER = {0: "own quarter", 1: "the next quarter", 2: "the quarter opposite", 3: "the quarter before"}


def main() -> None:
    found = common.items(common.wheel())
    lines = common.determined(common.lines_of_leaf())
    round_wheel = sorted((item for item in found if item.is_word), key=lambda item: (item.start - common.DRAWN_START) % 360)
    walks = {quarter: walk(round_wheel, quarter) for quarter in QUARTERS}
    for quarter, row in walks.items():
        print(f"quarter {quarter}: {' '.join(row)}")
    print()

    table, shown, way_of = {}, {}, {}
    for line in lines:
        for quarter in QUARTERS:
            best = (0.0, "", "")
            for said, way in WAYS.items():
                score, pairs = along.run_along(walks[quarter][::way], line.words)
                matched = [(item, word) for item, word in pairs if item != "-" and word != "-"]
                if len(matched) >= THREE and score > best[0]:
                    best = (score, said, "  ".join(f"{item}={word}" for item, word in matched))
            table[line.number, quarter], way_of[line.number, quarter], shown[line.number, quarter] = best

    print("== the best walk of every line through every quarter ==")
    for line in lines:
        own = line.quarters[0]
        fits = common.best_of_four(table, alone=True)(line, own)
        print(f"  line {line.number:>2} {line.sign:<3} q{own}  " + " ".join(f"{table[line.number, quarter]:.2f}" for quarter in QUARTERS) + f"  {'fits' if fits else '    '}  {way_of[line.number, own]:<17} {shown[line.number, own]}")
    for by, name in FURTHER.items():
        fits = common.best_of_four(table, alone=True)
        print(f"  {name}: {common.said(lines, lambda line, quarter, by=by: fits(line, (quarter - 1 + by) % common.QUARTERS + 1))}")

    print("\n== the best quarter of every line, whatever its sign ==")
    for line in common.lines_of_leaf():
        if not line.number:
            continue

        scores = {}
        for quarter in QUARTERS:
            tried = []
            for said, way in WAYS.items():
                score, pairs = along.run_along(walks[quarter][::way], line.words)
                matched = [(item, word) for item, word in pairs if item != "-" and word != "-"]
                tried.append((score if len(matched) >= THREE else 0.0, said, "  ".join(f"{item}={word}" for item, word in matched)))
            scores[quarter] = max(tried)
        best = max(scores, key=lambda quarter: scores[quarter][0])
        print(f"  line {line.number:>2} {line.sign:<4} " + " ".join(f"{scores[quarter][0]:.2f}" for quarter in QUARTERS) + f"   best q{best} {scores[best][1]:<17} {scores[best][2]}")


def walk(round_wheel: list[common.Item], quarter: int) -> list[str]:
    places = [place for place, item in enumerate(round_wheel) if item.quarter == quarter]
    first, last = places[0], places[-1]
    return [round_wheel[place % len(round_wheel)].text for place in range(first - REACH, last + REACH + 1)]


if __name__ == "__main__":
    main()
