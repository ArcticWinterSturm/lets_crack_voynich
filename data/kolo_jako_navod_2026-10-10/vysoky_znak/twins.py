"""
How often the book writes the k form and the t form of the words of the wheel that carry a two-legged sign
(all loci, raw EVA of label_pages.read(), f57v left out), and where tedar and kedar stand.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import label_pages
from collections import Counter

WORDS = "okees okey rkedam yty otey dkals oty karody okeey qokar okal shkeal okeeod lkeeol dkedar eeety tchor tedar otal teodar otodal sheky oteeody otodaram olkeedal otardaly okeely okear arkaldy".split()


def main() -> None:
    counts = Counter()
    places = {"tedar": [], "kedar": [], "dkedar": [], "dtedar": []}
    for page in label_pages.read().values():
        if page.name == "f57v":
            continue

        for line in page.lines:
            for word in line.words:
                text = "".join(word)
                counts[text] += 1
                if text in places:
                    places[text].append(line.locus)
    print("word as on the wheel: times in the book; the same word with the other two-legged sign: times")
    for word in WORDS:
        other = word.replace("k", "#").replace("t", "k").replace("#", "t") if ("k" in word) != ("t" in word) else None
        if other is None:
            print(f"  {word:<10} {counts[word]:4}   (holds both k and t)")
            continue

        print(f"  {word:<10} {counts[word]:4}   {other:<10} {counts[other]:4}")
    for word, found in places.items():
        print(f"{word}: {', '.join(found) or 'nowhere'}")


if __name__ == "__main__":
    main()
