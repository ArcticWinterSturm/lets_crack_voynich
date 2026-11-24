"""
H2 of the reader (S16): the turn of a disc as the setting of a line. The reader of reader_table.py (pieces of rings
1, 3, 4, the sign of the row under each place) with the disc of rings 3 and 4 turned against the standing rings 1
and 2: for every line, every one of the 68 stops, how many words read one way and how many bits the line lacks.

Stops     the turn that brings the middle of row place 0 onto the middle of row place k (k = 0..67); a turned spot
          reads the row place nearest to its anchor plus the turn.
Layouts   12|34 (rings 3 and 4 turn together, 68 stops), 12|3|4 (rings 3 and 4 each by itself, 68 x 68), 1|2|34
          (ring 1 by itself and the disc 34, both against the row, 68 x 68). An axis each, none his.
Words     the fewest pieces under the reader (they do not depend on the turn); the number of sequences of signs of a
          word at every stop by inclusion-exclusion over its decompositions (exact up to EXACT decompositions, else
          their sum, an upper bound, counted in the output).
Line      the stop with the fewest bits (ties kept), the words with one sequence there, the gap to the next value.
Nulls     the same freedom on the wheel dealt matched (reader_table.Wheel(seed)) and on the page with its words dealt
          among its lines (the lengths of lines kept), both through the same code.
Control   a clean writer with a secret stop per line: the letter's piece is the item over its sign of the row on a
          turned ring, cut as the reader reads, taken only where its places lie on more than one disc and all read
          that sign at that stop (first fit over quarters and turned rings in a drawn order); the reader must find
          the secret stop. A piece of one place, or of places on one disc, reads one way at every stop (another
          letter, as clean) and tells nothing of the stop: the bits of a line can find a stop only through pieces
          whose places lie on two discs and meet under one sign at it.
Column    the best stops of a line, and their change from the line before, against the sign of the column (order
          and height, reader_table.column_test).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_turns.py control --layout "12|34"
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_turns.py lines --layout "12|34" --seeds 20
"""

from __future__ import annotations

import random
import argparse
import functools
import itertools
import statistics
from dataclasses import dataclass

import numpy as np
import reader_table as rt

from box.wheel import cut
from box.wheel import dialing
from box.wheel import envelope

STOPS = 68
EXACT = 8
LAYOUTS = {"12|34": ((1,), (3, 4), ()), "12|3|4": ((1,), (3,), (4,)), "1|2|34": ((), (1,), (3, 4))}
POPCOUNT = np.array([k.bit_count() for k in range(1 << 17)], dtype=np.int64)
SPECIAL_LINES = {9: "169", 10: "x", 22: "172", 23: "x", 25: "195", 30: "x"}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("lines", "control", "pages"))
    parser.add_argument("--layout", choices=tuple(LAYOUTS), default="12|34")
    parser.add_argument("--seeds", type=int, default=20)
    parser.add_argument("--readers", default=",".join(rt.READERS))
    args = parser.parse_args()

    readers = args.readers.split(",")
    print(
        f"# reader_turns {args.what}; layout {args.layout}; readers {readers}; pieces of rings {rt.READER_RINGS}, fewest pieces"
    )
    if args.what == "control":
        show_control(args.layout, readers)
    elif args.what == "lines":
        show_lines(args.layout, readers, args.seeds)
    else:
        show_pages(args.layout, readers, args.seeds)


def show_lines(layout: str, readers: list[str], seeds: int) -> None:
    """f66r line by line: the best stop, how much better than the rest, against the nulls; the stops along the page."""
    text = rt.page_text("f66r")
    heights = rt.height_column()
    for reader in readers:
        print(f"\n## reader {reader}")
        lines = line_scores(text, rt.Wheel(), reader, layout)
        print("locus column heights words bits_drawn | best stops bits one_seq ties gap median_bits")
        for number, score in enumerate(lines, 1):
            special = f" *{SPECIAL_LINES[number]}" if number in SPECIAL_LINES else ""
            print(
                f"f66r.{49 + number} {rt.ORDER_COLUMN[number - 1]}{special} {','.join(sorted(heights.get(number, ()))) or '-'} {score.words} {score.drawn_bits:.1f} | "
                f"{stops_name(score.best, layout)} {score.best_bits:.1f} {score.best_one} {len(score.best)} {score.gap:.1f} {score.median:.1f}"
            )
        compare_nulls(text, lines, reader, layout, seeds)
        column_relation(lines, heights)


