"""
The steps of the proposal 'priklady' applied again to the part it was built on (rings 1 and 3 of f57v).

Question  Is the word right after a mark group rarer in the book than the other words of the rings, as claimed
          (median 2.5, 9 of 20 nowhere else, later words median 40), and what does the claim rest on?
Counted   Times each ring word stands in the book outside f57v, four ways (base.WAYS). The place of a word in
          its entry: first (right after a group), last of an entry of two or more words (right before the
          next group), inside, header of ring 3. And by what it touches: a group on both sides, only before
          it, only after it, on neither side.
Draws     DRAWS draws of as many words from several pools, the drawn word itself not counted: tokens of hand 1
          (the reader's pool), different words of hand 1, labels, ring texts, rays, and the centre of f57v and
          the word column of f66r as they stand. How often a draw has a median as low and as many words found
          nowhere else as the 20 words right after a group.
Merged    Nothing for 'written' and 'joined'; t as k, f as p, sh as ch, cth as ckh, cfh as cph, ii as i for
          'merged' and 'both'.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > recount_run.txt
"""

from __future__ import annotations

import base
import random
import statistics

SEED = 571
DRAWS = 3000


def main() -> None:
    placed = places()
    print("1 the entries, as read from the pack")
    for name in ("ring3", "ring1"):
        print(f"   {name}: " + " | ".join(f"[{' '.join(marks)}] {' '.join(words)}" for marks, words in base.entries(base.rings()[name])))

    print("\n2 every word: its place, what it touches, times in the book outside f57v (written / joined / merged / both)")
    for ring, word, place, touch in placed:
        print(f"   {ring} {word:10} {place:7} {touch:7} " + " ".join(f"{base.times(word, way):4}" for way in base.WAYS))

    for way in base.WAYS:
        print(f"\n3 by place in the entry, counted '{way}'")
        for place in ("first", "last", "inside", "header"):
            print(f"   {place:7} {base.summary([base.times(word, way) for _, word, kind, _ in placed if kind == place])}")
        later = [base.times(word, way) for _, word, kind, _ in placed if kind in ("last", "inside")]
        print(f"   later   {base.summary(later)}   (the reader's 'later in an entry': last and inside together)")
        print(f"   by what the word touches, counted '{way}'")
        for touch in ("both", "after", "before", "neither"):
            print(f"   {touch:7} {base.summary([base.times(word, way) for _, word, _, kind in placed if kind == touch])}")
        touching = [base.times(word, way) for _, word, _, kind in placed if kind != "neither"]
        print(f"   touches a group on any side: {base.summary(touching)}")

    print(f"\n4 draws of 20 words against the 20 words right after a group ({DRAWS} draws each)")
    rng = random.Random(SEED)
    for way in ("written", "both"):
        first = [base.times(word, way) for _, word, kind, _ in placed if kind == "first"]
        median, zeros = statistics.median(first), sum(value == 0 for value in first)
        print(f"   counted '{way}': the rings have median {median}, nowhere else {zeros} of {len(first)}")
        pools = {
            "tokens of hand 1 (reader's pool)": base.pool("P", "1"),
            "different words of hand 1": sorted(set(base.pool("P", "1"))),
            "labels (L)": base.pool("L"),
            "ring texts (C)": base.pool("C"),
            "ray texts (R)": base.pool("R"),
            "labels, rings and rays of hand 1 pages": [token for kind in "LCR" for token in base.pool(kind, "1")],
        }
        for label, words in pools.items():
            medians, rare = [], []
            for _ in range(DRAWS):
                drawn = [base.times(word, way) - 1 for word in rng.sample(words, len(first))]
                medians.append(statistics.median(drawn))
                rare.append(sum(value <= 0 for value in drawn))
            print(f"      {label:40} ({len(words):5}): median of medians {statistics.median(medians):5.1f}, mean nowhere else {statistics.mean(rare):4.1f}; median as low in {sum(m <= median for m in medians) / DRAWS:6.1%}; as many nowhere else in {sum(r >= zeros for r in rare) / DRAWS:6.1%}")
        for label, words in (("centre of f57v", base.CENTRE), ("word column of f66r (itself not counted)", base.COLUMN)):
            own = 0 if label.startswith("centre") else 1
            print(f"      {label:40}: {base.summary([base.times(word, way) - own for word in words])}")


def places() -> list[tuple[str, str, str, str]]:
    """
    Every word of rings 3 and 1 with its place in its entry and with what it touches. The rings are closed:
    the item before the first is the last one.
    """
    found = []
    for name in ("ring3", "ring1"):
        items = base.rings()[name]
        touches = {}
        for at, (text, is_mark) in enumerate(items):
            if is_mark:
                continue

            after = items[at - 1][1]
            before = items[(at + 1) % len(items)][1]
            touches[at] = "both" if after and before else "after" if after else "before" if before else "neither"

        at = 0
        for marks, words in base.entries(items):
            at += len(marks)
            for number, word in enumerate(words):
                place = "header" if not marks else "first" if number == 0 else "last" if number == len(words) - 1 else "inside"
                found.append((name, word, place, touches[at]))
                at += 1
    return found


if __name__ == "__main__":
    main()
