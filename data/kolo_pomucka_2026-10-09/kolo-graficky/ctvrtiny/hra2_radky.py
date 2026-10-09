"""
Play 2: the table used backwards. Every line of f66r: which of its words stand on the wheel nearly whole,
and in which quarter and under which signs of the row the item stands. The words of the left column and the
signs before the lines are printed beside, to see whether either of them tells the quarter or the place.
Nothing is measured against chance.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import kvlib
from hra1_soucastky import glyphs
from hra1_soucastky import items
from q_marker import read_lines

BLOCKS = [("rary", [(50, "y"), (51, "o")]), ("sals", [(52, "s"), (53, "sh")]), ("qor", [(54, "y"), (55, "d"), (56, "o")]), ("dary", [(57, "f"), (58, "169")]), ("ykeol", [(59, "x"), (60, "air"), (61, "d")]), ("saly", [(62, "sh")]), ("-", [(63, "y")]), ("salf", [(64, "f"), (65, "f")]), ("fary", [(66, "y")]), ("qotesy", [(67, "d"), (68, "s"), (69, "f")]), ("ykaly", [(70, "c"), (71, "172")]), ("doly", [(72, "x")]), ("saiin", [(73, "o"), (74, "172"), (75, "l")]), ("qokal", [(76, "r"), (77, "t")]), ("qolsa", [(78, "o"), (79, "x"), (80, "p")]), ("raral", [(81, "d")])]
COMMON = {"ar", "aiin", "daiin", "dal", "dar", "ol", "okal", "al"}
EXTRA = "ydsptkf"


def normal(word: str) -> str:
    """
    The word with q taken off the front, k/t and p/f merged, runs of e and of i made one, and the d before
    a final y after e dropped (list oteedy against wheel otey).
    """
    out = word[1:] if word.startswith("q") else word
    out = out.replace("cth", "ckh").replace("cfh", "cph")
    out = out.replace("t", "k").replace("f", "p")
    out = re.sub(r"e+", "e", out)
    out = re.sub(r"i+", "i", out)
    out = re.sub(r"edy$", "ey", out)
    return out


def wheel_words(made, cells) -> list[dict]:
    everything = items(made, cells)
    out = [dict(i, shown=i["text"]) for i in everything if len(glyphs(i["text"])) >= 2 and not i["text"].isdigit()]
    by_ring: dict[str, list[dict]] = {}
    for i in everything:
        by_ring.setdefault(i["ring"], []).append(i)
    for ring, found in by_ring.items():
        for first, second in zip(found, found[1:] + found[:1]):
            if first["component"] and not second["component"] and not first["text"].isdigit():
                out.append(dict(second, text=first["text"] + second["text"], shown=first["text"] + "+" + second["text"], start=first["start"]))
        for at in range(len(found)):
            run = []
            for step in range(3):
                item = found[(at + step) % len(found)]
                if not item["component"] or item["text"].isdigit():
                    break
                run.append(item)
            if len(run) == 3:
                out.append(dict(run[0], text="".join(r["text"] for r in run), shown=" ".join(r["text"] for r in run), end=run[-1]["end"]))
    return out


def matches(word: str, first: bool, table: dict[str, list[dict]]) -> list[tuple[str, dict]]:
    found = []
    key = normal(word)
    for hit in table.get(key, []):
        found.append(("=" if hit["text"] == word else "~", hit))
    if not found and len(word) > 3 and word[0] in EXTRA:
        for hit in table.get(normal(word[1:]), []):
            found.append(("+" + word[0], hit))
    return found


def main() -> None:
    made = kvlib.wheel()
    cells = kvlib.cells(made)
    table: dict[str, list[dict]] = {}
    for item in wheel_words(made, cells):
        table.setdefault(normal(item["text"]), []).append(item)
    lines = {line.number: line.words for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type == "P"}
    signs = kvlib.row(made)
    names = {place.place: place.sign for place in signs[: kvlib.PLACES]}
    for block, rows in BLOCKS:
        print(f"== {block}")
        tally = {1: [], 2: [], 3: [], 4: []}
        for number, sign in rows:
            words = lines[number]
            print(f"  line {number} sign {sign}: {' '.join(words)}")
            for at, word in enumerate(words):
                for kind, hit in matches(word, at == 0, table):
                    common = " (common)" if normal(hit["text"]) in {normal(c) for c in COMMON} else ""
                    over = " ".join(names[(place - 1) % kvlib.PLACES + 1] for place in range(int(hit["start"]), int(hit["end"]) + 1))
                    print(f"      {word:12s} {kind:3s} {hit['shown']:10s} r{hit['ring']} Q{hit['quarter']} places {hit['start']:4.1f}-{hit['end']:4.1f} ({over}){common}")
                    if not common:
                        tally[hit["quarter"]].append(word)
        print("  rare items by quarter: " + "  ".join(f"Q{q}: {len(set(found))} {sorted(set(found))}" for q, found in tally.items()))


if __name__ == "__main__":
    main()
