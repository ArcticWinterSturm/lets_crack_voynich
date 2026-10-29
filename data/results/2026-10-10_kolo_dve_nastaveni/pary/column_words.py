"""
Question: is the column word of a block of f66r made from the signs of its lines through the wheel?

Search grid, 232 rules of one shape: 'the first (or last) glyph of the column word is what the wheel gives for
the signs'. What the wheel gives is one of
  for one sign (the first, the second, the last, or any sign of the block), 23 look-ups: the sign itself; its
    neighbour on the row (next, previous); the neighbour of each of its copies on ring4 (next, previous); the ring4
    item under it and the row sign over it as the wheel is drawn (by angle, by bucket); the marks that share a mark
    group with it on ring1 / ring3; the first or last glyph of the word after / before such a group on ring1 / ring3;
    the first or last glyph of the ring1 item over it and of the ring3 item over it as drawn;
  for the first two signs as a position of the two wheels (first sign on ring4 under the second on the row, or
    the other way round; by angle or by bucket; all copies of equal signs allowed), 6 look-ups: the ring4 item
    under the first o of the row, the row sign over the first o of ring4, the first or last glyph of the ring1
    item over the first o of ring4, the first or last glyph of the ring3 item under the first o of the row.
A look-up gives a set of glyphs (several copies, several quarters); the rule holds for a word when its glyph is in the set.

Design set: the seven column words of the shape consonant + al/ar/ol + consonant (sals saly rary fary dary doly
salf). Held-out: the other eight. Also reported: the split of the protocol (rary and qor against the other thirteen).

Measure: number of column words for which the rule holds. High if the claim is true.
Nulls: (b) the signs of the whole leaf dealt anew among the lines (the column re-cut into the same blocks);
(b2) the sign groups dealt among the column words of the set; (c) the items of every ring dealt anew among its
places and the row signs among the row places. (a) does not apply: no columns of text are used.

Supplement ('all'): the same 232 rules on all fifteen column words at once, with the best-of-232 correction and
no held-out set. It was run after the held-out words had been looked at, so it is a second look, not the test.

Run: python3 column_words.py design | heldout <rule> ... | planted | all
"""

from __future__ import annotations

import sys
import random
import common as c

DRAWS = 1000
SEED = 7741
SEVEN = ("sals", "saly", "rary", "fary", "dary", "doly", "salf")
READINGS = {
    "transcript where it exists": {"ykeol": ("x", "air"), "saly": ("d", "sh")},
    "project": {"ykeol": ("x", "air", "d"), "saly": ("sh", "y")},
}
SINGLE = ("same", "row_next", "row_previous", "ring4_next", "ring4_previous", "under_angle", "under_bucket", "over_angle", "over_bucket", "partner1", "partner3", "after1_first", "after1_last", "after3_first", "after3_last", "before1_first", "before1_last", "before3_first", "before3_last", "ring1_over_first", "ring1_over_last", "ring3_over_first", "ring3_over_last")
PAIR = ("ring4_under_index", "row_over_index", "ring1_over_index_first", "ring1_over_index_last", "ring3_under_index_first", "ring3_under_index_last")


def column_words(reading: str) -> list[tuple[str, tuple[str, ...]]]:
    """
    The fifteen column words with the signs of their lines.
    """
    found = [(block["column_word"], tuple(line["sign"] for line in block["lines"])) for block in c.PACK["leaf_project"]]
    return [(word, READINGS[reading].get(word, signs)) for word, signs in found]


def variants() -> list[tuple]:
    found: list[tuple] = [("one", look, which, end) for look in SINGLE for which in ("first", "second", "last", "any") for end in ("first", "last")]
    found += [("two", look, inner, geometry, end) for look in PAIR for inner in ("first", "second") for geometry in ("angle", "bucket") for end in ("first", "last")]
    return found


def faces(item: dict, end: str) -> set[str]:
    signs = c.glyphs(item["text"])
    if item.get("kind", "mark") == "mark":
        return set(signs)

    return {signs[0] if end == "first" else signs[-1]}


