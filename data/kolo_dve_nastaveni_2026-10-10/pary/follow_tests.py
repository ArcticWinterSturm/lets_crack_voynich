"""
Question: is a mark group on a ring a written setting, and are the words that follow it what the device gives
there, the way a line of f66r follows its sign?

Two kinds of procedure, both for one line and its sign (28 variants):
  A1  the line is the ring text that follows a mark group holding the sign of the line (ring1, ring3 or both;
      the words up to the next group or the next six words; the sign anywhere in the group or as its last mark);
  A2  the sign of the line and the sign of the next line of the block (the last line takes the first) name a
      position of the two wheels (own sign on ring4 under the other sign on the row, or the other way round; by
      angle or by bucket; the first of equal signs or the best of all of them). At that position walk clockwise
      from the place over the start of ring3 and take the first eight words of ring1 ('outer'), or the first
      twelve words of ring1 and ring3 together as they come by ('both').

Measure: specific likeness. Word likeness = 2 x glyphs in common (LCS) / (sum of lengths), counted only when at
least 0.6; the line and a stretch are matched in order (no crossing) so that the sum of likenesses is highest.
Score of a line = likeness to the stretch of its own setting (the best one when equal signs leave a choice) minus
the mean likeness to the stretches of all settings the procedure knows (A1: every mark group of the rings used;
A2: the 68 turns of one row cell). Score = sum over the lines; a line whose sign gives no setting scores 0.
High if the claim is true. Merged before comparing: t>k, f>p, sh>ch, cth>ckh, cfh>cph, a run of i > i.

Nulls: (a) the words of the line dealt among its places; (b) the signs of the whole leaf dealt anew among the
lines; (b2) the same, only among the lines whose sign the procedure can use; (c) the items of every ring dealt
anew among its places and the row signs among the row places.

Run: python3 follow_tests.py design | heldout <variant> ... | planted [0|1|2]
"""

from __future__ import annotations

import sys
import random
import common as c

DRAWS = 1000
SEED = 6630
MERGE = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}
THRESHOLD = 0.6
_LIKE: dict = {}
_MERGED: dict = {}
_ORDER: dict = {}


def variants() -> list[tuple]:
    found: list[tuple] = [("A1", rings, stretch, where) for rings in ((1,), (3,), (1, 3)) for stretch in ("group", "six") for where in ("any", "last")]
    found += [("A2", geometry, own, copies, what) for geometry in ("angle", "bucket") for own in ("inner", "outer") for copies in ("first", "all") for what in ("outer", "both")]
    return found


def merged(word: str | tuple) -> tuple:
    if word not in _MERGED:
        signs = c.glyphs(word) if isinstance(word, str) else word
        _MERGED[word] = tuple("i" if glyph[0] == "i" else MERGE.get(glyph, glyph) for glyph in signs)
    return _MERGED[word]


def likeness(first: tuple, second: tuple) -> float:
    key = (first, second)
    if key not in _LIKE:
        value = 2 * c.lcs(first, second) / (len(first) + len(second))
        _LIKE[key] = value if value >= THRESHOLD else 0.0
    return _LIKE[key]


def in_order(line: tuple, stretch: tuple) -> float:
    """
    Highest sum of word likenesses over matchings of the line to the stretch that keep the order of both.
    """
    key = (line, stretch)
    if key in _ORDER:
        return _ORDER[key]

    previous = [0.0] * (len(stretch) + 1)
    for word in line:
        current = [0.0]
        for at, other in enumerate(stretch):
            current.append(max(previous[at + 1], current[at], previous[at] + likeness(word, other)))
        previous = current
    if len(_ORDER) > 2_000_000:
        _ORDER.clear()
    _ORDER[key] = previous[-1]
    return previous[-1]


def group_stretch(wheel: c.Wheel, ring: int, group: dict, stretch: str) -> tuple:
    items = wheel.rings[ring]
    if stretch == "group":
        return tuple(merged(items[at]["text"]) for at in group["after"])

    after = [items[(group["marks"][-1] + 1 + step) % len(items)] for step in range(len(items))]
    return tuple([merged(item["text"]) for item in after if item["kind"] == "word"][:6])


