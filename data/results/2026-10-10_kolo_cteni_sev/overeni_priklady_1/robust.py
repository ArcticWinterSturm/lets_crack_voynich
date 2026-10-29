"""
What carries the contrast 'rare after a group, common later' on rings 1 and 3 of f57v, and does it depend on our
reading of the rings?

Question  The control (kinds.py) gives the contrast of the proposal (median after a group at most 2.5, later at
          least 40) in under one deal of a hundred, while the rarity of the word after a group alone is reached
          by one deal in six (deal.py). Which words carry it: the word after a group, the word before the next
          one, or both edges of a run of words against its inside?
Classes   after only, before only, between two groups, touching none; the rings closed. And by the length of
          the run of words between two groups.
Null      The groups stay, the 48 words are dealt over the 48 word places, DEALS times.
Counted   Mean rank of times in the book (1 = rarest of the 48) of a class against the words that touch no
          group, and of 'after only' against 'before only'; the share of deals with a difference as large. The
          same for runs of one or two words against runs of three or more.
Readings  ours     the rings as the project reads them (pack)
          ZL       the two loci of the transcription as they stand: every token of one glyph a mark, every
                   other token a word (vs, ar, yf, vo words; sal y, dy das, s aiin cut at the uncertain space)
Times in the book as written and with free variants merged over joined runs.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > robust_run.txt
"""

from __future__ import annotations

import base
import deal
import corpus
import random
import statistics

SEED = 5705
DEALS = 20000
SHORT = 2


def main() -> None:
    readings = {"ours": {name: base.rings()[name] for name in ("ring3", "ring1")}, "ZL": transcribed()}
    for reading, rings in readings.items():
        print(f"\n################ reading '{reading}'")
        for name, items in rings.items():
            print(f"   {name}: " + " ".join(f"[{text}]" if is_mark else text for text, is_mark in items))
        for way in ("written", "both"):
            report(rings, way)


def report(rings: dict[str, tuple[base.Item, ...]], way: str) -> None:
    words, classes, lengths = [], [], []
    for items in rings.values():
        for at, (text, is_mark) in enumerate(items):
            if is_mark:
                continue

            after, before = items[at - 1][1], items[(at + 1) % len(items)][1]
            words.append(text)
            classes.append("between" if after and before else "after" if after else "before" if before else "apart")
            lengths.append(run_length(items, at))

    times = [base.times(word, way) for word in words]
    print(f"\n   times in the book counted '{way}'")
    for kind in ("between", "after", "before", "apart"):
        print(f"      {kind:8} {base.summary([value for value, found in zip(times, classes) if found == kind])}")
    for size in sorted(set(lengths)):
        print(f"      runs of {size} words: {base.summary([value for value, found in zip(times, lengths) if found == size])}")

    rng = random.Random(SEED)
    real = contrasts(times, classes, lengths)
    dealt = [contrasts(rng.sample(times, len(times)), classes, lengths) for _ in range(DEALS)]
    for key, value in real.items():
        low = sum(row[key] <= value for row in dealt) / DEALS
        high = sum(row[key] >= value for row in dealt) / DEALS
        print(f"      {key:62} rings {value:+6.2f}   deals as low in {low:6.1%}, as high in {high:6.1%}")


def contrasts(times: list[int], classes: list[str], lengths: list[int]) -> dict[str, float]:
    rank = deal.ranks(times)

    def mean(kind: str) -> float:
        return statistics.mean(value for value, found in zip(rank, classes) if found == kind)

    short = [value for value, size in zip(rank, lengths) if size <= SHORT]
    long = [value for value, size in zip(rank, lengths) if size > SHORT]
    first = [value for value, kind, size in zip(rank, classes, lengths) if size > SHORT and kind == "after"]
    last = [value for value, kind, size in zip(rank, classes, lengths) if size > SHORT and kind == "before"]
    inner = [value for value, kind, size in zip(rank, classes, lengths) if size > SHORT and kind == "apart"]
    return {
        "mean rank: after only minus touching none": mean("after") - mean("apart"),
        "mean rank: before only minus touching none": mean("before") - mean("apart"),
        "mean rank: between two groups minus touching none": mean("between") - mean("apart"),
        "mean rank: after only minus before only": mean("after") - mean("before"),
        f"mean rank: runs of at most {SHORT} words minus longer runs": statistics.mean(short) - statistics.mean(long),
        f"runs longer than {SHORT}: first word minus inner words": statistics.mean(first) - statistics.mean(inner) if first and inner else 0.0,
        f"runs longer than {SHORT}: last word minus inner words": statistics.mean(last) - statistics.mean(inner) if last and inner else 0.0,
    }


def run_length(items: tuple[base.Item, ...], at: int) -> int:
    """
    How many words stand in the run of words around place at, the ring closed.
    """
    size = len(items)
    if all(not is_mark for _, is_mark in items):
        return size

    start = at
    while not items[(start - 1) % size][1]:
        start -= 1
    stop = at
    while not items[(stop + 1) % size][1]:
        stop += 1
    return stop - start + 1


def transcribed() -> dict[str, tuple[base.Item, ...]]:
    found: dict[str, list[base.Item]] = {"ring3": [], "ring1": []}
    for token in corpus.tokens():
        if token.page != base.PAGE or token.locus not in ("2", "4"):
            continue

        found["ring1" if token.locus == "2" else "ring3"].append((token.written, len(base.glyphs(token.written)) == 1))
    return {name: tuple(items) for name, items in found.items()}


if __name__ == "__main__":
    main()
