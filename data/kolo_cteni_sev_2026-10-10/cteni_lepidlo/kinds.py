"""
What a rest can be: three tables built on line f66r.51 and the first half of ring 3 only, each then used
unchanged on line f66r.50, the second half of ring 3, ring 1 and line f86v5.7; and the leaf written out as
pairs of places.

A rest is the word with its start taken off (glue.py). A rest is cut into units by one pattern read from the
left: head (bench, tall sign, bench), run of e (up to three), tail (a or o, strokes, d, closing sign, y); a
unit takes as much as it can and the next unit begins where it stops. A sign that fits nowhere is a unit '?'.

Table A  one sign for a rest: the different rests of the built part (free forms merged, a run of e as one e,
         d before a last y dropped), numbered as they come. A rest not in the table comes out as '?'.
Table B  a pair of places: the heads and the tails of the units of the built part, numbered as they come;
         a unit is written head-place . run of e . tail-place, a head or tail not in the table as '?'.
Table C  a count: the run of e and the strokes of the tail as two digits.
Beside   The same pair reading with the lists of the BOOK (form 'clean', hands 1, 2 and 3: heads and tails of
         rests of one unit, by how often they stand); the run of e against the tail; how many different
         (head with its run) and tails stand above 1 %; how much head, run and tail say about each other
         with the start on and off (bits over the pieces dealt anew among the words of the same page).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > kinds_run.txt
"""

from __future__ import annotations

import re
import math
import glue
import corpus
import random
import metrics
import label_pages
from rests import bare
from seam_left import mutual
from collections import Counter

UNIT = re.compile(r"((?:ch|sh)?(?:ckh|cth|cph|cfh|k|t|p|f)?(?:ch|sh)?)(e{0,3})((?:o|a)?i{0,3}d?(?:n|r|l|m|s)?y?)")
HANDS = "123"
SHUFFLES = 20
SEED = 20261012
DISC = 17


