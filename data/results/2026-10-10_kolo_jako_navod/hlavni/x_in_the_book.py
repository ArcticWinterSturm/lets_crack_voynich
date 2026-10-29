"""
Every x of the book outside the leaf with the wheel: where in its word it stands, what stands right before
and after it, which hand and kind of locus wrote it, and which word of the book arises when the x is taken
out or swapped for another sign (the five commonest such words, with how often the book writes them).

The text is the raw transliteration (label_pages.read(), every kind of locus, f57v left out). A look and
counts, no null. Nothing is merged.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python kolo_jako_navod_2026-10-10/hlavni/x_in_the_book.py > kolo_jako_navod_2026-10-10/hlavni/x_in_the_book_run.txt
"""

from __future__ import annotations

import label_pages
from collections import Counter

WHEEL_PAGE = "f57v"
SWAPPED = ("k", "t", "p", "f", "l", "r", "d", "s", "y", "o", "a", "e", "ch", "sh", "m", "n", "")
COMPARED = ("x", "m", "f", "p", "k", "t", "v", "g")
SHOWN = 5


def main() -> None:
    pages = [page for page in label_pages.read().values() if page.name != WHEEL_PAGE]
    written = Counter("".join(word) for page in pages for line in page.lines for word in line.words)
    glyphs = Counter(glyph for page in pages for line in page.lines for word in line.words for glyph in word)
    print(f"glyphs outside {WHEEL_PAGE}: {sum(glyphs.values())}; " + ", ".join(f"{glyph} {glyphs[glyph]}" for glyph in COMPARED))

    where, before, after, hands, kinds = Counter(), Counter(), Counter(), Counter(), Counter()
    rows = []
    for page in pages:
        for line in page.lines:
            for at, word in enumerate(line.words):
                for place, glyph in enumerate(word):
                    if glyph != "x":
                        continue

                    where["alone" if len(word) == 1 else "first" if place == 0 else "last" if place == len(word) - 1 else "inside"] += 1
                    before[word[place - 1] if place else "start"] += 1
                    after[word[place + 1] if place < len(word) - 1 else "end"] += 1
                    hands[page.hand] += 1
                    kinds[line.kind[:1]] += 1
                    twins = [(swap or "nothing", written["".join(word[:place] + ((swap,) if swap else ()) + word[place + 1 :])]) for swap in SWAPPED]
                    shown = " ".join(f"{swap}:{times}" for swap, times in sorted(twins, key=lambda twin: -twin[1])[:SHOWN] if times)
                    rows.append(f"{line.locus:11} hand {page.hand} {line.kind:3} {''.join(word):14} sign {place + 1} of {len(word)}, word {at + 1} of {len(line.words)}; with x swapped: {shown or 'no word of the book'}")

    print(f"{len(rows)} x; place in the word {dict(where)}; hands {dict(hands)}; kinds of locus {dict(kinds)}")
    print("right before x: " + ", ".join(f"{glyph} {times}" for glyph, times in before.most_common()))
    print("right after x: " + ", ".join(f"{glyph} {times}" for glyph, times in after.most_common()))
    print("\n".join(rows))


if __name__ == "__main__":
    main()
