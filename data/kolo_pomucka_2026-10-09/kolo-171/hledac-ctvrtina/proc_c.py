"""
Procedure (c): does a line of f66r start where ITS quarter of the wheel of f57v starts and end where it ends,
or run along it?

Edges     The first word of the line against the first word of the quarter on rings 1, 3 and 4, and the
          last word against the last (the line read clockwise); and crosswise, the first against the last
          and the last against the first (read against the clock). The likeness is that of trial 1
          (f66r_along_rings.likeness). A line fits when the edge word of its own quarter is at least LIKE
          alike and no other quarter gives a word more alike.
Run       The words of the line laid in order along the items of one ring of the quarter (local alignment
          with gaps, f66r_along_rings.run_along), clockwise and against the clock, with REACH items of
          the neighbouring quarters at each end. A line fits when its own quarter gives the best run of
          the four and the run is at least TWO words long.
Whole     The same along a whole ring, round and round: where on the ring the best run of the line lies,
          and whether that is in its own quarter.

Every count against the quarters dealt again among the lines (common.dealt_again).

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/proc_c.py
"""

from __future__ import annotations

import common
import f66r_along_rings as along

LIKE = 0.6
REACH = 1
TWO = 2
QUARTERS = range(1, common.QUARTERS + 1)
WAYS = {"clockwise": 1, "against the clock": -1}


def main() -> None:
    drawn = common.wheel()
    found = common.items(drawn)
    lines = common.determined(common.lines_of_leaf())

    edges(found, lines)
    for name in common.TEXT_RINGS:
        run(found, lines, name)
    whole(found, lines)


def edges(found: list[common.Item], lines: list[common.TextLine]) -> None:
    firsts = {quarter: [common.words_of_quarter(found, quarter, (name,))[0].text for name in common.TEXT_RINGS if common.words_of_quarter(found, quarter, (name,))] for quarter in QUARTERS}
    lasts = {quarter: [common.words_of_quarter(found, quarter, (name,))[-1].text for name in common.TEXT_RINGS if common.words_of_quarter(found, quarter, (name,))] for quarter in QUARTERS}
    print("== the first and the last word of each quarter on rings 1, 3 and 4 ==")
    for quarter in QUARTERS:
        print(f"  q{quarter}: starts {' '.join(firsts[quarter])}   ends {' '.join(lasts[quarter])}")
    print()

    tries = (
        ("the first word of the line against the first words of the quarter", 0, firsts),
        ("the last word of the line against the last words of the quarter", -1, lasts),
        ("the first word of the line against the last words of the quarter", 0, lasts),
        ("the last word of the line against the first words of the quarter", -1, firsts),
    )
    for said, place, words in tries:
        table = {(line.number, quarter): max(along.likeness(line.words[place], item) for item in words[quarter]) for line in lines for quarter in QUARTERS}
        print(f"== {said} ==")
        for line in lines:
            own = line.quarters[0]
            item = max(words[own], key=lambda item: along.likeness(line.words[place], item))
            print(f"  line {line.number:>2} {line.sign:<3} q{own}  {line.words[place]:<12} " + " ".join(f"{table[line.number, quarter]:.2f}" for quarter in QUARTERS) + f"  {'fits ' + item if alike_most(table)(line, own) else ''}")
        print(f"  {common.said(lines, alike_most(table))}\n")


def alike_most(table: dict[tuple[int, int], float]) -> common.Fits:
    return lambda line, quarter: table[line.number, quarter] >= LIKE and all(table[line.number, quarter] >= table[line.number, other] for other in QUARTERS)


def run(found: list[common.Item], lines: list[common.TextLine], name: str) -> None:
    ring = [item for item in found if item.ring == name]
    for said, way in WAYS.items():
        table, shown = {}, {}
        for line in lines:
            for quarter in QUARTERS:
                score, pairs = along.run_along(stretch(ring, quarter)[::way], line.words)
                matched = [(item, word) for item, word in pairs if item != "-" and word != "-"]
                table[line.number, quarter] = score if len(matched) >= TWO else 0.0
                shown[line.number, quarter] = "  ".join(f"{item}={word}" for item, word in matched)
        print(f"== the line laid along ring {name[-1]} of the quarter, {said} ==")
        for line in lines:
            own = line.quarters[0]
            fits = common.best_of_four(table, alone=True)(line, own)
            print(f"  line {line.number:>2} {line.sign:<3} q{own}  " + " ".join(f"{table[line.number, quarter]:.2f}" for quarter in QUARTERS) + f"  {'fits' if fits else '    '}  {shown[line.number, own] if table[line.number, own] else ''}")
        print(f"  {common.said(lines, common.best_of_four(table, alone=True))}\n")


def stretch(ring: list[common.Item], quarter: int) -> list[str]:
    """
    The items of the ring in the quarter, in order, with REACH items of the neighbours at each end.
    """
    places = [place for place, item in enumerate(ring) if item.quarter == quarter]
    first, last = places[0], places[-1]
    return [ring[place % len(ring)].text for place in range(first - REACH, last + REACH + 1)]


def whole(found: list[common.Item], lines: list[common.TextLine]) -> None:
    for name in common.TEXT_RINGS:
        ring = [item for item in found if item.ring == name]
        for said, way in WAYS.items():
            around = (ring + ring)[::way]
            print(f"== the best run of the line along the whole of ring {name[-1]}, {said} ==")
            where = {}
            for line in lines:
                score, pairs = along.run_along([item.text for item in around], line.words)
                matched = [(item, word) for item, word in pairs if item != "-" and word != "-"]
                quarters = sorted({item.quarter for item in ring if item.text in [text for text, _ in matched]})
                where[line.number] = quarters_of_run(around, pairs) if len(matched) >= TWO else set()
                print(f"  line {line.number:>2} {line.sign:<3} q{line.quarters[0]}  {score:.2f}  in q{','.join(str(quarter) for quarter in sorted(where[line.number])) or '-':<5} {'fits' if line.quarters[0] in where[line.number] else '    '}  " + "  ".join(f"{item}={word}" for item, word in matched))
            print(f"  {common.said(lines, lambda line, quarter, where=where: quarter in where[line.number])}\n")


def quarters_of_run(around: list[common.Item], pairs: list[tuple[str, str]]) -> set[int]:
    """
    The quarters of the items a run is made of: the run is found again as a stretch of the ring read round.
    """
    texts = [item for item, _ in pairs if item != "-"]
    for start in range(len(around) - len(texts) + 1):
        if [item.text for item in around[start : start + len(texts)]] == texts:
            matched = {text for text, word in pairs if text != "-" and word != "-"}
            return {item.quarter for item in around[start : start + len(texts)] if item.text in matched}
    return set()


if __name__ == "__main__":
    main()