def show_pages(layout: str, readers: list[str], seeds: int) -> None:
    """His other pages: the page sums of the best stop per line against the same nulls."""
    for page in rt.PAGES:
        text = rt.page_text(page)
        for reader in readers:
            print(f"\n## {page} reader {reader}")
            lines = line_scores(text, rt.Wheel(), reader, layout)
            compare_nulls(text, lines, reader, layout, seeds)


def show_control(layout: str, readers: list[str]) -> None:
    """The clean writer with a secret stop per line in the shape of f66r: the reader must find the stop."""
    print("prediction: the secret stop is among the best stops of nearly every line, with all words read one way there")
    text = rt.page_text("f66r")
    reverse = rt.piece_by_glyphs()
    for reader in readers:
        found = rt.read_text(text, rt.Wheel(), reader, None, True)
        lengths = [[w.size for w in line if w.decomposable] for line in found]
        rng = random.Random(2411)
        plant, secrets, lost = turned_plant(lengths, reader, layout, reverse, rng)
        lines = line_scores(plant, rt.Wheel(), reader, layout)
        hit = sum(secret in score.best for secret, score in zip(secrets, lines, strict=True))
        alone = sum(score.best == frozenset({secret}) for secret, score in zip(secrets, lines, strict=True))
        whole = sum(score.best_one == score.words for score in lines)
        at_secret = sum(score.one_at(secret) for secret, score in zip(secrets, lines, strict=True))
        words = sum(score.words for score in lines)
        print(f"\n## writer {rt.WRITERS[reader]} / reader {reader}: {words} words, letters lost by the writer {lost}")
        print(
            f"  secret stop among the best {hit}/{len(lines)}, the only best {alone}; lines read whole at the best {whole}; words one way at the secret stop {at_secret}/{words}"
        )
        print(
            f"  page: sum of best bits {sum(s.best_bits for s in lines):.1f}, sum of median bits {sum(s.median for s in lines):.1f}"
        )


def line_scores(text, wheel: rt.Wheel, reader: str, layout: str) -> list[LineScore]:
    """Every line of a text scored at every stop of the layout."""
    return [
        line_score([word_counts(r, layout) for r in rt.read_text([line], wheel, reader, None, True)[0]])
        for line in text
    ]


def word_counts(reading: rt.Reading, layout: str) -> np.ndarray | None:
    """The number of sequences of signs of a word at every stop (a flat array over the stops), None off the wheel."""
    if not reading.decomposable:
        return None

    decompositions = [[piece_masks(spots, layout) for _, spots in d] for d in reading.decompositions]
    if len(decompositions) > EXACT:
        return sum(np.prod([POPCOUNT[mask] for mask in d], axis=0) for d in decompositions)

    total = np.zeros_like(decompositions[0][0], dtype=np.int64)
    for size in range(1, len(decompositions) + 1):
        for chosen in itertools.combinations(decompositions, size):
            meet = [functools.reduce(np.bitwise_and, masks) for masks in zip(*chosen, strict=True)]
            total += (-1) ** (size + 1) * np.prod([POPCOUNT[mask] for mask in meet], axis=0)
    return total


def piece_masks(spots: tuple[rt.Spot, ...], layout: str) -> np.ndarray:
    """The signs a piece reads at every stop as a 17-bit mask, flat over the stops of the layout."""
    _, first, second = LAYOUTS[layout]
    still = 0
    a = np.zeros(STOPS, dtype=np.int64)
    b = np.zeros(STOPS, dtype=np.int64)
    for spot in spots:
        if spot.ring in first:
            a |= 1 << signs_by_stop(spot.angle)
        elif spot.ring in second:
            b |= 1 << signs_by_stop(spot.angle)
        else:
            still |= 1 << spot.sign
    if not second:
        return still | a
    return (still | a[:, None] | b[None, :]).ravel()


@functools.cache
def stop_angles() -> np.ndarray:
    angles = dialing.place_angles()
    return (angles - angles[0]) % 360


@functools.cache
def signs_by_stop(angle: float) -> np.ndarray:
    """The sign of the row a spot reads at each of the 68 stops of its disc."""
    turned = (angle + stop_angles()) % 360
    off = np.abs((dialing.place_angles()[None, :] - turned[:, None] + 180) % 360 - 180)
    return (np.argmin(off, axis=1) % 17).astype(np.int64)


