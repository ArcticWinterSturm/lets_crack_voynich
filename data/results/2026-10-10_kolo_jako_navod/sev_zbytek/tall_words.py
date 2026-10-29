"""
Every word of rings 1, 3 and 4 with a tall sign among its first three glyphs: what stands before the tall sign, the
item before the word and its last glyph, what the circle table and the paragraph table give in that place, the
quarter of the row its first glyph stands in, and how far its first glyph is from the nearest quarter cut of the
row. Then: which words the seam explains and where the others stand; dealt anew for the words standing at the cuts.

Run: python3 tall_words.py
"""

from __future__ import annotations

import json
import random
from collections import Counter

import seamlib as s

TALL = {"k", "p"}
DEALS = 20000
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


def head_of(word: tuple[str, ...]) -> str | None:
    for place, glyph in enumerate(word[:3]):
        if glyph in TALL:
            return "".join(word[:place]) or "nic"
    return None


def gap(one: float, other: float) -> float:
    return (one - other + 180) % 360 - 180


def main() -> None:
    lines = s.text_lines()
    paragraph = s.starts_table(lines, "123")
    circle = circle_table()
    pack = s.wheel()
    cuts = pack["row_quarter_starts"]

    def quarter(angle: float) -> int:
        offset = (angle - cuts[0]) % 360
        bounds = [(cut - cuts[0]) % 360 for cut in cuts] + [360]
        return next(number for number in range(4) if bounds[number] <= offset < bounds[number + 1]) + 1

    rows = []
    for name in ("ring1", "ring3", "ring4"):
        items = pack[name]
        for place, item in enumerate(items):
            if item["kind"] != "word":
                continue
            word = s.glyphs(item["text"])
            head = head_of(word)
            if head is None:
                continue
            before = items[place - 1]
            last = s.glyphs(before["text"].replace("?", ""))[-1]
            width = (item["end"] - item["start"]) % 360
            first_angle = (item["start"] + width / (2 * len(word))) % 360
            nearest = min(cuts, key=lambda cut: abs(gap(first_angle, cut)))
            circle_fit = s.fits(circle, last, word)
            paragraph_fit = s.fits(paragraph, last, word)
            rows.append((name, item["text"], head, before["text"], last, circle_fit, paragraph_fit, quarter(first_angle), first_angle, gap(first_angle, nearest), nearest, item))
    print("ring   word       before-tall  item before (end)   circle table           paragraph table        quarter  first glyph  from the nearest cut")
    for name, text, head, before, last, circle_fit, paragraph_fit, q, angle, distance, nearest, _ in rows:
        show = lambda fit: f"{'ANO' if fit[0] else '-- ' if fit[0] is None else 'ne '} top {fit[2]:3} ({fit[3]:4})"
        print(f"{name}  {text:10} {head:5}        {before:9} -{last:3}   {show(circle_fit):22} {show(paragraph_fit):22}  Q{q}     {angle:6.1f}°     {distance:+5.1f}° of {nearest:5.1f}°")

    plain = [row for row in rows if row[2] == "o"]
    other = [row for row in rows if row[2] != "o"]
    print(f"\nwords with o before the tall sign: {len(plain)}; circle table fits {sum(bool(row[5][0]) for row in plain)} of {sum(row[5][0] is not None for row in plain)}; paragraph table fits {sum(bool(row[6][0]) for row in plain)} of {sum(row[6][0] is not None for row in plain)}")
    print(f"words with something else before the tall sign: {len(other)}: " + ", ".join(f"{row[1]} ({row[2]})" for row in other))
    print(f"   circle table fits {sum(bool(row[5][0]) for row in other)} of {sum(row[5][0] is not None for row in other)}; paragraph table fits {sum(bool(row[6][0]) for row in other)} of {sum(row[6][0] is not None for row in other)}")

    odd = {"d", "r", "l", "qo"}
    inner = cuts[1:]
    rng = random.Random(SEED)
    for name in ("ring1", "ring3"):
        items = pack[name]
        words = [item for item in items if item["kind"] == "word" and len(s.glyphs(item["text"])) > 1]
        firsts = []
        for cut in inner:
            after = min(words, key=lambda item: (item["start"] - (cut - 1.5)) % 360)
            firsts.append(after)
        marked = [item["text"] for item in words if head_of(s.glyphs(item["text"])) in odd]
        at_cut = [item["text"] for item in firsts]
        real = sum(head_of(s.glyphs(text)) in odd for text in at_cut)
        hits = 0
        slots = [words.index(item) for item in firsts]
        texts = [item["text"] for item in words]
        for _ in range(DEALS):
            dealt = texts[:]
            rng.shuffle(dealt)
            hits += sum(head_of(s.glyphs(dealt[slot])) in odd for slot in slots) >= real
        print(f"\n{name}: the first word standing at each of the three inner cuts of the row ({', '.join(f'{cut:.1f}°' for cut in inner)}): {at_cut}")
        print(f"   words of this ring with d, r, l or qo before a tall sign: {marked}; {real} of the three cut words are such words; words dealt anew over the word places: at least {real} in {hits} of {DEALS}")


if __name__ == "__main__":
    main()
