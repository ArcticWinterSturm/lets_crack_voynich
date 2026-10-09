"""
The kind of the words of the wheel of f57v with the hand held fixed: one kind against another inside one hand.

Question   Among the seven classes (c_kind.py) the kind and the hand run together: the circles of the book
           are of hand 4, the wheel of hand 1. Here a kind is set against a kind inside one hand, so that
           what tells them apart is not the habit of the hand: label or paragraph in hand 1 (L1 | P1), in
           hand 2 (L2 | P2) and in hand 4 (L4 | P4); circle or paragraph in hand 4 (C4 R4 | P4) and in
           hand 2 (C2 | P2); label or circle in hand 4 (L4 | C4 R4) and in hand 2 (L2 | C2). On which
           side do the words of the wheel fall, and do the hands agree? And the other way round, a hand
           against a hand inside one kind, because the header of the transliteration gives the wheel to
           hand 1 and the seven classes tell it as hand 4: hand 1 or hand 4 in the labels (L1 | L4) and in
           the paragraphs (P1 | P4), hand 1 or hands 2 and 3 in the paragraphs (P1 | P2 P3). There the
           contrast is "learned in" a kind and tried on the other kind.
Measure    The four readers of wheel_kind.py between two sides; how far a piece lies towards the first
           side is the difference of its two scores in bits a unit.
Known      Pieces of the classes of the two sides, read with their pages left out: how often the side is
answer     told right in the hand the contrast is learned in, and in the other hands (a contrast that
           holds only in its own hand tells the hand, not the kind).
Null       (1) Pieces mixed half and half of rows of the two sides: the range they fall in. (2) Pieces of
           the two sides with the glyphs shuffled inside every word: the side they are told, which is
           where what is no word goes.
Wheel      The side told; the share of the true pieces of the other side that lie this far towards the
           told side or farther (under LOW: the other side is shut out), the share of the true pieces of
           the told side that lie this near to the other side or nearer (over 1 - LOW: the wheel lies
           beyond the true pieces of the told side), and the share of the mixed pieces that lie this far
           or farther.
Merged     Nothing in the units (wheel_kind.py).
Prediction In the notes (poznamky.txt, P2 to P5), written before the first run; the contrasts inside a hand
           were added after the first run of c_kind.py showed that hand 4 draws its paragraphs to its
           circles.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/d_contrasts.py > <this folder>/d_contrasts_run.txt
"""

from __future__ import annotations

import numpy as np
import wheel_kind as wk
from collections import Counter

SEED = 9102027
PIECES = 200
SHUFFLED = 30
LOW = 0.025
CONTRASTS = {
    "label or paragraph": {
        "hand 1": {"label": ("L1",), "paragraph": ("P1",)},
        "hand 2": {"label": ("L2",), "paragraph": ("P2",)},
        "hand 4": {"label": ("L4",), "paragraph": ("P4",)},
    },
    "circle or paragraph": {
        "hand 4": {"circle": ("C4", "R4"), "paragraph": ("P4",)},
        "hand 2": {"circle": ("C2",), "paragraph": ("P2",)},
    },
    "label or circle": {
        "hand 4": {"label": ("L4",), "circle": ("C4", "R4")},
        "hand 2": {"label": ("L2",), "circle": ("C2",)},
    },
    "hand 1 or hand 4": {
        "labels": {"hand 1": ("L1",), "hand 4": ("L4",)},
        "paragraphs": {"hand 1": ("P1",), "hand 4": ("P4",)},
    },
    "hand 1 or hands 2 and 3": {
        "paragraphs": {"hand 1": ("P1",), "hands 2 and 3": ("P2", "P3")},
    },
}


def main() -> None:
    rng = np.random.default_rng(SEED)
    runs = wk.wheel_runs()
    sizes = {part: sum(map(len, runs[part])) for part in wk.PARTS}
    print(f"pieces of a class and size: {PIECES} (all starts where a class has fewer); a side is shut out when under {LOW:.1%} of its true pieces lie as far as the wheel")
    summary = []
    for form in wk.FORMS:
        shelf = wk.Shelf(form)
        print(f"\n\n=== form {form} ===")
        for part, size in sizes.items():
            print(f"\n--- size {size} written words (the {part}), form {form} ---")
            units = wk.in_form(runs[part], form)
            shape = [len(run) for run in runs[part]]
            for family, hands in CONTRASTS.items():
                print(f"  {family}")
                for hand, sides in hands.items():
                    summary.append(f"{form:<9}{part:<7} {family:<24} learned in {hand}: " + told(shelf, family, hand, sides, hands, size, units, shape, part, rng))

    print("\n\n=== summary: the side every reader tells of the wheel; in brackets the share of the true pieces of the other side this far or farther, and of the true pieces of the told side this near or nearer ===")
    print("\n".join(summary))


