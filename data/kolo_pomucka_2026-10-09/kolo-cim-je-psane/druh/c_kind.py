"""
What kind of text the words of the wheel of f57v are, among seven classes of the book (kind of locus x hand).

Question   RemoteFox, 9 Oct 2026: "if the whole text is enciphered, what is the cipher tool enciphered with?
           maybe the words on it are not enciphered? or enciphered the same as the labels?" Here: do the
           words of the wheel, as a whole and by place (ring 1, ring 3, ring 4, the centre), behave as
           paragraph text (of hand 1, which wrote the wheel, or of hands 2 and 3), as labels, or as the
           text written in circles and along rays elsewhere in the book?
Classes    Learned: P1 P2 P3 (paragraphs of hands 1, 2, 3), L1 L4 (labels of hands 1 and 4), C4 (circles
           of hand 4), R4 (rays of hand 4). The kind is paragraph / label / circle (C and R together); the
           hand is 1 / 2 or 3 / 4.
Measure    A piece of the book is as many consecutive rows of one class as the part of the wheel has
           written words, read in the same form. Four readers tell its class (wheel_kind.py): naive Bayes
           over all features of its units, over the features of shape only, over the features of
           vocabulary only, and the pairs of glyphs of every class. A piece is always read with its own
           pages left out of every class and of the counts of the book.
Known      (1) Pieces of the seven learned classes: how often each reader tells the class, the kind and
answer     the hand right, for every size. (2) Classes kept out of the learning, where a hand writes a
           kind it has no learned text of, as hand 1 does on the wheel: L2 (labels of hand 2), P4
           (paragraphs of hand 4), C2 (circles of hand 2); and P5, L5. Does the reader follow the kind or
           the hand?
Null       (1) Every learned class split in two by its pages at random; naive Bayes over all features must
           tell the half of a piece no more often than one in two (SPLITS splits). (2) Pieces mixed of rows
           drawn from all seven classes: where a reader puts them and with what lead; the wheel is told
           apart from a mixture only when its lead is larger than theirs. (3) Pieces of the book with the
           glyphs shuffled inside every word (cut by the rules of the manuscript, laid into the runs of
           the part of the wheel): where a reader puts what is no word, and whether its score under the
           class it is told lies below that of the true pieces of the class (below the lowest LOW of
           them: untypical).
Wheel      The units of the part in the form (cut by the rules learned on the manuscript without f57v), read
           by the same readers: the class told, the lead over the second in bits a unit, how many pieces
           of the book told that class are of it, and how many mixed pieces reach the lead. Then, for the
           told class T against every other class X: how far T is ahead of X on the wheel (bits a unit),
           the share of the true pieces of X that lie this far towards T or farther (under LOW: X is
           shut out), and the share of the true pieces of T that lie this near to X or nearer. A class
           with few pieces that do not overlap (printed for every size) is shut out only weakly. Last,
           for naive Bayes over all features, what every feature gives to the lead of T over P1, L4, C4, L1.
Merged     Nothing in the units (wheel_kind.py).
Prediction In the notes (poznamky.txt, P2 to P5), written before the first run.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/c_kind.py > <this folder>/c_kind_run.txt
"""

from __future__ import annotations

import numpy as np
import wheel_kind as wk
from collections import Counter

SEED = 9102026
PIECES = 300
SHUFFLED = 40
SPLITS = 5
LOW = 0.025
LEVELS = {"class": lambda name: name, "kind": wk.kind_of, "hand": wk.hand_of}
SHOWN = ("all", "glyph pairs")


