"""
Word by word, the way RemoteFox tried it by hand: a word of the line is looked up among the words of a
text ring and the row sign over that ring word is read.

Outer disc: ring 1 stands on the same disc as the row, so the table "ring-1 word > row sign under its
middle" never changes and every line of the leaf can be read. Inner disc: ring 3 is read at the turn of
the block (only blocks with a measured turn). A word of the line takes the ring word most like it
(share of glyphs in common in order, after t as k, f as p, sh as ch, bench gallows as bench + gallows,
runs of e and of i as one); below 0.6 it gives nothing ("-").

Usage (from data/): read_words.py <folder of this script>
"""

from __future__ import annotations

import re
import sys
from collections import Counter

sys.path.insert(0, sys.argv[1])
import wheel
from lines import GLYPHS

FOLD = {"t": "k", "f": "p", "sh": "ch"}
ALPHABET = "abcdefgilmnoprstv"
PLACE = {cell["sign"]: cell["place"] for cell in wheel.ROW}
PLACE["p"] = PLACE["f"]


def folded(word: str) -> tuple[str, ...]:
    out = []
    for g in GLYPHS.findall(re.sub(r"e+", "e", word)):
        if re.fullmatch(r"c[ktpf]h", g):
            out += ["ch", FOLD.get(g[1], g[1])]
        elif g[0] == "i":
            out.append("i")
        else:
            out.append(FOLD.get(g, g))
    return tuple(out)


def common(a: tuple, b: tuple) -> int:
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            table[i + 1][j + 1] = table[i][j] + 1 if x == y else max(table[i][j + 1], table[i + 1][j])
    return table[-1][-1]


def best(word: str, ring: list[dict]) -> tuple[dict | None, float]:
    mine = folded(word)
    scored = [(2 * common(mine, folded(i["text"])) / (len(mine) + len(folded(i["text"]))), -n, i) for n, i in enumerate(ring) if i["kind"] == "word"]
    share, _, item = max(scored)
    return (item, share) if share >= 0.6 else (None, share)


def main() -> None:
    print("ring-1 word > row sign under its middle (fixed)")
    for item in wheel.RING1:
        if item["kind"] == "word":
            cell = wheel.at(wheel.ROW, item["middle"], reach=3.5)
            print(f"  {item['text']:10s} {cell['sign'] if cell else '_':5s} place {cell['place'] + 1 if cell else '-'} copy {cell['quarter'] + 1 if cell else '-'}")
    tally = Counter()
    print()
    for column, sign, locus, words in wheel.leaf_lines():
        outer = []
        shown = []
        for w in words:
            item, share = best(w, wheel.RING1)
            cell = wheel.at(wheel.ROW, item["middle"], reach=3.5) if item else None
            outer.append(cell["sign"] if cell else "-")
            shown.append(f"{w}>{item['text'] if item else '-'}")
        tally.update(outer)
        letters = "".join(ALPHABET[PLACE[s]] if s in PLACE else "." for s in outer)
        print(f"{locus} {sign:4s} " + " ".join(words))
        print(f"   ring 1: {' '.join(shown)}")
        print(f"   row signs: {' '.join(outer)}    as the 17 letters {ALPHABET}: {letters}")
        if column in wheel.BLOCK_TURN:
            turn = wheel.BLOCK_TURN[column]
            inner = []
            for w in words:
                item, share = best(w, wheel.RING3)
                cell = wheel.at(wheel.ROW, item["middle"] + turn, reach=3.5) if item else None
                inner.append(f"{item['text']}={cell['sign'] if cell else '_'}" if item else "-")
            print(f"   ring 3 at turn {turn}: {' '.join(inner)}")
    total = sum(tally.values())
    print()
    print(f"outer disc, all lines: {total} words; " + ", ".join(f"{s} {n}" for s, n in tally.most_common()))
    never = [cell["sign"] for cell in wheel.ROW[:17] if cell["sign"] not in tally]
    print("row signs that never come out: " + " ".join(never))


if __name__ == "__main__":
    main()