def main() -> None:
    table = glue.seam_table()
    parts = parts_of(table)
    built = [rest for name in ("f66r.51", "ring 3, first half") for rest in parts[name]]
    unseen = ("f66r.50", "ring 3, second half", "ring 1", "f86v5.7")

    print("########## the parts with the glue off (marks of the rings left out)")
    for name, rests in parts.items():
        print(f"   {name:20} " + " ".join(rests))

    print("\n########## table A: a rest is one sign")
    signs = {}
    for rest in built:
        signs.setdefault(bare(glue.dress_off(rest)), len(signs) + 1)
    print("   table: " + "  ".join(f"{form}={number}" for form, number in signs.items()))
    for name, rests in parts.items():
        read = [str(signs.get(bare(glue.dress_off(rest)), "?")) for rest in rests]
        print(f"   {name:20} {' '.join(read):60} read {len(read) - read.count('?')} of {len(read)}")

    print("\n########## table B: a rest is a pair of places (head . run of e . tail), built part only")
    heads, tails = {}, {}
    for rest in built:
        for head, _, tail in units(glue.dress_off(rest)):
            heads.setdefault(head, len(heads))
            tails.setdefault(tail, len(tails))
    print("   heads: " + "  ".join(f"{head or '0'}={number}" for head, number in heads.items()))
    print("   tails: " + "  ".join(f"{tail or '0'}={number}" for tail, number in tails.items()))
    for name, rests in parts.items():
        read = [written_as(units(glue.dress_off(rest)), heads, tails) for rest in rests]
        known = sum("?" not in one for one in read)
        single = sum(len(units(glue.dress_off(rest))) == 1 for rest in rests)
        print(f"   {name:20} {'  '.join(read)}")
        print(f"   {'':20} whole rests read {known} of {len(read)}; rests of one unit {single} of {len(read)}")

    print("\n########## table C: a rest is a count (run of e, strokes of the tail)")
    for name, rests in parts.items():
        print(f"   {name:20} " + " ".join("+".join(f"{len(run)}{tail.count('i')}" for _, run, tail in units(rest)) for rest in rests))

    book = [(page, "".join(word)) for page, lines in pages_of(HANDS).items() for line in lines for word in line]
    cut = [(page, glue.start_and_rest(word)[0], units(glue.start_and_rest(word)[1])) for page, word in book]
    one = [(page, start, found[0]) for page, start, found in cut if len(found) == 1 and found[0][0] != "?"]
    print(f"\n########## the lists of the book (form 'clean', hands 1, 2 and 3): {len(book)} words, {len(one)} ({len(one) / len(book):.0%}) rests of one unit")
    book_heads = Counter(unit[0] for _, _, unit in one)
    book_tails = Counter(unit[2] for _, _, unit in one)
    fronts = Counter((unit[0], len(unit[1])) for _, _, unit in one)
    old_fronts = Counter((start + unit[0], len(unit[1])) for _, start, unit in one)
    total = len(one)
    for label, seen in (("heads", book_heads), ("tails", book_tails)):
        ranked = seen.most_common()
        print(f"   {label}: {len(ranked)} different; above 1 %: {sum(times / total >= 0.01 for _, times in ranked)}; the {DISC} commonest cover {sum(times for _, times in ranked[:DISC]) / total:.1%}; bits {entropy(seen):.2f}")
        print("      " + "  ".join(f"{place}:{piece or '0'} {times / total:.1%}" for place, (piece, times) in enumerate(ranked[:DISC], 1)))
    for label, seen in (("head with its run of e", fronts), ("start + head with its run of e (the old front piece with the run)", old_fronts)):
        ranked = seen.most_common()
        print(f"   {label}: {len(ranked)} different; above 1 %: {sum(times / total >= 0.01 for _, times in ranked)}; the {DISC} commonest cover {sum(times for _, times in ranked[:DISC]) / total:.1%}; bits {entropy(seen):.2f}")
        print("      " + "  ".join(f"{place}:{(piece or '0') + 'e' * run} {times / total:.1%}" for place, ((piece, run), times) in enumerate(ranked[:22], 1)))

    print("\n   the run of e against the tail (rests of one unit): share of each run for the commonest tails")
    by_tail: dict[str, Counter] = {}
    for _, _, (_, run, tail) in one:
        by_tail.setdefault(tail, Counter())[len(run)] += 1
    for tail, _ in book_tails.most_common(DISC):
        seen = by_tail[tail]
        count = sum(seen.values())
        print(f"      {tail or '0':6} {count:5}  " + "  ".join(f"{run}: {seen[run] / count:4.0%}" for run in range(4)))

    print("\n   what the pieces of one word say about each other, bits over pieces dealt anew on the same page")
    rng = random.Random(SEED)
    pairs = {
        "start+head ~ tail (the old front and back piece)": [(page, start + unit[0], unit[2]) for page, start, unit in one],
        "head ~ tail (start off)": [(page, unit[0], unit[2]) for page, _, unit in one],
        "head with run ~ tail (start off)": [(page, (unit[0], unit[1]), unit[2]) for page, _, unit in one],
        "run of e ~ tail": [(page, unit[1], unit[2]) for page, _, unit in one],
        "head ~ run of e": [(page, unit[0], unit[1]) for page, _, unit in one],
        "start ~ tail": [(page, start, unit[2]) for page, start, unit in one],
        "start ~ head": [(page, start, unit[0]) for page, start, unit in one],
    }
    for label, rows in pairs.items():
        real = mutual(Counter((a, b) for _, a, b in rows))
        dealt = [mutual(Counter(dealt_on_page(rows, rng))) for _ in range(SHUFFLES)]
        print(f"      {label:52} {real:.3f} - {sum(dealt) / SHUFFLES:.3f} = {real - sum(dealt) / SHUFFLES:+.3f}")

    print("\n########## table B with the lists of the book: place of the head . run of e . place of the tail ('+' = beyond place 17, '?' = not in the book's lists)")
    head_place = {piece: place for place, (piece, _) in enumerate(book_heads.most_common(), 1)}
    tail_place = {piece: place for place, (piece, _) in enumerate(book_tails.most_common(), 1)}
    for name, rests in parts.items():
        print(f"   {name:20} " + "  ".join(placed(units(rest), head_place, tail_place) for rest in rests))

    print("\n########## the leaf f66r as pairs of places (lists of the book), line by line")
    leaf_pairs, leaf_units, leaf_words = Counter(), 0, 0
    for line in label_pages.read()["f66r"].lines:
        if not line.kind.startswith("P"):
            continue

        words = ["".join(word) for word in line.words]
        rests = [glue.start_and_rest(word)[1] for word in words]
        print(f"   {line.locus:8} " + "  ".join(placed(units(rest), head_place, tail_place) for rest in rests))
        for rest in rests:
            found = units(rest)
            leaf_words += 1
            leaf_units += len(found)
            leaf_pairs.update((head, tail) for head, _, tail in found)
    print(f"\n   leaf: {leaf_words} rests, {leaf_units} units, {len(leaf_pairs)} different pairs (head, tail); commonest: " + "  ".join(f"{head or '0'}.{tail or '0'} {times}" for (head, tail), times in leaf_pairs.most_common(20)))


