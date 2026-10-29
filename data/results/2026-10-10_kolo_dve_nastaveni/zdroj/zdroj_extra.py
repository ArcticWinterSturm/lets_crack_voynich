"""
What the frozen transformations predict for the lines with the signs y and o, how many planted lines the
search needs, and three counts for the report.

Predictions  Lines f66r.63, 66 (sign y) and f66r.73, 78 (sign o) under the transformation of their sign
             (learned from block rary): the run inside the nine cells that f66r.50 renders (the first seven
             words of ring 3 from the start bar, clockwise), null (c) at that place; and the best run
             anywhere on ring 3, null (c).
Every line   The best run of each of the 32 lines on ring 3 (L1 strict), null (c).
Dose         Copy plants with only k of the 26 held-out lines planted (the rest are the real lines): how
             often F1 finds them, and how often a single planted line gives a run that a dealt ring gives in
             at most 5 %.
Same sign    Block salf has two lines with the sign f, block qor three words alike under sign y.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import numpy as np
import zdroj_common as common
import zdroj_frozen as frozen
from dataclasses import replace

DRAWS = 1000
DOSES = (2, 4, 8)
PLANTS = 10
NINE_CELLS = list(range(7))


def main() -> None:
    lines = common.leaf_lines()
    by_locus = {line.locus: line for line in lines}
    learned = frozen.learned_from([line for line in lines if line.design])
    ring = common.ring_words("ring3")
    texts = [item["text"] for item in ring]

    print("PREDICTIONS OF THE FROZEN TRANSFORMATIONS")
    for locus in ("f66r.54", "f66r.63", "f66r.66", "f66r.56", "f66r.73", "f66r.78"):
        line = by_locus[locus]
        for used in (line.sign, "prior"):
            table = frozen.learned_gains(learned[used], texts, line.words)
            tables = common.dealt_tables(table, DRAWS, frozen.SEED)
            there = common.run_scores(tables[:, NINE_CELLS, :], (1,), skip=frozen.LEARNED_SKIP, circular=False)
            anywhere = common.run_scores(tables, skip=frozen.LEARNED_SKIP)
            _, direction, pairs = common.run_pairs(table, skip=frozen.LEARNED_SKIP)
            print(f"  {locus} sign {line.sign} under {used:<5}: in the nine cells {there[0]:5.1f} (null c {common.share_at_least(there[1:], there[0]):.3f}); anywhere {anywhere[0]:5.1f} {'cw ' if direction == 1 else 'acw'} (null c {common.share_at_least(anywhere[1:], anywhere[0]):.3f})  " + "; ".join(f"{texts[place]}>{line.words[word]}" for place, word in pairs))

    print("\nEVERY LINE ON RING 3 (best run, L1 strict; share of dealt rings as good)")
    shares = []
    for line in lines:
        dealt = common.run_scores(common.dealt_tables(common.gains(texts, line.words, "L1", "strict"), DRAWS, frozen.SEED))
        shares.append(common.share_at_least(dealt[1:], dealt[0]))
    print("  " + "  ".join(f"{line.locus[5:]}{line.sign}:{share:.2f}" for line, share in zip(lines, shares)))
    print(f"  lines at or under 0.05: {sum(share <= 0.05 for share in shares)} of {len(lines)}; at or under 0.01: {sum(share <= 0.01 for share in shares)}")

    print("\nDOSE: HOW MANY PLANTED LINES DOES THE SEARCH NEED?")
    held = [line for line in lines if not line.design and line.locus not in frozen.KNOWN_BEFORE]
    fillers = [word for line in lines for word in line.words]
    single = []
    found = {dose: [] for dose in DOSES}
    for number in range(PLANTS):
        generator = np.random.default_rng(frozen.SEED + 500 + number)
        planted = {line.locus: line for line in frozen.planted_copy(lines, fillers, generator, by_sign=False)}
        for line in held[:: 3]:
            dealt = common.run_scores(common.dealt_tables(common.gains(texts, planted[line.locus].words, "L1", "strict"), 300, frozen.SEED))
            single.append(common.share_at_least(dealt[1:], dealt[0]))
        for dose in DOSES:
            chosen = set(generator.choice(len(held), size=dose, replace=False))
            mixed = [planted[line.locus] if at in chosen else line for at, line in enumerate(held)]
            real, null_c, _ = frozen.copy_statistic(mixed, 300)
            found[dose].append(common.share_at_least(null_c, real))
    print(f"  one planted line by itself: run that a dealt ring gives in at most 5 % in {sum(share <= 0.05 for share in single)} of {len(single)} planted lines; at most 1 % in {sum(share <= 0.01 for share in single)}")
    for dose in DOSES:
        print(f"  {dose} planted lines of {len(held)}: F1 (sum over all lines) share at most 0.01 in {sum(share <= 0.01 for share in found[dose])} of {PLANTS} leaves; median share {float(np.median(found[dose])):.3f}")

    print("\nSAME SIGN, SAME TEXT?")
    first, second = by_locus["f66r.64"], by_locus["f66r.65"]
    alike = [(one, other) for one, other in zip(first.words, second.words) if common.norm(one, "L1") == common.norm(other, "L1")]
    close = [(one, other) for one, other in zip(first.words, second.words) if common.text_likeness(one, other, "L1", "strict") > 0 or common.text_likeness(other, one, "L1", "strict") > 0]
    print(f"  block salf, signs {first.sign} and {second.sign}: columns with the same word {len(alike)} of {min(len(first.words), len(second.words))}; with one word lying in the other (one change in four) {len(close)}: {close}")
    for sign in ("y", "o", "d", "f", "x"):
        mine = [line for line in lines if line.sign == sign]
        pairs = [(one, other) for at, one in enumerate(mine) for other in mine[at + 1 :]]
        same = [sum(common.norm(a, "L1") == common.norm(b, "L1") for a, b in zip(one.words, other.words)) for one, other in pairs]
        print(f"  sign {sign}: {len(mine)} lines ({' '.join(line.locus[5:] for line in mine)}); columns with the same word in each pair of lines: {same}")


if __name__ == "__main__":
    main()
