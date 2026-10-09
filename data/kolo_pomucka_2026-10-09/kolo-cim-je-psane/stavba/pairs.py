"""
Does the wheel of f57v carry pairs "open form -> enciphered form"? (RemoteFox, 9 Oct 2026: is the cipher
aid itself enciphered; the working page already has that a pair of marks "dresses" the word behind it only
at o d okeeod and l o lkeeol, I68; this goes on from there.)

Reading   If the aid carried examples of a conversion, neighbouring items would be one a common word of the
          book and the other a word the book does not have, and the two would stand in one steady relation:
          the same length, the same order of classes of signs, a steady shift along the row of seventeen, or
          the marks between them as the key that turns one into the other.
Pairs     side by side   two words of a ring with nothing between them (rings 1, 3 and 4);
          across marks   a word, a group of marks, the next word (rings 1 and 3);
          on one ray     a word of ring 3 and the word of ring 1 that lies over its middle.
Measures  mixed          pairs of one own word and one that is not, under every labelling of places.py (a
                         unit the form of the book does not have, six forms, variants as they are and
                         merged; elsewhere FEW times at most; not of the pattern; rung D);
          relation       same number of glyphs; same order of classes of signs (tall, bench, e, a/o, run of
                         i, d, closing glyph, y, q); likeness of the glyphs and of the classes (one minus
                         the edit distance over the longer length); the signs of the row of seventeen in
                         the two words standing in one steady shift along the row (and: the same signs of
                         the row); the commonest shift between the first signs of the row of the two words,
                         and between the last ones. Counted over all pairs and over the mixed pairs (mixed
                         by the book as written: one word stands elsewhere more than FEW times, the other
                         does not);
          key            for a group of two glyphs of marks and more, the word before it and the word
                         behind it: how much nearer the word behind is to the word before after the first
                         mark is put in place of the last in it, or the last in place of the first, or
                         after its signs of the row are moved by the distance of the two marks in the row;
                         and how often the first mark is a glyph the word behind has and the word before
                         has not while the last mark is one the word before has and the word behind has
                         not, and the other way round.
Null      The words of every ring dealt anew among the places of its words, the marks left where they are
          (DEALS times). Printed: the share of the deals with as much or more. The relation is measured a
          second time against the words dealt only among the places of their ring and quarter, which keeps
          what a quarter has for itself (the words in -s of the first quarter of ring 1).
Direction Added after places.py showed that the word before a group of marks is the odd one: across marks,
          how often an own word stands before the marks and a word that is not behind them, against the
          other way round and against the deal.
Control   Examples planted in a wheel dealt anew: in a share of the pairs side by side the second word is
          made from the first (the same classes with other glyphs; one glyph changed; the signs of the row
          moved by one steady shift where every one of them lands on a sign the text writes), and in a share
          of the groups of marks the marks and the word behind are made from the word before (a glyph of the
          word and another glyph as the marks, the word behind the word before with the one put for the
          other). Shares SHARES. Printed: how often the measure flags it at one case in twenty.

Nothing of the text of the book is used but the counts that say which word is common; nothing is merged in
the words of the wheel.

Prediction (poznamky.txt, before the first run): no measure above the null; the one pair with a plain
relation, okeeod and lkeeol, is no pair of a common and a rare word; examples planted in half of the pairs
are seen in most runs, in a quarter seldom.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/pairs.py > <this folder>/pairs_run.txt
"""

from __future__ import annotations

import bisect
import corpus
import places
import random
import material
import functools
from typing import Callable
from collections import Counter
from f66r_wheel_match import apart

