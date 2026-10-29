"""
Are the frequent Voynich words padding and the rare ones the content? (labels are rare words)

If so, the stream of the remaining words, after the DROP most frequent types are thrown out, should show the
word-to-word dependence that the whole text lacks. Measured on that stream (lines kept, at least 2 words):
- word gain of lm_gain.py (identity of the previous kept word beyond its first and last glyph),
- repeated pairs: share of adjacent pairs that occur more than once, relative to the same stream shuffled
  inside pages of 300 words (collocations among content words),
- near pairs: share of adjacent kept words within one edit of each other, relative to shuffled.
Also the opposite cut: only the DROP most frequent types kept.

Calibration: every period text of at least 12k words (first WORDS words, 10 per line), where dropping the
frequent types removes the function words and leaves content words.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/rare_stream.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from lm_gain import evaluate
from collections import Counter
from lm_gain import read_text
from multiprocessing import Pool
from lines import voynich_paragraphs
from burst_structure import edit_distance

MINIMUM = 12_000
WORDS = 20_000
DROPS = (50, 200)
NAMES = ("kept", "word gain", "repeated pairs", "near pairs")


def main() -> None:
    rows = {}
    for language in ("B", "A"):
        lines = [line for p in voynich_paragraphs(language) for line in p]
        rows[f"Voynich {language}"] = measure(lines)
    with Pool(4) as pool:
        texts = dict(r for r in pool.imap_unordered(scan, sorted(Path("period").glob("*.txt"))) if r)

    for index, label in enumerate([f"without the {d} most frequent types" for d in DROPS] + [f"only the {d} most frequent types" for d in DROPS]):
        print(f"\n  {label}\n  {'':<24}" + "".join(f"{n:>16}" for n in NAMES))
        for name, values in rows.items():
            print(f"  {name:<24}" + "".join(f"{v:>16.3f}" for v in values[index]))
        for tag, position in (("5 %", 0.05), ("median", 0.5), ("95 %", 0.95)):
            cells = ""
            for k in range(len(NAMES)):
                column = sorted(v[index][k] for v in texts.values())
                cells += f"{column[min(int(position * len(column)), len(column) - 1)]:>16.3f}"
            print(f"  {f'{len(texts)} texts: {tag}':<24}{cells}")
        low = sorted((v[index][1], name) for name, v in texts.items())[:5]
        print("  lowest word gain: " + ", ".join(f"{name[:30]} {g:.3f}" for g, name in low))
    Path("rare_stream.tsv").write_text("text\t" + "\t".join(f"{n}_{i}" for i in range(2 * len(DROPS)) for n in NAMES) + "\n" + "".join(name + "\t" + "\t".join(f"{x:.4f}" for v in values for x in v) + "\n" for name, values in {**rows, **texts}.items()))


def scan(path: Path) -> tuple[str, list[tuple[float, ...]]] | None:
    words = read_text(path.stem)
    if len(words) < MINIMUM:
        return None
    words = [tuple(w) for w in words[:WORDS]]
    return path.stem, measure([words[i : i + 10] for i in range(0, len(words), 10)])


def measure(lines: list[list[tuple[str, ...]]]) -> list[tuple[float, ...]]:
    counts = Counter(w for line in lines for w in line)
    ranked = [w for w, _ in counts.most_common()]
    out = []
    for keep_frequent in (False, True):
        for drop in DROPS:
            top = set(ranked[:drop])
            kept = [[w for w in line if (w in top) == keep_frequent] for line in lines]
            out.append(stream(kept, sum(counts.values())))
    return out


def stream(lines: list[list[tuple[str, ...]]], total: int) -> tuple[float, ...]:
    rng = random.Random(1)
    lines = [line for line in lines if len(line) >= 2]
    kept = sum(map(len, lines))
    blocks = [lines[i : i + 20] for i in range(0, len(lines), 20)]
    train = [line for i, b in enumerate(blocks) if i % 2 == 0 for line in b]
    test = [line for i, b in enumerate(blocks) if i % 2 == 1 for line in b]
    _, class_bigram, word_bigram = evaluate(train, test, lambda w: (w[0], w[-1]))

    def rates(sequence: list[list[tuple[str, ...]]]) -> tuple[float, float]:
        pairs = [(a, b) for line in sequence for a, b in zip(line, line[1:])]
        seen = Counter(pairs)
        repeated = sum(c for c in seen.values() if c > 1) / len(pairs)
        near = sum(1 for a, b in pairs if a != b and abs(len(a) - len(b)) <= 1 and edit_distance(a, b) <= 1) / len(pairs)
        return repeated, near

    observed = rates(lines)
    flat = [w for line in lines for w in line]
    nulls = []
    for _ in range(3):
        shuffled = [w for i in range(0, len(flat), 300) for w in rng.sample(flat[i : i + 300], len(flat[i : i + 300]))]
        feed = iter(shuffled)
        nulls.append(rates([[next(feed) for _ in line] for line in lines]))
    null = [statistics.fmean(n[k] for n in nulls) for k in range(2)]
    return kept / total, class_bigram - word_bigram, observed[0] / max(null[0], 1e-9), observed[1] / max(null[1], 1e-9)


if __name__ == "__main__":
    main()
