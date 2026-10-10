"""
Prints the numbers behind the worked example of the report (procedure A4/pair_own_inner/3/angle on block rary)
and the angular width of the quarters of every ring when the ring is cut by count.

Run: python3 example.py
"""

from __future__ import annotations

import common as c
import word_signs as w
from follow_tests import likeness, merged


def main() -> None:
    wheel = c.Wheel()
    variant = ("A4", "pair_own_inner", 3, "angle")
    block = next(one for one in c.leaf() if one["word"] == "rary")
    cache: dict = {}
    for line, partner in zip(block["lines"], w.partners(block)):
        inner, outer = wheel.inner_places(line["sign"])[0], wheel.outer_places(partner)[0]
        turn = w.turn_of(variant, wheel, line["sign"], partner)
        print(f"{line['locus']} sign {line['sign']}, next sign {partner}: ring4 item {inner[1]} '{c.RINGS[4][inner[1]]['text']}' at {wheel.middle(4, inner[1], 'angle')} under row cell {outer[1]} '{c.ROW[outer[1]]['sign']}' at {wheel.middle('row', outer[1], 'angle')}: turn {turn:.1f}")
        for column, word in enumerate(line["cols"], start=1):
            place = w.found_on(wheel, 3, word, cache)
            if place is None:
                print(f"   column {column} {''.join(word):9} no ring3 word is like it (all below 0.6)")
                continue

            item = c.RINGS[3][place]
            angle = (item["middle"] + turn) % 360
            over = wheel.row_over(angle, "angle")
            cell = c.ROW[over] if over is not None else None
            print(f"   column {column} {''.join(word):9} most like ring3 item {place} '{item['text']}' (likeness {likeness(merged(word), merged(item['text'])):.2f}, middle {item['middle']}); {item['middle']} + {turn:.1f} = {angle:.1f}; row cell: {'none' if cell is None else cell['sign'] + ' of quarter ' + str(cell['quarter'] + 1) + ' (' + str(cell['start']) + ' to ' + str(cell['end']) + ')'}")

    print()
    print("quarters by count (start bar as one cell), their span in the drawing:")
    for ring, per in ((1, 13), (3, 8), (4, 9)):
        items = c.RINGS[ring]
        bounds = [0, per - 1, 2 * per - 1, 3 * per - 1, len(items)]
        spans = []
        for quarter in range(4):
            first, last = items[bounds[quarter]], items[bounds[quarter + 1] - 1]
            spans.append(f"items {bounds[quarter]}..{bounds[quarter + 1] - 1} ({first['text']} .. {last['text']}) {first['start']} to {last['end']} = {(last['end'] - first['start']) % 360:.1f} deg")
        print(f"  ring{ring}: {len(items)} items + bar = {len(items) + 1} cells = 4 x {per}; ideal cell {360 / (len(items) + 1):.2f} deg")
        for line in spans:
            print("      " + line)
    widths = [(c.PACK["row_quarter_starts"][(quarter + 1) % 4] - c.PACK["row_quarter_starts"][quarter]) % 360 for quarter in range(4)]
    print(f"  row: 68 cells = 4 x 17, ideal cell {360 / 68:.2f} deg; quarters start at {c.PACK['row_quarter_starts']} and are {[round(width, 1) for width in widths]} deg wide")
    for name in ("ring1", "ring3", "ring4"):
        items = c.PACK[name]
        print(f"  {name} items per quarter: by the angle of the row quarters {[sum(item['quarter_by_row_angle'] == quarter for item in items) for quarter in range(4)]}, by count {[sum(item['quarter_by_count'] == quarter for item in items) for quarter in range(4)]}, by count with the bar {[sum(item['quarter_by_count_with_start_bar'] == quarter for item in items) + (quarter == 0) for quarter in range(4)]} (bar counted in the first)")


if __name__ == "__main__":
    main()
