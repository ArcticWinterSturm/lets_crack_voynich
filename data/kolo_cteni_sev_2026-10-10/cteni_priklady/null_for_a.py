"""
The reading 'last mark = end of what stands, the word after has the commonest start of that place' against
chance: the words that stand right after the groups dealt anew among the groups.

Real: fits of judged (a place with fewer than FLOOR pairs in the text is not judged), for the rings as the
project reads them and with the aiin of ring 3 read as a mark (the end n, entry aiin > otal).
Null 1: the words after the groups dealt among the same groups (both rings together), 10 000 times.
Null 2: every word of the two rings dealt among the word places of its ring (a group then gets any ring word).
Printed: mean fits and judged of the deals, and how often a deal has at least the real number of fits and at
least the real share. The same for 'hard' entries only: those whose word carries a start (o, d, s, qo, y),
where 'nothing' cannot fit by itself.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > null_for_a_run.txt
"""

from __future__ import annotations

import common
import random

SEED = 20261010
DEALS = 10000
RING3_AIIN = common.RING3.replace("daiin aiin otal", "daiin [aiin] otal")


def main() -> None:
    for hands in ("123", "1"):
        starts = common.seam_table(hands)
        print(f"\n######## hands {hands}")
        for label, rings in (("rings as read", (common.RING3, common.RING1)), ("aiin of ring 3 as a mark", (RING3_AIIN, common.RING1))):
            groups = [(common.glyphs(marks[-1])[-1], words[0]) for written in rings for marks, words in common.entries(written) if marks and words]
            ends = [end for end, _ in groups]
            words = [word for _, word in groups]
            real = judge(starts, ends, words)
            print(f"\n   {label}: {len(groups)} groups; fits {real[0]} of {real[1]} judged; hard entries (the word has a start) {real[2]} of {real[3]}")
            print("      " + "  ".join(f"[{end}]{word}{mark(starts, end, word)}" for end, word in groups))
            rng = random.Random(SEED)
            report("words after the groups dealt among the groups", [judge(starts, ends, rng.sample(words, len(words))) for _ in range(DEALS)], real)
            pools = [[word for word, is_mark in common.items(written) if not is_mark] for written in rings]
            sizes = [sum(1 for marks, found in common.entries(written) if marks and found) for written in rings]
            dealt = []
            for _ in range(DEALS):
                drawn = [word for pool, size in zip(pools, sizes) for word in rng.sample(pool, size)]
                dealt.append(judge(starts, ends, drawn))
            report("any words of the ring put after its groups", dealt, real)


def judge(starts: dict, ends: list[str], words: list[str]) -> tuple[int, int, int, int]:
    fits = judged = hard_fits = hard = 0
    for end, word in zip(ends, words):
        start, _, _, _, verdict = common.told(starts, end, word)
        if verdict is None:
            continue
        judged += 1
        fits += verdict
        if start != "nic":
            hard += 1
            hard_fits += verdict
    return fits, judged, hard_fits, hard


def mark(starts: dict, end: str, word: str) -> str:
    verdict = common.told(starts, end, word)[4]
    return "?" if verdict is None else "+" if verdict else "-"


def report(label: str, dealt: list[tuple[int, int, int, int]], real: tuple[int, int, int, int]) -> None:
    count = len(dealt)
    share = real[0] / real[1]
    print(f"      {label}: fits {sum(d[0] for d in dealt) / count:.1f} of {sum(d[1] for d in dealt) / count:.1f} on average; at least {real[0]} fits in {sum(d[0] >= real[0] for d in dealt) / count:.2%}; share at least {share:.0%} in {sum(d[1] > 0 and d[0] / d[1] >= share for d in dealt) / count:.2%}")
    print(f"         hard entries: {sum(d[2] for d in dealt) / count:.1f} of {sum(d[3] for d in dealt) / count:.1f} on average; at least {real[2]} fits in {sum(d[2] >= real[2] for d in dealt) / count:.2%}")


if __name__ == "__main__":
    main()
