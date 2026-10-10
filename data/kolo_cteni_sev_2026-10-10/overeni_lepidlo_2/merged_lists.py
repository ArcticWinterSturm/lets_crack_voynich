"""
The parts of the proposal read with the lists of the book when the free forms are merged in the lists too.

The proposal's table merges t as k, f as p, sh as ch, cth as ckh, cfh as cph and a run of strokes as one stroke;
its lists of the book do not. Here the lists are made both ways (form 'clean', hands 1, 2 and 3, rests of one
unit) and every part is read with them: lists above 1 % with the run counted with the head (the two places of
the title), the 17 commonest with the run, and 17 heads without the run with 17 tails (what gives 44 of 56).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > merged_lists_run.txt
"""

from __future__ import annotations

import lep
from collections import Counter

DISC = 17


def main() -> None:
    parts = {name: [lep.rest_of(word) for word in words] for name, words in lep.parts().items()}
    book = [lep.rest_of(word) for _, word in lep.book_words("123")]
    unseen = [rest for name in lep.UNSEEN for rest in parts[name]]
    print(f"   {'lists':44} {'sizes':>9} | " + " ".join(f"{name[:12]:>12}" for name in parts) + f" | {'unseen':>8} | whole book")
    for merge in (False, True):
        cut = [lep.units(lep.merged(rest) if merge else rest) for rest in book]
        one = [found[0] for found in cut if len(found) == 1 and found[0][0] != "?"]
        fronts, plain, tails = Counter((head, run) for head, run, _ in one), Counter(head for head, _, _ in one), Counter(tail for _, _, tail in one)
        lists = {
            "above 1 %, run with the head": (above(fronts), above(tails), True),
            "17 commonest, run with the head": (commonest(fronts), commonest(tails), True),
            "17 heads without run, 17 tails": (commonest(plain), commonest(tails), False),
        }
        for name, (heads, some_tails, with_run) in lists.items():
            read = lambda rests: sum(all(((head, run) if with_run else head) in heads and tail in some_tails for head, run, tail in lep.units(lep.merged(rest) if merge else rest)) for rest in rests)
            print(f"   {name + (', merged' if merge else ', not merged'):44} {len(heads):3} + {len(some_tails):3} | " + " ".join(f"{str(read(rests)) + ' / ' + str(len(rests)):>12}" for rests in parts.values()) + f" | {str(read(unseen)) + ' / ' + str(len(unseen)):>8} | {read(book) / len(book):.1%}")


def above(seen: Counter) -> set:
    total = sum(seen.values())
    return {piece for piece, times in seen.items() if times / total >= 0.01}


def commonest(seen: Counter) -> set:
    return {piece for piece, _ in seen.most_common(DISC)}


if __name__ == "__main__":
    main()