def main() -> None:
    rng = np.random.default_rng(SEED)
    runs = wk.wheel_runs()
    sizes = {part: sum(map(len, runs[part])) for part in wk.PARTS}
    print(f"pieces of the book a class and size: {PIECES} (all starts where a class has fewer); readers: {', '.join(wk.READERS)}")
    print(f"smoothing: {wk.SMOOTH} on every count of a feature; glyph pairs drawn towards the book by {wk.PRIOR:.0f} pairs after a glyph")
    summary = []
    for form in wk.FORMS:
        shelf = wk.Shelf(form)
        print(f"\n\n=== form {form} ===")
        print("rows / units of a class: " + ", ".join(f"{name} {len(stream.rows)} / {wk.units_in(stream.total)}" for name, stream in shelf.streams.items()))
        for part, size in sizes.items():
            print(f"\n--- size {size} written words (the {part}), form {form} ---")
            known = [piece for name in wk.TRAINED for piece in pieces_of(shelf, name, size, rng)]
            print("  pieces that do not overlap, by class: " + ", ".join(f"{name} {len(shelf.streams[name].rows) // size}" for name in wk.TRAINED + wk.HELD_OUT))
            told_known(known)
            told_held_out([piece for name in wk.HELD_OUT for piece in pieces_of(shelf, name, size, rng)])
            told_halves(known, shelf, rng)
            mixed = mixed_pieces(shelf, size, rng)
            told_mixed(mixed)
            told_shuffled(shuffled_pieces(shelf, size, [len(run) for run in runs[part]], rng), known)
            summary.append(f"{form:<9}" + told_wheel(part, shelf.units_read(part, wk.in_form(runs[part], form), wk.SEVEN), known, mixed, shelf))

    print(f"\n\n=== summary: the class every reader tells, and the classes whose true pieces come this far towards it in {LOW:.1%} and more ===")
    print("\n".join(summary))


def pieces_of(shelf: wk.Shelf, name: str, size: int, rng: np.random.Generator) -> list[wk.Reading]:
    """
    Pieces of consecutive rows of one class, read against the seven learned classes.
    """
    starts = shelf.streams[name].starts(size, PIECES, rng)
    out = [shelf.rows_read(name, int(start), size, wk.SEVEN) for start in starts]
    for piece in out:
        piece.weight = 1 / len(out)
    return out


def told_known(known: list[wk.Reading]) -> None:
    print("  known answer: pieces of the learned classes; rows true, columns told, in % of the pieces of the class")
    for reader in SHOWN:
        print(f"    reader {reader}")
        print(f"      {'':<5}" + "".join(f"{name:>5}" for name in wk.TRAINED) + "   pieces")
        for name in wk.TRAINED:
            mine = [piece for piece in known if piece.true == name]
            seen = Counter(piece.told(reader) for piece in mine)
            print(f"      {name:<5}" + "".join(f"{seen[told] / max(len(mine), 1):>5.0%}" for told in wk.TRAINED) + f"   {len(mine)}")
    print("    right, mean over the classes (class / kind / hand):  " + ";  ".join(f"{reader} {' / '.join(f'{right(known, reader, level):.0%}' for level in LEVELS)}" for reader in wk.READERS))
    for reader in wk.READERS:
        print(f"    kind right by class, reader {reader:<11}: " + ", ".join(f"{name} {right([p for p in known if p.true == name], reader, 'kind'):.0%}" for name in wk.TRAINED))


def right(pieces: list[wk.Reading], reader: str, level: str) -> float:
    """
    The share of pieces told right at a level, every class weighing the same.
    """
    level_of = LEVELS[level]
    weight = sum(piece.weight for piece in pieces)
    return sum(piece.weight for piece in pieces if level_of(piece.told(reader)) == level_of(piece.true)) / max(weight, 1e-9)


def told_held_out(held: list[wk.Reading]) -> None:
    print("  known answer, classes kept out of the learning: what they are told as (% of the pieces), and how often the kind and the hand are right")
    for name in wk.HELD_OUT:
        mine = [piece for piece in held if piece.true == name]
        if not mine:
            print(f"    {name}: fewer rows than the size")
            continue

        for reader in wk.READERS:
            seen = Counter(piece.told(reader) for piece in mine)
            hand = f"{right(mine, reader, 'hand'):.0%}" if wk.hand_of(name) in ("1", "2 or 3", "4") else "no class of that hand"
            print(f"    {name} ({len(mine):>3} pieces) reader {reader:<11}: " + " ".join(f"{told} {count / len(mine):.0%}" for told, count in seen.most_common()) + f"; kind right {right(mine, reader, 'kind'):.0%}, hand right {hand}")


