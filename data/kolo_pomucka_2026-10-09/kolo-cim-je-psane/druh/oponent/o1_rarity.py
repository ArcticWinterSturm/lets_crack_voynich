"""
Do the finder's readings of the kind of the words of the wheel of f57v say more than "the wheel holds many rare
words"?

Question   Of the 65 written words of the wheel 24 stand nowhere else in the book, 11 one to five times, 11 six
           to fifty times and 19 more often; that was known before her work. Her pieces of the book are rows
           that follow one another, so a piece of paragraphs holds one such word in seven, and her reader
           "all" counts how often a word stands elsewhere. Are "the wheel is no paragraph text", "it falls on
           the side of the labels", "the centre behaves as labels" and "its words have the shape of a last
           word" still told when a piece of the book holds as many words of every rarity as the wheel does?
Measure    Her four readers (wheel_kind.py), (1) among her seven classes, (2) between label and paragraph in
           hands 1, 2 and 4 and between label and circle in hand 4, (3) between the three places of a word in
           a piece of writing (inside, first, last). For the side T told of a part of the wheel and every
           other side X: the share of the pieces of X that lie as far towards T as the wheel, among her
           pieces of consecutive rows and among the matched pieces (opp.py: the same rarity as the part,
           taken from one place of the class, read with their pages left out).
Known      The matched pieces of every class read by every reader: how often the kind (the side) is told
answer     right, beside the same for consecutive pieces. A reader that still tells the kind of matched pieces
           has more than rarity to go by.
Null       Her consecutive pieces read again here: the shares must come out near those of her prints (other
           seed, same pieces).
Plain      RATES, shares of the units of a piece: the part of the wheel against the range LOW to 1 - LOW of the
rates      consecutive and of the matched pieces of every class. "stands nowhere else" checks the matching: in
           the form as written every matched piece must have the share of the wheel.
Wheel      As she reads it: our reading, cut by the rules of the manuscript learned without f57v, five forms.
Merged     Nothing in the units (wheel_kind.py).
Prediction In the notes (oponent/poznamky.txt, O1 to O5), written before the first run.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<folder above> uv run --project .. --with quickjs --with cairosvg python <this folder>/o1_rarity.py > <this folder>/o1_rarity_run.txt
"""

from __future__ import annotations

import opp
import numpy as np
import wheel_kind as wk
from collections import Counter
from f_position import rows_at

SEED = 9102101
PIECES = 300
LOW = 0.025
TABLED = ("all", "shape")
CONTRASTS = {
    "label or paragraph, hand 1": {"label": ("L1",), "paragraph": ("P1",)},
    "label or paragraph, hand 2": {"label": ("L2",), "paragraph": ("P2",)},
    "label or paragraph, hand 4": {"label": ("L4",), "paragraph": ("P4",)},
    "label or circle, hand 4": {"label": ("L4",), "circle": ("C4", "R4")},
}
PLACES = ("inside", "first", "last")
HANDS = {"hand 1": "1", "hands 2 and 3": "23"}
RATES = {
    "stands nowhere else": [("elsewhere", "0")],
    "begins with o": [("first", "o")],
    "begins with d, s or y": [("first", "d"), ("first", "s"), ("first", "y")],
    "holds a bench": [("bench", "ch"), ("bench", "sh"), ("bench", "several")],
    "holds e": [("e", "1"), ("e", "2"), ("e", "3+")],
    "ends in y, dy": [("ending", "y"), ("ending", "dy")],
    "ends in ey, eey": [("ending", "ey"), ("ending", "eey")],
    "ends in ar, or, al, ol": [("ending", "ar"), ("ending", "or"), ("ending", "al"), ("ending", "ol")],
    "ends in s with no ending": [("ending", "+s")],
    "six glyphs and more": [("length", "6"), ("length", "7"), ("length", "8+")],
    "in the pattern": [("fits", "yes")],
}


def main() -> None:
    rng = np.random.default_rng(SEED)
    parts = opp.parts_of_wheel()
    written = wk.book("written")
    rarity = opp.rarity_of_rows(written)
    profiles = {part: opp.profile_of([word for run in runs for word in run], written) for part, runs in parts.items()}
    print(f"pieces of a class: {PIECES} consecutive and {PIECES} matched (all starts where a class has fewer rows); a side is shut out when under {LOW:.1%} of its pieces lie as far as the wheel")
    print("the profile of rarity of the parts of the wheel, written words that stand elsewhere " + " / ".join(wk.ELSEWHERE) + " times: " + "; ".join(f"{part} {' / '.join(map(str, profile))}" for part, profile in profiles.items()))
    summary = []
    for form in wk.FORMS:
        shelf = wk.Shelf(form)
        for hands in HANDS.values():
            for place in PLACES:
                shelf.add(f"{place} {hands}", rows_at(shelf.book, hands, place))

        matchers = {name: opp.Matcher(stream.rows, rarity) for name, stream in shelf.streams.items()}
        print(f"\n\n=== form {form} ===")
        print("the share of the rows of a class in every bin of rarity (" + " / ".join(wk.ELSEWHERE) + "): " + "; ".join(f"{name} " + " / ".join(f"{len(places) / max(len(matcher.rows), 1):.0%}" for places in matcher.places) for name, matcher in matchers.items() if name in wk.CLASSES))
        for part, runs in parts.items():
            size = sum(map(len, runs))
            units = wk.in_form(runs, form)
            print(f"\n--- the {part}: {size} written words, {len(units)} units, form {form} ---")
            families = {"seven classes": (wk.SEVEN, {name: name for name in wk.TRAINED}, wk.kind_of)}
            families |= {family: (sides, {name: side for side, classes in sides.items() for name in classes}, str) for family, sides in CONTRASTS.items()}
            families |= {f"place in a piece of writing, {label}": ({place: (f"{place} {hands}",) for place in PLACES}, {f"{place} {hands}": place for place in PLACES}, str) for label, hands in HANDS.items()}
            for family, (sides, pools, level_of) in families.items():
                summary += [f"{form:<9}{part:<7} {family}: {line}" for line in told(shelf, matchers, family, sides, pools, level_of, part, size, profiles[part], units, rng)]

    print("\n\n=== summary: the side told of the part; for every class of another side how far the part is ahead (bits a unit) and the share of the pieces of the class this far or farther: consecutive -> matched ===")
    print("\n".join(summary))


