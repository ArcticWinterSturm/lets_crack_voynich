"""
Reading N: a word of the rings that follows a WORD (no mark group before it) is written in the form the text gives
a word with nothing before it, the first word of a line; a word that follows a mark group is written in the form
after that end (the model reading A).

Line-start table: first words of lines of paragraph text that do not open a paragraph, as written (the extra sign
of the line start is kept), free variants merged; the start of the word by the first glyph of its rest.
For every word of rings 1, 3, 4: the start it has, the commonest start of the seam place (end of the item before)
and the commonest start of the line-start place.

Run: python3 neutral_form.py [hands]
"""

from __future__ import annotations

import sys
from collections import Counter

import seamlib as s

HANDS = sys.argv[1] if len(sys.argv) > 1 else "123"
RING1 = "[v] saly soeos [vs ar] okees [o d] soefchees [l m] sos okey defo [f o] rkedam [sh] ofol sar ddal yty [s y] daiir otey dshdy dkals oty pchchy [a r] opaiin dal karody [v r] okeey daram qokar okal okal [d o l] shkeal dydas [o k] sher saiin"
RING3 = "daiin otey ofchey shes [o d] okeeod [l o] lkeeol dkedar [yf] aros [s y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]"
RING4 = "[o] [v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] ar [o] [r] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l]"


def flat(written: str) -> list[tuple[str, bool]]:
    items, inside = [], False
    for token in written.replace("[", " [ ").replace("]", " ] ").split():
        if token in "[]":
            inside = token == "["
            continue
        items.append((token, inside))
    return items


def main() -> None:
    lines = s.text_lines()
    seam = s.starts_table(lines, HANDS)
    line_start: dict[str, Counter] = {}
    paragraph_start: dict[str, Counter] = {}
    for line in lines:
        if line["hand"] not in HANDS or not line["raw"]:
            continue
        word = s.glyphs("".join(line["raw"][0]))
        if len(word) < 2:
            continue
        start, first = s.shape(word)
        (line_start if line["line_in_paragraph"] else paragraph_start).setdefault(first, Counter())[start] += 1

    print(f"hands {HANDS}: the first word of a line (not of a paragraph), the start by the first glyph of the rest")
    for first, found in sorted(line_start.items(), key=lambda item: -sum(item[1].values()))[:14]:
        print(f"   before {first:4} ({sum(found.values()):4}): {s.top(found, 6)}")
    print("the first word of a paragraph")
    for first, found in sorted(paragraph_start.items(), key=lambda item: -sum(item[1].values()))[:8]:
        print(f"   before {first:4} ({sum(found.values()):4}): {s.top(found, 6)}")

    totals = Counter()
    for ring, written in (("1", RING1), ("3", RING3), ("4", RING4)):
        items = flat(written)
        print(f"\nring {ring}")
        for place, (word, is_mark) in enumerate(items):
            glyphs = s.glyphs(word)
            if is_mark or len(glyphs) < 2:
                continue
            before, before_mark = items[place - 1]
            start, first = s.shape(glyphs)
            seam_found = seam.get((s.glyphs(before)[-1], first), Counter())
            seam_total = sum(seam_found.values())
            seam_fit = None if seam_total < s.FLOOR else seam_found.most_common(1)[0][0] == start
            line_found = line_start.get(first, Counter())
            line_total = sum(line_found.values())
            line_fit = None if line_total < s.FLOOR else line_found.most_common(1)[0][0] == start
            line_share = line_found[start] / line_total if line_total else 0
            seam_share = seam_found[start] / seam_total if seam_total else 0
            kind = "mark" if before_mark else "word"
            totals[ring, kind, "seam", seam_fit] += 1
            totals[ring, kind, "line", line_fit] += 1
            totals[ring, kind, "either", bool(seam_fit) or bool(line_fit)] += 1
            mark = lambda fit: "ANO" if fit else "-- " if fit is None else "ne "
            print(f"   after {kind} {before:9} {word:10} start {start:3} before {first:3} | seam {mark(seam_fit)} {seam_share:4.0%} ({s.top(seam_found, 2)}) | line start {mark(line_fit)} {line_share:4.0%} ({s.top(line_found, 3)})")
    print()
    for ring in "134":
        for kind in ("mark", "word"):
            judged_seam = totals[ring, kind, "seam", True] + totals[ring, kind, "seam", False]
            judged_line = totals[ring, kind, "line", True] + totals[ring, kind, "line", False]
            all_ = totals[ring, kind, "either", True] + totals[ring, kind, "either", False]
            print(f"ring {ring}, word after a {kind}: seam fits {totals[ring, kind, 'seam', True]} of {judged_seam}; line-start form fits {totals[ring, kind, 'line', True]} of {judged_line}; one of the two {totals[ring, kind, 'either', True]} of {all_}")


if __name__ == "__main__":
    main()
