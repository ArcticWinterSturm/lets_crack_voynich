"""
Opponent's count for candidate 2: how many e stand right after a tall sign in the words of the book
(paragraph text, as transliterated). The steps of the candidate end on the ninth place after two e; a third
e would carry k past it. Also: where the e of the book stand at all (after a tall sign, after a bench,
elsewhere), since the candidate gives a meaning only to the first.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
from lines import GLYPHS
from pathlib import Path
from q_marker import read_lines
from collections import Counter

TALL = ("k", "t", "p", "f")
BENCH = ("ch", "sh", "ckh", "cth", "cph", "cfh")


def main() -> None:
    after: dict[str, Counter] = {sign: Counter() for sign in TALL}
    examples: dict[str, Counter] = {sign: Counter() for sign in TALL}
    where = Counter()
    words = with_tall = 0
    for line in read_lines(Path("ZL3b-n.txt")):
        if not line.locus_type.startswith("P"):
            continue

        for word in line.words:
            word = word.replace(",", "")
            if not word or "?" in word:
                continue

            found = GLYPHS.findall(word)
            words += 1
            with_tall += any(glyph in TALL for glyph in found)
            for index, glyph in enumerate(found):
                if glyph in TALL:
                    run = 0
                    while index + 1 + run < len(found) and found[index + 1 + run] == "e":
                        run += 1
                    after[glyph][min(run, 4)] += 1
                    if run >= 3:
                        examples[glyph][word] += 1
                if glyph == "e" and (index == 0 or found[index - 1] != "e"):
                    before = found[index - 1] if index else "^"
                    where["after a tall sign" if before in TALL else "after a bench" if before in BENCH else "elsewhere"] += 1
    print(f"words: {words}; with a tall sign (k, t, p, f): {with_tall}")
    for sign in TALL:
        print(f"  {sign}: followed by 0, 1, 2, 3, 4+ e: " + " ".join(str(after[sign][run]) for run in range(5)) + "   three or more: " + " ".join(f"{word} {count}" for word, count in examples[sign].most_common(6)))
    print("runs of e by what stands before them: " + "  ".join(f"{name} {count}" for name, count in where.most_common()))


if __name__ == "__main__":
    main()
