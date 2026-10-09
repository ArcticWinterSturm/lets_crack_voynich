"""
Two small checks of the opponent on the dead variants of the direction "latina".

  1  "the book knows k of n words of the output" (variants 1 and 4): the finder's set of known words holds the
     words of the wheel itself, because f57v is in the transliteration. The same count with f57v left out.
  2  the column of f66r: in how many of the fifteen words the last glyph of the word is one of the signs beside
     it, and the same with the groups of signs dealt anew among the words (forty deals).

Run from data/ with PYTHONPATH=../scripts:<this folder>:<the finder's folder> and PYTHONDONTWRITEBYTECODE=1
"""

from __future__ import annotations

import random
import latlib
import op_varianty
import v1_slabikar
import v4_telo_konec
from pathlib import Path
from lines import GLYPHS
from q_marker import read_lines

LINE_SIGNS = ("y", "d", "s")
DEALS = 40
SEED = 20261009


def main() -> None:
    lines = read_lines(Path("ZL3b-n.txt"))
    known = {word.replace(",", "") for line in lines for word in line.words}
    elsewhere = {word.replace(",", "") for line in lines if line.page != "f57v" for word in line.words}
    print(f"## 1 known words: {len(known)} with f57v, {len(elsewhere)} without it")

    home = latlib.new_wheel()
    static = latlib.table(home)
    words = latlib.herbal_paragraph()
    chunks = [words[at : at + 10] for at in range(0, len(words), 10)]
    fourth = [word for number, chunk in enumerate(chunks) for word in v4_telo_konec.told(home, static, chunk, LINE_SIGNS[number % 3], quiet=True)[0]]
    third = [(static[v1_slabikar.QUARTER[vowel], latlib.CONSONANTS.index(consonant) + 1][latlib.THIRD] or latlib.Under("·", False)).text for word in words for consonant, vowel, _ in latlib.syllables(word)]
    for title, output in (("variant 4, body and end", fourth), ("variant 1, ring 3 alone", third)):
        kinds = set(output)
        longer = {word for word in kinds if len(GLYPHS.findall(word)) >= 3}
        print(f"  {title}: {len(output)} words, {len(kinds)} different; the book knows {len(kinds & known)} with f57v and {len(kinds & elsewhere)} without it; of those of three signs and more {len(longer & known)} and {len(longer & elsewhere)} of {len(longer)}")
        print("    known only from the wheel itself: " + (" ".join(sorted((kinds & known) - elsewhere)) or "none"))

    print()
    print("## 2 the column of f66r: the last glyph of the word among the signs beside it")
    column = op_varianty.COLUMN
    groups = [op_varianty.COLUMN_SIGNS[word] for word in column]

    def hits(dealt: list[tuple[str, ...]]) -> list[str]:
        return [word for word, signs in zip(column, dealt) if GLYPHS.findall(word)[-1] in signs]

    print(f"  as the leaf stands: {len(hits(groups))} of {len(column)}: {' '.join(hits(groups))}")
    rng = random.Random(SEED)
    counts = []
    for _ in range(DEALS):
        dealt = groups[:]
        rng.shuffle(dealt)
        counts.append(len(hits(dealt)))
    counts.sort()
    print(f"  the groups of signs dealt anew among the words, {DEALS} deals: the middle deal {counts[DEALS // 2]}, the lowest {counts[0]}, the highest {counts[-1]}; as many as the leaf or more on {sum(count >= len(hits(groups)) for count in counts)}")


if __name__ == "__main__":
    main()
