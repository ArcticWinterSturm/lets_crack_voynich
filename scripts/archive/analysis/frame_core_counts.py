"""
Three cheap counts that RemoteFox's theory of 13 Oct 2026 implies ("kraje slova nesou polohu, jádro zprávu"; the
quarters are walked inside a line; the wheel turns one place per line or once per page), on the paragraph lines of
hands 2 and 3 (words as written, word_parts split):

  1. How many frames (prefix x ending) and cores there are, by tokens and types, and whether frame and core are
     independent: mutual information I(frame; core) in bits against the same with cores shuffled among tokens.
     The theory wants independence (the frame is the setting, the core the content); morphology wants dependence.
  2. Whether the frame repeats along the line with period 4 (one quarter per word): the share of word pairs at lag
     k (1 to 8) inside a line with the same frame, against the same with words shuffled inside the line.
  3. Whether the frame changes with the order of the line on the page (one click per line): I(frame; line index on
     the page) against lines shuffled inside the page.

Null = 20 shuffles each; "z" is (value - null mean) / null std.

Run from data/:
PYTHONPATH=../scripts python ../scripts/frame_core_counts.py > frame_core_counts_run.txt
"""

from __future__ import annotations

import sys
import math
import random
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
from lines import GLYPHS  # noqa: E402
from word_parts import parts  # noqa: E402

DRAWS = 20


def main() -> None:
    tagged = lamac.lines_with_pages("23")
    lines = [[frame_core(w) for w in words] for _, words in tagged]
    tokens = [fc for row in lines for fc in row]
    frames = Counter(f for f, _ in tokens)
    cores = Counter(c for _, c in tokens)
    print(f"ruce 2 a 3: {len(lines)} řádků, {len(tokens)} slov; rámů {len(frames)} typů (10 nejčastějších kryjí {sum(n for _, n in frames.most_common(10)) / len(tokens):.0%}), jader {len(cores)} typů ({sum(1 for c in cores.values() if c >= 5)} s pěti a více výskyty)")
    print(f"   rámy: {' '.join(f'{p}·{e}:{n}' for (p, e), n in frames.most_common(20))}")
    print(f"   jádra: {' '.join(f'{c}:{n}' for c, n in cores.most_common(25))}")

    rng = random.Random(1)
    mi = mutual_information([(f, c) for f, c in tokens])
    nulls = []
    for _ in range(DRAWS):
        cs = [c for _, c in tokens]
        rng.shuffle(cs)
        nulls.append(mutual_information(list(zip([f for f, _ in tokens], cs))))
    print(f"\n1. rám × jádro: I = {mi:.3f} bitu; jádra zpřeházená {mean(nulls):.3f} ± {std(nulls):.3f} (z = {z(mi, nulls):.0f}); H(rám) = {entropy(frames):.2f}, H(jádro) = {entropy(cores):.2f}")
    frames_of_core: dict[str, Counter] = {}
    for f, c in tokens:
        frames_of_core.setdefault(c, Counter())[f] += 1
    print("   rámy nejčastějších jader: " + "; ".join(f"{c}: " + " ".join(f"{p}·{e}" for (p, e), _ in frames_of_core[c].most_common(4)) for c, _ in cores.most_common(6)))

    print("\n2. stejný rám ve vzdálenosti k slov uvnitř řádku:")
    for k in range(1, 9):
        value = same_at_lag(lines, k)
        nulls = []
        for _ in range(DRAWS):
            shuffled = []
            for row in lines:
                r = row[:]
                rng.shuffle(r)
                shuffled.append(r)
            nulls.append(same_at_lag(shuffled, k))
        print(f"   k = {k}: {value:.4f}, zpřeházené {mean(nulls):.4f} ± {std(nulls):.4f} (z = {z(value, nulls):+.1f})")

    pages: dict[str, list[list]] = {}
    for (name, _), row in zip(tagged, lines):
        pages.setdefault(name, []).append(row)
    pairs = [(f, k) for rows in pages.values() for k, row in enumerate(rows) for f, _ in row]
    mi = mutual_information(pairs)
    nulls = []
    for _ in range(DRAWS):
        shuffled_pairs = []
        for rows in pages.values():
            r = rows[:]
            rng.shuffle(r)
            shuffled_pairs.extend((f, k) for k, row in enumerate(r) for f, _ in row)
        nulls.append(mutual_information(shuffled_pairs))
    print(f"\n3. rám × pořadí řádku na stránce ({len(pages)} stránek): I = {mi:.4f} bitu; řádky zpřeházené uvnitř stránky {mean(nulls):.4f} ± {std(nulls):.4f} (z = {z(mi, nulls):+.1f})")
    pairs = [(f, k % 17) for rows in pages.values() for k, row in enumerate(rows) for f, _ in row]
    print(f"   totéž s pořadím mod 17: I = {mutual_information(pairs):.4f}")


def frame_core(word: str) -> tuple[tuple[str, str], str]:
    p, c, e = parts(tuple(GLYPHS.findall(word)))
    return (p, e), c


def same_at_lag(lines: list, k: int) -> float:
    same = total = 0
    for row in lines:
        for i in range(len(row) - k):
            total += 1
            same += row[i][0] == row[i + k][0]
    return same / max(1, total)


def mutual_information(pairs: list[tuple]) -> float:
    n = len(pairs)
    joint = Counter(pairs)
    a = Counter(x for x, _ in pairs)
    b = Counter(y for _, y in pairs)
    return sum(c / n * math.log2(c * n / (a[x] * b[y])) for (x, y), c in joint.items())


def entropy(counts: Counter) -> float:
    n = sum(counts.values())
    return -sum(c / n * math.log2(c / n) for c in counts.values())


def mean(xs: list[float]) -> float:
    return sum(xs) / len(xs)


def std(xs: list[float]) -> float:
    m = mean(xs)
    return (sum((x - m) ** 2 for x in xs) / max(1, len(xs) - 1)) ** 0.5


def z(value: float, nulls: list[float]) -> float:
    s = std(nulls)
    return (value - mean(nulls)) / s if s else float("inf")


if __name__ == "__main__":
    main()
