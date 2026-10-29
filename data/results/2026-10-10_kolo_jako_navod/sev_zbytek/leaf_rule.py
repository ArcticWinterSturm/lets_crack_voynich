"""
Leaf f66r: are the 61 words that do not carry the commonest start of their place written by a rule?

(a) the exceptions by line, by the sign before the line, by the column word of the block, by the place in the line;
    the same count with the words of every line in shuffled order is not needed here: only where they stand.
(b) how many exceptions carry the second commonest start; how many carry the start the CIRCLE table gives.
(c) a finer table from hands 1, 2, 3 (the leaf is hand 5, so it is outside the table): for a word whose rest
    begins with a tall sign the place is (end, tall sign unmerged, kind of the glyph after the tall sign);
    how many words of the leaf carry the commonest start of that finer place.

Run: python3 leaf_rule.py
"""

from __future__ import annotations

import json
import re
from collections import Counter

import seamlib as s
import word_parts

RAW = re.compile(r"ckh|cth|cph|cfh|ch|sh|i+|.")
TALL = ("k", "t", "p", "f")


def after_kind(glyph: str) -> str:
    return "bench" if glyph in ("ch", "sh") else glyph if glyph in ("e", "a", "o", "y") else "other"


def fine_key(before: tuple[str, ...], raw_word: tuple[str, ...]):
    """
    (end, first of rest) as in the model; for a tall-first rest also the tall sign as written and what follows it.
    """
    merged = s.glyphs("".join(raw_word))
    start, core, ending = word_parts.split(merged)
    rest = core + ending
    start_name = "".join(start) or "nic"
    first = rest[0] if rest else "-"
    raw_rest = raw_word[len(start) :]
    if raw_rest and raw_rest[0] in TALL:
        return start_name, (before[-1], raw_rest[0], after_kind(raw_rest[1]) if len(raw_rest) > 1 else "-")
    return start_name, (before[-1], first)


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


def main() -> None:
    lines = s.text_lines()
    base = s.starts_table(lines, "123")
    circle = circle_table()
    fine: dict[tuple, Counter] = {}
    for line in lines:
        if line["hand"] not in "123":
            continue
        raw = [tuple(RAW.findall("".join(word))) for word in line["raw"]]
        for before, word in zip(raw, raw[1:]):
            if len(before) < 2 or len(word) < 2:
                continue
            start, key = fine_key(s.glyphs("".join(before)), word)
            fine.setdefault(key, Counter())[start] += 1

    pack = s.wheel()
    sign_of, block_of = {}, {}
    for block in pack["leaf_project"]:
        for line in block["lines"]:
            sign_of[line["locus"]] = line["sign"]
            block_of[line["locus"]] = block["column_word"]

    by_line, by_sign, by_block, by_place = {}, {}, {}, {}
    second = ring_like = judged = fits = fine_fits = fine_judged = 0
    fixed, broken = [], []
    exceptions = 0
    for line in lines:
        if line["page"] != "f66r":
            continue
        locus = line["locus"] if str(line["locus"]).startswith("f") else f"f66r.{line['locus']}"
        raw = [tuple(RAW.findall("".join(word))) for word in line["raw"]]
        for place in range(1, len(raw)):
            before_raw, word_raw = raw[place - 1], raw[place]
            before, word = s.glyphs("".join(before_raw)), s.glyphs("".join(word_raw))
            if len(before) < 2 or len(word) < 2:
                continue
            ok, share, best, total = s.fits(base, before[-1], word)
            if ok is None:
                continue
            judged += 1
            fits += ok
            start, first = s.shape(word)
            where = "second" if place == 1 else "last" if place == len(raw) - 1 else "middle"
            for table, key in ((by_line, locus), (by_sign, sign_of.get(locus, "?")), (by_block, block_of.get(locus, "?")), (by_place, where)):
                table.setdefault(key, [0, 0])
                table[key][0] += 1
                table[key][1] += not ok
            found = base[(before[-1], first)]
            if not ok:
                exceptions += 1
                ranked = [name for name, _ in found.most_common()]
                second += len(ranked) > 1 and ranked[1] == start
                circle_fit = s.fits(circle, before[-1], word)
                ring_like += bool(circle_fit[0])
            fine_start, key = fine_key(before, word_raw)
            cell = fine.get(key, Counter())
            if sum(cell.values()) >= s.FLOOR:
                fine_ok = cell.most_common(1)[0][0] == fine_start
            else:
                fine_ok = ok
            fine_judged += 1
            fine_fits += fine_ok
            if fine_ok and not ok:
                fixed.append(f"{locus} {''.join(before_raw)} {''.join(word_raw)} {key} top {cell.most_common(2)}")
            if ok and not fine_ok:
                broken.append(f"{locus} {''.join(before_raw)} {''.join(word_raw)} {key} top {cell.most_common(2)}")

    print(f"leaf f66r, base table: {fits} of {judged}; exceptions {exceptions}: {second} carry the second commonest start, {ring_like} carry the start the circle table gives")
    print(f"finer table (tall sign unmerged, glyph after it): {fine_fits} of {fine_judged}; fixed {len(fixed)}, broken {len(broken)}")
    for row in fixed:
        print("   fixed  ", row)
    for row in broken:
        print("   broken ", row)
    for name, table in (("by the place in the line", by_place), ("by the sign before the line", by_sign), ("by the column word of the block", by_block), ("by line", by_line)):
        print(f"\n{name}: words judged, exceptions")
        for key, (words, bad) in sorted(table.items(), key=lambda item: str(item[0])):
            print(f"   {str(key):10} {words:3} {bad:3}  {bad / words:4.0%}  {'#' * bad}")


if __name__ == "__main__":
    main()
