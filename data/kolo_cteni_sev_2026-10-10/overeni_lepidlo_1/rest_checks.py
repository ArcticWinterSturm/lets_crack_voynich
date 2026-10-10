"""
Three checks of what the undoing of the proposal 'lepidlo' leaves and of how sharp its own test is.

A  The seam after the undoing. Bits the last glyph of a word says about the next word, over the same with the
   words of every line in shuffled order (SHUFFLES times): about its start and the first glyph of its rest
   together, and about the first glyph of the rest alone (what is left when every start is thrown away).
B  How sharp 'the rest of the word adds nothing to the guess of its start' is. The starts of a hand written anew
   in two ways and scored as in own_rest.py: (1) glue only: the starts dealt anew among the words of one cell;
   (2) the same, but for rests that make up a share of the words the start belongs to the rest: every such rest
   keeps one start wherever it stands. Next to it the hand as it is.
C  Rests that carry a start whatever stands before them. For the commonest rests of the raw transcription
   (text of hands 1, 2, 3 and 5): how often the rest stands bare and how often with a start, after a word on
   -y and after a word on -n, -r, -l or -s, and what the table names there.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > rest_checks_run.txt
"""

from __future__ import annotations

import own
import math
import random
import own_rest
import label_pages
from collections import Counter

HANDS = ("1", "2", "3")
SHUFFLES = 20
SEED = 20261010
SHARES = (0.1, 0.25, 0.5, 1.0)
RESTS_SHOWN = 34
AFTER = (("-y", ("y",)), ("-n -r -l -s", ("n", "r", "l", "s")))


def main() -> None:
    rng = random.Random(SEED)
    print("########## A. the seam and what is left of it when every start is thrown away (bits over shuffled lines, bucket form)")
    print(f"   {'hand':5} | end -> start and first glyph of the rest | end -> first glyph of the rest alone | left in the rest")
    for hand in HANDS:
        lines = own.text_lines(hand)
        real = seam(lines)
        dealt = [seam([rng.sample(line, len(line)) for line in lines]) for _ in range(SHUFFLES)]
        both, rest = (real[place] - sum(one[place] for one in dealt) / SHUFFLES for place in (0, 1))
        print(f"   {hand:5} | {both:40.3f} | {rest:35.3f} | {rest / both:.0%}")

    print("\n########## B. the rest of the word adds this many bits to the guess of its start (out of sample), the hand as it is and with starts written anew")
    print(f"   {'hand':5} | {'as it is':>9} | {'glue only':>9} | " + " | ".join(f"start belongs to the rest for {share:.0%} of words" for share in SHARES))
    for hand in HANDS:
        halves = own_rest.page_halves(hand)
        row = [rest_adds(halves), rest_adds(rewritten(halves, 0.0, rng))] + [rest_adds(rewritten(halves, share, rng)) for share in SHARES]
        print(f"   {hand:5} | {row[0]:9.3f} | {row[1]:9.3f} | " + " | ".join(f"{value:43.3f}" for value in row[2:]))

    print("\n########## C. the commonest rests of the raw transcription: bare or with a start, by the end of the word before")
    table = own.seam_table()
    pages = label_pages.read()
    seen: dict[str, dict[str, Counter]] = {}
    firsts = {}
    for page in pages.values():
        if page.hand not in ("1", "2", "3", "5"):
            continue

        for line in page.lines:
            if not line.kind.startswith("P"):
                continue

            words = ["".join(word) for word in line.words]
            for before, word in zip(words, words[1:]):
                start, first, rest = own.shape(own.glyphs(word, True))
                end = own.glyphs(before, True)[-1]
                key = "".join(rest)
                firsts[key] = first
                for name, ends in AFTER:
                    if end in ends:
                        seen.setdefault(key, {}).setdefault(name, Counter())[start] += 1
    commonest = sorted(seen, key=lambda rest: -sum(sum(found.values()) for found in seen[rest].values()))[:RESTS_SHOWN]
    print(f"   {'rest':8} | " + " | ".join(f"after {name:12} bare / with a start (commonest)   table names" for name, _ in AFTER))
    for rest in commonest:
        cells = []
        for name, ends in AFTER:
            found = seen[rest].get(name, Counter())
            total = sum(found.values())
            with_start = Counter({start: times for start, times in found.items() if start != own.NONE})
            top = with_start.most_common(1)[0] if with_start else ("-", 0)
            named = Counter(own.named_by_cells(table, end, firsts[rest])[0] for end in ends if own.named_by_cells(table, end, firsts[rest]))
            cells.append(f"{found[own.NONE]:5} / {total - found[own.NONE]:5} ({top[0]:2} {top[1]:4}) {found[own.NONE] / total if total else 0:5.0%} bare   {' '.join(sorted(named)):10}")
        print(f"   {rest:8} | " + " | ".join(cells))


def seam(lines: list[list[own.Word]]) -> tuple[float, float]:
    both, rests = Counter(), Counter()
    for line in lines:
        for before, word in zip(line, line[1:]):
            if len(before) < 2 or len(word) < 2:
                continue

            start, first, _ = own.shape(word)
            both[before[-1], (start, first)] += 1
            rests[before[-1], first] += 1
    return own_rest.mutual(both), own_rest.mutual(rests)


def rest_adds(halves: tuple[list[own_rest.Row], list[own_rest.Row]]) -> float:
    scores = [own_rest.score(train, test, False) for train, test in (halves, halves[::-1])]
    words = sum(one.words for one in scores)
    return (sum(one.bits["EF"] for one in scores) - sum(one.bits["ER"] for one in scores)) / words


def rewritten(halves: tuple[list[own_rest.Row], list[own_rest.Row]], share: float, rng: random.Random) -> tuple[list[own_rest.Row], list[own_rest.Row]]:
    """
    Both halves with the starts dealt anew among the words of one cell; then, for rests chosen at random until
    they make up the share of the words, every word of the rest gets the one start drawn for that rest from the
    starts its first glyph carries.
    """
    rows = halves[0] + halves[1]
    dealt = own_rest.deal(rows, rng)
    by_first: dict[str, list[str]] = {}
    counts = Counter(row.rest for row in rows)
    for row in rows:
        by_first.setdefault(row.first, []).append(row.start)

    kinds = list(counts)
    rng.shuffle(kinds)
    own_start, covered = {}, 0
    for rest in kinds:
        if covered >= share * len(rows):
            break

        covered += counts[rest]
        own_start[rest] = None
    out = []
    for row in dealt:
        if row.rest in own_start:
            if own_start[row.rest] is None:
                own_start[row.rest] = rng.choice(by_first[row.first])
            row = own_rest.Row(row.end, row.first, own_start[row.rest], row.rest, row.written_first, row.written_rest)
        out.append(row)
    return out[: len(halves[0])], out[len(halves[0]) :]


if __name__ == "__main__":
    main()
