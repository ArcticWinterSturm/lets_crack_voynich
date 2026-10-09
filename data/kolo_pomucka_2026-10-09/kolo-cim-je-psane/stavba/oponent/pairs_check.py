"""
Are the words on the two sides of a group of marks on the wheel of f57v more alike than words dealt anew
because of the marks, and does a lone sign the book does not write stand between two words that begin alike?
(Opponent's check of the finder's claims 10, 12 and 13.)

Question  The finder: the 21 pairs across marks have a summed likeness of 5.54 against 3.84 when the words
          are dealt anew in their ring (2.9 %), the twelve mixed ones 3.54 against 1.71 (0.5 %); three of the
          four lone signs the book does not write stand between words with the same first two glyphs (none
          of 5 000 deals). Doubts:
          (1) the likeness is one of eight (ten) measures in three kinds of pairs and two choices of pairs;
          (2) words side by side are above the deal too (7.09 against 5.70): is "across marks" more than
              "neighbours"? The book is known to bring a core back within a few words (the echo);
          (3) two of the three lone signs are the seam of the ring (the last and the first word of rings 1
              and 3, known from the working page), one stands on two words we joined ourselves (saiin,
              saly), and two lie in one cluster of words in da- at the end of ring 3;
          (4) the classes of signs behind "no pair has the same order of classes" are the finder's.
Measures  The finder's (pairs.relations): likeness of two words is one minus the edit distance over the
          longer length. Here: its sum over the pairs across marks, over the pairs side by side, over both,
          and the difference of the two means.
Null      The words of every ring dealt anew among the places of its words (pairs.dealt), DEALS times; for
          the lone signs also dealt only inside ring and quarter (pairs.dealt_in_quarters).
Looks     Every measure of the finder in every kind of pairs and both choices of pairs: how often a wheel
          dealt anew has somewhere a tail share as small as the smallest of the wheel. Counted for the eight
          measures she had before the run and for all ten.
Known     The book, where the echo of neighbours is known: units of two glyphs and more that stand next to
answer    each other in a locus of circles and rays, and in a line of paragraphs of hand 1; the mean likeness
          of neighbours over that of the same units dealt anew inside the locus. And as many neighbouring
          pairs as the wheel has, drawn from the book SAMPLES times: where the sums of the wheel lie.
Control   The lone signs: the same count on the wheel as the transliteration splits it (loci 2 and 4, a unit
          of two glyphs and more is a word).

Prediction (poznamky.txt, P10 and P11, written before the first run): the pairs across marks and the pairs
side by side do not differ in likeness per pair (inside the null, over 20 %); neighbours in the book are more
alike than dealt units by a share like the wheel's; as the transliteration splits the ring two of the four
lone signs are left.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<the finder's folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/pairs_check.py > <this folder>/pairs_check_run.txt
"""

from __future__ import annotations

import pairs
import bisect
import corpus
import places
import random
import material
import functools
import statistics
from collections import defaultdict

DEALS = 3000
SAMPLES = 3000
SHUFFLES = 10
LATE = ("the same first two glyphs (added after reading the list)", "the same last two glyphs (added after reading the list)")
LONE = ("v", "x", "?")
COARSE = dict(pairs.CLASSES, d="C", y="V")
TEXT_LOCI = ("2", "4")

Glyphs = tuple[str, ...]


def main() -> None:
    layout = places.Layout()
    texts = {ring: [corpus.glyphs_of(item.text, False) for item in layout.words[ring]] for ring in places.RINGS}
    common = functools.lru_cache(maxsize=None)(lambda word: material.stands_elsewhere("".join(word)) > material.FEW)
    dealer = random.Random("pairs check")
    deals = [pairs.dealt(texts, dealer) for _ in range(DEALS)]

    neighbours_or_marks(layout, texts, deals)
    looks(layout, texts, deals, common)
    echo_of_the_book(layout, texts, dealer)
    lone_signs(layout, texts, deals, dealer)
    classes_of_signs(layout, texts, deals)


def neighbours_or_marks(layout: places.Layout, texts: pairs.Texts, deals: list[pairs.Texts]) -> None:
    print("# 1. Across marks or simply neighbours? Likeness of the glyphs\n")
    seen = likenesses(layout, texts)
    nulls = [likenesses(layout, deal) for deal in deals]
    for name, value in seen.items():
        null = sorted(found[name] for found in nulls)
        print(f"  {name:<52} wheel {value:>6.3f}; dealt mean {sum(null) / len(null):>6.3f}; as much or more {as_much(value, null):>6.1%}; as little or less {as_little(value, null):>6.1%}")
    print()


