"""
Is there a hidden stream of symbols behind the words, once the seam is taken out?

scripts/class_search.py (30 Sep 2026) looked for the split of the word types into K classes whose neighbours
know most about each other and found Voynich B no different from a simulated cipher "one letter a word" (held-out
gain 0.046 against 0.045). But the seam (the last glyph of a word steers the first glyph of the next) is itself
a bond between classes, and the search may have found nothing else. Here the same search is measured against a
null that keeps the seam exactly: inside every page the words are permuted only among places whose word has the
same first and the same last glyph (seam_shuffle of scripts/order_beyond_seam.py). What the text as written has
above that null is carried by which word stands where, not by its edges and not by its page.

Planted control: into the seam-kept shuffle of the same hand a Latin text is written one letter a word. Every
word type is dealt to a letter at random; at a place that carries a letter the word is replaced by a word of
that letter with the same first and last glyph (from the same page if there is one, else from the hand), so the
seam and the edges stay as they are. A share of the places carries letters, the rest stay as they were (nulls).

Classes are searched among the word types written at least FREQUENT times in the training half only; with every
type in the search (first run, 3 Oct 2026) the planted letters came out under the null, because two thousand
types dealt to twenty letters cannot be learnt from five thousand words.

Text: paragraph lines by hand, spaces made regular and free variants merged as in scripts/order_beyond_seam.py.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/class_seam.py [hands, default 1 2 3]
"""

from __future__ import annotations

import sys
import random
import statistics
import class_search
from lm_gain import read_text
from collections import Counter
from multiprocessing import Pool
from class_search import exchange
from collections import defaultdict
from order_beyond_seam import merge
from order_beyond_seam import voynich
from order_beyond_seam import respace
from class_search import held_out_gain
from order_beyond_seam import seam_shuffle

NULLS = 10
PLANTS = 3
SHARES = (1.0, 0.5, 0.25)
BLOCK = 20
SOURCE = "latin_herbarium_egerton747"
FREQUENT = 12
WORKERS = 3

Word = tuple[str, ...]
Page = list[list[Word]]


def main() -> None:
    hands = sys.argv[1:] or ["1", "2", "3"]
    jobs = [(hand, "written", 0.0, 0) for hand in hands]
    jobs += [(hand, "seam kept", 0.0, seed) for hand in hands for seed in range(NULLS)]
    jobs += [(hand, "planted", share, seed) for hand in hands for share in SHARES for seed in range(PLANTS)]
    with Pool(WORKERS) as pool:
        rows = pool.map(run, jobs)

    for hand in hands:
        mine = [row for row in rows if row["hand"] == hand]
        written = next(row for row in mine if row["kind"] == "written")
        nulls = [row["gain"] for row in mine if row["kind"] == "seam kept"]
        print(f"\n  hand {hand}: {written['words']} words, {written['types']} word types; held-out gain of the class bigram, bits a word")
        print(f"    as written                 {written['gain']:7.3f}   (train MI {written['train']:.3f})")
        print(f"    seam kept, {NULLS} shuffles     {statistics.fmean(nulls):7.3f} ± {statistics.stdev(nulls):.3f}   least {min(nulls):.3f}   most {max(nulls):.3f}   written above the null by {(written['gain'] - statistics.fmean(nulls)) / statistics.stdev(nulls):+.1f} sd")
        for share in SHARES:
            planted = [row for row in mine if row["kind"] == "planted" and row["share"] == share]
            gains = [row["gain"] for row in planted]
            print(f"    letters planted at {share:4.0%}    {statistics.fmean(gains):7.3f}   ({', '.join(f'{g:.3f}' for g in gains)})   places that got their letter {statistics.fmean(row['carried'] for row in planted):.0%}   above the most of the nulls in {sum(g > max(nulls) for g in gains)} of {len(gains)}")


def run(job: tuple[str, str, float, int]) -> dict:
    hand, kind, share, seed = job
    class_search.MIN_COUNT = FREQUENT
    rng = random.Random(f"{hand} {kind} {share} {seed}")
    pages = [[[merge(w) for w in line] for line in page] for page in respace(voynich()[hand])]
    carried = 0.0
    if kind != "written":
        pages = seam_shuffle(pages, rng)

    if kind == "planted":
        pages, carried = with_letters(pages, share, rng)

    lines = [["".join(w) for w in line] for page in pages for line in page if line]
    blocks = [lines[i : i + BLOCK] for i in range(0, len(lines), BLOCK)]
    train = [line for i, block in enumerate(blocks) if i % 2 == 0 for line in block]
    test = [line for i, block in enumerate(blocks) if i % 2 == 1 for line in block]
    partition, train_information = exchange(train, rng)
    words = [w for line in lines for w in line]
    return {"hand": hand, "kind": kind, "share": share, "gain": held_out_gain(train, test, partition), "train": train_information, "carried": carried, "words": len(words), "types": len(set(words))}


def with_letters(pages: list[Page], share: float, rng: random.Random) -> tuple[list[Page], float]:
    """
    Write a Latin text into the pages one letter a word; returns the pages and the share of the letter places
    where a word of the right letter with the right edges was found.
    """
    letters = [c for c in "".join(read_text(SOURCE)) if c.isalpha()]
    alphabet = sorted(set(letters))
    frequency = Counter(w for page in pages for line in page for w in line)
    letter_of = {w: rng.choice(alphabet) for w in frequency}
    in_hand = defaultdict(list)
    for w in frequency:
        in_hand[w[0], w[-1], letter_of[w]].append(w)

    feed = iter(letters)
    out, wanted, found = [], 0, 0
    for page in pages:
        on_page = defaultdict(set)
        for line in page:
            for w in line:
                on_page[w[0], w[-1], letter_of[w]].add(w)

        new_page = []
        for line in page:
            new_line = []
            for w in line:
                if rng.random() >= share:
                    new_line.append(w)
                    continue

                wanted += 1
                key = (w[0], w[-1], next(feed))
                options = sorted(on_page[key]) or in_hand[key]
                if not options:
                    new_line.append(w)
                    continue

                found += 1
                new_line.append(rng.choices(options, weights=[frequency[o] for o in options])[0])
            new_page.append(new_line)
        out.append(new_page)
    return out, found / max(wanted, 1)


if __name__ == "__main__":
    main()
