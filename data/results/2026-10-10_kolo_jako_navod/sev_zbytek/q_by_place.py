"""
q in line text by the place in the line. Words that are nothing, o, qo or y and then a tall sign (raw words):
share of each start by the number of the word from the start of the line and from its end, for words after -y and
for all words; first line of a paragraph against the other lines; the second word of a paragraph by the end of the
first word.

Run: python3 q_by_place.py [hands]
"""

from __future__ import annotations

import sys
from collections import Counter

import seamlib as s

HANDS = sys.argv[1] if len(sys.argv) > 1 else "123"
TALL = ("k", "t", "p", "f")


def kind(word: tuple[str, ...]):
    for head in (("q", "o"), ("o",), ("y",), ()):
        if word[: len(head)] == head and len(word) > len(head) and word[len(head)] in TALL:
            return "".join(head) or "nic"
    return None


def show(name: str, found: Counter, floor: int = 25) -> None:
    total = sum(found.values())
    if total < floor:
        return
    both = found["o"] + found["qo"]
    print(f"   {name:38}" + "".join(f"{100 * found[x] / total:6.0f}" for x in ("nic", "o", "qo", "y")) + f"   {found['qo'] / both if both else 0:6.0%}  {total:5}")


def main() -> None:
    lines = [line for line in s.text_lines() if line["hand"] in HANDS]
    from_start, from_end, from_start_y, from_end_y = {}, {}, {}, {}
    first_line, other_line, second = Counter(), Counter(), {}
    first_line_y, other_line_y = Counter(), Counter()
    for line in lines:
        words = [tuple(word) for word in line["raw"]]
        for place, word in enumerate(words):
            start = kind(word)
            if start is None or place == 0:
                continue
            before = words[place - 1]
            if len(before) < 2:
                continue
            from_start.setdefault(min(place + 1, 10), Counter())[start] += 1
            from_end.setdefault(min(len(words) - place, 8), Counter())[start] += 1
            (first_line if line["line_in_paragraph"] == 0 else other_line)[start] += 1
            if before[-1] == "y":
                from_start_y.setdefault(min(place + 1, 10), Counter())[start] += 1
                from_end_y.setdefault(min(len(words) - place, 8), Counter())[start] += 1
                (first_line_y if line["line_in_paragraph"] == 0 else other_line_y)[start] += 1
            if place == 1 and line["line_in_paragraph"] == 0:
                second.setdefault("-" + before[-1], Counter())[start] += 1
    print(f"hands {HANDS}")
    print(f"   {'':38}{'nic':>6}{'o':>6}{'qo':>6}{'y':>6}   qo/(o+qo)    n")
    for name, table in (("word number from the line start, all ends", from_start), ("word number from the line start, after -y", from_start_y)):
        print(" ", name)
        for place in sorted(table):
            show(f"word {place}{'+' if place == 10 else ''}", table[place])
    for name, table in (("word number from the line end (1 = last), all ends", from_end), ("from the line end, after -y", from_end_y)):
        print(" ", name)
        for place in sorted(table):
            show(f"{place}{'+' if place == 8 else ''} from the end", table[place])
    print("  first line of a paragraph against the other lines (words inside the line)")
    show("first line, all ends", first_line)
    show("other lines, all ends", other_line)
    show("first line, after -y", first_line_y)
    show("other lines, after -y", other_line_y)
    print("  the second word of a paragraph, by the end of its first word")
    for end, found in sorted(second.items(), key=lambda item: -sum(item[1].values())):
        show(f"second word after {end}", found, floor=8)


if __name__ == "__main__":
    main()
