"""
A first look at the data the check needs: the pack, the leaf f66r, f86v5 and the hands of pages.
"""

from __future__ import annotations

import json
import label_pages
from pathlib import Path
from collections import Counter

PACK = Path(__file__).parent.parent.parent / "isolog" / "pack.json"


def main() -> None:
    pack = json.loads(PACK.read_text())
    print("pack keys:", {key: type(value).__name__ for key, value in pack.items()})
    for key, value in pack.items():
        shown = json.dumps(value, ensure_ascii=False)
        print(f"\n== {key}: {shown[:600]}")

    pages = label_pages.read()
    hands = Counter()
    for name, page in pages.items():
        words = sum(len(line.words) for line in page.lines if line.kind.startswith("P"))
        hands[page.hand] += words
    print("\nwords of text by hand:", dict(hands))
    for hand in ("4", "5", "?"):
        print(f"hand {hand}:", [(name, sum(len(line.words) for line in page.lines if line.kind.startswith('P'))) for name, page in pages.items() if page.hand == hand])
    for name in ("f66r", "f86v5", "f86v6", "f57v"):
        page = pages[name]
        print(f"\n{name} hand {page.hand} sheet {page.sheet} section {page.section}")
        for line in page.lines:
            print(f"   {line.locus:10} {line.kind:4} " + " ".join("".join(word) for word in line.words))


if __name__ == "__main__":
    main()