def one_sign(wheel: c.Wheel, look: str, sign: str) -> set[str]:
    sign = c.canon(sign)
    if look == "same":
        return set(c.glyphs(sign))

    if look in ("row_next", "row_previous"):
        places = [at for at in range(17) if c.canon(wheel.row[at]["sign"]) == sign]
        return {wheel.row[(at + (1 if look == "row_next" else -1)) % 17]["sign"] for at in places}

    ring4 = wheel.rings[4]
    if look in ("ring4_next", "ring4_previous"):
        step, end = (1, "first") if look == "ring4_next" else (-1, "last")
        return set().union(*(faces(ring4[(at + step) % len(ring4)], end) for _, at in wheel.inner_places(sign)))

    if look.startswith("under_"):
        geometry = look.split("_")[1]
        found: set[str] = set()
        for _, at in wheel.outer_places(sign):
            under = wheel.item_at(4, wheel.middle("row", at, geometry), geometry)
            if under is not None:
                found |= faces(ring4[under], "first")
        return found

    if look.startswith("over_"):
        geometry = look.split("_")[1]
        found = set()
        for _, at in wheel.inner_places(sign):
            over = wheel.row_over(wheel.middle(4, at, geometry), geometry)
            if over is not None:
                found.add(wheel.row[over]["sign"])
        return found

    if look.startswith(("partner", "after", "before")):
        ring = int(look[-1]) if look.startswith("partner") else int(look.split("_")[0][-1])
        items = wheel.rings[ring]
        found = set()
        for group in wheel.groups(ring):
            if sign not in group["glyphs"]:
                continue

            if look.startswith("partner"):
                found |= set(group["glyphs"]) - {sign}
            elif look.startswith("after") and group["after"]:
                found |= faces(items[group["after"][0]], look.split("_")[1])
            elif look.startswith("before"):
                before = items[(group["marks"][0] - 1) % len(items)]
                if before["kind"] == "word":
                    found |= faces(before, look.split("_")[1])
        return found

    end = look.rsplit("_", 1)[1]
    found = set()
    if look.startswith("ring1_over"):
        for _, at in wheel.outer_places(sign):
            over = wheel.item_at(1, wheel.middle("row", at, "angle"), "angle")
            if over is not None:
                found |= faces(wheel.rings[1][over], end)
        return found

    for _, at in wheel.inner_places(sign):
        over = wheel.item_at(3, wheel.middle(4, at, "angle"), "angle")
        if over is not None:
            found |= faces(wheel.rings[3][over], end)
    return found


def two_signs(wheel: c.Wheel, look: str, inner_sign: str, outer_sign: str, geometry: str) -> set[str]:
    found: set[str] = set()
    for inner in wheel.inner_places(inner_sign):
        for outer in wheel.outer_places(outer_sign):
            turn = wheel.turn(inner, outer, geometry)
            if look == "ring4_under_index":
                under = wheel.item_at(4, wheel.middle("row", 0, geometry) - turn, geometry)
                if under is not None:
                    found |= faces(wheel.rings[4][under], "first")
            elif look == "row_over_index":
                over = wheel.row_over(wheel.middle(4, 0, geometry) + turn, geometry)
                if over is not None:
                    found.add(wheel.row[over]["sign"])
            elif look.startswith("ring1_over_index"):
                over = wheel.item_at(1, wheel.middle(4, 0, geometry) + turn, geometry)
                if over is not None:
                    found |= faces(wheel.rings[1][over], look.rsplit("_", 1)[1])
            else:
                under = wheel.item_at(3, wheel.middle("row", 0, geometry) - turn, geometry)
                if under is not None:
                    found |= faces(wheel.rings[3][under], look.rsplit("_", 1)[1])
    return found


def given(variant: tuple, wheel: c.Wheel, signs: tuple[str, ...], cache: dict) -> set[str]:
    """
    The glyphs the rule allows for a block with these signs.
    """
    if variant[0] == "one":
        _, look, which, _ = variant
        chosen = {"first": signs[:1], "second": signs[1:2], "last": signs[-1:], "any": signs}[which]
        found: set[str] = set()
        for sign in chosen:
            key = (look, sign)
            if key not in cache:
                cache[key] = one_sign(wheel, look, sign)
            found |= cache[key]
        return found

    _, look, inner, geometry, _ = variant
    first, second = signs[0], signs[1] if len(signs) > 1 else signs[0]
    pair = (first, second) if inner == "first" else (second, first)
    key = (look, pair, geometry)
    if key not in cache:
        cache[key] = two_signs(wheel, look, pair[0], pair[1], geometry)
    return cache[key]


