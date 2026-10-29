"""
Question: do the two (three) lines of one block of f66r carry the same text, with the signs before the lines
telling how one is rewritten into the other?

Three kinds of procedure, all between two lines of one block, column by column (29 variants):
  B1  the two signs are the rewrite pair: where the earlier line writes its sign, the later line writes its own (3 ways);
  B2  the mark groups of the wheel are rewrite pairs (neighbours inside one group of ring1 / ring3): count glyph
      substitutions between the two words of a column that are such pairs (3 ring sets x 3 directions x all pairs or
      only the pairs that hold a sign of the two lines);
  A3  the two signs name a position of the two wheels (sign of the line on ring4 under the sign of the other line on
      the row, or the other way round; by angle or by bucket), the position gives a table ring4 sign <-> row sign, each
      line is decoded through the table of its own position (2 x 2 x 2).

Measure: column excess. For map variants (B1, A3): glyphs in common (LCS) between the decoded words of one column,
minus the same for the undecoded words, minus what shuffled columns give on average. For B2: number of wheel-pair
substitutions in the column minus the average over shuffled columns. High if the claim is true.

Nulls: (a) words of the later line dealt among its columns; (b) the signs of the whole leaf dealt anew among the
lines; (b2) the same, only among the lines whose sign the procedure can use (B1: a plain glyph; B2 with chosen
pairs: a glyph of some wheel pair; A3: a sign that stands both on ring4 and on the row); (c) the items of every
ring dealt anew among its places (marks among mark places, words among word places, the seventeen row signs
among the seventeen places). Best-of-variants: for every draw the best share over all variants, compared with
the best share of the real leaf.

Nothing is merged; glyphs are EVA glyphs.

Run: python3 pair_tests.py design | heldout <variant> | planted
"""

from __future__ import annotations

import sys
import random
import common as c

DRAWS = 1000
SEED = 5718


def variants() -> list[tuple]:
    found: list[tuple] = [("B1", way) for way in ("forward", "backward", "swap")]
    found += [("B2", rings, way, chosen) for rings in ((1,), (3,), (1, 3)) for way in ("forward", "backward", "either") for chosen in ("all", "signs")]
    found += [("A3", geometry, own, way) for geometry in ("angle", "bucket") for own in ("inner", "outer") for way in ("to_row", "to_ring4")]
    return found


def wheel_pairs(wheel: c.Wheel, rings: tuple) -> set[tuple[str, str]]:
    """
    Ordered pairs (earlier glyph, later glyph) of neighbours inside one mark group.
    """
    pairs = set()
    for ring in rings:
        for group in wheel.groups(ring):
            signs = group["glyphs"]
            pairs |= {(signs[at], signs[at + 1]) for at in range(len(signs) - 1) if signs[at] != signs[at + 1]}
    return pairs


def table(wheel: c.Wheel, turn: float, geometry: str, way: str) -> dict[str, str]:
    """
    The table of one position: ring4 sign -> row sign over it ('to_row'), or row sign -> ring4 sign under it ('to_ring4').
    Of equal signs the first from the start bar counts (first copy on ring4, first quarter of the row).
    """
    ring4 = wheel.rings[4]
    found: dict[str, str] = {}
    if way == "to_row":
        for at, item in enumerate(ring4):
            if item["kind"] != "mark" or len(c.glyphs(item["text"])) != 1 or item["text"] in found:
                continue

            over = wheel.row_over(wheel.middle(4, at, geometry) + turn, geometry)
            if over is not None:
                found[item["text"]] = wheel.row[over]["sign"]
        return found

    for at in range(17):
        under = wheel.item_at(4, wheel.middle("row", at, geometry) - turn, geometry)
        if under is not None and ring4[under]["kind"] == "mark" and len(c.glyphs(ring4[under]["text"])) == 1:
            found[wheel.row[at]["sign"]] = ring4[under]["text"]
    return found


def position(wheel: c.Wheel, inner_sign: str, outer_sign: str, geometry: str) -> float | None:
    inner, outer = wheel.inner_places(inner_sign), wheel.outer_places(outer_sign)
    if not inner or not outer:
        return None

    return wheel.turn(inner[0], outer[0], geometry)


