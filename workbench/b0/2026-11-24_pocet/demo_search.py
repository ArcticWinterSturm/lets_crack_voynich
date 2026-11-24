"""
Scratch: which count members write f66r line 5 (qokeeody and qokeody side by side) with one turn of the holding disc
for the line, and how many words of line 6 the same member writes with one turn of its own.
"""

import sys
import time
import itertools
import functools
import collections

from box import sources
from box.wheel import dialing
from bruteforcers.short_programs import round_trip_prefix as rp

HEADS = ("whole", *(f"first{n}" for n in range(1, 7)), *(f"droplast{n}" for n in range(1, 7)), "firstrow")
TAILS = ("whole", *(f"last{n}" for n in range(1, 7)), *(f"dropfirst{n}" for n in range(1, 7)), "lastrow")
MOST = 4


@functools.cache
def strings(name: str, quarter: int, dial: str, hold: str) -> tuple[tuple[str, ...], ...]:
    pieces = rp.world().universe.pieces
    cells = rp.role_cells(rp.Cut.named(name), quarter, rp.marker_of(dial), rp.marker_of(hold), True)
    return tuple(tuple("".join(pieces[i]) if i >= 0 else "" for i in row) for row in cells.tolist())


def ways(word: str, first: tuple[str, ...], rest: tuple[str, ...]) -> list[tuple[int, ...]]:
    out = []
    for x, head in enumerate(first):
        if head and word.startswith(head):
            out += [(x,) + tail for tail in tails(word[len(head) :], rest, MOST - 1)]
    return out


def tails(word: str, rest: tuple[str, ...], left: int) -> list[tuple[int, ...]]:
    if not word:
        return [()]
    if left == 0:
        return []
    out = []
    for x, piece in enumerate(rest):
        if piece and word.startswith(piece):
            out += [(x,) + more for more in tails(word[len(piece) :], rest, left - 1)]
    return out


def written(line: list[str], first: tuple[str, ...], rest: tuple[str, ...]) -> dict[str, list[tuple[int, ...]]]:
    return {word: [w for w in ways(word, first, rest) if len(w) >= 2] for word in line}


def main() -> None:
    lines = sources.f66r.lines("paper")
    five = [w.written for w in lines[4]]
    six = [w.written for w in lines[5]]
    quarters = [int(q) for q in sys.argv[1:]] or [4]
    started = time.time()
    found = []
    tried = 0
    for quarter in quarters:
        for disc in rp.LETTER_DISCS:
            other = 4 if disc == 3 else 3
            for dial, hold in itertools.product(rp.disc_markers(disc), rp.disc_markers(other)):
                d, h = rp.marker_id(dial), rp.marker_id(hold)
                knives = [(d, other), (h, disc)]
                for head in HEADS:
                    first_table = strings(f"{d}.{head}.1", quarter, d, h)
                    for (knife, ring), tail in itertools.product(knives, HEADS + TAILS):
                        rest_name = f"{knife}.{tail}.{ring}"
                        rest_table = strings(rest_name, quarter, d, h)
                        tried += 1
                        best5 = None
                        for turn in range(68):
                            first, rest = first_table[turn], rest_table[turn]
                            if not ways("qokeeody", first, rest) or not ways("qokeody", first, rest):
                                continue
                            got = written(five, first, rest)
                            score = sum(bool(v) for v in got.values())
                            if best5 is None or score > best5[0]:
                                best5 = (score, turn, got)
                        if best5 is None:
                            continue
                        best6 = max(((sum(bool(v) for v in written(six, first_table[t], rest_table[t]).values()), t) for t in range(68)))
                        found.append((best5[0], best6[0], quarter, d, h, head, rest_name, best5[1], best6[1], best5[2]))
    print(f"{tried} members tried, {len(found)} write qokeeody and qokeody with one turn, {time.time() - started:.0f} s")
    found.sort(key=lambda row: (-row[0], -row[1]))
    histogram = collections.Counter((row[0], row[1]) for row in found)
    print("line 5 words / line 6 words: members", sorted(histogram.items(), reverse=True))
    kinds = collections.Counter((row[5], row[6].split(".")[2]) for row in found)
    print("prefix kind, rest kind: members", sorted(kinds.items(), key=lambda kv: -kv[1]))
    for row in found[:40]:
        five_n, six_n, quarter, d, h, head, rest_name, t5, t6, got = row
        print(f"{five_n}/8 {six_n}/8 q{quarter} dial {d} hold {h} prefix {d}.{head}.1 rest {rest_name} T5={t5} T6={t6}")
        print("    " + "; ".join(f"{word}={got[word][:2]}" for word in five))


if __name__ == "__main__":
    main()
