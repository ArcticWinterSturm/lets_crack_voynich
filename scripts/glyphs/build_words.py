from __future__ import annotations

import sys
import pickle
from pathlib import Path
from collections import Counter
from glyphs.words import WordCandidate
from glyphs.words import propose_page_words
from glyphs.consensus import filter_by_consensus
from concurrent.futures import ProcessPoolExecutor

CACHE = Path("scans/words.pkl")
TEXT_PAGES = [
    "f1r", "f3r", "f17v", "f31r", "f48r", "f66r", "f76r", "f77r", "f88r", "f99r",
    "f103r", "f104r", "f105r", "f106r", "f107r", "f108r", "f111r", "f112r", "f113r", "f114r", "f116r",
]


def main() -> None:
    pages = sys.argv[1:] or TEXT_PAGES
    with ProcessPoolExecutor(max_workers=8) as pool:
        per_page = list(pool.map(propose_page_words, pages))

    candidates = [word for words in per_page for word in words]
    for page, words in zip(pages, per_page):
        print(page, "candidate words", len(words))

    kept = filter_by_consensus(candidates)
    print("total candidates", len(candidates), "kept by consensus", len(kept))
    print("kept per scribe", Counter(word.scribe for word in kept))
    print("most common kept words", Counter(word.eva for word in kept).most_common(20))
    CACHE.write_bytes(pickle.dumps({"candidates": candidates, "kept": kept}))


def load_words() -> tuple[list[WordCandidate], list[WordCandidate]]:
    data = pickle.loads(CACHE.read_bytes())
    return data["candidates"], data["kept"]


if __name__ == "__main__":
    main()
