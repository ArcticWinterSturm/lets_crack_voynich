"""
Does the order of neighbouring words have a direction?

In a language a pair of words has a preferred order ("de la", not "la de"). In a text drawn from a bag the two
orders are equally likely. If the words were values of a series (numbers, degrees), neighbours differing by one
glyph would change in one direction more often than in the other.

Measured inside lines, on words without their prefix (the prefix follows the previous word's end, which would
fake a direction):
- order asymmetry: over all unordered pairs {u, v} of different words seen together at least MINIMUM times,
  sum |n(u,v) - n(v,u)| / sum (n(u,v) + n(v,u)), minus the value expected when every pair is a fair coin,
- the same for pairs within one edit of each other,
- direction of single-glyph changes: for neighbours that differ by one inserted, deleted or replaced glyph, the
  same asymmetry over the kind of change (e.g. "e inserted" against "e deleted").

Calibration: every period text of at least 12k words (10 words per line), the content-free generator gen_a
(has the seam but no order), Voynich shuffled inside lines.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/order_asymmetry.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from gen_a import generate
from collections import Counter
from lm_gain import read_text
from multiprocessing import Pool
from order_null import split
from lines import voynich_paragraphs

MINIMUM = 4
WORDS = 20_000
NAMES = ("pairs", "order asymmetry", "near pairs", "near asymmetry", "changes", "change asymmetry")

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(13)
    rows = {}
    for language in ("B", "A"):
        lines = [[split(w)[1] for w in line] for p in voynich_paragraphs(language) for line in p]
        rows[f"Voynich {language}"] = measure(lines, rng)
        rows[f"Voynich {language} shuffled in line"] = measure([rng.sample(line, len(line)) for line in lines], rng)
    generated = generate(voynich_paragraphs("B"), random.Random(101))
    rows["generator gen_a"] = measure([[split(w)[1] for w in line] for p in generated for line in p], rng)

    with Pool(4) as pool:
        texts = dict(r for r in pool.imap_unordered(scan, sorted(Path("period").glob("*.txt"))) if r)

    print(f"  {'':<30}" + "".join(f"{n:>18}" for n in NAMES))
    for name, values in rows.items():
        print(f"  {name:<30}" + "".join(f"{v:>18.3f}" for v in values))
    for tag, position in (("5 %", 0.05), ("median", 0.5), ("95 %", 0.95)):
        cells = ""
        for k in range(len(NAMES)):
            column = sorted(v[k] for v in texts.values())
            cells += f"{column[min(int(position * len(column)), len(column) - 1)]:>18.3f}"
        print(f"  {f'{len(texts)} texts: {tag}':<30}{cells}")
    low = sorted((v[1], name) for name, v in texts.items())[:6]
    print("  lowest order asymmetry: " + ", ".join(f"{name[:30]} {a:.3f}" for a, name in low))
    Path("order_asymmetry.tsv").write_text("text\t" + "\t".join(NAMES) + "\n" + "".join(name + "\t" + "\t".join(f"{v:.4f}" for v in values) + "\n" for name, values in {**rows, **texts}.items()))


def scan(path: Path) -> tuple[str, tuple[float, ...]] | None:
    words = read_text(path.stem)
    if len(words) < 12_000:
        return None
    words = [tuple(w) for w in words[:WORDS]]
    return path.stem, measure([words[i : i + 10] for i in range(0, len(words), 10)], random.Random(1))


def measure(lines: list[list[Word]], rng: random.Random) -> tuple[float, ...]:
    ordered = Counter((a, b) for line in lines for a, b in zip(line, line[1:]) if a != b)
    pairs, near = {}, {}
    for (a, b), count in ordered.items():
        key = (a, b) if a < b else (b, a)
        if key in pairs:
            continue
        both = (ordered[key], ordered[key[1], key[0]])
        if sum(both) >= MINIMUM:
            pairs[key] = both
            if abs(len(a) - len(b)) <= 1 and change(a, b) is not None:
                near[key] = both

    changes = Counter()
    for (a, b), count in ordered.items():
        if abs(len(a) - len(b)) <= 1:
            kind = change(a, b)
            if kind is not None:
                changes[kind] += count
    folded = {}
    for kind, count in changes.items():
        key = tuple(sorted((kind, opposite(kind))))
        if key not in folded and kind != opposite(kind):
            both = (changes[key[0]], changes[key[1]])
            if sum(both) >= MINIMUM:
                folded[key] = both

    return (
        len(pairs),
        excess(pairs.values(), rng),
        len(near),
        excess(near.values(), rng),
        sum(sum(v) for v in folded.values()),
        excess(folded.values(), rng),
    )


def excess(counts, rng: random.Random) -> float:
    counts = list(counts)
    total = sum(a + b for a, b in counts)
    if not total:
        return float("nan")
    observed = sum(abs(a - b) for a, b in counts) / total
    nulls = []
    for _ in range(20):
        nulls.append(sum(abs(2 * sum(rng.random() < 0.5 for _ in range(a + b)) - (a + b)) for a, b in counts) / total)
    return observed - statistics.fmean(nulls)


def change(a: Word, b: Word) -> tuple[str, str] | None:
    """
    The single-glyph change that turns a into b: ("+", glyph), ("-", glyph) or (old, new); None if not one edit.
    """
    if len(a) == len(b):
        different = [(x, y) for x, y in zip(a, b) if x != y]
        return different[0] if len(different) == 1 else None
    longer, shorter, sign = (b, a, "+") if len(b) > len(a) else (a, b, "-")
    for i in range(len(longer)):
        if longer[:i] + longer[i + 1 :] == shorter:
            return (sign, longer[i])
    return None


def opposite(kind: tuple[str, str]) -> tuple[str, str]:
    if kind[0] == "+":
        return ("-", kind[1])
    if kind[0] == "-":
        return ("+", kind[1])
    return (kind[1], kind[0])


if __name__ == "__main__":
    main()
