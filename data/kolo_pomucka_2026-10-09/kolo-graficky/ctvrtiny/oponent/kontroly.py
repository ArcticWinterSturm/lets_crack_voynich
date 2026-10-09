"""
Controls of the opponent for the four candidates of the direction "quarters as four rule sets" (f57v, f66r).
Every count of the seeker is made again with code of my own, and beside it stands the same count for a wheel
whose items of one ring are dealt again (the beak of the ring stays where it is, the gaps stay in their places)
or for the leaf with its signs dealt again among the lines or the words. Forty deals, nothing larger: the print
says "the wheel as drawn so many, dealt again usually so many".

Merged before words are compared: q taken off the front, t as k, f as p, cth as ckh, cfh as cph, a run of e or
of i as one, -edy as -ey; a first sign y d s p t k f of a word of the leaf longer than three may be dropped.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import re
import random
import itertools
import f57v_reading as reading
import f57v_turntable as turntable
from pathlib import Path
from q_marker import read_lines
from collections import Counter

GLYPHS = re.compile(r"\d+v?|c[ktpf]h|ch|sh|i+|[a-z]")
PAIRS_READ_AS_MARKS = ("vs", "ar", "yf", "vo")
DEALS = 40
NEAR = 1.0
ROW = "prstenec2"
TEXT_RINGS = ("prstenec1", "prstenec3", "prstenec4")
SIGNS = ["y", "o", "s", "sh", "y", "d", "o", "f", "169", "x", "air", "d", "sh", "y", "f", "f", "y", None, "d", "s", "f", "c", "172", "x", None, "o", "195", "l", "r", "t", "o", "x", "p", "d"]
BLOCKS = [("rary", 2), ("sals", 2), ("qor", 3), ("dary", 2), ("ykeol", 3), ("saly", 1), ("-", 1), ("salf", 2), ("fary", 1), ("qotesy", 3), ("ykaly", 2), ("doly", 1), ("saiin", 3), ("qokal", 2), ("qolsa", 3), ("raral", 1)]
COLUMN = [("rary", ["y", "o"]), ("sals", ["s", "sh"]), ("qor", ["y", "d", "o"]), ("dary", ["f", "169"]), ("ykeol", ["x", "air", "d"]), ("saly", ["sh", "y"]), ("salf", ["f", "f"]), ("fary", ["y", "o"]), ("qotesy", ["d", "s", "f"]), ("ykaly", ["c", "172"]), ("doly", ["x", "t"]), ("saiin", ["o", "195", "l"]), ("qokal", ["r", "t"]), ("qolsa", ["o", "x", "p"]), ("raral", ["d"])]
SEEKERS_TALLIES = {"rary": [4, 3, 3, 0], "sals": [3, 2, 2, 0], "qor": [2, 3, 2, 5], "dary": [1, 1, 3, 2], "ykeol": [1, 1, 2, 0], "saly": [0, 1, 0, 0], "-": [0, 0, 0, 1], "salf": [0, 0, 0, 1], "fary": [1, 0, 0, 0], "qotesy": [1, 2, 3, 2], "ykaly": [0, 0, 0, 1], "doly": [1, 1, 1, 0], "saiin": [2, 1, 2, 1], "qokal": [3, 2, 3, 0], "qolsa": [2, 1, 1, 0], "raral": [0, 0, 0, 0]}
COMMON = ("ar", "aiin", "daiin", "dal", "dar", "ol", "okal", "otal", "al", "okey")
EXTRA = "ydsptkf"
JOINED_MARKS = 3.5
SAME_COLUMN = 1.0

Item = tuple[str, float, float]


def main() -> None:
    rings = {name: [(text.replace("@", "").replace(";", ""), start, end) for text, start, end in ring] for name, ring in reading.joined(turntable.ring_items()).items()}
    rng = random.Random(9102026)
    back = quarter_back(rings)
    print(f"ring 3 a quarter back: {back:+.2f} degrees (its beak under the y of the third quarter)")

    print("\n== K1, the position: marks of ring 1 over the same letter of a word of ring 3")
    position_marked(rings, rng, back)

    print("\n== K1, use on the lines: the sign before a line as a ray, rare words of the wheel the line has")
    lines = leaf_lines()
    signs_as_rays(rings, rng, lines, back)

    print("\n== K1, use on the column: a word of the column that stands on the wheel, with all its signs on its ray")
    column_on_rays(rings, rng, back)

    print("\n== K1, p for f: under which half of the row the start of ring 3 lies after each quarter turn")
    halves(rings)

    print("\n== K2, four lines of one table: places of the row where three or four quarters carry forms of the same")
    same_columns(rings, rng)

    print("\n== K3, the first letter of a word of the column as the quarter")
    first_letters(rings, lines)

    print("\n== K4, pairs as swaps")
    swaps(rings)


def quarter_back(rings: dict[str, list[Item]]) -> float:
    beak = middle(rings["prstenec3"][-1])
    third_y = [item for item in rings[ROW] if item[0] == "y"][2]
    return (middle(third_y) - beak + 180) % 360 - 180


def position_marked(rings: dict[str, list[Item]], rng: random.Random, back: float) -> None:
    ys = [(middle(item) - middle(rings["prstenec3"][-1]) + 180) % 360 - 180 for item in rings[ROW] if item[0] == "y"]

    def counted(first: list[Item], third: list[Item]) -> tuple[int, int, int]:
        wanted = turns_wanted(letters(first, True), letters(third, False))
        return at_turn(wanted, back), max(at_turn(wanted, turn) for turn in ys), max(at_turn(wanted, step * 0.5 - 180) for step in range(720))

    marks, words = letters(rings["prstenec1"], True), letters(rings["prstenec3"], False)
    wanted = turns_wanted(marks, words)
    print(f"  marks of ring 1: {len(marks)} glyphs; glyphs of words of ring 3: {len(words)}; pairs of the same glyph: {len(wanted)}")
    for turn in (back, -86.5, -86.0, 0.0):
        found = [(glyph, text, word, round(apart(needed, turn), 2)) for needed, glyph, text, word in wanted if apart(needed, turn) <= 2.0]
        print(f"  as drawn, ring 3 by {turn:+.2f}: {at_turn(wanted, turn)} within {NEAR} degree; within 2 degrees: {found}")
    real = counted(rings["prstenec1"], rings["prstenec3"])
    print(f"  as drawn: at the quarter back {real[0]}, best of the four y {real[1]}, best of 720 turns {real[2]}")
    print(f"  turns of 720 with as many as at the quarter back: {sum(1 for step in range(720) if at_turn(wanted, step * 0.5 - 180) >= real[0])}")

    deals = (("ring 3 dealt again", lambda: (rings["prstenec1"], shuffled(rings["prstenec3"], rng, keep=-1))), ("ring 1 dealt again", lambda: (shuffled(rings["prstenec1"], rng, keep=0), rings["prstenec3"])))
    for name, dealt in deals:
        found = [counted(*dealt()) for _ in range(DEALS)]
        for at, said in enumerate(("at the quarter back", "best of the four y", "best of 720 turns")):
            tally = Counter(one[at] for one in found)
            print(f"  {name}, {said}: {dict(sorted(tally.items()))}; as many as drawn or more in {sum(1 for one in found if one[at] >= real[at])} of {DEALS}")


def signs_as_rays(rings: dict[str, list[Item]], rng: random.Random, lines: dict[int, list[str]], back: float) -> None:
    paired = [(number, sign) for number, sign in line_signs() if places_of(rings, sign, merged=True)]
    print(f"  lines whose sign the row has: {len(paired)}")
    for said, turn in (("as drawn", 0.0), ("ring 3 a quarter back", back)):
        for merged in (True, False):
            hits = {number: ray_hits(rings, turn, lines[number], sign, merged) for number, sign in paired}
            fitting = {number: found for number, found in hits.items() if found}
            print(f"  {said}, f and p {'as one' if merged else 'kept apart'}: {len(fitting)} of {len(paired)} lines")
            for number, found in fitting.items():
                print(f"      line {number - 49}: {'; '.join(found)}")

    for merged in (True, False):
        counts = []
        for _ in range(DEALS):
            dealt = [sign for _, sign in paired]
            rng.shuffle(dealt)
            counts.append(sum(1 for (number, _), sign in zip(paired, dealt) if ray_hits(rings, back, lines[number], sign, merged)))
        print(f"  signs dealt again among the lines, ring 3 a quarter back, f and p {'as one' if merged else 'kept apart'}: {dict(sorted(Counter(counts).items()))}")

    print("  the lines with the sign y, f or p and what stands on the rays of the sign (ring 3 a quarter back):")
    for number, sign in paired:
        if sign not in ("y", "f", "p"):
            continue

        print(f"      line {number - 49} sign {sign}: {' '.join(lines[number])}")
        for quarter, (low, high) in places_of(rings, sign, merged=False):
            print(f"          Q{quarter}: {' | '.join(' '.join(ray_items(rings, name, back if name == 'prstenec3' else 0.0, low, high)) or '-' for name in TEXT_RINGS)}")


def column_on_rays(rings: dict[str, list[Item]], rng: random.Random, back: float) -> None:
    def fitting(turn: float, groups: list[list[str]]) -> list[str]:
        found = []
        for (word, _), group in zip(COLUMN, groups):
            for name in TEXT_RINGS:
                for text, start, end in turned(rings[name], turn if name == "prstenec3" else 0.0):
                    if text != word:
                        continue

                    here: set[str] = set()
                    for other in ("prstenec1", ROW, "prstenec3", "prstenec4"):
                        for sign in ray_items(rings, other, turn if other == "prstenec3" else 0.0, start, end):
                            if len(GLYPHS.findall(sign)) <= 2:
                                here |= set(GLYPHS.findall(sign))
                    if here & {"f", "p"}:
                        here |= {"f", "p"}
                    wanted = {{"195": "172", "169": "169v"}.get(sign, sign) for sign in group}
                    if wanted <= here:
                        found.append(f"{word} ({' '.join(group)}) on the ray of {text} of ring {name[-1]}: {' '.join(sorted(here))}")
        return found

    groups = [group for _, group in COLUMN]
    on_wheel = [word for word, _ in COLUMN if any(text == word for name in TEXT_RINGS for text, _, _ in rings[name])]
    print(f"  words of the column that stand on the wheel as an item: {on_wheel} of {len(COLUMN)}")
    for said, turn in (("as drawn", 0.0), ("ring 3 a quarter back", back)):
        print(f"  {said}: {fitting(turn, groups) or 'none'}")
    counts = []
    for _ in range(DEALS):
        dealt = groups[:]
        rng.shuffle(dealt)
        counts.append(len(fitting(back, dealt)))
    print(f"  groups of signs dealt again among the words, ring 3 a quarter back: {dict(sorted(Counter(counts).items()))}")


def halves(rings: dict[str, list[Item]]) -> None:
    start = rings["prstenec3"][0]
    beak = middle(rings["prstenec3"][-1])
    for item in rings[ROW]:
        if item[0] != "y":
            continue

        turn = (middle(item) - beak + 180) % 360 - 180
        quarter, place = place_of(rings, (middle(start) + turn) % 360)
        ninth = rings[ROW][(quarter - 1) * 17 + 8][0]
        f_of_word = place_of(rings, (middle_of_glyph(rings["prstenec3"][2], 1) + turn) % 360)
        print(f"  beak under y at {middle(item):6.1f} (turn {turn:+7.1f}): daiin under Q{quarter} place {place:4.1f}, the ninth place of that quarter is {ninth}; the f of ofchey under place {f_of_word[1]:4.1f} of Q{f_of_word[0]}")


def same_columns(rings: dict[str, list[Item]], rng: random.Random) -> None:
    for strict in (True, False):
        said = "strict (one sign apart, or the shorter inside the longer and at least half of it)" if strict else "loose (two signs in a row shared)"
        print(f"  {said}")
        for name, keep in (("prstenec1", 0), ("prstenec3", -1)):
            found = columns(rings, rings[name], strict)
            print(f"    ring {name[-1]} as drawn: {len(found)}  {[' / '.join(group) for group in found]}")
            counts = [len(columns(rings, shuffled(rings[name], rng, keep), strict)) for _ in range(DEALS)]
            print(f"    ring {name[-1]} dealt again: {dict(sorted(Counter(counts).items()))}")


def first_letters(rings: dict[str, list[Item]], lines: dict[int, list[str]]) -> None:
    common = {normal(word) for word in COMMON}
    table: dict[str, set[int]] = {}
    for name in TEXT_RINGS:
        for text, start, end in words_of(rings[name]):
            if normal(text) not in common:
                table.setdefault(normal(text), set()).add(place_of(rings, (start + ((end - start) % 360) / 2) % 360)[0])

    mine = {}
    numbers = iter(range(50, 82))
    for word, count in BLOCKS:
        tally: Counter = Counter()
        seen = set()
        for _ in range(count):
            for found in lines[next(numbers)]:
                form = next((form for form in forms(found) if form in table), None)
                if form and form not in seen:
                    seen.add(form)
                    tally.update(table[form])
        mine[word] = [tally[quarter] for quarter in (1, 2, 3, 4)]

    for said, tallies in (("tallies of the seeker (hra2_radky_run.txt; the family of okey counted)", SEEKERS_TALLIES), ("my tallies (every form once, the family of okey and otal left out as common)", mine)):
        print(f"  {said}")
        print("    " + "  ".join(f"{word} {tally}" for word, tally in tallies.items()))
        keyed = [word for word in tallies if word[0] in "srdq"]
        real = wins(tallies, {"s": 1, "r": 2, "d": 3, "q": 4})
        others = [wins(tallies, dict(zip("srdq", order))) for order in itertools.permutations((1, 2, 3, 4))]
        print(f"    blocks whose own quarter alone has most (s 1, r 2, d 3, q 4): {real} of {len(keyed)}")
        print(f"    the same for all 24 ways to give the four letters the four quarters: {dict(sorted(Counter(others).items()))}")


def wins(tallies: dict[str, list[int]], key: dict[str, int]) -> int:
    won = 0
    for word, tally in tallies.items():
        own = key.get(word[0])
        if own and tally[own - 1] == max(tally) > 0 and tally.count(max(tally)) == 1:
            won += 1
    return won


def swaps(rings: dict[str, list[Item]]) -> None:
    row = [item[0] for item in rings[ROW][:17]]
    for order in ((("o", "d"), ("l", "o")), (("l", "o"), ("o", "d"))):
        print(f"  o l d, swap {' '.join(order[0])} then {' '.join(order[1])}: {' '.join(swapped(row, order)[:3])}")

    runs = [(unit[0], name[-1], middle(unit)) for name in ("prstenec1", "prstenec3") for unit in units(rings[name]) if " " in unit[0]]
    print("  runs of marks on rings 1 and 3: " + ", ".join(f"{text} (ring {ring}, {angle:.0f} degrees)" for text, ring, angle in runs))
    pairs = [tuple(text.split()) for text, _, _ in runs if len(text.split()) == 2 and all(sign in row for sign in text.split())]
    triples = {text for text, _, _ in runs if len(text.split()) == 3}
    print(f"  pairs whose both signs the row has: {pairs}; runs of three marks: {sorted(triples)}")
    tried = [(one, other, " ".join(swapped(row, (one, other))[:3])) for one, other in itertools.permutations(pairs, 2)]
    hits = [found for found in tried if found[2] in triples]
    print(f"  ordered pairs of swaps: {len(tried)}; those after which the row starts with a run of three marks of the wheel: {hits}")
    reached = Counter(found[2] for found in tried)
    print(f"  starts of the row reached by two swaps: {dict(reached)}")


def swapped(row: list[str], order: tuple[tuple[str, ...], ...]) -> list[str]:
    out = row[:]
    for one, other in order:
        first, second = out.index(one), out.index(other)
        out[first], out[second] = out[second], out[first]
    return out


def columns(rings: dict[str, list[Item]], ring: list[Item], strict: bool) -> list[list[str]]:
    """
    Groups of items of one ring that stand at the same place of the row (within SAME_COLUMN places) in three or
    four different quarters and are forms of the same; the groups are the connected parts of "same place, another
    quarter, form of the same".
    """
    found = []
    for text, start, end in units(ring):
        quarter, place = place_of(rings, (start + ((end - start) % 360) / 2) % 360)
        found.append((text, quarter, place))

    linked = {at: {at} for at in range(len(found))}
    for one, other in itertools.combinations(range(len(found)), 2):
        (text, quarter, place), (second, facing, there) = found[one], found[other]
        if quarter != facing and abs(place - there) <= SAME_COLUMN and alike(text, second, strict):
            merged = linked[one] | linked[other]
            for at in merged:
                linked[at] = merged

    groups = {frozenset(group) for group in linked.values() if len({found[at][1] for at in group}) >= 3}
    return [[f"{found[at][0]} (Q{found[at][1]}, {found[at][2]:.1f})" for at in sorted(group)] for group in groups]


def alike(one: str, other: str, strict: bool) -> bool:
    first, second = GLYPHS.findall(normal(one.replace(" ", ""))), GLYPHS.findall(normal(other.replace(" ", "")))
    if any(part.rstrip("v").isdigit() for part in first + second) or min(len(first), len(second)) < 2:
        return False

    if not strict:
        return bool({tuple(first[at : at + 2]) for at in range(len(first) - 1)} & {tuple(second[at : at + 2]) for at in range(len(second) - 1)})

    shorter, longer = sorted((first, second), key=len)
    inside = iter(longer)
    return distance(first, second) <= 1 or (all(glyph in inside for glyph in shorter) and len(shorter) * 2 >= len(longer))


def distance(one: list[str], other: list[str]) -> int:
    row = list(range(len(other) + 1))
    for at, glyph in enumerate(one, start=1):
        new = [at]
        for there, facing in enumerate(other, start=1):
            new.append(min(row[there] + 1, new[-1] + 1, row[there - 1] + (glyph != facing)))
        row = new
    return row[-1]


def units(ring: list[Item]) -> list[Item]:
    """
    The items of a ring with neighbouring marks (single signs and the pairs read as marks) joined into one unit,
    its signs kept apart by spaces, when the gap between them is at most JOINED_MARKS degrees; k and eeety of
    ring 3 are one unit too, as the seeker reads them.
    """
    out: list[Item] = []
    for text, start, end in ring:
        near = bool(out) and (start - out[-1][2]) % 360 <= JOINED_MARKS
        marks = bool(out) and is_mark(text) and all(is_mark(part) for part in out[-1][0].split())
        if near and (marks or (out[-1][0], text) == ("k", "eeety")):
            out[-1] = (out[-1][0] + " " + text, out[-1][1], end)
        else:
            out.append((text, start, end))
    return out


def is_mark(text: str) -> bool:
    return not text.rstrip("v").isdigit() and (len(GLYPHS.findall(text)) == 1 or text in PAIRS_READ_AS_MARKS)


def ray_hits(rings: dict[str, list[Item]], turn: float, words: list[str], sign: str, merged: bool) -> list[str]:
    found = []
    common = {normal(word) for word in COMMON}
    for quarter, (low, high) in places_of(rings, sign, merged):
        table = {}
        for name in TEXT_RINGS:
            for text, start, end in words_of(turned(rings[name], turn if name == "prstenec3" else 0.0)):
                if overlap(start, end, (low - NEAR) % 360, (high + NEAR) % 360) > 0 and normal(text) not in common:
                    table[normal(text)] = f"{text} (ring {name[-1]})"

        here = []
        for word in words:
            form = next((form for form in forms(word) if form in table), None)
            if form:
                here.append(f"{word}={table[form]}")
        if here:
            found.append(f"Q{quarter}: " + " ".join(dict.fromkeys(here)))
    return found


def ray_items(rings: dict[str, list[Item]], name: str, turn: float, low: float, high: float) -> list[str]:
    return [text for text, start, end in turned(rings[name], turn) if overlap(start, end, (low - NEAR) % 360, (high + NEAR) % 360) > 0]


def words_of(ring: list[Item]) -> list[Item]:
    """
    What a ring can give as a word: its words, a run of three marks read together (d o l) and sh with the word
    after it (sh ofol).
    """
    out = [(text, start, end) for text, start, end in ring if len(GLYPHS.findall(text)) >= 2 and not text.rstrip("v").isdigit() and text not in PAIRS_READ_AS_MARKS]
    out += [(text.replace(" ", ""), start, end) for text, start, end in units(ring) if len(text.split()) == 3]
    for (text, start, _), (after, _, end) in zip(ring, ring[1:] + ring[:1]):
        if text == "sh" and len(GLYPHS.findall(after)) >= 2:
            out.append((text + after, start, end))
    return out


def forms(word: str) -> list[str]:
    plain = word.replace(",", "")
    return [normal(plain)] + ([normal(plain[1:])] if len(plain) > 3 and plain[0] in EXTRA else [])


def normal(word: str) -> str:
    out = word[1:] if word.startswith("q") else word
    out = out.replace("cth", "ckh").replace("cfh", "cph").replace("t", "k").replace("f", "p")
    out = re.sub(r"e+", "e", out)
    out = re.sub(r"i+", "i", out)
    return re.sub(r"edy$", "ey", out)


def places_of(rings: dict[str, list[Item]], sign: str, merged: bool) -> list[tuple[int, tuple[float, float]]]:
    wanted = {"169": ("169v",), "195": ("172",)}.get(sign, (sign,))
    if merged and sign in ("f", "p"):
        wanted = ("f", "p")
    return [(at // 17 + 1, (start, end)) for at, (text, start, end) in enumerate(rings[ROW]) if text in wanted]


def place_of(rings: dict[str, list[Item]], angle: float) -> tuple[int, float]:
    """
    The quarter and the place in it (1.0 to 17.99) of an angle: a place of the row reaches from the middle of
    the gap before its sign to the middle of the gap after it.
    """
    row = rings[ROW]
    for at, (_, start, end) in enumerate(row):
        before, after = row[at - 1], row[(at + 1) % len(row)]
        low = (before[2] + ((start - before[2]) % 360) / 2) % 360
        high = (end + ((after[1] - end) % 360) / 2) % 360
        if (angle - low) % 360 <= (high - low) % 360:
            return at // 17 + 1, at % 17 + 1 + ((angle - low) % 360) / max((high - low) % 360, 0.01)
    raise ValueError(angle)


def line_signs() -> list[tuple[int, str]]:
    numbers = iter(range(50, 82))
    return [(next(numbers), sign) for sign in SIGNS if sign is not None]


def leaf_lines() -> dict[int, list[str]]:
    return {line.number: line.words for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type == "P"}


def letters(ring: list[Item], marks: bool) -> list[tuple[str, float, str]]:
    """
    The glyphs of the marks of a ring, or of its words, each with the angle of its middle when the glyphs of an
    item are spread evenly over the item (the model of the seeker; the ink is not measured).
    """
    out = []
    for text, start, end in ring:
        found = GLYPHS.findall(text)
        if text.rstrip("v").isdigit() or is_mark(text) != marks:
            continue

        span = (end - start) % 360
        out += [(glyph, (start + span * (at + 0.5) / len(found)) % 360, text) for at, glyph in enumerate(found)]
    return out


def turns_wanted(upper: list[tuple[str, float, str]], lower: list[tuple[str, float, str]]) -> list[tuple[float, str, str, str]]:
    """
    For every glyph of the upper ring and the same glyph of the lower one the turn of the lower ring that puts
    them on one ray.
    """
    return [((angle - where + 180) % 360 - 180, glyph, text, word) for glyph, angle, text in upper for other, where, word in lower if glyph == other]


def at_turn(wanted: list[tuple[float, str, str, str]], turn: float) -> int:
    return sum(1 for needed, _, _, _ in wanted if apart(needed, turn) <= NEAR)


def shuffled(ring: list[Item], rng: random.Random, keep: int) -> list[Item]:
    """
    The items of a ring dealt again: their order shuffled, the item at keep (the beak) left in its place, the
    gaps left where they are, so that the ring is as long as before.
    """
    count = len(ring)
    gaps = [(ring[(at + 1) % count][1] - ring[at][2]) % 360 for at in range(count)]
    kept = keep % count
    order = [at for at in range(count) if at != kept]
    rng.shuffle(order)
    order.insert(kept, kept)
    out = []
    at = ring[0][1]
    for place, index in enumerate(order):
        text, start, end = ring[index]
        width = (end - start) % 360
        out.append((text, at % 360, (at + width) % 360))
        at += width + gaps[place]
    return out


def turned(ring: list[Item], turn: float) -> list[Item]:
    return [(text, (start + turn) % 360, (end + turn) % 360) for text, start, end in ring]


def middle_of_glyph(item: Item, at: int) -> float:
    text, start, end = item
    return (start + ((end - start) % 360) * (at + 0.5) / len(GLYPHS.findall(text))) % 360


def overlap(start: float, end: float, low: float, high: float) -> float:
    span = (high - low) % 360
    begin = (start - low) % 360
    length = (end - start) % 360
    if begin > 180:
        begin -= 360
    return max(0.0, min(begin + length, span) - max(begin, 0.0))


def middle(item: Item) -> float:
    return (item[1] + ((item[2] - item[1]) % 360) / 2) % 360


def apart(one: float, other: float) -> float:
    return abs((one - other + 180) % 360 - 180)


if __name__ == "__main__":
    main()
