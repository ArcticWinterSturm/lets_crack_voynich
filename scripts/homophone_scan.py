"""
Which real text, written with several spellings per word, gives Voynich's pair "9 bits per word, no word-to-word gain"?

Every token of a text gets one of K spellings at random (a homophone at the level of the word). That breaks
the dependence between neighbouring words, but it also inflates the vocabulary by log2(K) bits. Voynich has
8.9-9.4 bits per word and a word gain of 0.003-0.005. So the plaintext must be poor enough (few different
words) for K spellings to fit under 9.6 bits, and K must be large enough to bring the gain under 0.025.

For every period text of at least 12k words (first CAP words, 10 per line) and K in KS: bits per word, class
gain and word gain of lm_gain.py, where the class of a spelled word is its first letter and its spelling number
(the spelling is visible in the written form, like a Voynich ending).

Output: data/homophone_scan.tsv and the texts that land inside the Voynich window.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/homophone_scan.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from lm_gain import evaluate
from lm_gain import read_text
from collections import defaultdict
from multiprocessing import Pool

MINIMUM = 12_000
CAP = 16_000
KS = (1, 4, 8, 16)
BITS = (8.4, 9.6)
GAIN = 0.025


def main() -> None:
    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(scan, sorted(Path("period").glob("*.txt"))) if r]
    rows.sort()
    header = "text\t" + "\t".join(f"bits_k{k}\tclass_gain_k{k}\tword_gain_k{k}" for k in KS)
    Path("homophone_scan.tsv").write_text(header + "\n" + "".join(name + "\t" + "\t".join(f"{v:.3f}" for triple in values for v in triple) + "\n" for name, values in rows))

    print(f"  {len(rows)} texts; Voynich window: {BITS[0]}-{BITS[1]} bits per word and word gain <= {GAIN}")
    for index, k in enumerate(KS):
        bits = [values[index][0] for _, values in rows]
        gains = [values[index][2] for _, values in rows]
        inside = [(values[index][0], values[index][2], name) for name, values in rows if BITS[0] <= values[index][0] <= BITS[1] and values[index][2] <= GAIN]
        print(f"\n  K = {k}: bits per word median {statistics.median(bits):.2f}, word gain median {statistics.median(gains):.3f}, minimum {min(gains):.3f}; inside the window: {len(inside)}")
        groups = defaultdict(int)
        for _, _, name in inside:
            groups[name.split("_", 1)[0]] += 1
        if inside:
            print("    groups: " + ", ".join(f"{g} {n}" for g, n in sorted(groups.items(), key=lambda item: -item[1])))
            for b, g, name in sorted(inside, key=lambda item: item[1])[:25]:
                print(f"    {name[:52]:<54}{b:6.2f} bits  gain {g:.3f}")
        near = sorted((values[index][2], values[index][0], name) for name, values in rows if values[index][0] <= BITS[1])[:8]
        print("    lowest gain among texts under 9.6 bits: " + ", ".join(f"{name[:30]} {g:.3f}/{b:.1f}" for g, b, name in near))


def scan(path: Path) -> tuple[str, list[tuple[float, float, float]]] | None:
    words = read_text(path.stem)
    if len(words) < MINIMUM:
        return None
    words = words[:CAP]
    rng = random.Random(5)
    out = []
    for k in KS:
        spelled = [(w, rng.randrange(k)) for w in words]
        lines = [spelled[i : i + 10] for i in range(0, len(spelled), 10)]
        blocks = [lines[i : i + 20] for i in range(0, len(lines), 20)]
        train = [line for i, b in enumerate(blocks) if i % 2 == 0 for line in b]
        test = [line for i, b in enumerate(blocks) if i % 2 == 1 for line in b]
        unigram, class_bigram, word_bigram = evaluate(train, test, lambda t: (t[0][0], t[1]))
        out.append((unigram, unigram - class_bigram, class_bigram - word_bigram))
    return path.stem, out


if __name__ == "__main__":
    main()