def told_halves(known: list[wk.Reading], shelf: wk.Shelf, rng: np.random.Generator) -> None:
    """
    Null: the pages of one class dealt into two halves at random; a piece has the half of its first page and
    is read by naive Bayes over all features between the two halves, its pages left out of both.
    """
    told = []
    for name in wk.TRAINED:
        stream = shelf.streams[name]
        mine = [piece for piece in known if piece.true == name]
        hits = []
        for _ in range(SPLITS):
            pages = sorted(stream.by_page)
            half = {page: at % 2 for at, page in zip(rng.permutation(len(pages)), pages)}
            tables = [sum(stream.by_page[page] for page in pages if half[page] == side) for side in (0, 1)]
            for piece in mine:
                left = {str(side): tables[side] - sum(stream.by_page[page] for page in piece.pages if page in half and half[page] == side) for side in (0, 1)}
                hits.append(wk.best(wk.scores(piece.vector, left))[0] == str(half[piece.first]))
        told.append(f"{name} {np.mean(hits):.0%}" if hits else f"{name} -")
    print(f"  null, a class split in two by its pages at random ({SPLITS} splits): reader all tells the half right (chance 50%): " + ", ".join(told))


def mixed_pieces(shelf: wk.Shelf, size: int, rng: np.random.Generator) -> list[wk.Reading]:
    """
    Null: pieces of rows drawn from all learned classes with the same chance.
    """
    out = []
    for _ in range(PIECES):
        drawn = Counter(rng.choice(wk.TRAINED, size).tolist())
        rows = {name: rng.choice(shelf.streams[name].rows, count, replace=False) for name, count in drawn.items()}
        out.append(shelf.scattered_read("mixed", rows, wk.SEVEN))
    return out


def told_mixed(mixed: list[wk.Reading]) -> None:
    print("  null, pieces mixed of all learned classes: told as (% of the pieces); lead over the second in bits a unit, median / 95th percentile")
    for reader in wk.READERS:
        seen = Counter(piece.told(reader) for piece in mixed)
        leads = [piece.lead(reader) for piece in mixed]
        print(f"    reader {reader:<11}: " + " ".join(f"{told} {count / len(mixed):.0%}" for told, count in seen.most_common()) + f"; lead {np.median(leads):.3f} / {np.percentile(leads, 95):.3f}")


def shuffled_pieces(shelf: wk.Shelf, size: int, shape: list[int], rng: np.random.Generator) -> list[wk.Reading]:
    """
    Null: pieces of every learned class with the glyphs shuffled inside every written word, laid into runs
    of the given lengths and cut by the rules of the manuscript; the first page of the piece is left out.
    """
    out = []
    for name in wk.TRAINED:
        stream = shelf.streams[name]
        for start in stream.starts(size, SHUFFLED, rng):
            rows = [shelf.book.rows[at] for at in stream.rows[start : start + size]]
            words = [wk.shuffled(wk.glyphs(row.written), rng) for row in rows if "?" not in row.written]
            out.append(shelf.units_read(name, wk.in_form(wk.as_runs(words, shape), shelf.form), wk.SEVEN, int(shelf.book.page_of[stream.rows[start]])))
    return out


def told_shuffled(shuffled: list[wk.Reading], known: list[wk.Reading]) -> None:
    print(f"  null, pieces with the glyphs shuffled inside the words ({len(shuffled)} pieces): told as (% of the pieces); untypical = the score under the told class below the lowest {LOW:.1%} of its true pieces")
    for reader in wk.READERS:
        seen = Counter(piece.told(reader) for piece in shuffled)
        untypical = np.mean([typical(piece, reader, piece.told(reader), known) < LOW for piece in shuffled])
        print(f"    reader {reader:<11}: " + " ".join(f"{told} {count / len(shuffled):.0%}" for told, count in seen.most_common()) + f"; untypical {untypical:.0%}")


