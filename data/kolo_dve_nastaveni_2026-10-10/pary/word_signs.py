"""
Question: is a line of f66r read off the wheel word by word the way RemoteFox does it by hand: find the word on
a word ring, and at the position the signs name take the sign of the other wheel that stands over (under) it?
If the lines of one block are the same text through different settings, the signs so read must agree column by column.

Procedure A4 for one line (12 variants):
  position: 'pair own inner' = the sign of the line on ring4 under the sign of the next line of the block on the
            row; 'pair own outer' = the sign of the next line on ring4 under the sign of the line on the row;
            'index' = the first o of ring4 under the sign of the line on the row (his hand setting).
            Of equal signs the first from the start bar counts; the last line of a block takes the first as its next.
  ring:     'ring3' = the word of the line is looked up on ring3 and the row sign over the middle of that ring
            word is read; 'ring1' = it is looked up on ring1 and the ring4 item under its middle is read.
  geometry: by angle or by bucket.
  A word is 'found' on a ring as the ring word most like it (LCS share at least 0.6, free variants t>k f>p sh>ch
  cth>ckh cfh>cph i-run>i merged; of equals the first on the ring); a word with no such ring word gives nothing.

Measure: number of columns in which two lines of a block give the same sign, minus the average over shuffled
columns (column excess). High if the claim is true.
Nulls: (a) words of the later line dealt among its columns; (b) the signs of the leaf dealt anew among the lines;
(b2) the same among the lines whose sign the procedure can use; (c) the items of every ring dealt anew among its
places and the row signs among the row places.

This procedure was added after the held-out runs of the seven procedures in frozen.txt; it was designed on rary
and qor only and then run once on the held-out blocks. It raises the number of frozen procedures to eight.

Run: python3 word_signs.py design | heldout <variant> | planted | robust
"""

from __future__ import annotations

import sys
import random
import common as c
from follow_tests import likeness, merged

DRAWS = 1000
SEED = 4426


def variants() -> list[tuple]:
    return [("A4", how, ring, geometry) for how in ("pair_own_inner", "pair_own_outer", "index") for ring in (3, 1) for geometry in ("angle", "bucket")]


def turn_of(variant: tuple, wheel: c.Wheel, sign: str, partner: str | None) -> float | None:
    _, how, _, geometry = variant
    if how == "index":
        outer = wheel.outer_places(sign)
        return wheel.turn((4, 0), outer[0], geometry) if outer else None

    if partner is None:
        return None

    inner_sign, outer_sign = (sign, partner) if how == "pair_own_inner" else (partner, sign)
    inner, outer = wheel.inner_places(inner_sign), wheel.outer_places(outer_sign)
    return wheel.turn(inner[0], outer[0], geometry) if inner and outer else None


def found_on(wheel: c.Wheel, ring: int, word: tuple, cache: dict) -> int | None:
    key = ("found", ring, word)
    if key not in cache:
        best, place = 0.0, None
        for at, item in enumerate(wheel.rings[ring]):
            if item["kind"] != "word":
                continue

            like = likeness(merged(word), merged(item["text"]))
            if like > best:
                best, place = like, at
        cache[key] = place
    return cache[key]


def read(variant: tuple, wheel: c.Wheel, word: tuple, turn: float, cache: dict) -> str | None:
    """
    The sign the device gives for one word at one turn, or None.
    """
    _, _, ring, geometry = variant
    place = found_on(wheel, ring, word, cache)
    if place is None:
        return None

    key = ("read", ring, geometry, place, round(turn, 3))
    if key not in cache:
        if ring == 3:
            over = wheel.row_over(wheel.middle(3, place, geometry) + turn, geometry)
            cache[key] = None if over is None else c.canon(wheel.row[over]["sign"])
        else:
            under = wheel.item_at(4, wheel.middle(1, place, geometry) - turn, geometry)
            cache[key] = None if under is None else wheel.rings[4][under]["text"]
    return cache[key]


def partners(block: dict) -> list[str | None]:
    signs = [line["sign"] for line in block["lines"]]
    return [signs[(at + 1) % len(signs)] if len(signs) > 1 else None for at in range(len(signs))]