def parts_of(table: dict) -> dict[str, list[str]]:
    """
    The rests of the built and the unseen parts, in order; marks of the rings are not rests.
    """
    parts = {}
    parts["f66r.51"] = [glue.start_and_rest(word)[1] for word in glue.LINE_51.split()]
    for name, ring in (("ring 3, first half", glue.RING3_FIRST_HALF), ("ring 3, second half", glue.RING3_SECOND_HALF), ("ring 1", glue.RING1)):
        parts[name] = [glue.start_and_rest(item)[1] for item, is_mark in glue.items(ring) if not is_mark and len(glue.raw(item)) > 1]
    for name in ("f66r.50", "f86v5.7"):
        words = glue.OPENINGS[name].split()
        parts[name] = [glue.start_and_rest(words[0][1:])[1]] + [glue.start_and_rest(word)[1] for word in words[1:]]
    return parts


def units(rest: str) -> list[tuple[str, str, str]]:
    found, place = [], 0
    while place < len(rest):
        unit = UNIT.match(rest, place)
        if unit is None or unit.end() == place:
            found.append(("?", "", rest[place]))
            place += 1
            continue

        found.append(unit.groups())
        place = unit.end()
    return found or [("", "", "")]


def written_as(found: list[tuple[str, str, str]], heads: dict[str, int], tails: dict[str, int]) -> str:
    return "+".join(f"{heads.get(head, '?')}.{len(run)}.{tails.get(tail, '?')}" for head, run, tail in found)


def placed(found: list[tuple[str, str, str]], heads: dict[str, int], tails: dict[str, int]) -> str:
    return "+".join(f"{place_of(heads, head)}.{len(run)}.{place_of(tails, tail)}" for head, run, tail in found)


def place_of(places: dict[str, int], piece: str) -> str:
    place = places.get(piece)
    return "?" if place is None else str(place) if place <= DISC else "+"


def pages_of(hands: str) -> dict[str, list[list[tuple[str, ...]]]]:
    pages: dict[str, list] = {}
    for paragraph in corpus.paragraph_tokens(hands=hands):
        for line in paragraph:
            words = [word for token in line for word in corpus.words_of(token, metrics.STACKS["clean"])]
            if words:
                pages.setdefault(line[0].page, []).append(words)
    return pages


def dealt_on_page(rows: list[tuple], rng: random.Random) -> list[tuple]:
    by_page: dict[str, list] = {}
    for page, _, other in rows:
        by_page.setdefault(page, []).append(other)
    for others in by_page.values():
        rng.shuffle(others)
    taken = Counter()
    out = []
    for page, one, _ in rows:
        out.append((one, by_page[page][taken[page]]))
        taken[page] += 1
    return out


def entropy(seen: Counter) -> float:
    total = sum(seen.values())
    return -sum(times / total * math.log2(times / total) for times in seen.values())


if __name__ == "__main__":
    main()
