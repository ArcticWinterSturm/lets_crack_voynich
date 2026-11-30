"""
Does a gallows (`k`, `t`, `f`, `p`) of an inscription of ring 1 of the f57v wheel stand over the same gallows of the
row of seventeen (ring 2)? A second reading of a reported finding (1 of 20, 4 of 20, 6 of 20 at +-0 / 1 / 2 places
against 1.44 / 3.44 / 5.44 over the 68 turns of the row): an independent second reading of the data (30 Nov 2026).

Measure   every item of ring 1 with a gallows (20). The places of the row under it, two ways:
            sign  the one place of the row whose middle is nearest to the middle of the gallows itself;
            item  every place of the row whose middle falls into the arc of the whole item (the reported way).
          The window is those places +- pad places (0, 1, 2). A hit: the same gallows stands in the window.
          strict: `f` and `p` are different signs (place 9 of the row is `f` in quarters 1-2, `p` in 3-4);
          merged: `f` = `p`. Value = the number of items hit.
Nulls     dealt   ring 1 dealt matched (box.wheel.dealt_items, 200 draws): which item stands where goes, the row,
                  the arcs and the items stay;
          turns   the row turned by 1 to 67 places under ring 1 (the reported null takes all 68, the drawn wheel
                  among them; both are printed). The row is seventeen signs four times over, so the turns hold only
                  17 different patterns for `k` and `t` (34 with `f` / `p` strict): the smallest p they can give
                  is 4 of 68, whatever the wheel.
Control   box.control, registered before the drawn wheel is measured. Planted wheels: ring 1 with gallows items
          turned so that the gallows stands over the nearest place of the row with the same sign, all 20, 10 and 5
          of them; a planted wheel with the row turned 8 places must not hold.
          Registered: sign, pad 0, strict, against dealt: z >= 3.
Merged    nothing beyond strict / merged `f`, `p`.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-30_overeni ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-30_overeni/gallows_over_row.py
"""

from __future__ import annotations

import sys
import random
import dataclasses
from dataclasses import dataclass

import second_common as common
from box import control
from box import sources
from box.wheel import cut
from box.wheel import dealt_items
from box.sources import wheel as wheel_source

SEED = 1130
DEALT_DRAWS = 200
PADS = (0, 1, 2)
HOLDS = "z >= 3"
RULE = control.Rule(
    holds=HOLDS,
    checks=(
        control.Check("planted wheel is found", "plant 20 of 20", HOLDS, "every"),
        control.Check("planted wheel, row turned 8 places, is not", "plant, row turned 8", HOLDS, "at most 0.1"),
    ),
    power=control.Power(effect="excess", sd="null sd", reference="plant 20 of 20", share=0.25),
    show=("value", "of", "null mean", "null sd", "z", "p dealt", "turns mean", "p turns"),
    prediction=(
        "plant 20 of 20: 20 hits, z far above 3 against dealt; plant 10 and 5 of 20: about 10 and 5 hits over the\n"
        "chance level; plant with the row turned 8 places: no more hits than dealt. The drawn wheel: the reported\n"
        "1 of 20 at pad 0 is at chance, so z under 3 is expected (no alignment). Power is asked for a quarter of the\n"
        "plant's excess (about 5 items of 20 standing over their sign)."
    ),
)


@dataclass(frozen=True)
class Setup:
    """One wheel to measure: ring 1, the row, how far the row is turned, and the way of counting."""

    ring1: tuple
    row: tuple
    turned: int = 0
    under: str = "sign"
    pad: int = 0
    merged: bool = False


def main() -> None:
    ring1 = cut.items(1)
    row = cut.items(2)
    run = control.Control("gallows_over_row", RULE, measure, SEED, None, __file__)
    print(run.header(sources.banner(list(wheel_source.rings()[1]), list(wheel_source.glyphs(1)))))

    for name, count in (("plant 20 of 20", 20), ("plant 10 of 20", 10), ("plant 5 of 20", 5)):
        planted = Setup(planted_ring(ring1, row, count), row)
        with_dealt_null(run, run.candidate(name, "f57v", planted), planted)

    turned = Setup(planted_ring(ring1, row, 20), row, turned=8)
    with_dealt_null(run, run.candidate("plant, row turned 8", "f57v", turned), turned)

    drawn = Setup(ring1, row)
    with_dealt_null(run, run.manuscript("f57v ring 1", drawn), drawn)
    print(run.report())

    print_every_way(ring1, row)
    print_by_sign(ring1, row)
    print_items(ring1, row)


