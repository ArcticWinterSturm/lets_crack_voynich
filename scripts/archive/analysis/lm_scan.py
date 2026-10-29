"""
Word-bigram gain over the class bigram (lm_gain.py) for every single period text of at least 12k words.

Looks for any real text whose next word is as unpredictable from the previous word as in the Voynich
manuscript (gain ~0.005 bits/word). Texts are capped at 24k words; the output is sorted by gain and
written to data/lm_scan.tsv.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/lm_scan.py
"""

from __future__ import annotations

from pathlib import Path
from lm_gain import chunked
from lm_gain import evaluate
from lm_gain import read_text
from lm_gain import letter_class
from multiprocessing import Pool

MINIMUM = 12_000
CAP = 24_000


def main() -> None:
    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(scan, sorted(Path("period").glob("*.txt"))) if r]
    rows.sort()
    for row in rows:
        print(f"{row[0]:6.3f} {row[1]:6.3f} {row[2]:6.2f}  {row[3]}")
    Path("lm_scan.tsv").write_text("word_gain\tclass_gain\tunigram\ttext\n" + "".join(f"{a:.3f}\t{b:.3f}\t{c:.2f}\t{d}\n" for a, b, c, d in rows))


def scan(path: Path) -> tuple[float, float, float, str] | None:
    words = read_text(path.stem)
    if len(words) < MINIMUM:
        return None
    lines = chunked(words[:CAP], 10)
    blocks = [lines[i : i + 20] for i in range(0, len(lines), 20)]
    train = [line for i, b in enumerate(blocks) if i % 2 == 0 for line in b]
    test = [line for i, b in enumerate(blocks) if i % 2 == 1 for line in b]
    unigram, class_bigram, word_bigram = evaluate(train, test, letter_class)
    return class_bigram - word_bigram, unigram - class_bigram, unigram, path.stem


if __name__ == "__main__":
    main()
