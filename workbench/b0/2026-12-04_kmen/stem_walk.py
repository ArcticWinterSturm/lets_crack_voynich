"""
A gate for the flow "carrier stem and adjustment": do the stems of consecutive words of a line stand on the same or
the next item of one ring of the wheel of f57v more often than on a wheel with the same items elsewhere?

Question  The scribe goes along the items of a ring; the item gives the base of the word, the plain letter the
          adjustment (prefix, number of `e`, ending). A wheel dealt at random writes the same words; the only thing
          it cannot write is their ORDER. So the order is measured.
Measure   stem_common.py: per word the items of the ring with the same stem (levels N1 to N4), per pair of
          consecutive words of a line that both have one the nearest step; the value is the share of pairs that
          stand or step one item on (forward), and the same read backward.
Nulls     by the same code: a the wheel dealt matched, b the items of the ring in a random order, c the words dealt
          within the line. The verdict stands on a and b.
Family    the verdict reads 3 units (f66r, B other lines, B first lines of paragraphs) x rings 1, 3, 4 x levels N1
          to N4 x 2 directions = 72 variants, exact match, every item a place; p is multiplied by 72. Beside, with
          no verdict: the centre (not dealt by null a) here, the loose match and the places counted over word items
          only in stem_beside.py.
Control   box.control, registered before the manuscript is measured. Planted texts of the shape of f66r and of the
          other lines of B, written from ring 3 (stem_common.planted): the walk at every word (must be found), at a
          half and a third of the words (shown), random items (must not be found), random items at a third.
Text      f66r from the paper transcript; f80r, f85r1, f85r2, f58r, f49v and the whole language B by hands as
          box.sources gives them. The three lines the hypothesis was read from (f66r.50, f86v5.7, f108v.20) are
          left out of every unit and shown by stem_show.py.
Merged    what the level says (stem_common.py, Stem); every reading of a word counts.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_kmen/stem_walk.py > results/2026-12-04_carrier_stem_walk/walk_run.txt
"""

from __future__ import annotations

import random
import hashlib
import argparse
import statistics
from pathlib import Path

import numpy as np

import stem_common as stems
import order_common as order
from box import control
from box import sources