def likenesses(layout: places.Layout, texts: pairs.Texts) -> dict[str, float]:
    across = [pairs.likeness(first, second) for first, second in pairs.across_marks(layout, texts)]
    beside = [pairs.likeness(first, second) for first, second in pairs.side_by_side(layout, {ring: texts[ring] for ring in places.RINGS})]
    text_rings = [pairs.likeness(texts[ring][at], texts[ring][(at + 1) % len(texts[ring])]) for ring in places.TEXT_RINGS for at, marks in enumerate(layout.marks_after[ring]) if not marks]
    return {
        "across marks, summed (21 pairs)": sum(across),
        "side by side, rings 1, 3 and 4, summed (31 pairs)": sum(beside),
        "side by side, rings 1 and 3, summed": sum(text_rings),
        "all neighbours of rings 1 and 3, summed": sum(across) + sum(text_rings),
        "mean across marks minus mean side by side (1, 3)": statistics.fmean(across) - statistics.fmean(text_rings),
    }


def looks(layout: places.Layout, texts: pairs.Texts, deals: list[pairs.Texts], common) -> None:
    """
    Every measure of the finder in every kind of pairs and both choices: the smallest tail share of the wheel
    against the smallest of wheels dealt anew.
    """
    choices = {"all": lambda pair: True, "mixed": lambda pair: common(pair[0]) != common(pair[1])}
    table = lambda found: {(kind, choice, measure): value for kind, find in pairs.KINDS.items() for choice, chosen in choices.items() for measure, value in pairs.relations([pair for pair in find(layout, found) if chosen(pair)]).items() if measure != "pairs"}
    seen = table(texts)
    dealt = [table(deal) for deal in deals]
    nulls = {key: sorted(found[key] for found in dealt) for key in seen}
    print("# 2. How many looks: the finder's measures in three kinds of pairs and two choices of pairs, upper tail\n")
    for said, keys in (("the eight measures she had before the run", [key for key in seen if key[2] not in LATE]), ("all ten measures", list(seen))):
        smallest = min(keys, key=lambda key: as_much(seen[key], nulls[key]))
        level = as_much(seen[smallest], nulls[smallest])
        as_small = sum(min(as_much(found[key], nulls[key]) for key in keys) <= level for found in dealt)
        print(f"  {said}: {len(keys)} looks; the smallest tail share of the wheel {level:.2%} ({smallest[0]}, {smallest[1]} pairs, {smallest[2]}); wheels dealt anew with a tail share as small somewhere: {as_small / len(dealt):.1%}")
    print()


def echo_of_the_book(layout: places.Layout, texts: pairs.Texts, dealer: random.Random) -> None:
    """
    Neighbours in the book: how much more alike than the same units dealt anew inside their locus, and where
    the sums of the wheel lie among as many neighbouring pairs of the book.
    """
    wheel = likenesses(layout, texts)
    sizes = {"across marks, summed (21 pairs)": 21, "side by side, rings 1, 3 and 4, summed (31 pairs)": 31}
    print("# 3. The echo of neighbours in the book (units of two glyphs and more, next to each other in a locus)\n")
    for said, wanted in (("circles and rays", lambda token: token.kind in "CR"), ("paragraphs of hand 1", lambda token: token.kind == "P" and token.hand == "1")):
        lines: dict[tuple[str, str], list[Glyphs]] = defaultdict(list)
        for token in corpus.tokens():
            if token.page == material.WHEEL or token.noise != "-" or not wanted(token):
                continue

            unit = corpus.glyphs_of(token.written, False)
            if len(unit) > 1:
                lines[token.page, token.locus].append(unit)
        near = [pairs.likeness(first, second) for line in lines.values() for first, second in zip(line, line[1:])]
        far = []
        for line in lines.values():
            for _ in range(SHUFFLES):
                mixed = dealer.sample(line, len(line))
                far += [pairs.likeness(first, second) for first, second in zip(mixed, mixed[1:])]
        cells = []
        for name, size in sizes.items():
            sums = sorted(sum(dealer.sample(near, size)) for _ in range(SAMPLES))
            cells.append(f"{size} neighbouring pairs of the book: {sums[len(sums) // 40]:.2f} / {statistics.median(sums):.2f} / {sums[-len(sums) // 40]:.2f} (2.5 %, median, 97.5 %), as much as the wheel ({wheel[name]:.2f}) or more {as_much(wheel[name], sums):.1%}")
        print(f"  {said}: {len(near)} neighbouring pairs, mean likeness {statistics.fmean(near):.3f}; dealt anew inside the locus {statistics.fmean(far):.3f}; ratio {statistics.fmean(near) / statistics.fmean(far):.2f}")
        for cell in cells:
            print(f"    {cell}")
    across, beside = wheel["across marks, summed (21 pairs)"], wheel["side by side, rings 1, 3 and 4, summed (31 pairs)"]
    print(f"  wheel: mean likeness across marks {across / 21:.3f}, side by side {beside / 31:.3f}; the finder's deal gives 3.84 / 21 = {3.84 / 21:.3f} and 5.70 / 31 = {5.70 / 31:.3f}\n")


