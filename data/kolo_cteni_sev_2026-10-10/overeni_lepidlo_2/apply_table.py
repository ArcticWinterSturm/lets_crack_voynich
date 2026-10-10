"""
The table and the steps of the proposal 'A rest is a pair of places' applied by my own parser.

Asked    1. Does the built part, read with the table of the proposal, come out as claimed, and is the table
            what its own recipe gives (heads and tails of the units of the built part, numbered as they come)?
         2. Do the unseen parts come out as claimed (39 of 56 rests read whole; 44 of 56 with the seventeen
            commonest heads and tails of the book)?
         3. What comes out on parts the reader did not use: the words of ring 4 and the word outside the
            wheel, the two lines of f86v6 that carry the words of ring 3, the first paragraph of the book
            (f1r, hand 1), the other side of the wheel leaf (f57r), the rest of leaf f66r, and every page.
         4. The proposal's own way to die: 'a part of the book where more than a quarter of the rests need a
            head or tail outside the two short lists'. Counted for every page with at least FLOOR rests, for
            every hand and for the whole book, with three pairs of lists.
Lists    built      the table of the proposal: 5 heads, 13 tails, free forms merged
         book 17    the 17 commonest heads (without the run) and the 17 commonest tails of the book, as the
                    reader counted them: form 'clean', hands 1, 2 and 3, rests of one unit, not merged
         title 1 %  what the title says: head WITH its run of e above 1 % (16) and tail above 1 % (15)
         title 17   the 17 commonest heads with run and the 17 commonest tails
Merged   the built table merges t as k, f as p, sh as ch, cth as ckh, cfh as cph and a run of strokes as one
         stroke; the book lists do not (the reader's choice, kept so that his numbers can be compared).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > apply_table_run.txt
"""

from __future__ import annotations

import lep
import label_pages
from collections import Counter

FLOOR = 30
QUARTER = 0.25
DISC = 17
CLAIMED = {
    "f66r.51": "0.0.0  1.1.1+2.1.2  2.2.3+0.0.4  2.0.5  2.1.6  2.2.6  2.0.5  2.1.6  3.0.3",
    "ring 3, first half": "0.0.7  2.1.2  4.1.2  1.1.8  2.2.9  0.0.10+2.2.11  2.1.3+0.0.4  0.0.4+0.0.12  1.1.3+0.0.7  0.3.1+2.0.2",
    "f66r.50": "0.0.7  2.2.6  4.1.6  1.0.?+?.0.1  1.1.1+4.0.2  1.0.3+0.0.6  4.1.8  1.0.11+4.0.3  2.1.3+0.0.5+0.0.8",
    "ring 3, second half": "0.2.9+0.0.5  3.0.?  2.1.3+0.0.4  0.0.5  0.0.7  0.0.7  2.0.5  0.0.4+0.0.?",
    "ring 1": "0.0.?  0.0.?+0.1.12  2.2.8  0.0.?+0.1.1+4.2.8  0.0.12  2.1.2  0.1.1+?.0.?  0.0.?+2.1.3+0.0.?  ?.0.11  0.0.4  0.0.3+0.0.5  2.0.2  0.0.0  2.1.2  1.0.6  2.0.5+0.0.8  2.0.2  4.0.1+1.0.2  ?.0.7  0.0.5  2.0.4+0.0.?  2.2.2  0.0.4+0.0.?  2.0.4  2.0.5  2.0.5  ?.1.5  0.0.2+0.0.3+0.0.?  1.1.?  0.0.7",
    "f86v5.7": "0.0.7  2.2.6  4.1.2  ?.0.?  2.0.11  3.0.6  4.2.2  1.0.3+0.0.4  4.0.1+?.0.2",
}


