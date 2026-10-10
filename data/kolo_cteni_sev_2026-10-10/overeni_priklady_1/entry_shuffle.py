"""
Control of the proposal 'priklady': the same entries with the words of every entry in shuffled order.

Question  The proposal says the specimen of a key is the word right after the group and that it is the odd one
          of the entry. If the place right after the group matters, an entry whose words stand in an order
          drawn by lot must show less of it. Entries of one word cannot change; all the weight is on the
          eleven entries of two words or more.
Null      Every entry of rings 1 and 3 keeps its group and its words; the words of the entry are put in an
          order drawn by lot, SHUFFLES times. The header of ring 3 stays out, as in the reader's cut.
Counted   For the 20 words right after a group: how many the book writes nowhere else, how many at most five
          times, their median, and the contrast of the proposal (median after a group at most as high as on
          the rings and median of the later words at least as high as on the rings). Times in the book as
          written and with free variants merged over joined runs. Beside it: how many rests right after a
          group begin with one of the reader's rare signs (o e l r p), and the mirror of the proposal, how
          many last words of the entries of two words or more the book writes nowhere else.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > entry_shuffle_run.txt
"""

from __future__ import annotations

import base
import random
import statistics

SEED = 5707
SHUFFLES = 20000
RARE = set("oelrp")


def main() -> None:
    found = [words for name in ("ring3", "ring1") for marks, words in base.entries(base.rings()[name]) if marks and words]
    for way in ("written", "both"):
        rng = random.Random(SEED)
        times = [[(base.times(word, way), base.rest_first(word) in RARE) for word in words] for words in found]
        real = measured(times)
        expected = sum(sum(value == 0 for value, _ in entry) / len(entry) for entry in times)
        dealt = [measured([rng.sample(entry, len(entry)) for entry in times]) for _ in range(SHUFFLES)]
        print(f"\ntimes in the book counted '{way}': {len(times)} entries, {sum(len(entry) > 1 for entry in times)} of two words or more")
        print(f"   words nowhere else right after a group: rings {real['nowhere']}, a word of the entry drawn by lot gives {expected:.2f} on average")
        rows = (
            ("nowhere", "after a group, nowhere else", False),
            ("five", "after a group, at most five times", False),
            ("median", "after a group, median", True),
            ("sign", "after a group, rest begins with o e l r p", False),
            ("last", "last word of an entry of two or more, nowhere else", False),
        )
        for key, label, low in rows:
            values = [row[key] for row in dealt]
            share = sum(value <= real[key] if low else value >= real[key] for value in values) / SHUFFLES
            print(f"   {label:52}: rings {real[key]:5.1f}, shuffled entries {statistics.mean(values):5.2f} on average, as far out in {share:6.1%}")
        contrast = sum(row["median"] <= real["median"] and row["later"] >= real["later"] for row in dealt) / SHUFFLES
        print(f"   contrast (median after a group at most {real['median']}, later words at least {real['later']}): shuffled entries reach it in {contrast:6.1%}")


def measured(times: list[list[tuple[int, bool]]]) -> dict[str, float]:
    first = [entry[0][0] for entry in times]
    later = [value for entry in times for value, _ in entry[1:]]
    return {
        "nowhere": sum(value == 0 for value in first),
        "five": sum(value <= 5 for value in first),
        "median": statistics.median(first),
        "later": statistics.median(later),
        "sign": sum(entry[0][1] for entry in times),
        "last": sum(entry[-1][0] == 0 for entry in times if len(entry) > 1),
    }


if __name__ == "__main__":
    main()
