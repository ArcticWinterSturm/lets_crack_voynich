"""
Ring 4 read for the seam item by item.

(1) Every word of ring 4 (aiin, ar, dar, teodar, otodal, sheky, oteeody): where the end is taken from, six ways:
    before   the item before it on the ring (clockwise reading; the model)
    two      the item two before it
    cell     the item in the same cell of the quarter before (nine items back; quarters of ring 4 by count 9 9 9 8)
    after    the item after it (the ring read against the clock)
    row      the sign of the row over its first glyph, as the wheel is drawn (within TOLERANCE degrees)
    ring3    the item of ring 3 over its first glyph (the inner disc is one piece)
    Judged with the paragraph table (hands 1, 2, 3) and with the circle table: does the word carry the commonest start.
(2) The single signs of ring 4 as a chain: how many times more often than by the shares of both the first glyph
    follows that end across a word boundary in the text (lift), for neighbours clockwise, against the clock, and
    every other item; counted OFTEN and more / SELDOM and less; the same with the items of ring 4 dealt anew.

Run: python3 ring4_seam.py
"""

from __future__ import annotations

import json
import random
from collections import Counter

import seamlib as s

TOLERANCE = 2.6
OFTEN, SELDOM = 1.5, 0.67
DEALS = 3000
SEED = 20261010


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


def over(angle: float, items: list[dict]) -> dict | None:
    for item in items:
        width = (item["end"] - item["start"]) % 360
        if (angle - item["start"]) % 360 <= width:
            return item
    return None


def main() -> None:
    lines = s.text_lines()
    paragraph = s.starts_table(lines, "123")
    circle = circle_table()
    pack = s.wheel()
    ring = pack["ring4"]
    texts = [item["text"].replace("?", "") for item in ring]
    size = len(ring)
    print("ring 4:", " ".join(texts))

    print("\n(1) the words of ring 4; for each way of taking the end: the end, paragraph table, circle table")
    totals = Counter()
    for place, item in enumerate(ring):
        word = s.glyphs(texts[place])
        if item["kind"] != "word":
            continue
        width = (item["end"] - item["start"]) % 360
        first_angle = (item["start"] + width / (2 * len(word))) % 360
        row_sign = next((sign for sign in pack["row"] if abs(gap(first_angle, sign["middle"])) <= TOLERANCE), None)
        ring3_item = over(first_angle, pack["ring3"])
        ways = {
            "before": texts[place - 1],
            "two": texts[place - 2],
            "cell": texts[(place - 9) % size],
            "after": texts[(place + 1) % size],
            "row": row_sign["sign"].replace("?", "") if row_sign else None,
            "ring3": ring3_item["text"] if ring3_item else None,
        }
        start, first = s.shape(word)
        print(f"   {texts[place]:8} (start {start}, before {first}; first glyph at {first_angle:5.1f}°)")
        for name, source in ways.items():
            if source is None:
                print(f"      {name:7} -")
                continue
            last = s.glyphs(source)[-1]
            shown = []
            for table_name, table in (("paragraph", paragraph), ("circle", circle)):
                ok, share, best, total = s.fits(table, last, word)
                if ok is not None:
                    totals[name, table_name, "judged"] += 1
                    totals[name, table_name, "fits"] += ok
                shown.append(f"{table_name} {'ANO' if ok else '-- ' if ok is None else 'ne '} {share:4.0%} (top {best}, {total})")
            print(f"      {name:7} {source:8} end -{last:4} " + " | ".join(shown))
    print()
    for name in ("before", "two", "cell", "after", "row", "ring3"):
        print(f"   end from {name:7}: paragraph table {totals[name, 'paragraph', 'fits']} of {totals[name, 'paragraph', 'judged']}; circle table {totals[name, 'circle', 'fits']} of {totals[name, 'circle', 'judged']}")

    pairs = Counter()
    for before, word, _, _ in s.seam_pairs(lines, "123"):
        pairs[before[-1], word[0]] += 1
    total = sum(pairs.values())
    ends, firsts = Counter(), Counter()
    for (end, first), times in pairs.items():
        ends[end] += times
        firsts[first] += times

    def lift(end: str, first: str):
        if not ends[end] or not firsts[first] or ends[end] < 20 or firsts[first] < 20:
            return None
        return pairs[end, first] * total / (ends[end] * firsts[first])

    def chain(order: list[str], step: int) -> tuple[int, int, list[str]]:
        often = seldom = 0
        shown = []
        for place, text in enumerate(order):
            other = order[(place + step) % len(order)]
            value = lift(s.glyphs(text)[-1], s.glyphs(other)[0])
            if value is None:
                continue
            often += value >= OFTEN
            seldom += value <= SELDOM
            if value >= OFTEN or value <= SELDOM:
                shown.append(f"{text}>{other} {value:.1f}x")
        return often, seldom, shown

    print("\n(2) the items of ring 4 as a chain of seams (end of the item, first glyph of the other item)")
    rng = random.Random(SEED)
    for name, step in (("clockwise, the next item", 1), ("against the clock, the item before", -1), ("clockwise, every other item", 2), ("against the clock, every other item", -2), ("the same cell of the next quarter (9 on)", 9)):
        real = chain(texts, step)
        better = 0
        mean = 0.0
        for _ in range(DEALS):
            dealt = texts[:]
            rng.shuffle(dealt)
            got = chain(dealt, step)
            better += got[0] - got[1] >= real[0] - real[1]
            mean += got[0] - got[1]
        print(f"   {name}: strong seams {real[0]}, against {real[1]} (difference {real[0] - real[1]}); dealt anew: difference {mean / DEALS:+.2f} on average, at least the real one in {better} of {DEALS}")
        print("      " + "  ".join(real[2]))


if __name__ == "__main__":
    main()