def told(shelf: wk.Shelf, matchers: dict[str, opp.Matcher], family: str, sides: dict[str, tuple[str, ...]], pools: dict[str, str], level_of, part: str, size: int, profile: np.ndarray, units: list[wk.Word], rng: np.random.Generator) -> list[str]:
    """
    Prints one family of sides for one part of the wheel and gives the lines of the summary, one a reader.
    """
    wheel = shelf.units_read(part, units, sides)
    consecutive = {name: [shelf.rows_read(name, int(start), size, sides) for start in shelf.streams[name].starts(size, PIECES, rng)] for name in pools}
    drawn = {name: matchers[name].pieces(profile, PIECES, rng) for name in pools}
    matched = {name: [opp.read_rows(shelf, name, rows, sides) for rows, _ in found] for name, found in drawn.items()}
    print(f"  {family}")
    print("    pieces of a class, consecutive / matched (rows of the class a matched piece walks over, median, of the rows of the class): " + ", ".join(f"{name} {len(consecutive[name])} / {len(matched[name])} ({np.median([span for _, span in drawn[name]]) if drawn[name] else float('nan'):.0f} of {len(shelf.streams[name].rows)})" for name in pools))
    for reader in wk.READERS:
        print(f"    known answer, reader {reader:<11}: the side (of seven classes the kind) told right, consecutive / matched: " + ", ".join(f"{name} {right(consecutive[name], reader, pools[name], level_of):.0%} / {right(matched[name], reader, pools[name], level_of):.0%}" for name in pools))

    for reader in TABLED:
        for name in pools:
            seen = Counter(piece.told(reader) for piece in matched[name])
            print(f"    matched pieces of {name}, reader {reader}, told: " + " ".join(f"{side} {count / len(matched[name]):.0%}" for side, count in seen.most_common()))

    out = []
    for reader in wk.READERS:
        side = wheel.told(reader)
        tests = []
        for name, true in pools.items():
            if true == side:
                continue

            ahead = wheel.ahead(reader, side, true)
            far = [opp.share([piece.ahead(reader, side, true) >= ahead for piece in found[name]]) for found in (consecutive, matched)]
            tests.append(f"{name} {ahead:.3f} ({far[0]:.1%} -> {far[1]:.1%})")
        print(f"    THE {part.upper()}, reader {reader:<11}: told {side}, lead {wheel.lead(reader):.3f}; ahead of the class (its pieces this far or farther, consecutive -> matched): " + ", ".join(tests))
        out.append(f"{reader} {side}: " + ", ".join(tests))

    if family == "seven classes":
        told_rates(part, wheel, consecutive, matched)
    return out


def right(pieces: list[wk.Reading], reader: str, true: str, level_of) -> float:
    return opp.share([level_of(piece.told(reader)) == level_of(true) for piece in pieces])


def told_rates(part: str, wheel: wk.Reading, consecutive: dict[str, list[wk.Reading]], matched: dict[str, list[wk.Reading]]) -> None:
    """
    The plain rates of the part against the ranges of the consecutive and of the matched pieces of every class.
    """
    print(f"    plain rates: the {part}; for every class the range {LOW:.1%} to {1 - LOW:.1%} of its consecutive | matched pieces, * where the {part} lies outside")
    inside = Counter()
    for rate, values in RATES.items():
        mine = rate_of(wheel, values)
        cells = []
        for name in consecutive:
            cell = []
            for kind, found in (("consecutive", consecutive[name]), ("matched", matched[name])):
                if not found:
                    cell.append("none")
                    continue

                low, high = np.percentile([rate_of(piece, values) for piece in found], [100 * LOW, 100 * (1 - LOW)])
                held = low - 1e-9 <= mine <= high + 1e-9
                inside[name, kind] += held
                cell.append(f"{low:.2f}-{high:.2f}{' ' if held else '*'}")
            cells.append(f"{name} {' | '.join(cell)}")
        print(f"      {rate:<26}{mine:>5.2f}   " + "   ".join(cells))
    print(f"      rates of the {part} in the range of a class, of {len(RATES)} (consecutive / matched): " + ", ".join(f"{name} {inside[name, 'consecutive']} / {inside[name, 'matched']}" for name in consecutive))


def rate_of(piece: wk.Reading, values: list[tuple[str, str]]) -> float:
    return sum(piece.share(feature, value) for feature, value in values)


if __name__ == "__main__":
    main()