SEED = 1204
EYE_PICKED = ("f66r.50", "f86v5.7", "f108v.20")
OTHER_PAGES = ("f80r", "f85r1", "f85r2", "f58r", "f49v")
HANDS = ("2", "3", "5")
VERDICT_UNITS = ("f66r", "B other lines", "B first lines")
FAMILY = len(VERDICT_UNITS) * len(stems.DEALT_RINGS) * len(stems.LEVELS) * len(stems.DIRECTIONS)
HOLDS = "p corrected <= 0.01"
PLANT_RING = 3
WALK = "P1 walk"
RANDOM = "P2 random items"
KINDS = {
    WALK: (True, 1.0),
    "P3 walk at a half": (True, 1 / 2),
    "P3 walk at a third": (True, 1 / 3),
    RANDOM: (False, 1.0),
    "P2 random items at a third": (False, 1 / 3),
}
SHAPES = ("f66r", "B other lines")
BESIDE_DRAWS = 999
WHEELS: dict[tuple[int, str, str], stems.Wheels] = {}
PLACES: dict[tuple[int, str], np.ndarray] = {}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--draws", type=int, default=9999, help="wheels per null a and b")
    parser.add_argument("--line-draws", type=int, default=200, help="draws of null c")
    parser.add_argument("--plants", type=int, default=20, help="planted texts of each kind and shape")
    parser.add_argument("--only-plants", action="store_true", help="the probe of power: nothing of the manuscript")
    args = parser.parse_args()

    whole_b = sources.pages(language="B")
    page = stems.paper_f66r()
    others = {name: sources.page(name) for name in OTHER_PAGES}
    book = stems.book_of([tuple(word.readings()[0]) for word in whole_b.words()])
    rule = control.Rule(
        holds=HOLDS,
        checks=(
            control.Check("walk found", tuple(f"{WALK}, {shape}" for shape in SHAPES), HOLDS, "at least 0.9"),
            control.Check(
                "random items not found",
                tuple(f"{kind}, {shape}" for kind in KINDS if not KINDS[kind][0] for shape in SHAPES),
                HOLDS,
                "at most 0.1",
            ),
        ),
        power=None,
        show=("p corrected", "value", "pairs", "a mean", "p a", "b mean", "p b", "ring", "level", "direction"),
        prediction=(
            f"p corrected is {FAMILY} times the smallest, over rings 1, 3, 4 x levels N1 to N4 x 2 directions, of"
            " the larger of the tail p against null a (the ring dealt matched) and null b (its items in a random"
            " order), of the share of pairs of consecutive words with an item that stand or step one item on. P1"
            " (every word from the finger, 0.3 standing, 0.05 errors) holds in at least 0.9 of the plants of both"
            " shapes, P2 (random items) in at most 0.1; the walks at a half and a third of the words are shown"
            " without a check: they say how weak a walk is still seen. The gate, in words: WALK when f66r or the"
            " other lines of B hold AND the best variant of that unit has its value above the means of both nulls"
            " on at least 3 of the 5 other pages; WEAK when a unit holds and the pages do not follow; ONLY FIRST"
            " LINES when only the first lines of paragraphs of B hold; NO when no unit holds and the control"
            " passed (a NO reaches only as weak a walk as the plants show is seen); UNDECIDED when the control"
            " fails. Expected: NO. The wheel behaves as a sample of the words of the book, so many words have the"
            " stem of an item; but ring 1 has been walked by word starts with no result, and the words that share"
            " a stem with an item of one ring are few kinds (`daiin`, `aiin`, `dal`, `ar`, the `ot` and `ok` words),"
            " which mostly repeat (a pair that stands, kept by both nulls) or stand far apart."
        ),
        changes=(
            "nothing of the manuscript was measured by this code before. A probe with --only-plants ran first"
            " (probe_run.txt: P1 found in 20 of 20 in both shapes, the walks at a half and a third in 20 of 20, P2 in"
            " 0 of 80); after it only the tables of the beside variants (loose match, word items only) were moved"
            " to stem_beside.py, the measure and the rule are as probed"
        ),
    )
    run = control.Control("carrier_stem_walk", rule, measure, seed=SEED, script=__file__, streams="row")
    print(sources.banner(whole_b, *others.values(), list(sources.wheel.glyphs(PLANT_RING))))
    print(
        run.header(
            f"family modules: stem_common.py sha256 {sha(stems.__file__)}, order_common.py sha256 {sha(order.__file__)}"
        )
    )
    print(
        f"verdict family: {FAMILY} variants; null a and b {args.draws} wheels each, null c {args.line_draws} draws,"
        f" beside variants {BESIDE_DRAWS} wheels; plants written from ring {PLANT_RING}, standing {stems.STAY}, errors {stems.ERRORS}",
        flush=True,
    )
    build_wheels(args.draws)

    b_text = stems.pages_text("B", whole_b).without(EYE_PICKED)
    units = {
        "f66r": page.without(EYE_PICKED),
        "B other lines": b_text.only("B other lines", first=False),
        "B first lines": b_text.only("B first lines", first=True),
    }
    shapes = {name: tuple(len(line.words) for line in units[name].lines) for name in SHAPES}
    for shape_name, shape in shapes.items():
        for kind, (walk, share) in KINDS.items():
            name = f"{kind}, {shape_name}"
            rows = [
                run.candidate(
                    name,
                    f"{name} {k}",
                    stems.planted(f"{name} {k}", shape, PLANT_RING, book, run.stream(name, k), walk, share),
                )
                for k in range(args.plants)
            ]
            found = sum(row.values["p corrected"] <= 0.01 for row in rows)
            print(
                f"  {name}: found in {found} of {len(rows)}; value {span(rows, 'value')}, a mean {span(rows, 'a mean')},"
                f" pairs {span(rows, 'pairs', 0)}, best ring {tally(rows, 'ring')}, level {tally(rows, 'level')}",
                flush=True,
            )
    if args.only_plants:
        print(run.report())
        return

    rows = {name: run.manuscript(name, text) for name, text in units.items()}
    for name, row in rows.items():
        print(f"  {name}: {brief(row.values)}", flush=True)
    verdict = run.verdict()
    print(run.report(verdict))
    beside = {name: stems.pages_text(name, text).without(EYE_PICKED) for name, text in others.items()}
    print(gate(rows, beside, verdict))

    for name, text in units.items():
        print_table(text, "exact", "all", args.line_draws)
    for name, text in beside.items():
        print_table(text, "exact", "all", args.line_draws, f" ({reading_of(others[name])})")
    for hand in HANDS:
        of_hand = stems.pages_text(f"B hand {hand}", sources.pages(language="B", hands=hand)).without(EYE_PICKED)
        print_table(of_hand.only(f"B hand {hand} other lines", first=False), "exact", "all", args.line_draws)
        print_table(of_hand.only(f"B hand {hand} first lines", first=True), "exact", "all", args.line_draws)