def lone_signs(layout: places.Layout, texts: pairs.Texts, deals: list[pairs.Texts], dealer: random.Random) -> None:
    print("# 4. A lone sign the book does not write between two words that begin alike\n")
    lone = lambda found: [(before, marks, after) for before, marks, after in found if len(marks) == 1 and marks[0] in pairs.LONE]
    count = lambda found: sum(before[:2] == after[:2] for before, _, after in lone(found))
    groups = pairs.across_with_marks(layout, texts)
    print("  our reading: " + "; ".join(f"{''.join(before)} [{marks[0]}] {''.join(after)}{' *' if before[:2] == after[:2] else ''}" for before, marks, after in lone(groups)))
    seen = count(groups)
    null = sorted(count(pairs.across_with_marks(layout, deal)) for deal in deals)
    in_quarters = sorted(count(pairs.across_with_marks(layout, pairs.dealt_in_quarters(layout, texts, dealer))) for _ in range(DEALS))
    print(f"    same first two glyphs {seen} of {len(lone(groups))}; dealt in the ring: mean {sum(null) / len(null):.2f}, as many or more {as_much(seen, null):.2%}; dealt inside ring and quarter: mean {sum(in_quarters) / len(in_quarters):.2f}, as many or more {as_much(seen, in_quarters):.2%}")
    single = [(before, marks, after) for before, marks, after in groups if len(marks) == 1]
    print(f"    every group of one mark ({len(single)}): " + "; ".join(f"{''.join(before)} [{marks[0]}] {''.join(after)}{' *' if before[:2] == after[:2] else ''}" for before, marks, after in single))
    every = lambda found: sum(before[:2] == after[:2] for before, marks, after in found if len(marks) == 1)
    null = sorted(every(pairs.across_with_marks(layout, deal)) for deal in deals)
    print(f"    same first two glyphs {every(groups)} of {len(single)}; dealt in the ring: mean {sum(null) / len(null):.2f}, as many or more {as_much(every(groups), null):.2%}")

    rings = {locus: [(corpus.glyphs_of(token.written, False), token.noise) for token in corpus.tokens() if token.page == material.WHEEL and token.locus == locus] for locus in TEXT_LOCI}
    words = {locus: [unit for unit, noise in items if is_word(unit, noise)] for locus, items in rings.items()}
    found = across_lone(rings, words)
    print("\n  as the transliteration splits the rings (a unit of two glyphs and more is a word; ? is the sign 172): " + "; ".join(f"{''.join(before)} [{mark}] {''.join(after)}{' *' if before[:2] == after[:2] else ''}" for before, mark, after in found))
    seen = sum(before[:2] == after[:2] for before, _, after in found)
    null = sorted(sum(before[:2] == after[:2] for before, _, after in across_lone(rings, {locus: dealer.sample(units, len(units)) for locus, units in words.items()})) for _ in range(DEALS))
    print(f"    same first two glyphs {seen} of {len(found)}; words dealt in the ring: mean {sum(null) / len(null):.2f}, as many or more {as_much(seen, null):.2%}\n")


def is_word(unit: Glyphs, noise: str) -> bool:
    return noise != "unreadable" and len(unit) > 1


def across_lone(rings: dict[str, list[tuple[Glyphs, str]]], words: dict[str, list[Glyphs]]) -> list[tuple[Glyphs, str, Glyphs]]:
    """
    The word before and the word behind every group of marks that is one sign the book does not write, round
    the ring; the words of the ring are taken in the order given (dealt or as they stand).
    """
    out = []
    for locus, items in rings.items():
        order = iter(words[locus])
        placed = [(next(order) if is_word(unit, noise) else None, unit) for unit, noise in items]
        size = len(placed)
        for at, (word, unit) in enumerate(placed):
            if word is not None or "".join(unit) not in LONE:
                continue

            before, behind = placed[(at - 1) % size][0], placed[(at + 1) % size][0]
            if before is not None and behind is not None:
                out.append((before, "".join(unit), behind))
    return out


def classes_of_signs(layout: places.Layout, texts: pairs.Texts, deals: list[pairs.Texts]) -> None:
    """
    "No pair has the same order of classes of signs" with coarser classes: d with the closing glyphs, y with
    a and o.
    """
    coarse = functools.lru_cache(maxsize=None)(lambda word: tuple("I" if glyph.startswith("i") else COARSE.get(glyph, glyph) for glyph in word))
    print("# 5. The same order of classes of signs, with the finder's classes and with coarser ones (d a closing glyph, y with a and o)\n")
    for kind, find in pairs.KINDS.items():
        for said, classes in (("the finder's classes", pairs.classes), ("coarser classes", coarse)):
            same = [(first, second) for first, second in find(layout, texts) if classes(first) == classes(second)]
            null = sorted(sum(classes(first) == classes(second) for first, second in find(layout, deal)) for deal in deals)
            print(f"  {kind:<14}{said:<22}{len(same)} pairs ({', '.join(''.join(first) + ' ' + ''.join(second) for first, second in same) or '-'}); dealt mean {sum(null) / len(null):.2f}, as many or more {as_much(len(same), null):.1%}")
    print()


def as_much(seen: float, null: list[float]) -> float:
    return (len(null) - bisect.bisect_left(null, seen)) / len(null)


def as_little(seen: float, null: list[float]) -> float:
    return bisect.bisect_right(null, seen) / len(null)


if __name__ == "__main__":
    main()