DEALS = 5000
PLANTS = 1000
FLAGGED = 0.05
SHARES = (0.25, 0.5, 1.0)
ROW_SIZE = 17
CLASSES = {"k": "T", "t": "T", "p": "T", "f": "T", "ckh": "T", "cth": "T", "cph": "T", "cfh": "T", "ch": "B", "sh": "B", "e": "E", "a": "V", "o": "V", "d": "D", "n": "C", "r": "C", "l": "C", "m": "C", "s": "C", "g": "C", "y": "Y", "q": "Q"}
SAME_CLASS = {"T": ("k", "t", "p", "f"), "B": ("ch", "sh"), "V": ("a", "o"), "C": ("r", "l", "s", "m", "n")}
MARKED = ("o", "d", "l", "s", "y", "r", "k", "f", "a", "m")
LONE = ("v", "x", "c", "169", "170", "171", "172")

Glyphs = tuple[str, ...]
Texts = dict[str, list[Glyphs]]
Pair = tuple[Glyphs, Glyphs]


def main() -> None:
    layout = places.Layout()
    texts = {ring: [corpus.glyphs_of(item.text, False) for item in layout.words[ring]] for ring in places.RINGS}
    labellings = places.labellings_of()
    common = functools.lru_cache(maxsize=None)(lambda word: material.stands_elsewhere("".join(word)) > material.FEW)

    listed(layout, texts, common)
    dealer = random.Random("pairs")
    deals = [dealt(texts, dealer) for _ in range(DEALS)]
    mixed_pairs(layout, texts, deals, labellings)
    direction_across_marks(layout, texts, deals, labellings)
    related(layout, texts, deals, common, "dealt among the places of their ring")
    in_quarters = [dealt_in_quarters(layout, texts, dealer) for _ in range(DEALS)]
    related(layout, texts, in_quarters, common, "dealt only among the places of their ring and quarter")
    marks_as_key(layout, texts, deals)
    beside_lone_signs(layout, texts, deals)
    planted(layout, texts, common)


def listed(layout: places.Layout, texts: Texts, common: Callable[[Glyphs], bool]) -> None:
    print("# 1. The pairs one by one\n")
    print("C a word that stands elsewhere more than five times, - any other; length in glyphs; classes of signs; signs of the row as places of the row\n")
    for kind, find in KINDS.items():
        print(f"## {kind}\n")
        for first, second in find(layout, texts):
            notes = []
            if len(first) == len(second):
                notes.append("same length")
            if classes(first) == classes(second):
                notes.append("same classes")
            shift = steady_shift(first, second)
            if shift is not None:
                notes.append(f"signs of the row in a steady shift of {shift}")
            print(f"  {''.join(first):<10}{'C' if common(first) else '-':<3}{''.join(second):<10}{'C' if common(second) else '-':<3}{'mixed' if common(first) != common(second) else '':<7}{len(first)}:{len(second)}  {''.join(classes(first)):<9}{''.join(classes(second)):<9} row {' '.join(map(str, row_places(first))) or '-':<12} | {' '.join(map(str, row_places(second))) or '-':<12} likeness {likeness(first, second):.2f}  {', '.join(notes)}")
        print()

    print("## across marks, with the marks\n")
    for before, marks, after in across_with_marks(layout, texts):
        print(f"  {''.join(before):<10} [{' '.join(marks)}]".ljust(28) + f"{''.join(after):<10} first for last: {''.join(put_for(before, marks[0], marks[-1])):<10} last for first: {''.join(put_for(before, marks[-1], marks[0])):<10} moved along the row: {''.join(moved_by_marks(before, marks)):<12} distance to the word behind {apart(before, after)} / {apart(put_for(before, marks[0], marks[-1]), after)} / {apart(put_for(before, marks[-1], marks[0]), after)} / {apart(moved_by_marks(before, marks), after)}")
    print()


