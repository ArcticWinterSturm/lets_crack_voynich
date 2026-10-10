"""
Is qo at the start of a line a seam across the line break, or the form of a word with nothing before it?

First words of lines (not of paragraphs) that are nothing, o, qo or y and then a tall sign: the start by the last
glyph of the last word of the line before (same paragraph). And for comparison labels: single words standing
alone (loci of kind L in the transcription, read through label_pages), the same kind of word.

Raw words. Run from data/ through uv (label_pages): see the call below.
"""

from __future__ import annotations

from collections import Counter

import seamlib as s

TALL = ("k", "t", "p", "f")


def kind(word: tuple[str, ...]):
    for head in (("q", "o"), ("o",), ("y",), ()):
        if word[: len(head)] == head and len(word) > len(head) and word[len(head)] in TALL:
            return "".join(head) or "nic"
    return None


def main() -> None:
    lines = s.text_lines()
    for hands in ("123", "1", "2", "3"):
        table: dict[str, Counter] = {}
        previous = None
        for line in lines:
            if line["hand"] not in hands or not line["raw"]:
                previous = None
                continue
            words = [tuple(word) for word in line["raw"]]
            if previous is not None and line["line_in_paragraph"] > 0 and previous["paragraph"] == line["paragraph"]:
                start = kind(words[0])
                last = tuple(previous["raw"][-1])
                if start is not None and len(last) > 1:
                    table.setdefault("-" + last[-1], Counter())[start] += 1
            previous = line
        print(f"\nhands {hands}: first word of a line, by the end of the line before")
        print(f"   {'':8}{'nic':>6}{'o':>6}{'qo':>6}{'y':>6}  qo/(o+qo)    n")
        everything = sum(table.values(), Counter())
        for end, found in [("all", everything)] + sorted(table.items(), key=lambda item: -sum(item[1].values())):
            total = sum(found.values())
            if total < 25:
                continue
            both = found["o"] + found["qo"]
            print(f"   {end:8}" + "".join(f"{100 * found[x] / total:6.0f}" for x in ("nic", "o", "qo", "y")) + f"  {found['qo'] / both if both else 0:9.0%}  {total:5}")


if __name__ == "__main__":
    main()