def readings(variant: tuple, wheel: c.Wheel, block: dict, cache: dict) -> list[list[str | None] | None]:
    found = []
    for line, partner in zip(block["lines"], partners(block)):
        turn = turn_of(variant, wheel, line["sign"], partner) if line["cols"] else None
        found.append(None if turn is None else [read(variant, wheel, word, turn, cache) for word in line["cols"]])
    return found


def matrices(variant: tuple, wheel: c.Wheel, blocks: list[dict], cache: dict) -> list[list[list[float]]]:
    made = []
    for block in blocks:
        given = [one for one in readings(variant, wheel, block, cache) if one]
        for first in range(len(given)):
            for second in range(first + 1, len(given)):
                made.append([[float(one is not None and one == other) for other in given[second]] for one in given[first]])
    return made


def score(variant: tuple, wheel: c.Wheel, blocks: list[dict], cache: dict) -> float:
    return sum(c.excess(one) for one in matrices(variant, wheel, blocks, cache))


def usable(variant: tuple, signs: list[str]) -> set[str]:
    wheel = c.Wheel()
    if variant[1] == "index":
        return {sign for sign in signs if wheel.outer_places(sign)}

    return {sign for sign in signs if wheel.inner_places(sign) and wheel.outer_places(sign)}


def nulls(tested: list[tuple], everything: list[dict], names: set[str], draws: int, seed: int) -> dict:
    wheel = c.Wheel()
    blocks = c.subset(everything, names)
    rng = random.Random(seed)
    cache: dict = {}
    made = {variant: matrices(variant, wheel, blocks, cache) for variant in tested}
    column = c.sign_column(everything)
    can_use = {variant: usable(variant, column) for variant in tested}
    result: dict = {kind: {variant: [] for variant in tested} for kind in c.KINDS}
    result["real"] = {variant: sum(c.excess(one) for one in made[variant]) for variant in tested}
    result["units"] = {variant: len(made[variant]) for variant in tested}
    result["same"] = {variant: sum(one[at][at] for one in made[variant] for at in range(min(len(one), len(one[0])))) for variant in tested}
    for _ in range(draws):
        state = rng.getstate()
        for variant in tested:
            rng.setstate(state)
            result["columns"][variant].append(sum(c.shuffled_excess(one, rng) for one in made[variant]))
        dealt = c.subset(c.dealt_signs(everything, rng), names)
        keys = [rng.random() for _ in column]
        other = c.dealt_wheel(rng)
        fresh: dict = {}
        for variant in tested:
            result["signs"][variant].append(score(variant, wheel, dealt, cache))
            result["usable"][variant].append(score(variant, wheel, c.subset(c.dealt_signs_among(everything, can_use[variant], keys), names), cache))
            result["rings"][variant].append(score(variant, other, blocks, fresh))
    return result


def planted(everything: list[dict], variant: tuple, rng: random.Random, errors: float = 0.15) -> list[dict]:
    """
    A synthetic leaf: every block gets a row of signs as its text; every line that has a position writes for each
    sign a word of the ring that gives that sign at the position of the line (a word of the leaf when no ring word
    does); then 15 % of the words are replaced by other words of the leaf.
    """
    wheel = c.Wheel()
    words_of_leaf = [word for block in everything for line in block["lines"] for word in line["cols"]]
    ring = variant[2]
    ring_words = [(at, c.glyphs(item["text"])) for at, item in enumerate(wheel.rings[ring]) if item["kind"] == "word"]
    made = []
    for block in everything:
        longest = max((len(line["cols"]) for line in block["lines"]), default=0)
        turns = [turn_of(variant, wheel, line["sign"], partner) if line["cols"] else None for line, partner in zip(block["lines"], partners(block))]
        if sum(turn is not None for turn in turns) < 2:
            made.append(block)
            continue

        gives = [{word: read(variant, wheel, word, turn, {}) for _, word in ring_words} for turn in turns if turn is not None]
        common = sorted(set.intersection(*(set(value for value in one.values() if value) for one in gives)))
        text = [rng.choice(common) if common else None for _ in range(longest)]
        lines = []
        for line, turn in zip(block["lines"], turns):
            if turn is None:
                lines.append(line)
                continue

            words = []
            for sign, old in zip(text, line["cols"]):
                fitting = [word for _, word in ring_words if sign and read(variant, wheel, word, turn, {}) == sign]
                word = rng.choice(fitting) if fitting else old
                words.append(rng.choice(words_of_leaf) if rng.random() < errors else word)
            lines.append({**line, "cols": words})
        made.append({**block, "lines": lines})
    return made