def line_score(counts: list[np.ndarray | None]) -> LineScore:
    read = [c for c in counts if c is not None]
    if not read:
        return LineScore(0, 0.0, frozenset(), 0.0, 0, 0.0, 0.0, None)
    bits = np.sum([np.log2(np.maximum(c, 1)) for c in read], axis=0)
    one = np.sum([c == 1 for c in read], axis=0)
    best_bits = float(bits.min())
    best = frozenset(int(k) for k in np.flatnonzero(np.abs(bits - best_bits) < 1e-9))
    others = bits[np.abs(bits - best_bits) >= 1e-9]
    gap = float(others.min() - best_bits) if others.size else 0.0
    return LineScore(len(read), float(bits[0]), best, best_bits, int(one[min(best)]), gap, float(np.median(bits)), one)


def compare_nulls(text, lines: list[LineScore], reader: str, layout: str, seeds: int) -> None:
    """The page sums (best bits, words one way at the best, gap) on the wheel as drawn, dealt matched, and with the words dealt among lines."""

    def sums(scores: list[LineScore]) -> tuple[float, float, float]:
        return sum(s.best_bits for s in scores), sum(s.best_one for s in scores), sum(s.gap for s in scores)

    drawn = sums(lines)
    matched = [sums(line_scores(text, rt.Wheel(seed), reader, layout)) for seed in range(seeds)]
    shuffled = [sums(line_scores(shuffled_lines(text, seed), rt.Wheel(), reader, layout)) for seed in range(seeds)]
    for k, name in enumerate(("best bits (sum)", "words one way at the best (sum)", "gap to the next stop (sum)")):
        for label, nulls in (("matched", matched), ("words dealt among lines", shuffled)):
            values = [n[k] for n in nulls]
            low, high = min(values), max(values)
            beat = sum(v <= drawn[k] for v in values) if k == 0 else sum(v >= drawn[k] for v in values)
            print(
                f"  {name}: drawn {drawn[k]:.1f}; {label} ({len(values)}) {statistics.mean(values):.1f} (range {low:.1f} to {high:.1f}), as good or better {beat}"
            )


def shuffled_lines(text, seed: int):
    """The words of a page dealt among its lines, every line keeping its number of words."""
    words = [word for line in text for word in line]
    random.Random(seed).shuffle(words)
    out, at = [], 0
    for line in text:
        out.append(words[at : at + len(line)])
        at += len(line)
    return out


def column_relation(lines: list[LineScore], heights: dict[int, set[str]]) -> None:
    """The stops along the page: the best of each line, the change from the line before, both against the column."""
    best = [s.best for s in lines]
    single = [min(b) if len(b) == 1 else None for b in best]
    print("  best stop per line where one: " + " ".join("." if k is None else str(k) for k in single))
    steps = [
        (
            frozenset((b - a) % STOPS for a in before for b in after)
            if before and after and len(before) * len(after) <= 16
            else frozenset()
        )
        for before, after in itertools.pairwise(best)
    ]
    print(
        "  change from the line before where both are one: "
        + " ".join(str(min(s)) if len(s) == 1 else "." for s in steps)
    )
    signs = {
        "order": [frozenset({s}) for s in rt.ORDER_COLUMN],
        "height": [frozenset(heights.get(n, ())) for n in range(1, len(lines) + 1)],
    }
    for name, column in signs.items():
        share, null, p, pairs = rt.column_test(best, column)
        print(f"  column {name}, best stop: same-sign pairs sharing {share:.3f} ({pairs}), dealt {null:.3f}, p {p:.3f}")
        share, null, p, pairs = rt.column_test([frozenset(), *steps], column)
        print(
            f"  column {name}, change from the line before: same-sign pairs sharing {share:.3f} ({pairs}), dealt {null:.3f}, p {p:.3f}"
        )


def stops_name(stops: frozenset[int], layout: str) -> str:
    if len(stops) > 4:
        return f"{len(stops)} stops"
    if LAYOUTS[layout][2]:
        return ",".join(f"{k // STOPS}/{k % STOPS}" for k in sorted(stops))
    return ",".join(map(str, sorted(stops)))


