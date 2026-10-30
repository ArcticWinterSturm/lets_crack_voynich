"""
Where is the dependence between words, if not between neighbours? (RemoteFox, 2 Oct 2026)

For gaps 1 to 12: held-out bits per word that the word `gap` places back adds to guessing a word.
Two numbers per gap:
- order = the text as written minus the same text with the words shuffled inside every page; what the
  exact distance carries,
- page = the shuffled text itself; what "being on the same page" carries, whatever the order.
A stream of every second or third word is the same thing as gap 2 or 3.

Voynich by hand (pages as written, lines joined); every period text cut to SIZE words in pages of PAGE words.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/word_distance.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from pages import voynich_pages
from lm_gain import read_text
from ending_channel import gain
from multiprocessing import Pool

GAPS = (1, 2, 3, 4, 6, 8, 12)
SIZE = 10_000
PAGE = 150
SHUFFLES = 3


def main() -> None:
    pages = voynich_pages()
    print(f"  bits per word added by the word `gap` places back; order = as written minus shuffled inside the page, page = shuffled inside the page")
    print(f"  {'':<34}" + "".join(f"{g:>8}" for g in GAPS))
    for hand in ("1", "2", "3"):
        units = [["".join(w) for w in p.words] for p in pages if p.hand == hand and len(p.words) >= 30]
        order, page = profile(units)
        print(f"  {'hand ' + hand + ' order':<34}" + "".join(f"{v:>8.3f}" for v in order))
        print(f"  {'hand ' + hand + ' page':<34}" + "".join(f"{v:>8.3f}" for v in page))

    with Pool(4) as pool:
        texts = [r for r in pool.imap_unordered(scan, sorted(Path("period").glob("*.txt"))) if r]
    print(f"\n  {len(texts)} texts")
    for index, name in ((0, "order"), (1, "page")):
        for label, pick in (("5 %", lambda c: c[len(c) // 20]), ("median", statistics.median), ("95 %", lambda c: c[-len(c) // 20])):
            print(f"  {'texts ' + name + ' ' + label:<34}" + "".join(f"{pick(sorted(t[index][k] for t in texts)):>8.3f}" for k in range(len(GAPS))))


def profile(units: list[list[str]]) -> tuple[list[float], list[float]]:
    rng = random.Random(3)
    written = [gain(units, g) for g in GAPS]
    shuffled = [0.0] * len(GAPS)
    for _ in range(SHUFFLES):
        mixed = [rng.sample(u, len(u)) for u in units]
        for k, g in enumerate(GAPS):
            shuffled[k] += gain(mixed, g) / SHUFFLES
    return [w - s for w, s in zip(written, shuffled)], shuffled


def scan(path: Path) -> tuple[list[float], list[float]] | None:
    words = read_text(path.stem)
    if len(words) < SIZE:
        return None
    return profile([words[i : i + PAGE] for i in range(0, SIZE, PAGE)])


if __name__ == "__main__":
    main()
