"""
Second count, claim (c), with the rule the report needs: an item stands on the ray of a row sign when its ink
overlaps the ink of the sign (not only its middle ray). Ring 1 and the row are the outer disc and stay; ring 3
turns with the inner disc.

For a row sign and a turn, every one of its four copies is a ray. A ray carries a tall sign on both rings when
an item of ring 1 over the sign has k or t and an item of ring 3 under it has k or t; it says 'other' when the
two differ and 'same' when they are equal (a ray with both k and t on one ring is counted on both sides).

Printed: the four rays of 171 at the turns of the report; every place of the row at those turns; all 720
half-degree turns x 17 places (where three or four rays agree); pairs of turns a quarter of the row apart
(beak under one 169v, then under the next) that give 'other' and then 'same' on one row sign; the same search
on ring 3 with its items dealt anew (the items keep their widths, the gaps keep their order).

Also the whole ring at every turn: marks of ring 3 under marks of ring 1, like words under like words, rays
with equal counts of curves.

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import random
import wheel_common as common
import f57v_virtual_wheel as virtual
from collections import Counter

ROW_SIGNS = 17
HALF = 0.5
DEALS = 300
QUARTER_TURN = 93.1
TURNS = (64.0, 157.1, 247.8, 327.8)

Span = tuple[float, float]


def main() -> None:
    row = common.items_of(virtual.ROW)
    ring1 = common.items_of("prstenec1")
    ring3 = common.items_of("prstenec3")

    for tedar in (True, False):
        outer = [tall_over(ring1, (sign.start, sign.end), 0.0, tedar) for sign in row]
        print(f"## kedar read as {'tedar' if tedar else 'kedar'}")
        print("  tall signs of ring 1 over every row sign (four copies): " + " ".join(f"{row[place].text}:{'/'.join(''.join(sorted(outer[place + copy * ROW_SIGNS])) or '-' for copy in range(4))}" for place in range(ROW_SIGNS)))
        for turn in TURNS:
            print(f"  turn {turn}:")
            for copy in range(4):
                sign = row[13 + copy * ROW_SIGNS]
                above = [item.text for item in ring1 if overlap(item, (sign.start, sign.end), 0.0)]
                below = [item.text for item in ring3 if overlap(item, (sign.start, sign.end), turn)]
                print(f"    171 copy {copy + 1} ({sign.start:.1f}-{sign.end:.1f}): ring 1 {' '.join(above) or '-'} | ring 3 {' '.join(below) or '-'}")
            told = []
            for place in range(ROW_SIGNS):
                both, same, other = said(row, outer, ring3, place, turn, tedar)
                if both:
                    told.append(f"{row[place].text} {both} rays ({other} other, {same} same)")
            print("    row signs with a tall sign on both rings: " + "; ".join(told))

        found = search(row, outer, spans_of(ring3), ring3, tedar)
        print(f"  all 720 turns x 17 places: {found['summary']}")
        for line in found["lines"]:
            print("    " + line)
        print()

    print("## ring 3 dealt anew (items in a new order with their widths, gaps in their order), kedar read as tedar")
    rng = random.Random(171)
    outer = [tall_over(ring1, (sign.start, sign.end), 0.0, True) for sign in row]
    drawn = strongest(row, outer, ring3, True)
    print(f"  as drawn: four rays all other at {drawn['four_other']} (turn, place) pairs; four rays all same at {drawn['four_same']}; three or four rays all one thing at {drawn['three']}; turn pairs a quarter of the row apart with other (3+) then same (3+) on one sign: {drawn['pairs']}")
    counts = Counter()
    for _ in range(DEALS):
        dealt = strongest(row, outer, new_order(ring3, rng), True)
        counts["four_other"] += dealt["four_other"] > 0
        counts["four_any"] += dealt["four_other"] + dealt["four_same"] > 0
        counts["three"] += dealt["three"] >= drawn["three"]
        counts["pairs"] += dealt["pairs"] > 0
    print(f"  {DEALS} deals: some turn and row sign with four rays all other in {counts['four_other']}; four rays all other or all same in {counts['four_any']}; as many (turn, place) pairs with three or four agreeing rays as drawn in {counts['three']}; some pair of turns a quarter apart with other then same on one sign in {counts['pairs']}")
    print()

    print("## the whole ring at every turn (ring 3 under ring 1): marks under marks, like words, equal counts")
    whole = {step * HALF: whole_ring(ring1, ring3, step * HALF) for step in range(720)}
    for turn in (0.0, 64.0, 157.0, 157.1, 158.5, 161.0, 185.5, 223.5, 247.8, 327.8):
        print(f"  turn {turn}: {told_whole(whole_ring(ring1, ring3, turn))}")
    for key in ("marks_overlap", "marks_middle", "like_overlap", "like_middle", "equal_middle", "equal_overlap", "tall_same", "tall_other"):
        best = max(value[key] for value in whole.values())
        where = [turn for turn, value in whole.items() if value[key] == best]
        print(f"  most {key}: {best} at turns {stretches(where)}")
    two_like = [turn for turn, value in whole.items() if value["like_middle"] >= 2]
    print(f"  turns with two like words by middle: {len(two_like)} of 720: {stretches(two_like)}")
    two_like = [turn for turn, value in whole.items() if value["like_overlap"] >= 2]
    print(f"  turns with two like words by overlap: {len(two_like)} of 720: {stretches(two_like)}")


def overlap(item: common.Item, span: Span, turn: float) -> bool:
    """
    Whether the ink of the item, turned, overlaps the span of angles.
    """
    start, width = (item.start + turn) % 360, (item.end - item.start) % 360
    span_width = (span[1] - span[0]) % 360
    return (span[0] - start) % 360 <= width or (start - span[0]) % 360 <= span_width


def tall_of(item: common.Item, tedar: bool) -> set[str]:
    if tedar and item.text == "kedar":
        return {"t"}

    return {glyph for glyph in item.glyphs if glyph in ("k", "t")}


def tall_over(ring: list[common.Item], span: Span, turn: float, tedar: bool) -> set[str]:
    found: set[str] = set()
    for item in ring:
        if overlap(item, span, turn):
            found |= tall_of(item, tedar)
    return found


def spans_of(ring: list[common.Item]) -> list[common.Item]:
    return [item for item in ring if tall_of(item, True)]


def said(row: list[common.Item], outer: list[set[str]], ring3: list[common.Item], place: int, turn: float, tedar: bool) -> tuple[int, int, int]:
    both = same = other = 0
    for copy in range(4):
        above = outer[place + copy * ROW_SIGNS]
        if not above:
            continue

        sign = row[place + copy * ROW_SIGNS]
        below = tall_over(ring3, (sign.start, sign.end), turn, tedar)
        if not below:
            continue

        both += 1
        same += bool(above & below)
        other += any(a != b for a in above for b in below)
    return both, same, other


def search(row: list[common.Item], outer: list[set[str]], _: list[common.Item], ring3: list[common.Item], tedar: bool) -> dict:
    tall3 = [item for item in ring3 if tall_of(item, tedar)]
    agreeing: dict[tuple[str, str, int], list[float]] = {}
    shape = Counter()
    for step in range(720):
        turn = step * HALF
        for place in range(ROW_SIGNS):
            both, same, other = said(row, outer, tall3, place, turn, tedar)
            shape[both] += 1
            if both >= 3 and other == both and same == 0:
                agreeing.setdefault((row[place].text, "other", both), []).append(turn)
            if both >= 3 and same == both and other == 0:
                agreeing.setdefault((row[place].text, "same", both), []).append(turn)
    lines = [f"{text} {kind} on {both} of {both} rays: turns {stretches(turns)} ({len(turns)} half-degree steps)" for (text, kind, both), turns in sorted(agreeing.items(), key=lambda kv: (-kv[0][2], kv[0][0]))]
    return {"summary": f"(turn, place) pairs by number of rays with a tall sign on both rings: {dict(sorted(shape.items()))}", "lines": lines}


def strongest(row: list[common.Item], outer: list[set[str]], ring3: list[common.Item], tedar: bool) -> dict[str, int]:
    tall3 = [item for item in ring3 if tall_of(item, tedar)]
    table = {}
    for step in range(720):
        for place in range(ROW_SIGNS):
            if not any(outer[place + copy * ROW_SIGNS] for copy in range(4)):
                continue

            table[step, place] = said(row, outer, tall3, place, step * HALF, tedar)
    out = Counter()
    for (step, place), (both, same, other) in table.items():
        out["four_other"] += both == 4 and other == 4 and same == 0
        out["four_same"] += both == 4 and same == 4 and other == 0
        out["three"] += both >= 3 and ((other == both and same == 0) or (same == both and other == 0))
    quarter = round(QUARTER_TURN / HALF)
    pairs = set()
    for (step, place), (both, same, other) in table.items():
        if not (both >= 3 and other == both and same == 0):
            continue

        for slack in range(-4, 5):
            later = table.get(((step + quarter + slack) % 720, place))
            if later and later[0] >= 3 and later[1] == later[0] and later[2] == 0:
                pairs.add((step, place))
    out["pairs"] = len(pairs)
    return out


def new_order(ring: list[common.Item], rng: random.Random) -> list[common.Item]:
    """
    The items of the ring in a new order: each keeps its width, the gaps stay in the order drawn.
    """
    gaps = [(following.start - item.end) % 360 for item, following in zip(ring, ring[1:])]
    order = rng.sample(ring, len(ring))
    out, where = [], ring[0].start
    for place, item in enumerate(order):
        width = (item.end - item.start) % 360
        out.append(common.Item(item.ring, place, item.text, where % 360, (where + width) % 360, item.word))
        where += width + (gaps[place] if place < len(gaps) else 0)
    return out


def whole_ring(ring1: list[common.Item], ring3: list[common.Item], turn: float) -> dict[str, int]:
    out = Counter()
    for inner in ring3:
        middle = (inner.middle + turn) % 360
        for outer in ring1:
            by_middle = outer.covers(middle)
            by_overlap = overlap(inner, (outer.start, outer.end), turn)
            if not by_overlap:
                continue

            if not inner.word and not outer.word:
                out["marks_overlap"] += 1
                out["marks_middle"] += by_middle
            if inner.word and outer.word:
                like = alike(inner.glyphs, outer.glyphs)
                equal = common.curves(inner.glyphs) == common.curves(outer.glyphs) > 0
                talls = (tall_of(inner, True), tall_of(outer, True))
                out["like_overlap"] += like
                out["like_middle"] += like and by_middle
                out["equal_overlap"] += equal
                out["equal_middle"] += equal and by_middle
                if by_middle and talls[0] and talls[1]:
                    out["tall_same"] += bool(talls[0] & talls[1])
                    out["tall_other"] += not talls[0] & talls[1]
    return {key: out[key] for key in ("marks_overlap", "marks_middle", "like_overlap", "like_middle", "equal_overlap", "equal_middle", "tall_same", "tall_other")}


def alike(one: tuple[str, ...], other: tuple[str, ...]) -> bool:
    """
    The same word, or one glyph changed, added or left out.
    """
    if one == other:
        return True

    if len(one) == len(other):
        return sum(a != b for a, b in zip(one, other)) == 1

    short, long = sorted((one, other), key=len)
    return len(long) - len(short) == 1 and any(long[:cut] + long[cut + 1 :] == short for cut in range(len(long)))


def told_whole(found: dict[str, int]) -> str:
    return ", ".join(f"{key} {value}" for key, value in found.items())


def stretches(turns: list[float]) -> str:
    if not turns:
        return "none"

    out, start, last = [], turns[0], turns[0]
    for turn in turns[1:]:
        if turn - last > HALF + 1e-9:
            out.append((start, last))
            start = turn
        last = turn
    out.append((start, last))
    return ", ".join(f"{a:g}-{b:g}" if a != b else f"{a:g}" for a, b in out)


if __name__ == "__main__":
    main()
