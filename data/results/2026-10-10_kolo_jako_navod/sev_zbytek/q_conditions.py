"""
What decides q on top of o: among words that start with o or qo (the rest beginning with a tall sign), the share of
qo, cut by one thing at a time. Raw words (as written, no merging) so that k and t, p and f stay apart.

Run: python3 q_conditions.py 123
"""

from __future__ import annotations

import sys
from collections import Counter

import seamlib as s

HANDS = sys.argv[1] if len(sys.argv) > 1 else "123"
TALL = ("k", "t", "p", "f")


def kind(word: tuple[str, ...]) -> tuple[str, str] | None:
    """
    (start, tall sign) for a word that is nothing, o, qo or y and then a tall sign; None otherwise.
    """
    for head in (("q", "o"), ("o",), ("y",), ()):
        if word[: len(head)] == head and len(word) > len(head) and word[len(head)] in TALL:
            return "".join(head) or "nic", word[len(head)]
    return None


def table(name: str, found: dict, floor: int = 30, order=None) -> None:
    print(f"\n  {name}")
    print(f"     {'':14}{'nic':>6}{'o':>6}{'qo':>6}{'y':>6}   {'qo/(o+qo)':>10}   n")
    keys = order or sorted(found, key=lambda key: -sum(found[key].values()))
    for key in keys:
        counts = found.get(key, Counter())
        total = sum(counts.values())
        if total < floor:
            continue
        both = counts["o"] + counts["qo"]
        share = f"{counts['qo'] / both:10.0%}" if both else f"{'-':>10}"
        print(f"     {str(key):14}" + "".join(f"{100 * counts[start] / total:6.0f}" for start in ("nic", "o", "qo", "y")) + f"   {share}   {total}")


def main() -> None:
    lines = [line for line in s.text_lines() if line["hand"] in HANDS]
    by_end, by_two, by_tall, by_end_tall = {}, {}, {}, {}
    by_prev_start, by_place, by_next, by_prev_kind, by_end_prevstart = {}, {}, {}, {}, {}
    by_after_tall = {}
    for line in lines:
        words = [tuple(word) for word in line["raw"]]
        for place, word in enumerate(words):
            found = kind(word)
            if found is None or len(word) < 2:
                continue
            start, tall = found
            by_tall.setdefault(tall, Counter())[start] += 1
            rest = word[(0 if start == "nic" else len(start)) + 1 :]
            by_after_tall.setdefault(rest[0] if rest else "-", Counter())[start] += 1
            if place == 0:
                state = "line start" if line["line_in_paragraph"] else "paragraph start"
                by_end.setdefault(state, Counter())[start] += 1
                continue
            before = words[place - 1]
            if len(before) < 2:
                continue
            by_end.setdefault("-" + before[-1], Counter())[start] += 1
            by_two.setdefault("-" + "".join(before[-2:]), Counter())[start] += 1
            by_end_tall.setdefault(("-" + before[-1], tall), Counter())[start] += 1
            previous = kind(before)
            before_start = s.shape(s.glyphs("".join(before)))[0]
            by_prev_start.setdefault(before_start, Counter())[start] += 1
            by_prev_kind.setdefault(previous[0] + "+tall" if previous else "other", Counter())[start] += 1
            if before[-1] == "y":
                by_end_prevstart.setdefault(("-y", previous[0] + "+tall" if previous else "other"), Counter())[start] += 1
                where = "last" if place == len(words) - 1 else "second" if place == 1 else "middle"
                by_place.setdefault(("-y", where), Counter())[start] += 1
            if place + 1 < len(words):
                after = kind(words[place + 1])
                if before[-1] == "y":
                    by_next.setdefault(("-y", "next " + (after[0] + "+tall" if after else "other")), Counter())[start] += 1

    print(f"hands {HANDS}, words as written: nothing, o, qo or y and then a tall sign (share in %)")
    table("by the end of the word before (and the first word of a line)", by_end)
    table("by the tall sign", by_tall, order=TALL)
    table("by the end before and the tall sign", by_end_tall, floor=40)
    table("by the last two glyphs of the word before", by_two, floor=60)
    table("by the glyph after the tall sign", by_after_tall, floor=60)
    table("by the start of the word before", by_prev_start)
    table("by the kind of the word before", by_prev_kind)
    table("after -y, by the kind of the word before", by_end_prevstart)
    table("after -y, by the place in the line", by_place)
    table("after -y, by the kind of the word after", by_next)


if __name__ == "__main__":
    main()
