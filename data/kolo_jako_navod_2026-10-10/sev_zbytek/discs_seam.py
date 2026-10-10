"""
The seam through the two discs: an item of the inner disc (a sign of ring 4, or a mark of ring 3) is the END of what
stands already; the word of ring 1 on the outer disc whose first glyph stands on its ray is what is written after it.
The inner disc is turned by every half degree; for every position: how many such pairs there are and how many carry
the commonest start of the text (paragraph table of the model; the circle table beside it).

Shown: the position of today's find (107.8 degrees: y of ring 4 under o of the row and o under y) pair by pair,
the drawn position, and the spread over all positions.

Run: python3 discs_seam.py
"""

from __future__ import annotations

import json
from collections import Counter

import seamlib as s

TOLERANCE = 2.6
STEP = 0.5
AS_END = {"aiin": "n", "ar": "r", "r?": "r"}


def circle_table() -> dict:
    loci = json.loads((s.HERE / "loci_cache.json").read_text())
    starts: dict[tuple[str, str], Counter] = {}
    for row in loci:
        if row["kind"][0] not in "CR" or row["page"] == "f57v":
            continue
        words = [s.glyphs(word) for word in row["words"] if "?" not in word]
        for before, word in zip(words, words[1:]):
            if len(before) > 1 and len(word) > 1:
                start, first = s.shape(word)
                starts.setdefault((before[-1], first), Counter())[start] += 1
    return starts


def gap(one: float, other: float) -> float:
    return (one - other + 180) % 360 - 180


def middle(item: dict) -> float:
    return (item["start"] + ((item["end"] - item["start"]) % 360) / 2) % 360


def first_glyph(item: dict) -> float:
    width = (item["end"] - item["start"]) % 360
    return (item["start"] + width / (2 * len(s.glyphs(item["text"], merged=False)))) % 360


def main() -> None:
    lines = s.text_lines()
    paragraph = s.starts_table(lines, "123")
    circle = circle_table()
    pack = s.wheel()
    outer = [(item, first_glyph(item)) for item in pack["ring1"] if item["kind"] == "word" and len(s.glyphs(item["text"])) > 1]
    row = pack["row"]
    for name in ("ring4", "ring3"):
        inner = []
        for place, item in enumerate(pack[name]):
            text = item["text"]
            if item["kind"] == "mark" or text in AS_END:
                end = AS_END.get(text, s.glyphs(text.replace("?", ""))[-1])
                if end.isdigit() or end in ("x", "c", "v"):
                    continue
                if name == "ring3" and place + 1 < len(pack[name]) and pack[name][place + 1]["kind"] == "mark":
                    continue
                inner.append((item, end))

        def count(turn: float, show: bool):
            fits = judged = circle_fits = circle_judged = 0
            for item, end in inner:
                where = (middle(item) + turn) % 360
                for word, angle in outer:
                    if abs(gap(angle, where)) > TOLERANCE:
                        continue
                    glyphs = s.glyphs(word["text"])
                    ok, share, best, total = s.fits(paragraph, end, glyphs)
                    circle_ok = s.fits(circle, end, glyphs)
                    if ok is not None:
                        judged += 1
                        fits += ok
                    if circle_ok[0] is not None:
                        circle_judged += 1
                        circle_fits += circle_ok[0]
                    if show:
                        above = next((sign["sign"] for sign in row if abs(gap(sign["middle"], where)) <= TOLERANCE), "-")
                        print(f"      {name} {item['text']:5} (end -{end}) at {where:6.1f}°, row above: {above:5} ring 1: {word['text']:10} paragraph {'ANO' if ok else '-- ' if ok is None else 'ne '} {share:4.0%} (top {best}, {total}) | circle {'ANO' if circle_ok[0] else '-- ' if circle_ok[0] is None else 'ne '} {circle_ok[1]:4.0%} (top {circle_ok[2]}, {circle_ok[3]})")
            return fits, judged, circle_fits, circle_judged

        print(f"\n{name} as the ends, ring 1 as what follows")
        for turn, told in ((0.0, "as drawn"), (107.8, "inner disc turned 107.8° (y under o and o under y)")):
            print(f"   {told}")
            got = count(turn, True)
            print(f"      paragraph table {got[0]} of {got[1]}; circle table {got[2]} of {got[3]}")
        spread = Counter()
        rows = []
        steps = int(360 / STEP)
        for step in range(steps):
            turn = step * STEP
            got = count(turn, False)
            rows.append((got[0] - (got[1] - got[0]), got[0], got[1], turn))
            spread[got[0] - (got[1] - got[0])] += 1
        rows.sort(reverse=True)
        print(f"   over {steps} positions, fits minus misfits (paragraph table): spread {sorted(spread.items())}")
        print("   best positions:", [(f"{turn:.1f}°", f"{fits} of {judged}") for _, fits, judged, turn in rows[:8]])
        at = count(107.8, False)
        value = at[0] - (at[1] - at[0])
        print(f"   107.8°: {at[0]} of {at[1]}; positions with at least this difference: {sum(times for difference, times in spread.items() if difference >= value)} of {steps}")


if __name__ == "__main__":
    main()