def mixed_pairs(layout: places.Layout, texts: Texts, deals: list[Texts], labellings: dict[str, Callable[[str], bool]]) -> None:
    print("# 2. Pairs of one own word and one that is not\n")
    print("a reading with examples of a conversion asks for more mixed pairs than a wheel dealt anew has\n")
    print(f"  {'labelling':<66}" + "".join(f"{kind + ': wheel / dealt / as many or more':<52}" for kind in KINDS))
    for name, own in labellings.items():
        is_own = functools.lru_cache(maxsize=None)(lambda word, own=own: own("".join(word)))
        cells = []
        for kind, find in KINDS.items():
            count = lambda found: sum(is_own(first) != is_own(second) for first, second in found)
            seen = count(find(layout, texts))
            null = sorted(count(find(layout, deal)) for deal in deals)
            cells.append(f"{seen} of {len(find(layout, texts))} / {sum(null) / len(null):.1f} / {as_much(seen, null):.1%}")
        print(f"  {name:<66}" + "".join(f"{cell:<52}" for cell in cells))
    print()


def direction_across_marks(layout: places.Layout, texts: Texts, deals: list[Texts], labellings: dict[str, Callable[[str], bool]]) -> None:
    """
    The reading in its plainest shape: an own (or odd) word, then the marks, then a word that is not. Counted
    against the same thing the other way round and against the words dealt anew.
    """
    print("# 2b. Across marks: an own word before the marks and a word that is not behind them\n")
    print(f"  {'labelling':<66}{'own, marks, not own: wheel / dealt / as many or more':<56}{'not own, marks, own: wheel / dealt / as many or more':<56}")
    for name, own in labellings.items():
        is_own = functools.lru_cache(maxsize=None)(lambda word, own=own: own("".join(word)))
        cells = []
        for forward in (True, False):
            count = lambda found: sum(is_own(before) == forward and is_own(after) != forward for before, after in found)
            seen = count(across_marks(layout, texts))
            null = sorted(count(across_marks(layout, deal)) for deal in deals)
            cells.append(f"{seen} of {len(across_marks(layout, texts))} / {sum(null) / len(null):.1f} / {as_much(seen, null):.1%}")
        print(f"  {name:<66}" + "".join(f"{cell:<56}" for cell in cells))
    print()


def related(layout: places.Layout, texts: Texts, deals: list[Texts], common: Callable[[Glyphs], bool], said: str) -> None:
    print(f"# 3. Is there a steady relation inside the pairs? The words {said}\n")
    for kind, find in KINDS.items():
        for label, chosen in (("all pairs", lambda pair: True), ("mixed pairs (one word common in the book, the other not)", lambda pair: common(pair[0]) != common(pair[1]))):
            found = [pair for pair in find(layout, texts) if chosen(pair)]
            nulls = [relations([pair for pair in find(layout, deal) if chosen(pair)]) for deal in deals]
            seen = relations(found)
            print(f"## {kind}, {label}: {len(found)} pairs on the wheel, {sum(null['pairs'] for null in nulls) / len(nulls):.1f} when dealt\n")
            print(f"  {'measure':<52}{'wheel':>8}{'dealt, mean':>13}{'as much or more':>17}")
            for measure in seen:
                if measure == "pairs":
                    continue

                null = sorted(found[measure] for found in nulls)
                print(f"  {measure:<52}{seen[measure]:>8.2f}{sum(null) / len(null):>13.2f}{as_much(seen[measure], null):>17.1%}")
            print()


def relations(pairs: list[Pair]) -> dict[str, float]:
    firsts = Counter(shift for shift in (edge_shift(first, second, 0) for first, second in pairs) if shift is not None)
    lasts = Counter(shift for shift in (edge_shift(first, second, -1) for first, second in pairs) if shift is not None)
    steady = [steady_shift(first, second) for first, second in pairs]
    return {
        "pairs": len(pairs),
        "same number of glyphs": sum(len(first) == len(second) for first, second in pairs),
        "same order of classes of signs": sum(classes(first) == classes(second) for first, second in pairs),
        "likeness of the glyphs, summed": sum(likeness(first, second) for first, second in pairs),
        "likeness of the classes, summed": sum(likeness(classes(first), classes(second)) for first, second in pairs),
        "signs of the row in a steady shift (not 0)": sum(shift not in (None, 0) for shift in steady),
        "the same signs of the row (two and more)": sum(shift == 0 for shift in steady),
        "commonest shift between first signs of the row": max(firsts.values(), default=0),
        "commonest shift between last signs of the row": max(lasts.values(), default=0),
        "the same first two glyphs (added after reading the list)": sum(first[:2] == second[:2] for first, second in pairs),
        "the same last two glyphs (added after reading the list)": sum(first[-2:] == second[-2:] for first, second in pairs),
    }