def typical(piece: wk.Reading, reader: str, side: str, known: list[wk.Reading]) -> float:
    """
    The share of the true pieces of a class whose score under their class, in bits a unit, is not above the
    score of the piece under that class.
    """
    true = [other.under(reader, side) for other in known if other.true == side]
    return float(np.mean([score <= piece.under(reader, side) for score in true])) if true else float("nan")


def told_wheel(part: str, wheel: wk.Reading, known: list[wk.Reading], mixed: list[wk.Reading], shelf: wk.Shelf) -> str:
    """
    Prints what every reader tells of a part of the wheel and gives the line of the summary.
    """
    print(f"  THE {part.upper()}: {wheel.units} units")
    summary = []
    for reader in wk.READERS:
        told, lead = wheel.told(reader), wheel.lead(reader)
        same = [piece for piece in known if piece.told(reader) == told]
        sure = [piece for piece in same if piece.lead(reader) >= lead]
        reach = np.mean([piece.lead(reader) >= lead for piece in mixed])
        print(f"    reader {reader:<11}: told {told}, lead {lead:.3f} bits a unit; mixed pieces reach this lead in {reach:.0%}")
        print(f"      of the pieces of the book told {told}: are {told} {share_true(same, told, 'class'):.0%}, of its kind {share_true(same, told, 'kind'):.0%}, of its hand {share_true(same, told, 'hand'):.0%}; with this lead or more ({len(sure)} pieces): {share_true(sure, told, 'class'):.0%} / {share_true(sure, told, 'kind'):.0%} / {share_true(sure, told, 'hand'):.0%}")
        print("      the score under a class lies above that of this share of its true pieces: " + " ".join(f"{name} {typical(wheel, reader, name, known):.0%}" for name in wk.TRAINED))
        kept = [told]
        for other in sorted((name for name in wk.TRAINED if name != told), key=lambda name: wheel.ahead(reader, told, name)):
            ahead = wheel.ahead(reader, told, other)
            as_far = share_of([piece for piece in known if piece.true == other], lambda piece: piece.ahead(reader, told, other) >= ahead)
            as_near = share_of([piece for piece in known if piece.true == told], lambda piece: piece.ahead(reader, told, other) <= ahead)
            kept += [other] if as_far >= LOW else []
            print(f"      {told} ahead of {other} by {ahead:.3f} bits a unit; true {other} pieces this far towards {told} or farther {as_far:.1%}; true {told} pieces this near to {other} or nearer {as_near:.1%}")
        summary.append(f"{reader}: {told} (not shut out: {' '.join(kept)})")

    told = wheel.told("all")
    for other in [name for name in ("P1", "L4", "C4", "L1") if name != told]:
        tables = {name: shelf.streams[name].total for name in (told, other)}
        given = {name: (wheel.vector @ (wk.log_shares(tables[told], (name,)) - wk.log_shares(tables[other], (name,)))) / wheel.units for name in wk.FEATURES}
        print(f"    reader all, {told} ahead of {other} feature by feature (bits a unit): " + ", ".join(f"{name} {value:+.3f}" for name, value in sorted(given.items(), key=lambda item: -abs(item[1]))))
    return f"{part:<7} {wheel.units:>3} units  " + ";  ".join(summary)


def share_of(pieces: list[wk.Reading], holds) -> float:
    return float(np.mean([holds(piece) for piece in pieces])) if pieces else float("nan")


def share_true(pieces: list[wk.Reading], told: str, level: str) -> float:
    """
    Of the pieces told a class, the share that are of it at the level, every class weighing the same.
    """
    level_of = LEVELS[level]
    weight = sum(piece.weight for piece in pieces)
    return sum(piece.weight for piece in pieces if level_of(piece.true) == level_of(told)) / weight if weight else float("nan")


if __name__ == "__main__":
    main()
