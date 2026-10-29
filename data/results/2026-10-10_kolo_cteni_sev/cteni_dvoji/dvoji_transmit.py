"""
When the book writes the same run of rests twice, which part of a word comes back with it?

Runs      Windows of LENGTH neighbouring words in one line whose row of keys (level loose: start off, and e-runs,
          d before y, k/t, p/f, ch/sh and the forms of aiin set aside) stands in at least two different lines.
Counted   For every place of a row and every word of the run: for each part the writing has (start, e, d before
          the last y, k or t, p or f, bench, form of aiin), the share of the other places of the row (in other
          lines) whose writing agrees in it. Every writing weighs one, so the commonest rows do not drown the
          rest. Split by how many places the row has, and by partners on the same sheet or in another hand.
Null      The seam kept (dvoji_count_runs.seam_shuffle): the same words on the same pages, dealt among places of
          the same first and last glyph. It keeps what the page and the hand like to write and what the seam
          does, and has no run written twice on purpose. SHUFFLES deals.
Reading   A part that agrees in the real pairs as often as in the dealt ones is not carried along when a run is
          repeated: dress. A part that agrees clearly more often is carried along: it belongs to what is
          repeated. (Most pairs are chance in the real text too, about four in five, so a part that is always
          carried along by a true repeat shows as a few points above the null, not as 100 %.)

Text      forms clean and bucket; every hand.
Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > dvoji_transmit_run.txt
"""

from __future__ import annotations

import random
import statistics
from collections import defaultdict

import dvoji_base as base
from dvoji_count_runs import seam_shuffle
from dvoji_surplus import windows
from dvoji_surplus import in_two_lines

SHUFFLES = 20
SEED = 20261015
LEVEL = "loose"
PARTS = ("start", "e", "d", "kt", "pf", "bench", "n", "whole word")
KINDS = ("all rows", "rows on two or three places", "rows on four to ten places", "rows on more than ten places", "partners on the same sheet", "partners in another hand")
ANATOMY: dict[str, dict[str, str]] = {}


def main() -> None:
    rng = random.Random(SEED)
    for form in ("clean", "bucket"):
        lines = base.read(form)
        dealt = [seam_shuffle(lines, rng) for _ in range(SHUFFLES)]
        for length in (3, 4):
            real = agreeing(lines, length)
            null = [agreeing(deal, length) for deal in dealt]
            print(f"\n########## form {form}, runs of {length} at level {LEVEL}: share of agreeing partners, every place of a run weighing one (real | null mean ± sd | z)")
            for kind in KINDS:
                print(f"  {kind}: {real[kind, 'whole word'][1]:.0f} writings in the real text, {statistics.fmean(found[kind, 'whole word'][1] for found in null):.0f} in the null")
                for part in PARTS:
                    agree, judged = real[kind, part]
                    shares = [found[kind, part][0] / found[kind, part][1] for found in null if found[kind, part][1]]
                    if not judged or len(shares) < 2:
                        continue

                    mean, spread = statistics.fmean(shares), statistics.pstdev(shares)
                    print(f"     {part:11} {agree / judged:6.1%} of {judged:6.0f} | {mean:6.1%} ± {spread:5.1%} | {(agree / judged - mean) / spread if spread else float('nan'):+5.1f}")


def agreeing(lines: list[base.Line], length: int) -> dict[tuple[str, str], list[float]]:
    """
    For every place of a row held in two lines and every word of it: the share of the places in other lines
    whose writing agrees in the part. Sums of the shares and numbers of writings judged, per kind of row.
    """
    out: dict[tuple[str, str], list[float]] = defaultdict(lambda: [0.0, 0.0])
    for found in windows(lines, LEVEL, length).values():
        if not in_two_lines(found):
            continue

        rarity = "rows on two or three places" if len(found) <= 3 else "rows on four to ten places" if len(found) <= 10 else "rows on more than ten places"
        for line_one, at_one in found:
            partners = [(line_two, at_two) for line_two, at_two in found if line_two != line_one]
            here = lines[line_one][at_one]
            near = [(line_two, at_two) for line_two, at_two in partners if lines[line_two][at_two].sheet == here.sheet]
            far = [(line_two, at_two) for line_two, at_two in partners if lines[line_two][at_two].hand != here.hand]
            for kind, chosen in (("all rows", partners), (rarity, partners), ("partners on the same sheet", near), ("partners in another hand", far)):
                if not chosen:
                    continue

                for step in range(length):
                    first = lines[line_one][at_one + step].text
                    parts_one = anatomy(first)
                    others = [lines[line_two][at_two + step].text for line_two, at_two in chosen]
                    for part in PARTS[:-1]:
                        if part != "start" and parts_one[part] == "-":
                            continue

                        judged = [anatomy(second)[part] for second in others if part == "start" or anatomy(second)[part] != "-"]
                        if judged:
                            out[kind, part][0] += sum(value == parts_one[part] for value in judged) / len(judged)
                            out[kind, part][1] += 1
                    out[kind, "whole word"][0] += sum(second == first for second in others) / len(others)
                    out[kind, "whole word"][1] += 1
    return out


def anatomy(word: str) -> dict[str, str]:
    if word not in ANATOMY:
        ANATOMY[word] = base.anatomy(word)
    return ANATOMY[word]


if __name__ == "__main__":
    main()