def maps(variant: tuple, wheel: c.Wheel, first: str, second: str) -> tuple[dict, dict] | None:
    """
    Glyph maps for the earlier and the later line of a pair, or None when the procedure cannot be run with these signs.
    """
    if variant[0] == "B1":
        one, other = c.glyphs(first), c.glyphs(second)
        if len(one) != 1 or len(other) != 1 or one[0][0].isdigit() or other[0][0].isdigit():
            return None

        one, other = one[0], other[0]
        if variant[1] == "forward":
            return {one: other}, {}

        if variant[1] == "backward":
            return {other: one}, {}

        return {one: other, other: one}, {}

    _, geometry, own, way = variant
    if own == "inner":
        turns = (position(wheel, first, second, geometry), position(wheel, second, first, geometry))
    else:
        turns = (position(wheel, second, first, geometry), position(wheel, first, second, geometry))
    if turns[0] is None or turns[1] is None:
        return None

    return table(wheel, turns[0], geometry, way), table(wheel, turns[1], geometry, way)


def decoded(word: tuple, mapping: dict) -> tuple:
    return tuple(mapping.get(glyph, glyph) for glyph in word)


_SUBS: dict = {}


def substitutions(first: tuple, second: tuple) -> list[tuple]:
    key = (first, second)
    if key not in _SUBS:
        _SUBS[key] = [(one, other) for one, other in c.aligned(first, second) if one and other and one != other]
    return _SUBS[key]


def matrix(variant: tuple, wheel: c.Wheel, block: dict, first: dict, second: dict, cache: dict) -> list[list[float]] | None:
    """
    Value of every pair (column of the earlier line, column of the later line): what the measure sums on the diagonal.
    """
    if variant[0] == "B2":
        _, rings, way, chosen = variant
        key = ("pairs", rings, id(wheel))
        if key not in cache:
            cache[key] = wheel_pairs(wheel, rings)
        pairs = cache[key]
        if chosen == "signs":
            signs = set(c.glyphs(first["sign"])) | set(c.glyphs(second["sign"]))
            pairs = {pair for pair in pairs if pair[0] in signs or pair[1] in signs}
        if not pairs:
            return None

        if way == "backward":
            pairs = {(later, earlier) for earlier, later in pairs}
        elif way == "either":
            pairs = pairs | {(later, earlier) for earlier, later in pairs}
        return [[float(sum(pair in pairs for pair in substitutions(one, other))) for other in second["cols"]] for one in first["cols"]]

    both = maps(variant, wheel, first["sign"], second["sign"])
    if both is None or not both[0] and not both[1]:
        return None

    left = [decoded(word, both[0]) for word in first["cols"]]
    right = [decoded(word, both[1]) for word in second["cols"]]
    return [[float(c.lcs(left[row], right[column]) - c.lcs(first["cols"][row], second["cols"][column])) for column in range(len(right))] for row in range(len(left))]


def matrices(variant: tuple, wheel: c.Wheel, blocks: list[dict]) -> list[list[list[float]]]:
    cache: dict = {}
    found = []
    for block, first, second in c.line_pairs(blocks):
        made = matrix(variant, wheel, block, first, second, cache)
        if made is not None:
            found.append(made)
    return found


def score(variant: tuple, wheel: c.Wheel, blocks: list[dict]) -> float:
    return sum(c.excess(made) for made in matrices(variant, wheel, blocks))


def usable(variant: tuple, signs: list[str]) -> set[str]:
    wheel = c.Wheel()
    if variant[0] == "B1":
        return {sign for sign in signs if len(c.glyphs(sign)) == 1 and not sign[0].isdigit()}

    if variant[0] == "B2":
        if variant[3] == "all":
            return set(signs)

        known = {glyph for pair in wheel_pairs(wheel, variant[1]) for glyph in pair}
        return {sign for sign in signs if set(c.glyphs(sign)) & known}

    return {sign for sign in signs if wheel.inner_places(sign) and wheel.outer_places(sign)}


def nulls(tested: list[tuple], everything: list[dict], names: set[str], draws: int, seed: int) -> dict:
    """
    Real scores and the four nulls for every variant on the blocks named; the same draws for all variants.
    """
    wheel = c.Wheel()
    blocks = c.subset(everything, names)
    rng = random.Random(seed)
    made = {variant: matrices(variant, wheel, blocks) for variant in tested}
    column = c.sign_column(everything)
    can_use = {variant: usable(variant, column) for variant in tested}
    result: dict = {kind: {variant: [] for variant in tested} for kind in c.KINDS}
    result["real"] = {variant: score(variant, wheel, blocks) for variant in tested}
    result["units"] = {variant: len(made[variant]) for variant in tested}
    for _ in range(draws):
        state = rng.getstate()
        for variant in tested:
            rng.setstate(state)
            result["columns"][variant].append(sum(c.shuffled_excess(one, rng) for one in made[variant]))
        dealt = c.subset(c.dealt_signs(everything, rng), names)
        keys = [rng.random() for _ in column]
        other = c.dealt_wheel(rng)
        for variant in tested:
            result["signs"][variant].append(score(variant, wheel, dealt))
            result["usable"][variant].append(score(variant, wheel, c.subset(c.dealt_signs_among(everything, can_use[variant], keys), names)))
            result["rings"][variant].append(score(variant, other, blocks))
    return result