def measure(setup: Setup, rng: random.Random) -> dict[str, float]:
    hits = [count_hits(setup, turned) for turned in range(len(setup.row))]
    value = hits[setup.turned]
    others = [hit for turned, hit in enumerate(hits) if turned != setup.turned]
    return {
        "value": value,
        "of": len(gallows_items(setup.ring1)),
        "turns mean": common.mean(others),
        "p turns": common.share_at_least(others, value),
        "turns mean of 68": common.mean(hits),
        "p turns of 68": common.share_at_least(hits, value),
        "turn patterns": len(set(turn_pattern(setup, turned) for turned in range(len(setup.row)))),
    }


def with_dealt_null(run: control.Control, row: control.run.Row, setup: Setup) -> None:
    rng = random.Random(SEED)
    dealt = [dataclasses.replace(setup, ring1=deal(setup.ring1, rng)) for _ in range(DEALT_DRAWS)]
    run.null(row, dealt, "value")
    values = [count_hits(one, one.turned) for one in dealt]
    row.values["p dealt"] = common.share_at_least(values, row.values["value"])


def deal(ring1: tuple, rng: random.Random) -> tuple:
    return dealt_items.dealt_rings({1: ring1}, rng, matched=True)[1]


def count_hits(setup: Setup, turned: int) -> int:
    return sum(is_hit(item, setup, turned) for item in gallows_items(setup.ring1))


def turn_pattern(setup: Setup, turned: int) -> tuple[bool, ...]:
    return tuple(is_hit(item, setup, turned) for item in gallows_items(setup.ring1))


def is_hit(item, setup: Setup, turned: int) -> bool:
    count = len(setup.row)
    for unit in item.units:
        if unit.eva not in common.GALLOWS:
            continue

        under = places_under(item, unit, setup.row, setup.under)
        window = {setup.row[(place + step + turned) % count].text for place in under for step in range(-setup.pad, setup.pad + 1)}
        if same_sign(unit.eva, setup.merged) & {same for sign in window for same in same_sign(sign, setup.merged)}:
            return True

    return False


def places_under(item, unit, row: tuple, under: str) -> list[int]:
    """
    The places of the row under a gallows of an item.

    Raises:
        ValueError: An unknown way of looking under.
    """
    if under == "sign":
        return [nearest_place(row, middle(unit.start, unit.end))]

    if under != "item":
        raise ValueError(f"unknown way of looking under an item: {under!r}")

    inside = [k for k, place in enumerate(row) if in_arc(middle(place.start, place.end), item.start, item.end)]
    return inside or [nearest_place(row, middle(item.start, item.end))]


