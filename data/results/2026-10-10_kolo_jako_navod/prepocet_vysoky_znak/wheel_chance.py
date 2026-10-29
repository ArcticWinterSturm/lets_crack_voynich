"""
Second count, key vysoky_znak: the accounts of the report on the wheel, counted again (the first agent's scripts
not opened).

The tall signs come from wheel_inventory.json (the project's reading). LEGS holds the middle between the legs of
a sign where I read it off my own cuts of the scan (strips.py); for the rest the angle is the glyph's share of the
item's ink. Two readings are carried side by side: the word of ring 3 at 207 to 220 degrees as kedar (the
project's reading) and as tedar (what the scan shows), and the tall sign of pchchy as p (the reading) and as f.

A place is forced by the rule of the report: the sign stands after l, r, d or sh inside its word, after the
start qo, after she, or it is the first sign of an item that follows an item ending in l. A second rule takes
what stands right before the sign alike inside the word and across the items.

Counts:
  arcs       for every band the open signs in the order of the ring, how many must be taken out to leave two
             arcs, and how often the loops dealt anew among the same places give as few (every deal counted,
             no sampling); the same with every tall sign and no exemption; a deal that keeps the kind of the
             sign (two legs, one leg) at its place
  after      what stands right before every two-legged sign
  rays       the c of the row over a tall sign of ring 3, the y of the row over a t of ring 4, with the inner
             ring turned the whole way round by half a degree
  neighbours l k and y t on ring 4 with its single signs dealt anew
  halves     the half of the row (f or p at place 9) against the loop of the signs of the rings

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import json
import random
import itertools
from pathlib import Path

HERE = Path(__file__).parent
PACK = HERE.parent.parent / "isolog" / "pack.json"
LEGS = {
    ("prstenec3", "otey"): 320.5, ("prstenec3", "ofchey"): 332.5, ("prstenec3", "okeeod"): 11.65, ("prstenec3", "lkeeol"): 36.5, ("prstenec3", "dkedar"): 53.5,
    ("prstenec3", "yf"): 71.1, ("prstenec3", "k"): 125.3, ("prstenec3", "eeety"): 138.35, ("prstenec3", "tchor"): 184.2, ("prstenec3", "kedar"): 209.1, ("prstenec3", "otal"): 271.9,
    ("prstenec4", "f"): 15.5, ("prstenec4", "k"): 45.5, ("prstenec4", "t"): 121.1, ("prstenec4", "teodar"): 177.75, ("prstenec4", "otodal"): 207.9, ("prstenec4", "sheky"): 238.75, ("prstenec4", "oteeody"): 253.7,
    ("prstenec1", "soefchees"): 2.2, ("prstenec1", "defo"): 33.2, ("prstenec1", "f"): 38.0, ("prstenec1", "ofol"): 64.0, ("prstenec1", "yty"): 91.9, ("prstenec1", "otey"): 116.7,
    ("prstenec1", "dkals"): 136.15, ("prstenec1", "oty"): 146.0, ("prstenec1", "pchchy"): 151.0, ("prstenec1", "opaiin"): 168.0, ("prstenec1", "shkeal"): 263.3,
}
BANDS = ("prstenec1", "prstenec3", "prstenec4", "prstenec2", "centre")
HALF = 0.5
DEALS = 200000


def main() -> None:
    signs = json.loads((HERE / "wheel_inventory.json").read_text())
    for sign in signs:
        sign["angle"] = LEGS.get((sign["band"], sign["item"]), sign["angle"])
        sign["band"] = "centre" if sign["band"].startswith("centre") else sign["band"]
    pack = json.loads(PACK.read_text())

    for reading in ("kedar and pchchy as the project reads them", "tedar (scan), pchchy as p", "tedar (scan), pchchy as f (the left loop is a faint trace)"):
        print(f"\n######## reading: {reading}")
        read = [dict(sign) for sign in signs]
        for sign in read:
            if "tedar" in reading and sign["band"] == "prstenec3" and sign["item"] == "kedar":
                sign.update(sign="t", loop="looped", item="tedar")
            if "as f" in reading and sign["item"] == "pchchy":
                sign.update(sign="f", loop="plain")
        for rule in ("report", "alike"):
            arcs(read, rule)
        if reading.startswith("tedar (scan), pchchy as p"):
            after(read)
            halves(read, pack)

    rays(signs, pack)
    neighbours(pack)
    pairs_on_rays(signs)


def forced(sign: dict, rule: str) -> bool:
    if sign["legs"] != 2 or sign["band"] == "prstenec2":
        return False

    inside = sign["how"] == "inside"
    before = sign["before"]
    if rule == "report":
        if inside and before in ("l", "r", "d", "sh"):
            return True
        if inside and sign["item"].startswith("qo") and sign["index"] == 2:
            return True
        if inside and before == "e" and sign["item"].startswith("she"):
            return True
        return not inside and before == "l"

    if before in ("l", "r", "d", "sh"):
        return True
    return inside and ((sign["item"].startswith("qo") and sign["index"] == 2) or (before == "e" and sign["item"].startswith("she")))


def outside(row: list[bool]) -> int:
    """
    The fewest signs to take out of a ring so that the looped ones and the plain ones are one arc each.
    """
    size = len(row)
    if size < 2:
        return 0

    best = size
    for start in range(size):
        for length in range(size + 1):
            wrong = sum(not row[(start + i) % size] for i in range(length)) + sum(row[(start + i) % size] for i in range(length, size))
            best = min(best, wrong)
    return best


def dealt(row: list[bool], most: int, groups: list[int] | None = None) -> tuple[int, int]:
    """
    Of all the ways to give the same number of loops to the places, in how many the ring has at most that many
    signs outside two arcs. With groups the loops are dealt only inside each group of places (two legs, one leg).
    """
    size = len(row)
    if groups is None:
        groups = [0] * size
    kinds = sorted(set(groups))
    chosen = []
    for kind in kinds:
        members = [place for place in range(size) if groups[place] == kind]
        chosen.append([set(combo) for combo in itertools.combinations(members, sum(row[place] for place in members))])
    good, whole = 0, 0
    for pick in itertools.product(*chosen):
        looped = set().union(*pick)
        whole += 1
        good += outside([place in looped for place in range(size)]) <= most
    return good, whole


def arcs(signs: list[dict], rule: str) -> None:
    print(f"\n## arcs; a place is forced by the rule '{rule}'")
    fit, total, forced_k, forced_all = 0, 0, 0, 0
    for band in BANDS:
        here = sorted((sign for sign in signs if sign["band"] == band), key=lambda sign: sign["angle"])
        if band == "prstenec2":
            here = [sign for sign in here if sign["legs"] == 1]
        open_signs = [sign for sign in here if not forced(sign, rule)]
        held = [sign for sign in here if forced(sign, rule)]
        row = [sign["loop"] == "looped" for sign in open_signs]
        wrong = outside(row)
        fit += len(row) - wrong
        total += len(row)
        forced_k += sum(sign["sign"] == "k" for sign in held)
        forced_all += len(held)
        said = " ".join(f"{sign['item']}:{sign['sign']}@{sign['angle']:.0f}" for sign in open_signs)
        print(f"  {band}: open {len(row)}, outside two arcs {wrong}; forced {len(held)}: " + (" ".join(f"{sign['item']}:{sign['sign']}" for sign in held) or "none"))
        print(f"      {said}")
        if 2 <= sum(row) <= len(row) - 1:
            good, whole = dealt(row, wrong)
            print(f"      loops dealt anew among the open places: as few outside in {good} of {whole} deals ({100 * good / whole:.2f} %)")
            legs = [sign["legs"] for sign in open_signs]
            if len(set(legs)) > 1 and all(0 < sum(row[i] for i in range(len(row)) if legs[i] == kind) for kind in set(legs)):
                good, whole = dealt(row, wrong, legs)
                print(f"      dealt with the kind of the sign kept (t only among two-legged places, p only among one-legged): {good} of {whole} ({100 * good / whole:.2f} %)")
        every = [sign["loop"] == "looped" for sign in here]
        wrong_all = outside(every)
        if band != "prstenec2":
            good, whole = dealt(every, wrong_all)
            print(f"      every tall sign, no exemption: {len(every) - wrong_all} of {len(every)} in two arcs; loops dealt anew as few outside in {good} of {whole} ({100 * good / whole:.2f} %)")
    print(f"  all bands: open signs in two arcs {fit} of {total}; forced places with k {forced_k} of {forced_all}")
    row_all = sorted((sign for sign in signs if sign["band"] == "prstenec2"), key=lambda sign: sign["angle"])
    every = [sign["loop"] == "looped" for sign in row_all]
    print(f"  the row with its k and t counted too: {len(every) - outside(every)} of {len(every)} in two arcs ({''.join(sign['sign'] for sign in row_all)})")


def after(signs: list[dict]) -> None:
    print("\n## what stands right before every two-legged sign (rings 1, 3, 4 and the centre; the row left out)")
    two = [sign for sign in signs if sign["legs"] == 2 and sign["band"] != "prstenec2"]
    table: dict[str, list[str]] = {}
    for sign in two:
        table.setdefault(sign["before"] + (" (inside)" if sign["how"] == "inside" else " (across)"), []).append(f"{sign['item']}:{sign['sign']}")
    for before, found in sorted(table.items()):
        k = sum(item.endswith(":k") for item in found)
        print(f"  after {before:<14} k {k}, t {len(found) - k}: " + " ".join(found))
    print(f"  two-legged signs: {len(two)}, k {sum(sign['sign'] == 'k' for sign in two)}, t {sum(sign['sign'] == 't' for sign in two)}")
    one = [sign for sign in signs if sign["legs"] == 1 and sign["band"] != "prstenec2"]
    print("  one-legged signs and what stands before: " + " ".join(f"{sign['item']}:{sign['sign']}<{sign['before']}" for sign in one))


def halves(signs: list[dict], pack: dict) -> None:
    print("\n## the half of the row (place 9 is f in quarters 1 and 2, p in quarters 3 and 4) against the loop of the sign")
    starts = pack["row_quarter_starts"]

    def quarter(angle: float) -> int:
        return max(range(4), key=lambda q: -((angle - starts[q]) % 360))

    for band in ("prstenec1", "prstenec3", "prstenec4", "centre"):
        here = [sign for sign in signs if sign["band"] == band]
        two = [sign for sign in here if sign["legs"] == 2]
        fits_two = [sign for sign in two if (sign["loop"] == "looped") == (quarter(sign["angle"]) >= 2)]
        fits_all = [sign for sign in here if (sign["loop"] == "looped") == (quarter(sign["angle"]) >= 2)]
        print(f"  {band}: two-legged by angle {len(fits_two)} of {len(two)}; every tall sign by angle {len(fits_all)} of {len(here)}; misses: " + " ".join(f"{sign['item']}:{sign['sign']}@{sign['angle']:.0f}" for sign in here if sign not in fits_all))
    for name in ("ring1", "ring3", "ring4"):
        band = {"ring1": "prstenec1", "ring3": "prstenec3", "ring4": "prstenec4"}[name]
        here = [sign for sign in signs if sign["band"] == band]
        fits = [sign for sign in here if (sign["loop"] == "looped") == (pack[name][sign["place"]]["quarter_by_count"] >= 2)]
        print(f"  {band}: every tall sign by quarters by count {len(fits)} of {len(here)}; misses: " + " ".join(f"{sign['item']}:{sign['sign']}" for sign in here if sign not in fits))


def apart(one: float, other: float) -> float:
    return abs((one - other + 180) % 360 - 180)


def rays(signs: list[dict], pack: dict) -> None:
    print("\n## the c of the row over a tall sign of ring 3")
    row = pack["row"]
    cs = [item["middle"] for item in row if item["sign"] == "c"]
    ys = [item["middle"] for item in row if item["sign"] == "y"]
    third = [sign for sign in signs if sign["band"] == "prstenec3"]
    fourth = [sign for sign in signs if sign["band"] == "prstenec4"]
    for c in cs:
        nearest = min(third, key=lambda sign: apart(sign["angle"], c))
        print(f"  c at {c:.1f}: nearest tall sign of ring 3 {nearest['item']} ({nearest['sign']}) at {nearest['angle']:.1f}, {apart(nearest['angle'], c):.1f} away")
    for reach in (1.0, 1.5, 2.0, 2.5):
        as_drawn = sum(any(apart(sign["angle"], c) <= reach for sign in third) for c in cs)
        turns = [sum(any(apart(sign["angle"] + step * HALF, c) <= reach for sign in third) for c in cs) for step in range(720)]
        print(f"  within {reach}: as drawn {as_drawn} quarters of 4; ring 3 turned round: {as_drawn} or more in {sum(found >= as_drawn for found in turns)} of 720 turns; three or more in {sum(found >= 3 for found in turns)}; mean {sum(turns) / 720:.2f}")
    print("  the same with ring 3 and ring 4 turned as one disc (tall signs of both under c): ", end="")
    both = third + fourth
    turns = [sum(any(apart(sign["angle"] + step * HALF, c) <= 2.0 for sign in both) for c in cs) for step in range(720)]
    print(f"as drawn {turns[0]}; three or more in {sum(found >= 3 for found in turns)} of 720")
    for sign_of_row, places in (("y", ys), ("c", cs)):
        for name, band in (("ring 3", third), ("ring 4", fourth)):
            for wanted in ("t", "k", "any"):
                chosen = [sign for sign in band if wanted == "any" or sign["sign"] == wanted]
                if not chosen:
                    continue
                turns = [sum(any(apart(sign["angle"] + step * HALF, place) <= 1.0 for sign in chosen) for place in places) for step in range(720)]
                print(f"  {sign_of_row} of the row over a {wanted} tall sign of {name} within 1.0: as drawn {turns[0]} quarters; two or more in {sum(found >= 2 for found in turns)} of 720 turns; {turns[0]} or more in {sum(found >= turns[0] for found in turns)}")
    print("  y of the row and the t signs of ring 4, as drawn:")
    for y in ys:
        nearest = min((sign for sign in fourth if sign["sign"] == "t"), key=lambda sign: apart(sign["angle"], y))
        print(f"    y at {y:.1f}: nearest t of ring 4 {nearest['item']} at {nearest['angle']:.1f}, {apart(nearest['angle'], y):.1f} away")
    for reach in (1.5, 2.0):
        turns = [sum(any(apart(sign["angle"] + step * HALF, y) <= reach for sign in fourth if sign["sign"] == "t") for y in ys) for step in range(720)]
        print(f"    within {reach}: as drawn {turns[0]}; two or more in {sum(found >= 2 for found in turns)} of 720")
    every_row = {name: [item["middle"] for item in row if item["sign"] == name] for name in dict.fromkeys(item["sign"] for item in row)}
    print("  every sign of the row against the tall signs of ring 3 (within 2.0) and against the t of ring 4 (within 1.0), as drawn:")
    print("    ring 3 tall: " + ", ".join(f"{name} {sum(any(apart(sign['angle'], place) <= 2.0 for sign in third) for place in places)}" for name, places in every_row.items()))
    print("    ring 4 t:    " + ", ".join(f"{name} {sum(any(apart(sign['angle'], place) <= 1.0 for sign in fourth if sign['sign'] == 't') for place in places)}" for name, places in every_row.items()))
    f_mark = next(sign for sign in fourth if sign["sign"] == "f")
    t_mark = next(sign for sign in fourth if sign["item"] == "t")
    row_f = next(item["middle"] for item in row if item["sign"] == "f" and item["quarter"] == 0)
    row_t = next(item["middle"] for item in row if item["sign"] == "t" and item["quarter"] == 1)
    print(f"  marks f and t of ring 4: {(t_mark['angle'] - f_mark['angle']) % 360:.1f} apart by the legs, {(pack['ring4'][22]['middle'] - pack['ring4'][9]['middle']) % 360:.1f} by the middles of the ink; f of quarter 1 and t of quarter 2 of the row {(row_t - row_f) % 360:.1f} apart; the turn that puts f under f {(row_f - f_mark['angle'] + 180) % 360 - 180:.1f}, t under t {(row_t - t_mark['angle'] + 180) % 360 - 180:.1f}")
    row_tall = [(item["sign"], item["middle"]) for item in row if item["sign"] in ("k", "t", "f", "p")]
    marks = [sign for sign in fourth if sign["item"] in ("f", "k", "t")]
    for reach in (0.5, 1.0):
        hits = 0
        for step in range(720):
            under = sum(any(name == sign["sign"] or {name, sign["sign"]} == {"f", "p"} for name, place in row_tall if apart(sign["angle"] + step * HALF, place) <= reach) for sign in marks)
            hits += under >= 2
        print(f"    two or three of the single marks f, k, t of ring 4 under the same sign of the row (within {reach}): {hits} of 720 turns (1 in {720 / max(1, hits):.0f})")


def neighbours(pack: dict) -> None:
    print("\n## l k and y t as neighbours on ring 4, its single signs dealt anew")
    ring = [item["text"] for item in pack["ring4"]]
    single = [place for place, item in enumerate(pack["ring4"]) if item["kind"] == "mark" and item["text"] != "ar"]
    print(f"  ring 4: {' '.join(ring)}")
    print(f"  single signs {len(single)}: l {sum(ring[p] == 'l' for p in single)}, y {sum(ring[p] == 'y' for p in single)}, k {sum(ring[p] == 'k' for p in single)}, t {sum(ring[p] == 't' for p in single)}")

    def has(items: list[str], one: str, other: str) -> bool:
        return any(items[place] == one and items[(place + 1) % len(items)] == other for place in range(len(items)))

    print(f"  as drawn: l k {has(ring, 'l', 'k')}, y t {has(ring, 'y', 't')}, t l {has(ring, 't', 'l')}, k x {has(ring, 'k', 'x')}, y l {has(ring, 'y', 'l')}, l r {has(ring, 'l', 'r')}")
    rng = random.Random(4)
    counts = {"l k and y t": 0, "l k": 0, "y t": 0, "(l k or y k) and (y t or l t): each tall sign after one of l, y": 0, "l k and y t, or l t and y k": 0}
    for _ in range(DEALS):
        texts = [ring[place] for place in single]
        rng.shuffle(texts)
        dealt_ring = list(ring)
        for place, text in zip(single, texts):
            dealt_ring[place] = text
        lk, yt, lt, yk = has(dealt_ring, "l", "k"), has(dealt_ring, "y", "t"), has(dealt_ring, "l", "t"), has(dealt_ring, "y", "k")
        counts["l k and y t"] += lk and yt
        counts["l k"] += lk
        counts["y t"] += yt
        counts["(l k or y k) and (y t or l t): each tall sign after one of l, y"] += (lk or yk) and (yt or lt)
        counts["l k and y t, or l t and y k"] += (lk and yt) or (lt and yk)
    for name, count in counts.items():
        print(f"  {name}: {count} of {DEALS} deals ({100 * count / DEALS:.2f} %; of 20 000 that is {20000 * count / DEALS:.0f})")


def pairs_on_rays(signs: list[dict]) -> None:
    print("\n## two tall signs of two bands on one ray (legs within 3 degrees); kedar read as tedar")
    read = [dict(sign) for sign in signs]
    for sign in read:
        if sign["band"] == "prstenec3" and sign["item"] == "kedar":
            sign.update(sign="t", loop="looped")
    for bands in (("prstenec1", "prstenec2", "prstenec3", "prstenec4"), ("prstenec1", "prstenec3", "prstenec4"), ("prstenec1", "prstenec2", "prstenec3", "prstenec4", "centre")):
        here = [sign for sign in read if sign["band"] in bands]
        found = [(one, other) for one, other in itertools.combinations(here, 2) if one["band"] != other["band"] and apart(one["angle"], other["angle"]) <= 3.0]
        same = sum(one["loop"] == other["loop"] for one, other in found)
        print(f"  bands {' '.join(band[-1] if band != 'centre' else 's' for band in bands)}: pairs {len(found)}, the same loop in {same}, different in {len(found) - same}")


if __name__ == "__main__":
    main()