def build_wheels(draws: int) -> None:
    for ring in stems.RINGS:
        PLACES[ring, "b"] = stems.null_places(ring, "b", draws, SEED)
        if ring in stems.DEALT_RINGS:
            PLACES[ring, "a"] = stems.null_places(ring, "a", draws, SEED)
        print(f"  null wheels of ring {ring or 'centre'} built", flush=True)


def wheels(ring: int, view: str, null: str) -> stems.Wheels:
    """The wheels of a ring under a view: drawn, null a or null b; the beside views take the first BESIDE_DRAWS."""
    if (ring, view, null) not in WHEELS:
        places = stems.drawn_places(ring) if null == "drawn" else PLACES[ring, null]
        WHEELS[ring, view, null] = stems.Wheels(ring, view, places)
    return WHEELS[ring, view, null]


def measure(text: stems.Text, rng: random.Random) -> dict:
    """The best variant of the verdict family on one text: the smallest larger-of-two tail p, times the family."""
    best: dict | None = None
    for ring in stems.DEALT_RINGS:
        for level in stems.LEVELS:
            variant = stems.Variant(ring, level)
            pairs = stems.pairs_of(stems.sets_of(text, variant))
            if not pairs:
                continue

            names = tuple(stems.MAIN.values())
            drawn, dealt, shuffled = (wheels(ring, "all", null).shares(pairs, names) for null in ("drawn", "a", "b"))
            for sign, direction in ((1, "forward"), (-1, "backward")):
                name = stems.MAIN[direction]
                value = float(drawn[name][0])
                a = order.against(value, dealt[name])
                b = order.against(value, shuffled[name])
                found = {
                    "p gate": max(a[2], b[2]),
                    "value": value,
                    "pairs": float(sum(pairs.values())),
                    "a mean": a[0],
                    "p a": a[2],
                    "b mean": b[0],
                    "p b": b[2],
                    "ring": float(ring),
                    "level": float(stems.LEVELS.index(level) + 1),
                    "direction": float(sign),
                }
                if best is None or found["p gate"] < best["p gate"]:
                    best = found

    if best is None:
        best = dict.fromkeys(("value", "pairs", "a mean", "p a", "b mean", "p b", "ring", "level", "direction"), 0.0)
        best["p gate"] = 1.0
    best["p corrected"] = min(1.0, best["p gate"] * FAMILY)
    return best


def gate(rows: dict, beside: dict[str, stems.Text], verdict) -> str:
    lines = []
    following: dict[str, list[str]] = {}
    for name in VERDICT_UNITS:
        values = rows[name].values
        variant = stems.Variant(int(values["ring"]), stems.LEVELS[int(values["level"]) - 1])
        direction = "forward" if values["direction"] > 0 else "backward"
        following[name] = [page for page, text in beside.items() if above_both(text, variant, direction)]
        lines.append(
            f"{name}: best variant {variant} {direction}, p corrected {values['p corrected']:.4f};"
            f" other pages with the value above the means of both nulls: {len(following[name])} of {len(beside)}"
            f" ({', '.join(following[name]) or 'none'})"
        )

    held = [name for name in VERDICT_UNITS if rows[name].values["p corrected"] <= 0.01]
    main_held = [name for name in held if name != "B first lines"]
    if verdict.word == "control failed":
        word = "UNDECIDED (the control failed: the test has no power)"
    elif main_held:
        follows = any(len(following[name]) >= 3 for name in main_held)
        word = "WALK" if follows else "WEAK (a unit holds, the other pages do not follow)"
    elif held:
        word = "ONLY FIRST LINES"
    else:
        word = "NO (as far as the plants above are found)"
    return "\n".join([*lines, f"GATE: {word}"])