def planted(everything: list[dict], variant: tuple, rng: random.Random, errors: float = 0.15) -> list[dict]:
    """
    A synthetic leaf: the first line of every block stays, every later line is the first line rewritten by the
    procedure of the variant on the real wheel (B1 or A3), then a share of its words is replaced by other words of the leaf.
    """
    wheel = c.Wheel()
    pool = [word for block in everything for line in block["lines"] for word in line["cols"]]
    made = []
    for block in everything:
        written = [line for line in block["lines"] if line["cols"]]
        lines = []
        for line in block["lines"]:
            if not line["cols"] or line is written[0]:
                lines.append(line)
                continue

            source = written[0]
            if variant[0] == "B2":
                rewrite: dict = {}
                for ring in variant[1]:
                    for group in wheel.groups(ring):
                        signs = group["glyphs"]
                        for at in range(len(signs) - 1):
                            rewrite.setdefault(signs[at], signs[at + 1])
                both = (rewrite, {})
            else:
                both = maps(variant, wheel, source["sign"], line["sign"])
            if both is None:
                lines.append(line)
                continue

            if variant[0] in ("B1", "B2"):
                words = [decoded(word, both[0]) for word in source["cols"]]
            else:
                back = {value: key for key, value in both[1].items()}
                words = [decoded(decoded(word, both[0]), back) for word in source["cols"]]
            words = (words + [rng.choice(pool) for _ in line["cols"]])[: len(line["cols"])]
            words = [rng.choice(pool) if rng.random() < errors else word for word in words]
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
        print(f"{len(tested)} variants, {DRAWS} draws per null, design blocks {sorted(design)}; 'units' = pairs of lines the procedure can run on")
        c.report(nulls(tested, everything, design, DRAWS, SEED), tested, "DESIGN (rary, qor)")
    elif mode == "heldout":
        chosen = [variant for variant in tested if c.name_of(variant) in sys.argv[2:]]
        for names, title in ((held, "HELD-OUT, transcript blocks (sals, dary, ykeol, saly)"), (rest, "HELD-OUT, blocks only the project reads"), (held | rest, "HELD-OUT, all")):
            c.report(nulls(chosen, everything, names, 2000, SEED + 1), chosen, title)
    elif mode == "planted":
        rng = random.Random(SEED + 2)
        for variant in (("B1", "forward"), ("B2", (1, 3), "forward", "all"), ("A3", "angle", "inner", "to_row"), ("A3", "bucket", "inner", "to_row")):
            leaf = planted(everything, variant, rng)
            print(f"PLANTED {c.name_of(variant)}: later lines are the first line through this procedure, 15 % of words replaced")
            result = nulls(tested, leaf, design, 500, SEED + 3)
            ranked = sorted(tested, key=lambda one: (max(c.share(result["real"][one], result[kind][one]) for kind in applies(one)), -result["real"][one]))
            print("  design: best three variants by their worst null share (over the nulls that apply):", [(c.name_of(one), round(result["real"][one], 1), [round(c.share(result["real"][one], result[kind][one]), 3) for kind in c.KINDS]) for one in ranked[:3]])
            for kind in c.KINDS:
                print(f"  design best-of-{len(tested)} under null {c.KIND_NAMES[kind]}:", c.best_of(result, kind, tested))
            c.report(nulls([ranked[0]], leaf, held | rest, 500, SEED + 4), [ranked[0]], "  held-out of the planted leaf, the variant chosen on design")


def applies(variant: tuple) -> tuple:
    """
    The nulls that can speak about a variant: B1 does not use the wheel, B2 with all pairs does not use the signs.
    """
    if variant[0] == "B1":
        return ("columns", "signs", "usable")

    if variant[0] == "B2" and variant[3] == "all":
        return ("columns", "rings")

    return c.KINDS


if __name__ == "__main__":
    main()
