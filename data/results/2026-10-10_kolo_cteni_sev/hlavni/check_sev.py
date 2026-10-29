"""
Checks of what the readers of the run kolo-cteni-sev say about the wheel of f57v and about the lines that
write its text again, done on the project's reading of the wheel and on the transliteration.

A  rings 1 and 3 item by item with the sign of the row that stands on the same ray
B  the words of rings 1 and 3 with two or three e: does a mark stand right before them
C  the signs 170, 171 and 169v of every copy of the row with the items of rings 1 and 3 on their ray
D  every dairal of the book with its line, and the lines the readers name
E  words ending in d: their share, and whether o or qo stands before a tall sign after them

An item of a ring counts as a word when it has three glyphs or more and is no numbered sign; aiin is a word by
that rule. The text is the raw transliteration (label_pages), every locus for D, paragraph text for E; nothing
is merged. Counts only, no null.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file> > check_sev_run.txt
"""

from __future__ import annotations

import label_pages
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from lines import GLYPHS
from collections import Counter

RINGS = ("prstenec1", "prstenec3")
COPY = 17
ASKED = ("170", "171", "169v")
NAMED = ("f66r.50", "f66r.51", "f66r.58", "f66r.68", "f86v5.7", "f86v6.36", "f86v6.40", "f86v6.42", "f67v1.27", "f115v.39", "f107v.14", "f107r.40", "f33r.4")
TALL = ("k", "t")
HANDS = ("1", "2", "3", "5")


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    row = wheel.standing(virtual.ROW)
    print("row of signs as drawn: " + " ".join(f"{item.text}@{item.middle:.1f}" for item in row))
    rings = {name: wheel.standing(name) for name in RINGS}
    for name, items in rings.items():
        print(f"\nA  {name}, {len(items)} items")
        for place, item in enumerate(items):
            under = nearest(row, item.middle)
            print(f"  {place + 1:2} {item.text:10} {item.start:6.1f} to {item.end:6.1f}  {'word' if is_word(item.text) else 'mark'}  row: {row[under].text} (place {under % COPY + 1} of copy {under // COPY + 1})")

    print("\nB  words with two or three e")
    after = Counter()
    for name, items in rings.items():
        for place, item in enumerate(items):
            if not is_word(item.text):
                continue

            before = items[place - 1]
            kind = "after a word" if is_word(before.text) else "after a mark"
            long_run = "ee" in item.text
            after[kind, long_run] += 1
            if long_run:
                print(f"  {name} {item.text}: {kind} ({before.text})")
    for kind in ("after a mark", "after a word"):
        print(f"  {kind}: {after[kind, True]} of {after[kind, True] + after[kind, False]} words have two or three e")

    print("\nC  what stands on the ray of a sign of the row")
    for under, sign in enumerate(row):
        if sign.text not in ASKED:
            continue

        found = []
        for name, items in rings.items():
            at = nearest(items, sign.middle)
            found.append(f"{name}: {items[at - 1].text} | [{items[at].text}] | {items[(at + 1) % len(items)].text}")
        print(f"  copy {under // COPY + 1}, {sign.text:5} at {sign.middle:6.1f}   " + "   ".join(found))

    pages = label_pages.read()
    print("\nD  dairal and the named lines")
    for page in pages.values():
        for line in page.lines:
            words = ["".join(word) for word in line.words]
            if "dairal" in words or line.locus in NAMED:
                print(f"  {line.locus:10} {line.kind:4} hand {page.hand}: {' '.join(words)}")

    print("\nE  after a word ending in d (paragraph text, raw)")
    follows: dict[str, Counter] = {hand: Counter() for hand in HANDS + ("all",)}
    ends = Counter()
    lines_with = lines_all = 0
    for page in pages.values():
        for line in page.lines:
            if not line.kind.startswith("P"):
                continue

            lines_all += 1
            has = False
            for word in line.words:
                if len(word) > 1:
                    ends["all", word[-1] == "d"] += 1
                    ends[page.name, word[-1] == "d"] += 1
            for before, word in zip(line.words, line.words[1:]):
                if len(before) < 2 or before[-1] != "d" or len(word) < 2:
                    continue

                kind = dress(word)
                has = has or kind == "o + tall sign"
                follows["all"][kind] += 1
                if page.hand in HANDS:
                    follows[page.hand][kind] += 1
            lines_with += has
    for hand, found in follows.items():
        print(f"  hand {hand}: " + ", ".join(f"{kind} {times}" for kind, times in found.most_common()))
    for where in ("all", "f66r"):
        print(f"  words ending in d, {where}: {ends[where, True]} of {ends[where, True] + ends[where, False]} = {ends[where, True] / (ends[where, True] + ends[where, False]):.1%}")
    print(f"  lines with a word ending in d followed by o + tall sign: {lines_with} of {lines_all}")


def is_word(text: str) -> bool:
    return len(GLYPHS.findall(text)) >= 3 and not text[0].isdigit()


def nearest(items: list[virtual.Standing], angle: float) -> int:
    covering = [place for place, item in enumerate(items) if item.covers(angle)]
    if covering:
        return covering[0]

    return min(range(len(items)), key=lambda place: virtual.apart(items[place].middle, angle))


def dress(word: tuple[str, ...]) -> str:
    if word[0] == "o" and word[1] in TALL:
        return "o + tall sign"
    if word[:2] == ("q", "o") and len(word) > 2 and word[2] in TALL:
        return "qo + tall sign"
    if word[0] in TALL:
        return "tall sign bare"
    return "other"


if __name__ == "__main__":
    main()