def main() -> None:
    everything = c.leaf()
    tested = variants()
    design = set(c.DESIGN)
    held = set(c.HELD_TRANSCRIPT)
    rest = {block["word"] for block in everything} - design - held
    mode = sys.argv[1] if len(sys.argv) > 1 else "design"
    if mode == "design":
        print(f"{len(tested)} variants, {DRAWS} draws per null, design blocks {sorted(design)}; 'units' = pairs of lines that both have a position")
        result = nulls(tested, everything, design, DRAWS, SEED)
        c.report(result, tested, "DESIGN (rary, qor)")
        print("  columns in which the two lines give the same sign:", {c.name_of(variant): int(result["same"][variant]) for variant in tested})
    elif mode == "heldout":
        chosen = [variant for variant in tested if c.name_of(variant) in sys.argv[2:]]
        for names, title in ((held, "HELD-OUT, transcript blocks (sals, dary, ykeol, saly)"), (rest, "HELD-OUT, blocks only the project reads"), (held | rest, "HELD-OUT, all")):
            result = nulls(chosen, everything, names, 2000, SEED + 1)
            c.report(result, chosen, title)
            print("  columns in which the two lines give the same sign:", {c.name_of(variant): int(result["same"][variant]) for variant in chosen})
    elif mode == "robust":
        frozen = [("A4", "pair_own_inner", 3, "angle")]
        print("ROBUSTNESS of the held-out result of A4/pair_own_inner/3/angle (run after it; descriptive, not part of the hit decision)")
        result = nulls(tested, everything, held | rest, 1000, SEED + 5)
        c.report(result, tested, "all twelve variants on all held-out blocks")
        print("  columns in which two lines give the same sign:", {c.name_of(variant): int(result["same"][variant]) for variant in tested})
        for names, title in (((held | rest) - {"salf"}, "frozen variant, held-out without block salf (same sign f before both lines)"), ((held | rest) - {"salf", "qolsa"}, "frozen variant, held-out without salf and qolsa"), ({"qolsa"}, "frozen variant, block qolsa alone"), ({"salf"}, "frozen variant, block salf alone")):
            result = nulls(frozen, everything, names, 2000, SEED + 6)
            c.report(result, frozen, title)
            print("  columns in which two lines give the same sign:", int(result["same"][frozen[0]]))
    elif mode == "planted":
        rng = random.Random(SEED + 2)
        for variant in (("A4", "pair_own_inner", 3, "angle"), ("A4", "index", 3, "angle"), ("A4", "pair_own_outer", 1, "bucket")):
            leaf = planted(everything, variant, rng)
            print(f"PLANTED {c.name_of(variant)}: the lines of a block write one row of signs through their own positions, 15 % of words replaced")
            result = nulls(tested, leaf, design, 500, SEED + 3)
            ranked = sorted(tested, key=lambda one: (c.worst_share(result, one), -result["real"][one]))
            print("  design: best three variants by their worst null share:", [(c.name_of(one), round(result["real"][one], 1), [round(c.share(result["real"][one], result[kind][one]), 3) for kind in c.KINDS]) for one in ranked[:3]])
            for kind in c.KINDS:
                print(f"  design best-of-{len(tested)} under null {c.KIND_NAMES[kind]}:", c.best_of(result, kind, tested))
            c.report(nulls([ranked[0]], leaf, held | rest, 500, SEED + 4), [ranked[0]], "  held-out of the planted leaf, the variant chosen on design")


if __name__ == "__main__":
    main()
