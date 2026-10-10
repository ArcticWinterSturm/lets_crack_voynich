"""
Is a copied line of the leaf the ring-3 word plus what ring 1 holds over it at some turn of the inner disc?

For every word of the line that copies an item of ring 3: the glyphs the leaf has beyond the ring-3 item
("extras"), and how many of them the ring-1 items standing over that ring-3 item supply. For a word of the
line with no ring-3 item: how many of its glyphs the ring-1 items over the gap supply. The sum is taken at
every turn of the inner disc in steps of half a degree; ring 1 dealt anew is the second control.

Usage (from data/): blend.py <folder of this script>
"""

from __future__ import annotations

import sys
import random
from collections import Counter

sys.path.insert(0, sys.argv[1])
import wheel
from lines import GLYPHS

FOLD = {"p": "f"}
LINE_50 = [("pdaiin", [0]), ("oteedy", [1]), ("opchedy", [2]), ("chap", None), ("chefchy", None), ("shddy", None), ("ypches", [3]), ("cholpchd", [4, 5]), ("okedals", [6, 7])]
LINE_63 = [("pchof", None), ("sholfordaiin", [26]), ("qotar", None), ("otalor", [28]), ("fchedyr", None), ("chedy", None), ("dar", [29]), ("odair", [0]), ("ofaram", None)]


def bag(word: str) -> Counter:
    return Counter(FOLD.get(g, g) for g in GLYPHS.findall(word) if not g.isdigit())


def spans(line) -> list[tuple[str, float, float, Counter]]:
    """
    For every word of the line: the arc of ring 3 it belongs to (its item, or the gap between its neighbours'
    items) and the glyphs the ring-3 item does not give.
    """
    out = []
    for n, (word, items) in enumerate(line):
        if items:
            start, end = wheel.RING3[items[0]]["start"], wheel.RING3[items[-1]]["end"]
            given = Counter()
            for i in items:
                given += bag(wheel.RING3[i]["text"])
            extras = bag(word) - given
        else:
            before = next((line[k][1] for k in range(n - 1, -1, -1) if line[k][1]), None)
            after = next((line[k][1] for k in range(n + 1, len(line)) if line[k][1]), None)
            start = wheel.RING3[before[-1]]["end"] if before else wheel.RING3[after[0]]["start"] - 12.0
            end = wheel.RING3[after[0]]["start"] if after else wheel.RING3[before[-1]]["end"] + 12.0
            extras = bag(word)
        out.append((word, start, end, extras))
    return out


def supplied(line_spans, ring1, turn: float, show: bool = False) -> int:
    total = 0
    for word, start, end, extras in line_spans:
        over = wheel.over_span(ring1, start + turn - 1.0, end + turn + 1.0)
        have = Counter()
        for item in over:
            have += bag(item["text"])
        got = sum((extras & have).values())
        total += got
        if show:
            print(f"    {word:13s} extras {' '.join(sorted(extras.elements())):22s} ring 1 over it: {' '.join(('[' + i['text'] + ']') if i['kind'] == 'mark' else i['text'] for i in over):28s} supplies {got} of {sum(extras.values())}")
    return total


def dealt(rng: random.Random) -> list[dict]:
    """
    Ring 1 with its items dealt anew among its places (marks among mark places, words among word places).
    """
    marks = [i["text"] for i in wheel.RING1 if i["kind"] == "mark"]
    words = [i["text"] for i in wheel.RING1 if i["kind"] == "word"]
    rng.shuffle(marks)
    rng.shuffle(words)
    out = []
    for item in wheel.RING1:
        out.append(dict(item, text=marks.pop() if item["kind"] == "mark" else words.pop()))
    return out


def main() -> None:
    rng = random.Random(66)
    turns = [t / 2 for t in range(720)]
    for name, line in (("f66r.50", LINE_50), ("f66r.63", LINE_63)):
        line_spans = spans(line)
        total = sum(sum(e.values()) for _, _, _, e in line_spans)
        scores = {t: supplied(line_spans, wheel.RING1, t) for t in turns}
        ranked = sorted(turns, key=lambda t: -scores[t])
        print(f"\n{name}: {total} glyphs beyond ring 3")
        print(f"  mean over all turns {sum(scores.values()) / len(turns):.1f}, best {scores[ranked[0]]} at {ranked[0]}")
        print("  top turns: " + ", ".join(f"{t}:{scores[t]}" for t in ranked[:15]))
        for turn in (156.0, 107.5, 89.0, 0.0, 22.5):
            better = sum(scores[t] >= scores[turn] for t in turns)
            print(f"  turn {turn}: supplies {scores[turn]}; {better} of {len(turns)} turns supply as much")
        again = [supplied(line_spans, dealt(rng), 156.0) for _ in range(500)]
        print(f"  ring 1 dealt anew, turn 156: mean {sum(again) / len(again):.1f}, as much as the real ring in {sum(a >= scores[156.0] for a in again) / len(again):.3f}")
        print("  at turn 156:")
        supplied(line_spans, wheel.RING1, 156.0, show=True)
        print(f"  at the best turn {ranked[0]}:")
        supplied(line_spans, wheel.RING1, ranked[0], show=True)


if __name__ == "__main__":
    main()