def marks_as_key(layout: places.Layout, texts: Texts, deals: list[Texts]) -> None:
    print("# 4. The marks between two words as the key that turns the word before into the word behind\n")
    seen = keys(across_with_marks(layout, texts))
    nulls = [keys(across_with_marks(layout, deal)) for deal in deals]
    print(f"groups of two glyphs of marks and more: {len([group for group in across_with_marks(layout, texts) if len(group[1]) > 1])}\n")
    print(f"  {'measure':<74}{'wheel':>8}{'dealt, mean':>13}{'as much or more':>17}")
    for measure in seen:
        null = sorted(found[measure] for found in nulls)
        print(f"  {measure:<74}{seen[measure]:>8.2f}{sum(null) / len(null):>13.2f}{as_much(seen[measure], null):>17.1%}")
    print()


def beside_lone_signs(layout: places.Layout, texts: Texts, deals: list[Texts]) -> None:
    """
    Seen in the list, not predicted: a group that is one sign the book does not write (v, x, 172) stands
    between two words that begin alike (saiin v saly, daro v daiin, dal 172 daiin).
    """
    lone = lambda found: [(before, after) for before, marks, after in found if len(marks) == 1 and marks[0] in LONE]
    count = lambda found: sum(before[:2] == after[:2] for before, after in lone(found))
    seen = lone(across_with_marks(layout, texts))
    null = sorted(count(across_with_marks(layout, deal)) for deal in deals)
    print("# 4b. A lone sign the book does not write between two words (added after reading the list)\n")
    print("  " + "; ".join(f"{''.join(before)} | {''.join(after)}" for before, after in seen))
    print(f"  pairs that begin with the same two glyphs: {count(across_with_marks(layout, texts))} of {len(seen)}; dealt {sum(null) / len(null):.2f}; as many or more {as_much(count(across_with_marks(layout, texts)), null):.1%}\n")


def keys(groups: list[tuple[Glyphs, Glyphs, Glyphs]]) -> dict[str, float]:
    wide = [group for group in groups if len(group[1]) > 1]
    return {
        "nearer after the first mark is put for the last (glyphs, summed)": sum(apart(before, after) - apart(put_for(before, marks[0], marks[-1]), after) for before, marks, after in wide),
        "nearer after the last mark is put for the first (glyphs, summed)": sum(apart(before, after) - apart(put_for(before, marks[-1], marks[0]), after) for before, marks, after in wide),
        "nearer after the signs of the row are moved by the distance of the marks": sum(apart(before, after) - apart(moved_by_marks(before, marks), after) for before, marks, after in wide),
        "first mark only in the word behind and last mark only in the word before": sum(marks[0] in left_over(after, before) and marks[-1] in left_over(before, after) for before, marks, after in wide),
        "last mark only in the word behind and first mark only in the word before": sum(marks[-1] in left_over(after, before) and marks[0] in left_over(before, after) for before, marks, after in wide),
    }