def holds(variant: tuple, wheel: c.Wheel, word: str, signs: tuple[str, ...], cache: dict) -> bool:
    spelled = c.glyphs(word.split("#")[0])
    return (spelled[0] if variant[-1] == "first" else spelled[-1]) in given(variant, wheel, signs, cache)


def score(variant: tuple, wheel: c.Wheel, words: list[tuple[str, tuple[str, ...]]], cache: dict) -> int:
    return sum(holds(variant, wheel, word, signs, cache) for word, signs in words)


def recut(words: list[tuple[str, tuple[str, ...]]], rng: random.Random) -> list[tuple[str, tuple[str, ...]]]:
    """
    The signs of the whole leaf dealt anew and cut into blocks of the same sizes.
    """
    signs = [sign for _, group in words for sign in group]
    rng.shuffle(signs)
    signs_left = iter(signs)
    return [(word, tuple(next(signs_left) for _ in group)) for word, group in words]


def nulls(tested: list[tuple], everything: list[tuple[str, tuple[str, ...]]], names: set[str], draws: int, seed: int) -> dict:
    wheel = c.Wheel()
    words = [(word, signs) for word, signs in everything if word in names]
    rng = random.Random(seed)
    cache: dict = {}
    result: dict = {kind: {variant: [] for variant in tested} for kind in ("signs", "usable", "rings")}
    result["real"] = {variant: score(variant, wheel, words, cache) for variant in tested}
    result["units"] = {variant: len(words) for variant in tested}
    for _ in range(draws):
        dealt = [(word, signs) for word, signs in recut(everything, rng) if word in names]
        groups = [signs for _, signs in words]
        rng.shuffle(groups)
        among = [(word, signs) for (word, _), signs in zip(words, groups)]
        other = c.dealt_wheel(rng)
        fresh: dict = {}
        for variant in tested:
            result["signs"][variant].append(score(variant, wheel, dealt, cache))
            result["usable"][variant].append(score(variant, wheel, among, cache))
            result["rings"][variant].append(score(variant, other, words, fresh))
    return result


def ranked(result: dict, tested: list[tuple]) -> list[tuple]:
    """
    Variants from the best: smallest worst share over the nulls that apply, then highest score.
    """
    def worst(variant: tuple) -> float:
        kinds = ["signs", "usable"] + ([] if variant[1] == "same" else ["rings"])
        return max(c.share(result["real"][variant], result[kind][variant]) for kind in kinds)

    return sorted(tested, key=lambda variant: (worst(variant), -result["real"][variant]))


def show(result: dict, tested: list[tuple], title: str, top: int | None = None) -> None:
    print(title)
    order = ranked(result, tested)
    for variant in order[:top] if top else order:
        cells = [f"{c.share(result['real'][variant], result[kind][variant]):6.4f} (mean {sum(result[kind][variant]) / len(result[kind][variant]):4.2f})" for kind in ("signs", "usable", "rings")]
        print(f"  {c.name_of(variant):44} holds for {result['real'][variant]} of {result['units'][variant]}   (b) {cells[0]}   (b2) {cells[1]}   (c) {cells[2]}")
    for kind in ("signs", "usable", "rings"):
        chosen = [variant for variant in tested if not (kind == "rings" and variant[1] == "same")]
        if not chosen:
            continue

        best, corrected = c.best_of(result, kind, chosen)
        print(f"  best-of-{len(chosen)} under null {c.KIND_NAMES[kind]}: best real share {best:.4f}, share of draws with a best share as small {corrected:.4f}")


def planted(everything: list[tuple[str, tuple[str, ...]]], variant: tuple, rng: random.Random, errors: int = 2) -> list[tuple[str, tuple[str, ...]]]:
    """
    Synthetic column words: the glyph the rule speaks of is replaced by one the rule allows on the real wheel
    (where it allows one); then 'errors' of the fifteen words get a glyph the rule does not allow.
    """
    wheel = c.Wheel()
    wrong = set(rng.sample(range(len(everything)), errors))
    made = []
    for at, (word, signs) in enumerate(everything):
        spelled = list(c.glyphs(word))
        allowed = sorted(glyph for glyph in given(variant, wheel, signs, {}) if not glyph[0].isdigit() and glyph != "r?")
        place = 0 if variant[-1] == "first" else -1
        if at in wrong:
            others = [glyph for glyph in "odylrskaeqnm" if glyph not in allowed]
            spelled[place] = rng.choice(others)
        elif allowed:
            spelled[place] = rng.choice(allowed)
        made.append(("".join(spelled) + "#" + word, signs))
    return made