def walk(wheel: c.Wheel, turn: float, geometry: str, what: str) -> tuple:
    """
    Words met clockwise from the place of the outer wheel that stands over the start of the first item of ring3.
    """
    origin = wheel.span(3, 0, geometry)[0] + turn
    met = [((wheel.middle(1, at, geometry) - origin) % 360, item["text"]) for at, item in enumerate(wheel.rings[1]) if item["kind"] == "word"]
    if what == "both":
        met += [((wheel.middle(3, at, geometry) + turn - origin) % 360, item["text"]) for at, item in enumerate(wheel.rings[3]) if item["kind"] == "word"]
    return tuple([merged(text) for _, text in sorted(met)][: 8 if what == "outer" else 12])


def stretches(variant: tuple, wheel: c.Wheel, sign: str, partner: str | None, cache: dict) -> list[tuple]:
    """
    The stretches of ring text the procedure gives for one line (several when equal signs leave a choice).
    """
    if variant[0] == "A1":
        _, rings, stretch, where = variant
        key = ("groups", rings, stretch)
        if key not in cache:
            cache[key] = [(group["glyphs"], group_stretch(wheel, ring, group, stretch)) for ring in rings for group in wheel.groups(ring)]
        return [made for signs, made in cache[key] if c.canon(sign) in ((signs[-1],) if where == "last" else signs)]

    _, geometry, own, copies, what = variant
    if partner is None:
        return []

    inner_sign, outer_sign = (sign, partner) if own == "inner" else (partner, sign)
    inner, outer = wheel.inner_places(inner_sign), wheel.outer_places(outer_sign)
    if not inner or not outer:
        return []

    if copies == "first":
        inner, outer = inner[:1], outer[:1]
    found = []
    for one in inner:
        for other in outer:
            turn = wheel.turn(one, other, geometry)
            key = ("walk", geometry, what, round(turn, 3))
            if key not in cache:
                cache[key] = walk(wheel, turn, geometry, what)
            found.append(cache[key])
    return found


def pool(variant: tuple, wheel: c.Wheel, cache: dict) -> list[tuple]:
    """
    The stretches of all settings the procedure knows, as the yardstick of plain likeness.
    """
    if variant[0] == "A1":
        key = ("pool", variant[1], variant[2])
        if key not in cache:
            cache[key] = [group_stretch(wheel, ring, group, variant[2]) for ring in variant[1] for group in wheel.groups(ring)]
        return cache[key]

    key = ("pool", variant[1], variant[4])
    if key not in cache:
        cache[key] = [walk(wheel, step * c.ROW_PITCH, variant[1], variant[4]) for step in range(68)]
    return cache[key]


def usable(variant: tuple, signs: list[str]) -> set[str]:
    wheel = c.Wheel()
    if variant[0] == "A1":
        known = {glyph for ring in variant[1] for group in wheel.groups(ring) for glyph in group["glyphs"]}
        return {sign for sign in signs if c.canon(sign) in known}

    return {sign for sign in signs if wheel.inner_places(sign) and wheel.outer_places(sign)}


def partners(block: dict) -> list[str | None]:
    signs = [line["sign"] for line in block["lines"]]
    return [signs[(at + 1) % len(signs)] if len(signs) > 1 else None for at in range(len(signs))]


def score(variant: tuple, wheel: c.Wheel, blocks: list[dict], cache: dict, rng: random.Random | None = None) -> float:
    """
    Sum over the written lines of the specific likeness; with rng the words of every line are dealt among its places first.
    'cache' belongs to the wheel and must not outlive it.
    """
    total = 0.0
    for block in blocks:
        for line, partner in zip(block["lines"], partners(block)):
            if not line["cols"]:
                continue

            words = [merged(word) for word in line["cols"]]
            if rng is not None:
                rng.shuffle(words)
            words = tuple(words)
            own = stretches(variant, wheel, line["sign"], partner, cache)
            if not own:
                continue

            key = ("mean", words, variant[0], variant[1], variant[2] if variant[0] == "A1" else variant[4])
            if key not in cache:
                yardstick = pool(variant, wheel, cache)
                cache[key] = sum(in_order(words, stretch) for stretch in yardstick) / len(yardstick)
            total += max(in_order(words, stretch) for stretch in own) - cache[key]
    return total