def main() -> None:
    parts = lep.parts()
    heads = {head: number for number, head in enumerate(lep.HEADS)}
    tails = {tail: number for number, tail in enumerate(lep.TAILS)}

    print("########## 1. the table of the proposal against its own recipe")
    own_heads, own_tails, built_units = {}, {}, 0
    for name in lep.BUILT:
        for word in parts[name]:
            for head, _, tail in lep.units(lep.merged(lep.rest_of(word))):
                own_heads.setdefault(head, len(own_heads))
                own_tails.setdefault(tail, len(own_tails))
                built_units += 1
    print(f"   heads from the built part: {' '.join(head or '0' for head in own_heads)}   same as the proposal: {own_heads == heads}")
    print(f"   tails from the built part: {' '.join(tail or '0' for tail in own_tails)}   same as the proposal: {own_tails == tails}")
    built_rests = sum(len(parts[name]) for name in lep.BUILT)
    print(f"   built part: {built_rests} rests, {built_units} units; the table has {len(heads)} heads and {len(tails)} tails, {len(heads) + len(tails)} entries")

    print("\n########## 2. every part read with the table of the proposal, against what the proposal claims")
    whole_unseen = units_unseen = known_unseen = 0
    for name, words in parts.items():
        cut = [lep.units(lep.merged(lep.rest_of(word))) for word in words]
        read = "  ".join(lep.numbered(found, heads, tails) for found in cut)
        whole = sum(lep.reads_whole(found, heads, tails) for found in cut)
        single = sum(len(found) == 1 for found in cut)
        all_units = sum(len(found) for found in cut)
        known = sum(head in heads and tail in tails for found in cut for head, _, tail in found)
        print(f"   {name:20} rests: {' '.join(''.join(lep.rest_of(word)) for word in words)}")
        print(f"   {'':20} {read}")
        print(f"   {'':20} as claimed: {read == CLAIMED[name]}; rests read whole {whole} of {len(cut)}; rests of one unit {single} of {len(cut)}; units read {known} of {all_units}")
        if name in lep.UNSEEN:
            whole_unseen, units_unseen, known_unseen = whole_unseen + whole, units_unseen + all_units, known_unseen + known
    unseen_rests = sum(len(parts[name]) for name in lep.UNSEEN)
    print(f"   unseen together: rests read whole {whole_unseen} of {unseen_rests}; units read {known_unseen} of {units_unseen}")
    with_p = lep.parts(paragraph_letter_off=False)
    for name in ("f66r.50", "f86v5.7"):
        found = lep.units(lep.merged(lep.rest_of(with_p[name][0])))
        print(f"   {name} with the paragraph letter left on: first rest {''.join(lep.rest_of(with_p[name][0]))} = {lep.numbered(found, heads, tails)}")

    print("\n########## 3. the lists of the book (form 'clean', hands 1, 2 and 3, rests of one unit, not merged)")
    lists = book_lists("123")
    for name, (some_heads, some_tails, with_run) in lists.items():
        print(f"   {name:10} heads{' with run' if with_run else ''} ({len(some_heads)}): {' '.join(shown(head) for head in some_heads)}")
        print(f"   {'':10} tails ({len(some_tails)}): {' '.join(tail or '0' for tail in some_tails)}")

    print("\n########## 4. rests read whole, by part and by pair of lists")
    more = dict(parts)
    more["ring 4 and dairal"] = lep.ring_words(lep.RING4) + [lep.glyphs(lep.OUTSIDE)]
    pages = label_pages.read()
    text = {name: [line for line in page.lines if line.kind.startswith("P")] for name, page in pages.items()}
    more["f86v6.36 and f86v6.40"] = [word for line in text["f86v6"] if line.locus in ("f86v6.36", "f86v6.40") for word in line.words]
    more["f1r, first paragraph (lines 1 to 5)"] = [word for line in text["f1r"][:5] for word in line.words]
    more["f57r, whole page"] = [word for line in text["f57r"] for word in line.words]
    more["f66r, lines 52 to 81"] = [word for line in text["f66r"] if line.locus not in ("f66r.50", "f66r.51") for word in line.words]
    print(f"   {'part':38} {'rests':>5} {'one unit':>8} | {'built':>9} {'book 17':>9} {'title 1 %':>9} {'title 17':>9}")
    for name, words in more.items():
        print(f"   {name:38} {len(words):5} {one_unit(words):8} | " + " ".join(f"{count(words, name_of_lists, lists, heads, tails):>9}" for name_of_lists in ("built", "book 17", "title 1 %", "title 17")))
    unseen_words = [word for name in lep.UNSEEN for word in parts[name]]
    print(f"   {'unseen together':38} {len(unseen_words):5} {one_unit(unseen_words):8} | " + " ".join(f"{count(unseen_words, name_of_lists, lists, heads, tails):>9}" for name_of_lists in ("built", "book 17", "title 1 %", "title 17")))

    print(f"\n########## 5. the proposal's own way to die: parts where more than a quarter of the rests need a head or tail outside the lists (pages with at least {FLOOR} rests)")
    by_hand: dict[str, list] = {}
    for name, page in pages.items():
        words = [word for line in text[name] for word in line.words]
        by_hand.setdefault(page.hand, []).append((name, words))
    for name_of_lists in ("built", "book 17", "title 1 %", "title 17"):
        print(f"   lists '{name_of_lists}'")
        for hand in sorted(by_hand):
            everything = [word for _, words in by_hand[hand] for word in words]
            if len(everything) < FLOOR:
                continue

            shares = [(1 - read_whole(words, name_of_lists, lists, heads, tails) / len(words), name) for name, words in by_hand[hand] if len(words) >= FLOOR]
            dead = [name for share, name in shares if share > QUARTER]
            outside = 1 - read_whole(everything, name_of_lists, lists, heads, tails) / len(everything)
            low, high = min(shares), max(shares)
            print(f"      hand {hand}: {len(everything):6} rests, outside the lists {outside:5.1%}; pages above a quarter {len(dead):3} of {len(shares):3}; best page {low[1]} {low[0]:.1%}, worst page {high[1]} {high[0]:.1%}")
        everything = [word for group in by_hand.values() for _, words in group for word in words]
        print(f"      whole book: {len(everything)} rests, outside the lists {1 - read_whole(everything, name_of_lists, lists, heads, tails) / len(everything):.1%}")