def planted(layout: places.Layout, texts: Texts, common: Callable[[Glyphs], bool]) -> None:
    """
    What the measures can see on a wheel of this size: examples of a conversion planted in a wheel dealt anew.
    """
    dealer = random.Random("planted pairs")
    deals = [dealt(texts, dealer) for _ in range(DEALS)]
    side_nulls = [relations(side_by_side(layout, deal)) for deal in deals]
    key_nulls = [keys(across_with_marks(layout, deal)) for deal in deals]
    print("# 5. What a wheel of this size can show\n")
    print("examples planted in a wheel dealt anew; how often the measure flags the planted wheel at one case in twenty\n")
    plants: tuple[tuple[str, str, Callable[[Glyphs, random.Random], Glyphs | None]], ...] = (
        ("same classes, other glyphs", "same order of classes of signs", other_of_class),
        ("same classes, other glyphs", "likeness of the classes, summed", other_of_class),
        ("one glyph changed", "likeness of the glyphs, summed", one_changed),
        ("signs of the row moved by a steady shift", "signs of the row in a steady shift (not 0)", moved_along_row),
    )
    pairs = len(side_by_side(layout, texts))
    print(f"  pairs side by side ({pairs}); the second word of a share of them made from the first")
    for said, measure, convert in plants:
        null = sorted(found[measure] for found in side_nulls)
        cells = []
        for share in SHARES:
            values, made = [], 0
            for _ in range(PLANTS):
                wheel, count = with_examples(layout, dealt(texts, dealer), share, convert, dealer)
                values.append(relations(side_by_side(layout, wheel))[measure])
                made += count
            cells.append(f"{share:.0%} of the pairs ({made / PLANTS:.1f} made): {sum(flagged(value, null) for value in values) / len(values):.0%}")
        print(f"    {said:<44}{measure:<46}" + "   ".join(cells))

    groups = len([group for group in across_with_marks(layout, texts) if len(group[1]) > 1])
    print(f"\n  groups of two marks and more ({groups}); the marks and the word behind made from the word before in a share of them")
    for said, measure, convert in (
        ("a glyph of the word and another as marks, one put for the other", "nearer after the first mark is put for the last (glyphs, summed)", keyed_swap),
        ("two signs of the row as marks, the word moved by their distance", "nearer after the signs of the row are moved by the distance of the marks", keyed_shift),
    ):
        null = sorted(found[measure] for found in key_nulls)
        cells = []
        for share in SHARES:
            values, made = [], 0
            for _ in range(PLANTS):
                found, count = with_keys(across_with_marks(layout, dealt(texts, dealer)), share, convert, dealer)
                values.append(keys(found)[measure])
                made += count
            cells.append(f"{share:.0%} of the groups ({made / PLANTS:.1f} made): {sum(flagged(value, null) for value in values) / len(values):.0%}")
        print(f"    {said:<66}" + "   ".join(cells))

    fresh = [relations(side_by_side(layout, dealt(texts, dealer))) for _ in range(PLANTS)]
    cells = []
    for measure in dict.fromkeys(measure for _, measure, _ in plants):
        null = sorted(found[measure] for found in side_nulls)
        cells.append(f"{measure} {sum(flagged(found[measure], null) for found in fresh) / len(fresh):.1%}")
    print("\n  fresh deals flagged: " + ", ".join(cells))


def with_examples(layout: places.Layout, texts: Texts, share: float, convert: Callable[[Glyphs, random.Random], Glyphs | None], dealer: random.Random) -> tuple[Texts, int]:
    """
    The wheel with the second word of a share of its pairs side by side made from the first; pairs that
    share a word are not both taken. Gives the wheel and how many pairs were made.
    """
    out = {ring: list(found) for ring, found in texts.items()}
    made = 0
    for ring in places.RINGS:
        taken: set[int] = set()
        places_of_pairs = [at for at, marks in enumerate(layout.marks_after[ring]) if not marks]
        dealer.shuffle(places_of_pairs)
        for at in places_of_pairs:
            after = (at + 1) % len(out[ring])
            if at in taken or after in taken or dealer.random() >= share:
                continue

            converted = convert(out[ring][at], dealer)
            if converted is None:
                continue

            out[ring][after] = converted
            taken |= {at, after}
            made += 1
    return out, made


def with_keys(groups: list[tuple[Glyphs, Glyphs, Glyphs]], share: float, convert: Callable[[Glyphs, random.Random], tuple[Glyphs, Glyphs] | None], dealer: random.Random) -> tuple[list[tuple[Glyphs, Glyphs, Glyphs]], int]:
    out, made = [], 0
    for before, marks, after in groups:
        converted = convert(before, dealer) if len(marks) > 1 and dealer.random() < share else None
        if converted is None:
            out.append((before, marks, after))
            continue

        out.append((before, *converted))
        made += 1
    return out, made


