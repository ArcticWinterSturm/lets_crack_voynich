from __future__ import annotations
import re
from collections import Counter
import label_pages

GLYPHS = re.compile(r"ckh|cth|cph|cfh|ch|sh|i+|.")
TALL = ("k", "t", "p", "f")

def kind(word):
    for head in (("q", "o"), ("o",), ("y",), ()):
        if word[: len(head)] == head and len(word) > len(head) and word[len(head)] in TALL:
            return "".join(head) or "nic"
    return None

pages = label_pages.read()
found = {}
for name, page in pages.items():
    for line in page.lines:
        words = [tuple(GLYPHS.findall("".join(word))) for word in line.words]
        if not words:
            continue
        group = "label, first word" if line.kind.startswith("L") else "circle/ray, first word" if line.kind[0] in "CR" else None
        if group and kind(words[0]):
            found.setdefault(group, Counter())[kind(words[0])] += 1
        if line.kind[0] in "CR":
            for before, word in zip(words, words[1:]):
                if kind(word) and len(before) > 1:
                    found.setdefault("circle/ray, after -" + before[-1], Counter())[kind(word)] += 1
for group, counts in sorted(found.items(), key=lambda item: -sum(item[1].values())):
    total = sum(counts.values())
    if total < 20:
        continue
    both = counts["o"] + counts["qo"]
    print(f"{group:28}" + "".join(f"{x} {100 * counts[x] / total:3.0f}%  " for x in ("nic", "o", "qo", "y")) + f" qo/(o+qo) {counts['qo'] / both if both else 0:.0%}  n {total}")