def main() -> None:
    tested = variants()
    mode = sys.argv[1] if len(sys.argv) > 1 else "design"
    if mode == "design":
        for reading in READINGS:
            everything = column_words(reading)
            print(f"READING: {reading}; {len(tested)} rules, {DRAWS} draws per null")
            for word, signs in everything:
                print(f"    {word:7} {' '.join(signs)}")
            show(nulls(tested, everything, set(SEVEN), DRAWS, SEED), tested, "DESIGN: the seven words consonant + al/ar/ol + consonant (ten best rules)", 10)
            show(nulls(tested, everything, {"rary", "qor"}, DRAWS, SEED), tested, "DESIGN by the split of the protocol: rary and qor only (five best rules)", 5)
    elif mode == "heldout":
        chosen = [variant for variant in tested if c.name_of(variant) in sys.argv[2:]]
        for reading in READINGS:
            everything = column_words(reading)
            names = {word for word, _ in everything}
            print(f"READING: {reading}")
            show(nulls(chosen, everything, names - set(SEVEN), 5000, SEED + 1), chosen, "HELD-OUT: the other eight column words")
            show(nulls(chosen, everything, names - {"rary", "qor"}, 5000, SEED + 1), chosen, "HELD-OUT by the split of the protocol: the thirteen words that are not rary or qor")
            wheel = c.Wheel()
            for variant in chosen:
                print("  ", c.name_of(variant), [(word, " ".join(signs), "".join(sorted(given(variant, wheel, signs, {}))) or "-", holds(variant, wheel, word, signs, {})) for word, signs in everything])
    elif mode == "planted":
        rng = random.Random(SEED + 2)
        everything = column_words("transcript where it exists")
        for variant in (("one", "ring1_over_first", "first", "first"), ("one", "under_angle", "first", "last"), ("two", "ring4_under_index", "first", "angle", "first")):
            leaf = planted(everything, variant, rng)
            names = {word for word, _ in leaf}
            seven = {word for word in names if word.split("#")[1] in SEVEN}
            print(f"PLANTED {c.name_of(variant)}: column words rewritten to obey it, 2 of 15 wrong on purpose:", " ".join(word.split("#")[0] for word, _ in leaf))
            result = nulls(tested, leaf, seven, 500, SEED + 3)
            show(result, tested, "  design (seven words), three best rules", 3)
            order = ranked(result, tested)
            print(f"  the planted rule itself stands at place {order.index(variant) + 1} of {len(order)}: holds for {result['real'][variant]} of {result['units'][variant]}, shares " + ", ".join(f"{c.KIND_NAMES[kind]} {c.share(result['real'][variant], result[kind][variant]):.4f}" for kind in ("signs", "usable", "rings")))
            wheel_rules = [one for one in order if one[1] != "same"]
            frozen = [order[0]] + ([wheel_rules[0]] if wheel_rules[0] != order[0] else [])
            print("  frozen as in the real run (the best rule and the best rule that goes through the wheel):", [c.name_of(one) for one in frozen], "; the planted rule is among them:", variant in frozen)
            show(nulls(frozen, leaf, names - seven, 2000, SEED + 4), frozen, "  held-out (eight words) for the frozen rules")
            whole = nulls(tested, leaf, names, 500, SEED + 5)
            show(whole, tested, "  supplement: all fifteen planted words, three best rules", 3)
            order = ranked(whole, tested)
            print(f"  the planted rule itself stands at place {order.index(variant) + 1} of {len(order)} on fifteen words: holds for {whole['real'][variant]}")
    elif mode == "all":
        for reading in READINGS:
            everything = column_words(reading)
            print(f"READING: {reading}; all fifteen column words, {len(tested)} rules, 2000 draws per null")
            show(nulls(tested, everything, {word for word, _ in everything}, 2000, SEED + 6), tested, "ALL FIFTEEN (second look, not a held-out test), ten best rules", 10)


if __name__ == "__main__":
    main()