def told(shelf: wk.Shelf, family: str, hand: str, sides: dict[str, tuple[str, ...]], hands: dict[str, dict[str, tuple[str, ...]]], size: int, units: list[wk.Word], shape: list[int], part: str, rng: np.random.Generator) -> str:
    """
    Prints one contrast learned in one hand for one size and gives the line of the summary.
    """
    first, second = sides
    pieces = {other: {side: [piece for name in classes for piece in pieces_of(shelf, name, size, sides, rng)] for side, classes in other_sides.items()} for other, other_sides in hands.items()}
    rows = ", ".join(f"{name} {len(shelf.streams[name].rows) // size}" for classes in sides.values() for name in classes)
    print(f"    learned in {hand} ({' '.join(sides[first])} | {' '.join(sides[second])}); pieces that do not overlap: {rows}")
    for reader in wk.READERS:
        right = "; ".join(f"{other} {np.mean([share(found[side], lambda piece: piece.told(reader) == side) for side in sides]):.0%}" for other, found in pieces.items() if all(found.values()))
        print(f"      known answer, reader {reader:<11}: side right on the pieces of {right}")

    own = pieces[hand]
    if not all(own.values()):
        print("      a side has fewer rows than the size")
        return "a side has fewer rows than the size"

    mixed = mixed_pieces(shelf, sides, size, rng)
    shuffled = shuffled_pieces(shelf, sides, size, shape, rng)
    wheel = shelf.units_read(part, units, sides)
    line = []
    for reader in wk.READERS:
        between = [piece.ahead(reader, first, second) for piece in mixed]
        garbage = Counter(piece.told(reader) for piece in shuffled)
        side = wheel.told(reader)
        other = second if side == first else first
        ahead = wheel.ahead(reader, side, other)
        as_far = share(own[other], lambda piece: piece.ahead(reader, side, other) >= ahead)
        as_near = share(own[side], lambda piece: piece.ahead(reader, side, other) <= ahead)
        mixed_far = float(np.mean([piece.ahead(reader, side, other) >= ahead for piece in mixed]))
        print(f"      reader {reader:<11}: mixed pieces lie towards {first} by {np.percentile(between, 2.5):+.3f} to {np.percentile(between, 97.5):+.3f} bits a unit (median {np.median(between):+.3f}); shuffled pieces told " + " ".join(f"{name} {count / len(shuffled):.0%}" for name, count in garbage.most_common()))
        print(f"      {'THE ' + part.upper():<18}: {side} by {ahead:.3f} bits a unit; true {other} pieces this far or farther {as_far:.1%}; true {side} pieces this near or nearer {as_near:.1%}; mixed pieces this far or farther {mixed_far:.1%}")
        line.append(f"{reader} {side} [{as_far:.1%}, {as_near:.0%}]")
    return ";  ".join(line)


def pieces_of(shelf: wk.Shelf, name: str, size: int, sides: dict[str, tuple[str, ...]], rng: np.random.Generator) -> list[wk.Reading]:
    return [shelf.rows_read(name, int(start), size, sides) for start in shelf.streams[name].starts(size, PIECES, rng)]


def share(pieces: list[wk.Reading], holds) -> float:
    return float(np.mean([holds(piece) for piece in pieces])) if pieces else float("nan")


def mixed_pieces(shelf: wk.Shelf, sides: dict[str, tuple[str, ...]], size: int, rng: np.random.Generator) -> list[wk.Reading]:
    """
    Null: pieces of rows drawn from the two sides with the same chance (inside a side every row with the
    same chance), read with those rows left out.
    """
    pools = {side: np.concatenate([shelf.streams[name].rows for name in classes]) for side, classes in sides.items()}
    owner = {int(at): name for classes in sides.values() for name in classes for at in shelf.streams[name].rows}
    out = []
    for _ in range(PIECES):
        drawn = Counter(rng.choice(list(sides), size).tolist())
        rows: dict[str, list[int]] = {}
        for side, count in drawn.items():
            for at in rng.choice(pools[side], min(count, len(pools[side])), replace=False):
                rows.setdefault(owner[int(at)], []).append(int(at))
        out.append(shelf.scattered_read("mixed", {name: np.array(mine) for name, mine in rows.items()}, sides))
    return out


def shuffled_pieces(shelf: wk.Shelf, sides: dict[str, tuple[str, ...]], size: int, shape: list[int], rng: np.random.Generator) -> list[wk.Reading]:
    """
    Null: pieces of the classes of the two sides with the glyphs shuffled inside every written word.
    """
    out = []
    for name in (name for classes in sides.values() for name in classes):
        stream = shelf.streams[name]
        for start in stream.starts(size, SHUFFLED, rng):
            rows = [shelf.book.rows[at] for at in stream.rows[start : start + size]]
            words = [wk.shuffled(wk.glyphs(row.written), rng) for row in rows if "?" not in row.written]
            out.append(shelf.units_read(name, wk.in_form(wk.as_runs(words, shape), shelf.form), sides, int(shelf.book.page_of[stream.rows[start]])))
    return out


if __name__ == "__main__":
    main()