def book_lists(hands: str) -> dict[str, tuple[tuple, tuple, bool]]:
    """
    The pairs of lists of the book, each as heads, tails and whether the head carries its run of e.
    """
    one = [found[0] for found in (lep.units(lep.rest_of(word)) for _, word in lep.book_words(hands)) if len(found) == 1 and found[0][0] != "?"]
    total = len(one)
    plain, tails, with_run = Counter(head for head, _, _ in one), Counter(tail for _, _, tail in one), Counter((head, run) for head, run, _ in one)
    return {
        "book 17": (tuple(head for head, _ in plain.most_common(DISC)), tuple(tail for tail, _ in tails.most_common(DISC)), False),
        "title 1 %": (tuple(piece for piece, times in with_run.most_common() if times / total >= 0.01), tuple(tail for tail, times in tails.most_common() if times / total >= 0.01), True),
        "title 17": (tuple(piece for piece, _ in with_run.most_common(DISC)), tuple(tail for tail, _ in tails.most_common(DISC)), True),
    }


def shown(head) -> str:
    return (head[0] or "0") + "e" * head[1] if isinstance(head, tuple) else head or "0"


def read_whole(words: list, name_of_lists: str, lists: dict, heads: dict, tails: dict) -> int:
    """
    How many of the words have a rest whose every unit has its head and its tail in the lists.
    """
    if name_of_lists == "built":
        return sum(lep.reads_whole(lep.units(lep.merged(lep.rest_of(word))), heads, tails) for word in words)

    some_heads, some_tails, with_run = lists[name_of_lists]
    return sum(all(((head, run) if with_run else head) in some_heads and tail in some_tails for head, run, tail in lep.units(lep.rest_of(word))) for word in words)


def count(words: list, name_of_lists: str, lists: dict, heads: dict, tails: dict) -> str:
    return f"{read_whole(words, name_of_lists, lists, heads, tails)} / {len(words)}"


def one_unit(words: list) -> int:
    return sum(len(lep.units(lep.rest_of(word))) == 1 for word in words)


if __name__ == "__main__":
    main()
