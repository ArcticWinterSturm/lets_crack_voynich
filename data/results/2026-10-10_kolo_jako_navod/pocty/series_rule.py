"""
How many pairs of neighbouring words follow the order of the series of ring 3 as a rule?

The rule: the next word has the same count of curves or one fewer; after a word with no curve anything may come
(strict form: after no curve comes three or more, or none again). Found, against the words shuffled inside the
line and against the shuffle that keeps the seam (inside the page, among places with the same first and last
glyph). Also: how many lines carry a run of four words going down by one (3 2 1 0), with the lines listed for f66r.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import random
from collections import Counter

import label_pages
from staircase_checks import count_of, seam_shuffle

SHUFFLES = 100


def main() -> None:
    pages = label_pages.read()
    rng = random.Random(4)
    for hands in (("1",), ("2",), ("3",), ("5",)):
        text = [[list(line.words) for line in page.lines if line.kind.startswith("P") and len(line.words) >= 2] for page in pages.values() if page.hand in hands]
        text = [page for page in text if page]
        found = tally(text)
        in_line, seam = Counter(), Counter()
        for _ in range(SHUFFLES):
            in_line.update(tally([[rng.sample(line, len(line)) for line in page] for page in text]))
            seam.update(tally(seam_shuffle(text, rng)))
        print(f"hand {hands[0]}: {found['pairs']} pairs")
        for name in ("rule", "strict rule", "four down by one"):
            print(f"   {name:<17} {found[name]:6d} ({100 * found[name] / found['pairs']:.1f} %) | shuffled in the line {in_line[name] / SHUFFLES:8.1f} ({100 * in_line[name] / SHUFFLES / found['pairs']:.1f} %) | seam kept {seam[name] / SHUFFLES:8.1f} ({100 * seam[name] / SHUFFLES / found['pairs']:.1f} %)")

    print("\nf66r, lines with three and more words going down by one each time:")
    for line in pages["f66r"].lines:
        if not line.kind.startswith("P"):
            continue
        counts = [count_of(word) for word in line.words]
        for start in range(len(counts) - 2):
            if counts[start + 1] == counts[start] - 1 and counts[start + 2] == counts[start] - 2:
                words = ["".join(word) for word in line.words]
                print(f"   {line.locus}: {' '.join(words)}   counts {' '.join(map(str, counts))}")
                break


def tally(text: list) -> Counter:
    out = Counter()
    for page in text:
        for line in page:
            counts = [min(count_of(word), 4) for word in line]
            for a, b in zip(counts, counts[1:]):
                out["pairs"] += 1
                out["rule"] += a == 0 or b == a or b == a - 1
                out["strict rule"] += (a == 0 and (b == 0 or b >= 3)) or (a > 0 and (b == a or b == a - 1))
            for i in range(len(counts) - 3):
                out["four down by one"] += all(counts[i + k + 1] == counts[i + k] - 1 for k in range(3))
    return out


if __name__ == "__main__":
    main()