def other_of_class(word: Glyphs, dealer: random.Random) -> Glyphs | None:
    """
    The word with every glyph that has others of its class changed for one of them.
    """
    out = tuple(dealer.choice([other for other in SAME_CLASS[CLASSES[glyph]] if other != glyph]) if CLASSES.get(glyph) in SAME_CLASS else glyph for glyph in word)
    return out if out != word else None


def one_changed(word: Glyphs, dealer: random.Random) -> Glyphs | None:
    at = dealer.randrange(len(word))
    return word[:at] + (dealer.choice([glyph for glyph in MARKED if glyph != word[at]]),) + word[at + 1 :]


def moved_along_row(word: Glyphs, dealer: random.Random) -> Glyphs | None:
    """
    The word with its signs of the row moved by one shift, when a shift exists that puts every one of them
    on a sign the text writes and the word has two signs of the row and more.
    """
    if len(row_places(word)) < 2:
        return None

    shifts = [shift for shift in range(1, ROW_SIZE) if all((place + shift - 1) % ROW_SIZE + 1 in written_at() for place in row_places(word))]
    return moved_by(word, dealer.choice(shifts)) if shifts else None


def keyed_swap(before: Glyphs, dealer: random.Random) -> tuple[Glyphs, Glyphs] | None:
    first = dealer.choice(before)
    last = dealer.choice([glyph for glyph in MARKED if glyph != first])
    return (first, last), put_for(before, first, last)


def keyed_shift(before: Glyphs, dealer: random.Random) -> tuple[Glyphs, Glyphs] | None:
    if not row_places(before):
        return None

    shifts = [shift for shift in range(1, ROW_SIZE) if all((place + shift - 1) % ROW_SIZE + 1 in written_at() for place in row_places(before))]
    if not shifts:
        return None

    shift = dealer.choice(shifts)
    starts = [place for place in written_at() if (place + shift - 1) % ROW_SIZE + 1 in written_at()]
    first = dealer.choice(starts)
    return (written_at()[first], written_at()[(first + shift - 1) % ROW_SIZE + 1]), moved_by(before, shift)


def flagged(seen: float, null: list[float]) -> bool:
    return (len(null) - bisect.bisect_left(null, seen)) / len(null) <= FLAGGED


def as_much(seen: float, null: list[float]) -> float:
    return (len(null) - bisect.bisect_left(null, seen)) / len(null)


def dealt(texts: Texts, dealer: random.Random) -> Texts:
    out = {ring: list(found) for ring, found in texts.items()}
    for found in out.values():
        dealer.shuffle(found)
    return out


def dealt_in_quarters(layout: places.Layout, texts: Texts, dealer: random.Random) -> Texts:
    """
    The words dealt anew among the places of their ring that lie in the same quarter: a null that keeps what
    a quarter has for itself and asks only about the neighbours.
    """
    out = {ring: list(found) for ring, found in texts.items()}
    for ring, found in texts.items():
        for quarter in range(1, 5):
            at = [place for place, item in enumerate(layout.words[ring]) if item.quarter == quarter]
            mixed = [found[place] for place in at]
            dealer.shuffle(mixed)
            for place, word in zip(at, mixed):
                out[ring][place] = word
    return out


def side_by_side(layout: places.Layout, texts: Texts) -> list[Pair]:
    return [(texts[ring][at], texts[ring][(at + 1) % len(texts[ring])]) for ring in places.RINGS for at, marks in enumerate(layout.marks_after[ring]) if not marks]


def across_marks(layout: places.Layout, texts: Texts) -> list[Pair]:
    return [(before, after) for before, _, after in across_with_marks(layout, texts)]


