"""
Side check, not part of the claim: the cracker's non-blind observation that the signs of a block name one position.

For a block with signs s1..sk (at least two, not all equal, each on ring4 and on the row) every pair 'si on ring4
under s(i+1) on the row' (the last under the first) gives a set of turns: all copies on ring4 times all four
quarters of the row. Spread = half of the shortest arc that holds one turn of every pair.
"""

from __future__ import annotations

import sys
import random
import core
import attack_mechanism

HALF_CELL = 360 / 68 / 2
FOLD = core.SIGN_FOLD


def turns_of_pair(wheel: core.Wheel, inner: str, outer: str) -> list[float]:
    inner, outer = FOLD.get(inner, inner), FOLD.get(outer, outer)
    below = [item["middle"] for item in wheel.ring4 if item["text"] == inner]
    above = [cell["middle"] for cell in wheel.row if FOLD.get(cell["sign"], cell["sign"]) == outer]
    return sorted({round((one - other) % 360, 2) for one in above for other in below})


def spread(wheel: core.Wheel, signs: tuple[str, ...], cache: dict) -> float | None:
    if signs in cache:
        return cache[signs]

    found = None
    if len(signs) >= 2 and len({FOLD.get(sign, sign) for sign in signs}) > 1:
        candidates = [turns_of_pair(wheel, sign, signs[(at + 1) % len(signs)]) for at, sign in enumerate(signs)]
        if all(candidates):
            found = 360.0
            for turns in candidates:
                for start in turns:
                    reach = max(min((one - start) % 360 for one in other) for other in candidates)
                    found = min(found, reach / 2)
    cache[signs] = found
    return found


def measure(wheel: core.Wheel, blocks: list[tuple[str, ...]], cache: dict, distinct: bool) -> tuple[int, int, float]:
    """
    (blocks at once, blocks that can be tested, mean spread of the tested).
    """
    if distinct:
        blocks = sorted(set(blocks))
    found = [one for one in (spread(wheel, signs, cache) for signs in blocks) if one is not None]
    return sum(one <= HALF_CELL for one in found), len(found), (sum(found) / len(found) if found else 360.0)


def dealt(blocks: list[tuple[str, ...]], usable: set[str], rng: random.Random) -> list[tuple[str, ...]]:
    flat = [sign for block in blocks for sign in block]
    places = [at for at, sign in enumerate(flat) if sign in usable]
    signs = [flat[at] for at in places]
    rng.shuffle(signs)
    for at, sign in zip(places, signs):
        flat[at] = sign
    made, at = [], 0
    for block in blocks:
        made.append(tuple(flat[at : at + len(block)]))
        at += len(block)
    return made


def run(title: str, wheel: core.Wheel, blocks: list[tuple[str, ...]], names: list[str], draws: int, seed: int) -> None:
    cache: dict = {}
    usable = {sign for block in blocks for sign in block if turns_of_pair(wheel, sign, sign)}
    print(f"== {title}")
    for name, signs in zip(names, blocks):
        one = spread(wheel, signs, cache)
        if one is not None:
            sizes = [len(turns_of_pair(wheel, sign, signs[(at + 1) % len(signs)])) for at, sign in enumerate(signs)]
            print(f"   {name:7} {' '.join(signs):8} spread {one:5.2f} {'at once' if one <= HALF_CELL else '       '}  turns to choose from per pair: {sizes}")
    for distinct in (False, True):
        real = measure(wheel, blocks, cache, distinct)
        rng = random.Random(seed)
        at_once = spread_low = both = comparable = 0
        single_hits = single_tests = 0
        for _ in range(draws):
            got = measure(wheel, dealt(blocks, usable, rng), cache, distinct)
            single_hits += got[0]
            single_tests += got[1]
            at_once += got[0] >= real[0]
            if got[1] >= real[1]:
                comparable += 1
                spread_low += got[2] <= real[2] + 1e-9
                both += got[0] == got[1]
        print(f"   {'each different run of signs once' if distinct else 'every block'}: at once {real[0]} of {real[1]}, mean spread {real[2]:.2f}; signs dealt among usable lines: a block is at once in {single_hits / max(1, single_tests):.3f} of cases, at least {real[0]} at once in {at_once / draws:.4f} of deals; of the {comparable} deals with at least {real[1]} testable blocks, mean spread as low in {spread_low / max(1, comparable):.4f}, all at once in {both / max(1, comparable):.4f}")


if __name__ == "__main__":
    draws = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    leaf = core.PACK["leaf_project"]
    names = [block["column_word"] for block in leaf]
    blocks = [tuple(line["sign"] for line in block["lines"]) for block in leaf]
    print("signs of the blocks (project reading):", list(zip(names, blocks)))
    run("measured angles, all fifteen blocks", core.Wheel(), blocks, names, draws, 1)
    written = [tuple(line["sign"] for line in block["lines"] if line["words"]) for block in leaf]
    run("measured angles, only signs that stand before a written line (fary and doly lose their second sign)", core.Wheel(), written, names, draws, 2)
    run("equal cells (bucket geometry), all fifteen blocks", attack_mechanism.bucket_wheel(), blocks, names, draws, 3)
