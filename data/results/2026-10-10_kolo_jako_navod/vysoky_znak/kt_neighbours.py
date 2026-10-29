"""
What stands with k and what with t inside the word: the share of t among k and t by the glyph before the
sign (or "first" when the word starts with it) and by the glyph after it; the same for the wheel of f57v as we
read it (ring 3, 207 to 220 degrees, read tedar from the scan, the transliteration has kedar).

Text: lines of paragraphs that are not first lines, the first word of a line left out; forms written and
bucket; hands 1, 2, 3. Nothing merged.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import corpus
import metrics
from collections import Counter

WHEEL = {
    "ring 1": "okees okey rkedam yty otey dkals oty karody okeey qokar okal okal shkeal".split(),
    "ring 3": "otey okeeod lkeeol dkedar eeety tchor tedar otal".split(),
    "ring 4": "teodar otodal sheky oteeody".split(),
    "centre": "otodaram olkeedal otardaly okeely okear arkaldy".split(),
}
FLOOR = 40

Word = tuple[str, ...]


def main() -> None:
    for stack in ("written", "bucket"):
        for hand in ("1", "2", "3"):
            words = []
            for paragraph in corpus.paragraph_tokens(hands=hand):
                for line in paragraph[1:]:
                    found = [word for token in line for word in corpus.words_of(token, metrics.LAYERS[stack])]
                    words += found[1:]
            print(f"\n########## {stack}, hand {hand}: {len(words)} words")
            tables(words)

    print("\n########## the wheel")
    glyphs = [tuple(corpus.glyphs_of(word, False)) for ring in WHEEL.values() for word in ring]
    tables(glyphs, floor=1)
    for ring, found in WHEEL.items():
        print(f"  {ring}: " + " ".join(found))


def tables(words: list[Word], floor: int = FLOOR) -> None:
    before, after, start = Counter(), Counter(), Counter()
    for word in words:
        for place, glyph in enumerate(word):
            if glyph not in ("k", "t"):
                continue

            before["first" if place == 0 else word[place - 1], glyph] += 1
            after["last" if place + 1 == len(word) else word[place + 1], glyph] += 1
            start["".join(word[:place]) or "first", glyph] += 1
    for name, table in (("the glyph before", before), ("the glyph after", after), ("everything before it in the word", start)):
        keys = Counter()
        for (key, _), times in table.items():
            keys[key] += times
        total_t = sum(times for (_, glyph), times in table.items() if glyph == "t")
        print(f"  by {name} (share of t; overall {total_t / sum(keys.values()):.3f}):")
        print("    " + "   ".join(f"{key} {table[key, 't'] / times:.2f} ({table[key, 't']}/{times})" for key, times in keys.most_common(14) if times >= floor))


if __name__ == "__main__":
    main()