def across_with_marks(layout: places.Layout, texts: Texts) -> list[tuple[Glyphs, Glyphs, Glyphs]]:
    return [(texts[ring][at], layout.groups_after[ring][at], texts[ring][(at + 1) % len(texts[ring])]) for ring in places.TEXT_RINGS for at, marks in enumerate(layout.marks_after[ring]) if marks]


def on_one_ray(layout: places.Layout, texts: Texts) -> list[Pair]:
    return [(texts["1"][outer], texts["3"][inner]) for inner, outer in layout.rays]


KINDS: dict[str, Callable[[places.Layout, Texts], list[Pair]]] = {"side by side": side_by_side, "across marks": across_marks, "on one ray": on_one_ray}


@functools.lru_cache(maxsize=None)
def classes(word: Glyphs) -> Glyphs:
    return tuple("I" if glyph.startswith("i") else CLASSES.get(glyph, glyph) for glyph in word)


@functools.lru_cache(maxsize=None)
def likeness(first: Glyphs, second: Glyphs) -> float:
    return 1 - apart(first, second) / max(len(first), len(second))


@functools.lru_cache(maxsize=None)
def place_in_row() -> dict[str, int]:
    """
    The place of a glyph in the row of seventeen, from 1; r is taken at its first place (the twelfth is the
    doubted one), p stands with f.
    """
    out: dict[str, int] = {}
    for place, sign in enumerate(material.row_of_seventeen(), start=1):
        out.setdefault(sign, place)
    out["p"] = out["f"]
    return out


@functools.lru_cache(maxsize=None)
def written_at() -> dict[int, str]:
    """
    The places of the row whose sign the text of the book writes (o l d r k m f t y), by place.
    """
    return {place: sign for sign, place in place_in_row().items() if sign in ("o", "l", "d", "r", "k", "m", "f", "t", "y")}


@functools.lru_cache(maxsize=None)
def row_places(word: Glyphs) -> tuple[int, ...]:
    return tuple(place_in_row()[glyph] for glyph in word if glyph in place_in_row())


@functools.lru_cache(maxsize=None)
def steady_shift(first: Glyphs, second: Glyphs) -> int | None:
    """
    The one shift along the row that takes the signs of the row of the first word to those of the second,
    when both have the same number of them, two and more.
    """
    one, other = row_places(first), row_places(second)
    if len(one) != len(other) or len(one) < 2:
        return None

    shifts = {(there - here) % ROW_SIZE for here, there in zip(one, other)}
    return shifts.pop() if len(shifts) == 1 else None


@functools.lru_cache(maxsize=None)
def edge_shift(first: Glyphs, second: Glyphs, edge: int) -> int | None:
    one, other = row_places(first), row_places(second)
    return (other[edge] - one[edge]) % ROW_SIZE if one and other else None


@functools.lru_cache(maxsize=None)
def put_for(word: Glyphs, old: str, new: str) -> Glyphs:
    return tuple(new if glyph == old else glyph for glyph in word)


def moved_by_marks(word: Glyphs, marks: Glyphs) -> Glyphs:
    """
    The word with its signs of the row moved by the distance of the first and the last mark in the row; as
    it is when one of the two marks is no sign of the row.
    """
    row = place_in_row()
    if marks[0] not in row or marks[-1] not in row:
        return word

    return moved_by(word, (row[marks[-1]] - row[marks[0]]) % ROW_SIZE)


@functools.lru_cache(maxsize=None)
def moved_by(word: Glyphs, shift: int) -> Glyphs:
    """
    A sign that lands on a place whose sign the text does not write becomes the name of that sign.
    """
    row = place_in_row()
    signs = material.row_of_seventeen()
    return tuple(signs[(row[glyph] + shift - 1) % ROW_SIZE] if glyph in row else glyph for glyph in word)


@functools.lru_cache(maxsize=None)
def left_over(word: Glyphs, other: Glyphs) -> frozenset[str]:
    """
    The glyphs the word has more of than the other word.
    """
    return frozenset((Counter(word) - Counter(other)).keys())


if __name__ == "__main__":
    main()
