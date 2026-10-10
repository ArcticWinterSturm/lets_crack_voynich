"""
Leaf f66r word by word: for every word that follows a word inside a line, the end before it, the first glyph of its
rest, the start written and the commonest start of the text in that place (the model table, hands 1, 2, 3, bucket
form, merged). Exceptions listed with the sign before the line and the column word of the block (project blocks).

Run: python3 leaf_exceptions.py
"""

from __future__ import annotations

from collections import Counter

import seamlib as s


def main() -> None:
    lines = s.text_lines()
    starts = s.starts_table(lines, "123")
    pack = s.wheel()
    sign_of, block_of = {}, {}
    for block in pack["leaf_project"]:
        for line in block["lines"]:
            sign_of[line["locus"]] = line["sign"]
            block_of[line["locus"]] = block["column_word"]

    fits = judged = 0
    by_kind = Counter()
    rows = []
    for line in lines:
        if line["page"] != "f66r":
            continue
        locus = f"{line['page']}.{line['locus']}" if not str(line["locus"]).startswith("f") else line["locus"]
        words = [s.glyphs("".join(word)) for word in line["raw"]]
        for place in range(1, len(words)):
            before, word = words[place - 1], words[place]
            if len(before) < 2 or len(word) < 2:
                continue
            ok, share, best, total = s.fits(starts, before[-1], word)
            if ok is None:
                continue
            judged += 1
            fits += ok
            start, first = s.shape(word)
            found = starts[(before[-1], first)]
            rows.append((locus, sign_of.get(locus, "?"), block_of.get(locus, "?"), place + 1, len(words), "".join(before), "".join(word), before[-1], first, start, best, share, s.top(found, 4), total, line["line_in_paragraph"]))
            if not ok:
                by_kind[(best, start)] += 1
    print(f"leaf f66r: {fits} of {judged} words inside lines carry the commonest start of their place; exceptions {judged - fits}")
    print("exceptions by (expected, written):", sorted(by_kind.items(), key=lambda item: -item[1]))
    print()
    print("locus    sign block   place  before       word         after  bef  written expected share  text")
    for row in rows:
        locus, sign, block, place, length, before, word, last, first, start, best, share, shown, total, in_paragraph = row
        flag = "   " if start == best else "EXC"
        print(f"{locus:9}{sign:4} {block:7} {place:2}/{length:<2}  {before:12} {word:12} -{last:3}  {first:3}  {start:4}   {best:4}    {share:4.0%}  {flag} {shown} ({total})")


if __name__ == "__main__":
    main()