def turned_plant(lengths: list[list[int]], reader: str, layout: str, reverse: dict, rng: random.Random):
    """
    The clean writer with a secret stop per line (module, Control): the plant text as reader_table.page_text gives a
    page, the secret stops (flat), the letters lost (no ring and quarter gives a clean piece).
    """
    letters = iter(rt.latin17.LatinModel.letters_of(rt.latin17.PLANT_TEXT, sum(map(sum, lengths)) + 10))
    pieces = envelope.index(rt.MODE, rt.READER_RINGS)
    wheel = rt.Wheel()
    _, _, second = LAYOUTS[layout]
    text, secrets, lost = [], [], 0
    for line in lengths:
        a, b = rng.randrange(STOPS), rng.randrange(STOPS) if second else 0
        secrets.append(a * STOPS + b if second else a)
        row = []
        for size in line:
            written: list[str] = []
            for _ in range(size):
                letter = next(letters)
                piece = clean_piece(letter, reader, layout, (a, b), reverse, wheel, rng)
                if piece is None:
                    lost += 1
                    continue
                written += piece
            if not written:
                continue
            letters_of = tuple(written)
            variant = envelope.Variant(
                0,
                "",
                letters_of,
                frozenset(),
                envelope.lattice(letters_of, pieces),
                (),
                frozenset(),
                rt.MODE,
                rt.READER_RINGS,
            )
            row.append((envelope.render(letters_of), (variant,)))
        text.append(row)
    return text, secrets, lost


def clean_piece(
    letter: int, reader: str, layout: str, stops: tuple[int, int], reverse: dict, wheel: rt.Wheel, rng: random.Random
) -> tuple[str, ...] | None:
    """The first quarter and ring (in a drawn order) whose piece for the letter reads only the letter's sign at the stops."""
    _, first, second = LAYOUTS[layout]
    options = [(q, ring) for q in range(4) for ring in first + second]
    rng.shuffle(options)
    for quarter, ring in options:
        turn = stop_angles()[stops[0]] if ring in first else stop_angles()[stops[1]] if ring in second else 0.0
        piece = turned_piece(ring, quarter * 17 + letter, rt.WRITERS[reader], reverse, turn)
        if piece is None:
            continue
        spots = wheel.spots(piece, reader)
        if len({disc_of(spot, layout) for spot in spots}) > 1 and all(
            sign_at(spot, layout, stops) == letter for spot in spots
        ):
            return piece
    return None


def disc_of(spot: rt.Spot, layout: str) -> int:
    """0 a standing ring, 1 and 2 the rings of the first and the second turn."""
    _, first, second = LAYOUTS[layout]
    return 1 if spot.ring in first else 2 if spot.ring in second else 0


def turned_piece(ring: int, row_place: int, kind: str, reverse: dict, turn: float) -> tuple[str, ...] | None:
    """reader_table.written_piece with the ring's disc turned by `turn` degrees."""
    angle = cut.frame(float(dialing.place_angles()[row_place]), turn)
    crossing = dialing.on_edge(cut.cross(ring, angle, cut.SIGN, tolerance=360.0)[0])
    atoms = crossing.atoms
    under = dialing.sign_under(crossing)
    if kind == dialing.HEAD:
        span = (0, atoms[under].glyphs[1])
    elif kind == dialing.TAIL:
        span = (atoms[under].glyphs[0], atoms[-1].glyphs[1])
    else:
        span = (0, atoms[-1].glyphs[1])
    return reverse.get((ring, crossing.place, *span))


def sign_at(spot: rt.Spot, layout: str, stops: tuple[int, int]) -> int:
    _, first, second = LAYOUTS[layout]
    if spot.ring in first:
        return int(signs_by_stop(spot.angle)[stops[0]])
    if spot.ring in second:
        return int(signs_by_stop(spot.angle)[stops[1]])
    return spot.sign


@dataclass(frozen=True, slots=True)
class LineScore:
    """A line at every stop: its words read, bits at the drawn stop, the best stops, their bits and words one way, the gap to the next value, the median."""

    words: int
    drawn_bits: float
    best: frozenset[int]
    best_bits: float
    best_one: int
    gap: float
    median: float
    one: np.ndarray | None

    def one_at(self, stop: int) -> int:
        return 0 if self.one is None else int(self.one[stop])


if __name__ == "__main__":
    main()
