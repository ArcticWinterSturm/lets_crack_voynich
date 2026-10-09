"""
Opponent, K3 and K4: every line of f66r against the words of ring 3 read from its drawn start and from the
"second start" (the second daiin, after the ring is turned so that its 172 stands under 172 of the row).

Dressing, the same for every line (taken from what the finder allows for his two lines): the gallows k t p f
are one sign, a run of e is one e, a d before the last y is dropped (-edy is -ey), a last m is l, and the
first word of a line may carry one sign more in front. A word of the line is a word of the ring when their
skeletons are the same. For every line: how many of the first SEVEN words of the ring from each start it has
(as a bag) and the longest run of them it has in the order of the ring.
"""

from __future__ import annotations

import re
import opp
import f66r_figure as leaf
import f66r_wheel_match as match

SEVEN = 7
MARKS = {"o", "d", "l", "yf", "s", "y", "k", "x", "vo", "sh", "172", "v"}
GALLOWS = {"k": "K", "t": "K", "p": "K", "f": "K"}


def skeleton(word: str) -> tuple[str, ...]:
    glyphs = [GALLOWS.get(glyph, glyph) for glyph in match.glyphs(word)]
    out: list[str] = []
    for glyph in glyphs:
        if glyph == "e" and out and out[-1] == "e":
            continue
        out.append(glyph)
    if len(out) >= 3 and out[-1] == "y" and out[-2] == "d" and out[-3] == "e":
        del out[-2]
    if out and out[-1] == "m":
        out[-1] = "l"
    return tuple(out)


def longest_in_order(line: list[tuple[str, ...]], ring: list[tuple[str, ...]]) -> int:
    table = [[0] * (len(ring) + 1) for _ in range(len(line) + 1)]
    for one in range(len(line)):
        for other in range(len(ring)):
            table[one + 1][other + 1] = table[one][other] + 1 if line[one] == ring[other] else max(table[one][other + 1], table[one + 1][other])
    return table[-1][-1]


def main() -> None:
    wheel = opp.wheel()
    words = [item.text for item in wheel.standing("prstenec3") if item.text not in MARKS]
    second = words.index("daiin", 1)
    starts = {"drawn start": words[:SEVEN], "second start": (words[second:] + words[:second])[:SEVEN]}
    for name, ring in starts.items():
        print(f"{name}: {' '.join(ring)}   skeletons: {' '.join(''.join(skeleton(word)) for word in ring)}")

    rows = leaf.read_rows()
    signs = [match.shown(row.text) for row in rows["znak"]]
    lines = leaf.read_lines()
    print(f"\nsigns of the column: {len(signs)}; lines: {len(lines)}")
    with_line = [sign for sign, row in zip(signs, rows["znak"])]
    print("line  sign  | drawn: bag, in order | second: bag, in order | words of the line that are words of the ring")
    table = []
    lonely = {17: "o", 23: "t"}
    sign_of_line = []
    at = 0
    for number in range(len(lines)):
        if at in (17, 24):
            at += 1
        sign_of_line.append(signs[at])
        at += 1
    for number, (locus, raw) in enumerate(lines):
        parts = [part for word in raw for part in re.split(r"[,]", word) if part]
        line = [skeleton(part) for part in parts]
        if line:
            line_first = [line[0], line[0][1:]]
        found = {}
        said = []
        for name, ring in starts.items():
            ring_skeletons = [skeleton(word) for word in ring]
            best_bag, best_order = 0, 0
            for first in line_first:
                tried = [first] + line[1:]
                bag = sum(1 for one in set(ring_skeletons) if one in tried)
                order = longest_in_order(tried, ring_skeletons)
                best_bag, best_order = max(best_bag, bag), max(best_order, order)
            found[name] = (best_bag, best_order)
        all_ring = {skeleton(word): word for word in words}
        hits = [f"{part}={all_ring[one]}" for part, one in zip(parts, line) if one in all_ring]
        if line and line[0][1:] in all_ring and line[0] not in all_ring:
            hits.insert(0, f"{parts[0]}=+{all_ring[line[0][1:]]}")
        table.append((number + 1, sign_of_line[number], found, hits))
        print(f"{number + 1:>4}  {sign_of_line[number]:<5} | {found['drawn start'][0]}, {found['drawn start'][1]}              | {found['second start'][0]}, {found['second start'][1]}               | {' '.join(hits)}")

    for name in starts:
        ranked = sorted(table, key=lambda row: (-row[2][name][1], -row[2][name][0]))
        print(f"\nbest lines for the {name} (in order, bag): " + "; ".join(f"line {number} ({sign}): {found[name][1]}, {found[name][0]}" for number, sign, found, hits in ranked[:6]))


if __name__ == "__main__":
    main()
