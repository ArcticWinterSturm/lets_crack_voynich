"""
Words of the text that carry d, r or l (or s) directly before a tall sign at the word start, as dkedar, dkals,
rkedam, lkeeol do on the wheel: after which end they stand, where in the line, in which hand.

Words as written (raw), no merging. Run: python3 odd_starts.py
"""

from __future__ import annotations

from collections import Counter

import seamlib as s

TALL = ("k", "t", "p", "f")


def main() -> None:
    lines = s.text_lines()
    for head in ("d", "r", "l", "s"):
        ends, places, hands, words = Counter(), Counter(), Counter(), Counter()
        shown = []
        for line in lines:
            raw = [tuple(word) for word in line["raw"]]
            for place, word in enumerate(raw):
                if len(word) > 2 and word[0] == head and word[1] in TALL:
                    before = raw[place - 1] if place else None
                    ends["line start" if before is None else "-" + before[-1]] += 1
                    places["first" if place == 0 else "last" if place == len(raw) - 1 else "inside"] += 1
                    hands[line["hand"]] += 1
                    words["".join(word)] += 1
                    shown.append(f"{line['page']}.{line['locus']}:{place + 1}/{len(raw)} {''.join(before) if before else '|'} {''.join(word)}")
        total = sum(ends.values())
        print(f"\n{head} + tall sign: {total} words; after: {ends.most_common(9)}; place: {dict(places)}; hands: {dict(hands)}")
        print("   words:", words.most_common(25))
        print("   ", "; ".join(shown[:40]))

    all_ends = Counter()
    for line in lines:
        raw = [tuple(word) for word in line["raw"]]
        for place, word in enumerate(raw):
            if place and len(word) > 1 and len(raw[place - 1]) > 1:
                all_ends["-" + raw[place - 1][-1]] += 1
    total = sum(all_ends.values())
    print("\nall words inside lines, the end of the word before:", [(end, f"{times / total:.0%}") for end, times in all_ends.most_common(8)])


if __name__ == "__main__":
    main()