def planted_ring(ring1: tuple, row: tuple, count: int) -> tuple:
    """Ring 1 with every (20 // count)-th gallows item turned so that its first gallows stands over its own sign of the row."""
    with_gallows = [item.place for item in gallows_items(ring1)]
    moved = set(with_gallows[:: len(with_gallows) // count][:count])
    return tuple(over_own_sign(item, row) if item.place in moved else item for item in ring1)


def over_own_sign(item, row: tuple):
    unit = next(unit for unit in item.units if unit.eva in common.GALLOWS)
    at = middle(unit.start, unit.end)
    same = [place for place in row if place.text == unit.eva]
    target = min(same, key=lambda place: distance(at, middle(place.start, place.end)))
    by = (middle(target.start, target.end) - at) % 360
    glyphs = tuple(dataclasses.replace(glyph, start=(glyph.start + by) % 360, end=(glyph.end + by) % 360) for glyph in item.glyphs)
    units = tuple(dataclasses.replace(one, start=(one.start + by) % 360, end=(one.end + by) % 360) for one in item.units)
    return dataclasses.replace(item, glyphs=glyphs, units=units)


def print_every_way(ring1: tuple, row: tuple) -> None:
    print("\nEVERY WAY OF COUNTING on the drawn wheel (descriptive, beside the registered row)")
    print("  under  pad  f/p     hits  | dealt mean  sd    p     | turns 1..67 mean  p     | all 68 turns mean  p     patterns")
    for under in ("sign", "item"):
        for merged in (False, True):
            for pad in PADS:
                setup = Setup(ring1, row, under=under, pad=pad, merged=merged)
                found = measure(setup, random.Random(SEED))
                rng = random.Random(SEED)
                dealt = [count_hits(dataclasses.replace(setup, ring1=deal(ring1, rng)), 0) for _ in range(DEALT_DRAWS)]
                print(
                    f"  {under:5s}  +-{pad}  {'merged' if merged else 'strict'}  {found['value']:2d}/{found['of']}"
                    f" | {common.mean(dealt):5.2f}       {common.spread(dealt):4.2f}  {common.share_at_least(dealt, found['value']):5.3f}"
                    f" | {found['turns mean']:5.2f}             {found['p turns']:5.3f}"
                    f" | {found['turns mean of 68']:5.2f}              {found['p turns of 68']:5.3f}  {found['turn patterns']}"
                )


def print_by_sign(ring1: tuple, row: tuple) -> None:
    print("\nBY SIGN (under the gallows itself, strict): items with the sign, hits at pad 0 / 1 / 2, dealt mean at pad 0 / 1 / 2")
    for signs in (("k",), ("t",), ("f",), ("p",), ("k", "t"), ("f", "p")):
        only = tuple(item for item in gallows_items(ring1) if any(unit.eva in signs for unit in item.units))
        hits = []
        dealt_means = []
        for pad in PADS:
            hits.append(sum(is_hit(restricted(item, signs), Setup(ring1, row, pad=pad), 0) for item in only))
            rng = random.Random(SEED)
            draws = []
            for _ in range(DEALT_DRAWS):
                dealt = deal(ring1, rng)
                draws.append(sum(is_hit(restricted(item, signs), Setup(dealt, row, pad=pad), 0) for item in gallows_items(dealt) if any(unit.eva in signs for unit in item.units)))
            dealt_means.append(common.mean(draws))

        print(f"  {'/'.join(signs):4s} items {len(only):2d}  hits {hits[0]} / {hits[1]} / {hits[2]}   dealt {dealt_means[0]:.2f} / {dealt_means[1]:.2f} / {dealt_means[2]:.2f}")


def restricted(item, signs: tuple[str, ...]):
    """The item with only its gallows of `signs` left as gallows (the others renamed so that they do not count)."""
    units = tuple(unit if unit.eva in signs or unit.eva not in common.GALLOWS else dataclasses.replace(unit, eva=unit.eva.upper()) for unit in item.units)
    return dataclasses.replace(item, units=units)


def print_items(ring1: tuple, row: tuple) -> None:
    print("\nTHE ITEMS: gallows item of ring 1, its gallows at angle, the row under the gallows (+-2 places), the row under the whole item")
    count = len(row)
    for item in gallows_items(ring1):
        for unit in item.units:
            if unit.eva not in common.GALLOWS:
                continue

            at = nearest_place(row, middle(unit.start, unit.end))
            near = " ".join(("[" + short(row[(at + step) % count].text) + "]") if step == 0 else short(row[(at + step) % count].text) for step in range(-2, 3))
            whole = " ".join(short(row[k].text) for k in places_under(item, unit, row, "item"))
            mark = "HIT" if row[at].text == unit.eva else ""
            print(f"  place {item.place:2d}  {item.text:10s} {unit.eva} at {middle(unit.start, unit.end):6.1f}  under the sign: {near:24s} {mark:3s}  under the item: {whole}")


def gallows_items(ring1: tuple) -> list:
    return [item for item in ring1 if gallows_of(item)]


def gallows_of(item) -> list[str]:
    return [unit.eva for unit in item.units if unit.eva in common.GALLOWS]


def same_sign(sign: str, merged: bool) -> set[str]:
    return {"f", "p"} if merged and sign in ("f", "p") else {sign}


def nearest_place(row: tuple, angle: float) -> int:
    return min(range(len(row)), key=lambda k: distance(angle, middle(row[k].start, row[k].end)))


def middle(start: float, end: float) -> float:
    return (start + ((end - start) % 360) / 2) % 360


def in_arc(angle: float, start: float, end: float) -> bool:
    return (angle - start) % 360 <= (end - start) % 360


def distance(left: float, right: float) -> float:
    return abs((left - right + 180) % 360 - 180)


def short(text: str) -> str:
    return text.replace("@", "").replace(";", "")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
