"""
Is the missing q of circular text a matter of the kind of text or of the hand?

Words that are nothing, o, qo or y and then a tall sign (raw words, no merging), counted apart for: paragraph text
by hand; circles and rays by hand and by section of the page; labels by section; f57v itself. For words inside a
line or ring the count is also given after -y alone, the place where paragraph text writes qo most.

Run: python3 q_by_kind.py
"""

from __future__ import annotations

import json
import re
from collections import Counter

import seamlib as s

GLYPHS = re.compile(r"ckh|cth|cph|cfh|ch|sh|i+|.")
TALL = ("k", "t", "p", "f")


def kind(word: tuple[str, ...]):
    for head in (("q", "o"), ("o",), ("y",), ()):
        if word[: len(head)] == head and len(word) > len(head) and word[len(head)] in TALL:
            return "".join(head) or "nic"
    return None


def show(name: str, found: Counter) -> None:
    total = sum(found.values())
    if total < 15:
        return
    both = found["o"] + found["qo"]
    print(f"   {name:46}" + "".join(f"{100 * found[x] / total:6.0f}" for x in ("nic", "o", "qo", "y")) + f"   {found['qo'] / both if both else 0:6.0%}  {total:5}")


def main() -> None:
    loci = json.loads((s.HERE / "loci_cache.json").read_text())
    groups: dict[str, Counter] = {}
    for row in loci:
        letter = row["kind"][0]
        words = [tuple(GLYPHS.findall(word)) for word in row["words"]]
        if letter == "P":
            name = f"paragraphs, hand {row['hand']}"
        elif letter in "CR":
            name = "f57v itself" if row["page"] == "f57v" else f"circles and rays, hand {row['hand']}, section {row['section']}"
        elif letter == "L":
            name = f"labels, section {row['section']}"
        else:
            continue
        for place, word in enumerate(words):
            start = kind(word)
            if start is None:
                continue
            if place == 0:
                groups.setdefault(name + " | first word", Counter())[start] += 1
                continue
            before = words[place - 1]
            if len(before) < 2:
                continue
            groups.setdefault(name + " | inside, any end", Counter())[start] += 1
            if before[-1] == "y":
                groups.setdefault(name + " | inside, after -y", Counter())[start] += 1
    print(f"   {'':46}{'nic':>6}{'o':>6}{'qo':>6}{'y':>6}   qo/(o+qo)    n")
    for name in sorted(groups):
        show(name, groups[name])


if __name__ == "__main__":
    main()