def above_both(text: stems.Text, variant: stems.Variant, direction: str) -> bool:
    pairs = stems.pairs_of(stems.sets_of(text, variant))
    if not pairs:
        return False

    name = stems.MAIN[direction]
    value = float(wheels(variant.ring, "all", "drawn").shares(pairs, (name,))[name][0])
    return all(
        value > float(wheels(variant.ring, "all", null).shares(pairs, (name,))[name].mean()) for null in ("a", "b")
    )


def print_table(text: stems.Text, match: str, view: str, line_draws: int, note: str = "") -> None:
    """Every ring, level and direction on one text: the value against the three nulls and the measures beside."""
    words = sum(len(line.words) for line in text.lines)
    print(
        f"\nTABLE {text.name}{note}, match {match}, places {view}: {len(text.lines)} lines, {words} words."
        " Per ring, level: words with an item, pairs; per direction the main value, null a, b, c as mean (tail p);"
        " then forward-or-backward alone as value / a mean / b mean; within 1; within 2"
    )
    rng = np.random.default_rng(SEED)
    for ring in stems.RINGS:
        for level in stems.LEVELS:
            variant = stems.Variant(ring, level, match, view)
            sets = stems.sets_of(text, variant)
            pairs = stems.pairs_of(sets)
            matched = sum(bool(found) for line in sets for found in line)
            head = f"  ring {ring or 'centre':>6} {level}: items {matched:5d} pairs {sum(pairs.values()):5d}"
            if not pairs:
                print(head)
                continue

            drawn = wheels(ring, view, "drawn").shares(pairs)
            nulls = {null: null_shares(ring, view, null, pairs) for null in ("a", "b") if (ring, null) in PLACES}
            dealt = stems.line_shuffled_shares(sets, wheels(ring, view, "drawn"), line_draws, rng)
            print(head)
            for direction in stems.DIRECTIONS:
                main, alone = stems.MAIN[direction], direction
                value = float(drawn[main][0])
                cells = [f"{null} {cell(value, shares[main])}" for null, shares in nulls.items()]
                cells.append(f"c {cell(value, dealt[main])}")
                beside = " / ".join(f"{float(shares[alone].mean()):.3f}" for shares in nulls.values())
                print(
                    f"      {direction:8s} {value:.3f}  {'  '.join(cells)}  | alone {float(drawn[alone][0]):.3f} / {beside}"
                )
            for name in ("within 1", "within 2"):
                value = float(drawn[name][0])
                cells = [f"{null} {cell(value, shares[name])}" for null, shares in nulls.items()]
                print(f"      {name:8s} {value:.3f}  {'  '.join(cells)}  c {cell(value, dealt[name])}")
    print(flush=True)


def null_shares(ring: int, view: str, null: str, pairs) -> dict[str, np.ndarray]:
    if view == "all" and len(pairs) <= 2000:
        return wheels(ring, view, null).shares(pairs)
    few = stems.Wheels(ring, view, PLACES[ring, null][:BESIDE_DRAWS])
    return few.shares(pairs)


def cell(value: float, null) -> str:
    found = [float(x) for x in null if not np.isnan(x)]
    if len(found) < 2:
        return "-"
    mean, _, p = order.against(value, found)
    return f"{mean:.3f} ({p:.4f})"


def brief(values: dict) -> str:
    return (
        f"p corrected {values['p corrected']:.4f} (p gate {values['p gate']:.4f}); best variant ring {values['ring']:.0f}"
        f" N{values['level']:.0f} direction {values['direction']:+.0f}: value {values['value']:.3f} on {values['pairs']:.0f} pairs,"
        f" a {values['a mean']:.3f} (p {values['p a']:.4f}), b {values['b mean']:.3f} (p {values['p b']:.4f})"
    )


def span(rows: list, key: str, digits: int = 3) -> str:
    found = [row.values[key] for row in rows]
    return f"{min(found):.{digits}f} to {max(found):.{digits}f} (median {statistics.median(found):.{digits}f})"


def tally(rows: list, key: str) -> str:
    found = sorted({int(row.values[key]) for row in rows})
    return "/".join(f"{value}x{sum(int(row.values[key]) == value for row in rows)}" for value in found)


def reading_of(text) -> str:
    return "/".join(sorted({word.source.reading for line in text.lines() for word in line}))


def sha(path: str) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


if __name__ == "__main__":
    main()