def nulls(tested: list[tuple], everything: list[dict], names: set[str], draws: int, seed: int) -> dict:
    wheel = c.Wheel()
    blocks = c.subset(everything, names)
    rng = random.Random(seed)
    cache: dict = {}
    real = {variant: score(variant, wheel, blocks, cache) for variant in tested}
    column = c.sign_column(everything)
    can_use = {variant: usable(variant, column) for variant in tested}
    result: dict = {kind: {variant: [] for variant in tested} for kind in c.KINDS}
    for _ in range(draws):
        state = rng.getstate()
        for variant in tested:
            rng.setstate(state)
            result["columns"][variant].append(score(variant, wheel, blocks, cache, rng))
        dealt = c.subset(c.dealt_signs(everything, rng), names)
        keys = [rng.random() for _ in column]
        other = c.dealt_wheel(rng)
        fresh: dict = {}
        for variant in tested:
            result["signs"][variant].append(score(variant, wheel, dealt, cache))
            result["usable"][variant].append(score(variant, wheel, c.subset(c.dealt_signs_among(everything, can_use[variant], keys), names), cache))
            result["rings"][variant].append(score(variant, other, blocks, fresh))
    result["real"] = real
    result["units"] = {variant: sum(bool(line["cols"]) and bool(stretches(variant, wheel, line["sign"], partner, cache)) for block in blocks for line, partner in zip(block["lines"], partners(block))) for variant in tested}
    return result


def planted(everything: list[dict], variant: tuple, rng: random.Random, errors: float = 0.15) -> list[dict]:
    """
    A synthetic leaf: every line whose sign gives a stretch is that stretch of the real wheel (the first one when
    there is a choice) in its order, 15 % of its words replaced by other words of the leaf, then filled up to the
    length of the line with words of the leaf at random places.
    """
    wheel = c.Wheel()
    words_of_leaf = [word for block in everything for line in block["lines"] for word in line["cols"]]
    made = []
    for block in everything:
        lines = []
        for line, partner in zip(block["lines"], partners(block)):
            found = stretches(variant, wheel, line["sign"], partner, {}) if line["cols"] else []
            if not found or not found[0]:
                lines.append(line)
                continue

            words = [rng.choice(words_of_leaf) if rng.random() < errors else word for word in found[0][: len(line["cols"])]]
            while len(words) < len(line["cols"]):
                words.insert(rng.randrange(len(words) + 1), rng.choice(words_of_leaf))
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
        print(f"{len(tested)} variants, {DRAWS} draws per null, design blocks {sorted(design)}; 'units' = written lines whose sign gives a setting")
        c.report(nulls(tested, everything, design, DRAWS, SEED), tested, "DESIGN (rary, qor)")
    elif mode == "heldout":
        chosen = [variant for variant in tested if c.name_of(variant) in sys.argv[2:]]
        for names, title in ((held, "HELD-OUT, transcript blocks (sals, dary, ykeol, saly)"), (rest, "HELD-OUT, blocks only the project reads"), (held | rest, "HELD-OUT, all")):
            c.report(nulls(chosen, everything, names, 2000, SEED + 1), chosen, title)
    elif mode == "planted":
        plants = (("A1", (1, 3), "group", "any"), ("A2", "angle", "inner", "first", "outer"), ("A2", "bucket", "inner", "all", "both"))
        for number, variant in enumerate(plants):
            if len(sys.argv) > 2 and int(sys.argv[2]) != number:
                continue

            rng = random.Random(SEED + 2 + number)
            leaf = planted(everything, variant, rng)
            print(f"PLANTED {c.name_of(variant)}: lines are the stretch this procedure gives, 15 % of its words replaced, filled up with words of the leaf")
            result = nulls(tested, leaf, design, 500, SEED + 3)
            ranked = sorted(tested, key=lambda one: (c.worst_share(result, one), -result["real"][one]))
            print("  design: best three variants by their worst null share:", [(c.name_of(one), round(result["real"][one], 1), [round(c.share(result["real"][one], result[kind][one]), 3) for kind in c.KINDS]) for one in ranked[:3]])
            for kind in c.KINDS:
                print(f"  design best-of-{len(tested)} under null {c.KIND_NAMES[kind]}:", c.best_of(result, kind, tested))
            c.report(nulls([ranked[0]], leaf, held | rest, 500, SEED + 4), [ranked[0]], "  held-out of the planted leaf, the variant chosen on design")


if __name__ == "__main__":
    main()
