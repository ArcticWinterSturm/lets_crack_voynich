"""
Where along a ring of text the words with p or f stand: by the place of the word from the start of the ring
(circles of the book with 15 words and more, f57v left out), and the rings of the wheel f57v by their items.
Raw EVA. Run from data/ with PYTHONPATH=../scripts.
"""

from __future__ import annotations

import json
import label_pages
from pathlib import Path
from collections import Counter

PACK = Path(__file__).resolve().parents[2] / "isolog" / "pack.json"


def main() -> None:
    pages = label_pages.read()
    by_place, by_tenth = Counter(), Counter()
    words_place, words_tenth = Counter(), Counter()
    print("circles with p or f, the places of those words (place/length):")
    for name, page in pages.items():
        if name == "f57v":
            continue
        for line in page.lines:
            if not line.kind.startswith("C") or len(line.words) < 15:
                continue
            words = ["".join(w) for w in line.words]
            hits = [i for i, w in enumerate(words) if "p" in w or "f" in w]
            for i, w in enumerate(words):
                words_place[min(i, 12)] += 1
                words_tenth[int(10 * i / len(words))] += 1
            for i in hits:
                by_place[min(i, 12)] += 1
                by_tenth[int(10 * i / len(words))] += 1
            if len(hits) >= 3:
                print(f"   {line.locus:<10} {len(words):>3} words: " + " ".join(f"{i + 1}:{words[i]}" for i in hits))
    print("\nplace from the start of the ring: words with p or f / words (share)")
    for place in range(13):
        print(f"   {place + 1:>2}{'+' if place == 12 else ' '} {by_place[place]:>3} / {words_place[place]:<4} {by_place[place] / words_place[place]:.3f}")
    print("tenth of the ring: " + "  ".join(f"{by_tenth[t]}/{words_tenth[t]}" for t in range(10)))

    pack = json.loads(PACK.read_text())
    print("\nwheel f57v: items with p or f by their number in the ring (words and marks)")
    for ring in ("ring1", "ring3", "ring4"):
        items = pack[ring]
        print(f"   {ring}: " + ", ".join(f"{item['index'] + 1}/{len(items)} {item['text']} ({item['middle']:.0f} deg)" for item in items if "p" in item["text"] or "f" in item["text"]))


if __name__ == "__main__":
    main()
