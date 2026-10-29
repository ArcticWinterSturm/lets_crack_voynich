"""
The whole protocol of cracker 'kusy' on one leaf: design on blocks rary and qor, choice of one variant, the frozen
variant and all the others on the held-out blocks, with nulls (a), (b), (c) and the count of variants.

Run: python3 run_pipeline.py real [design|heldout|frozen NAME]
     python3 run_pipeline.py planted ERROR SEED [design|heldout|frozen NAME]
The leaf 'planted' is written by kusy_engine.planted_leaf on the real wheel with the given share of errors.

Choice   The variant with the smallest share of null (a) on the design blocks; ties go to the order of the list
         (the variant named beforehand, SA:back:D1, stands first).
Counted  Every variant of the lists SA, NAT, MS (design and held-out) and DL (held-out only).
"""

from __future__ import annotations

import sys
import time
import random
import kusy_engine as ke
from collections import Counter

DRAWS = 1000
MS_DRAWS = 500
FROZEN_DRAWS = 20000
SEED = 66


def main() -> None:
    args = sys.argv[1:]
    rng = random.Random(SEED)
    wheel = ke.Wheel()
    leaf = ke.real_leaf()
    if args[0] == "planted":
        error, seed = float(args[1]), int(args[2])
        leaf, told = ke.planted_leaf(leaf, wheel, random.Random(seed), error)
        print(f"PLANTED leaf: error {error}, seed {seed}; words not read back by the cutter {told['not read back']} of {told['written']}")
        print("   back disc:  " + " ".join(map(str, told["discs"]["back"])))
        print("   front disc: " + " ".join(map(str, told["discs"]["front0"])))
        print("   secret places of signs that are not on the row: " + str(told["secret"]))
        for name, _, lines in leaf:
            for sign, cells in lines:
                print(f"   {name:<7} {sign:<4} " + " ".join(cell for cell in cells if cell is not None))
        args = args[3:]
    else:
        print("REAL leaf: lines f66r.50-62 from the transcript of RemoteFox, the other blocks from the project reading")
        args = args[1:]
    step = args[0] if args else "design"
    describe(leaf, wheel)
    if step == "design":
        design(leaf, wheel, rng)
    elif step == "heldout":
        heldout(leaf, wheel, rng)
    elif step == "frozen":
        frozen(leaf, wheel, rng, args[1])
    elif step == "auto":
        chosen, _ = design(leaf, wheel, rng)
        frozen(leaf, wheel, rng, chosen)


def describe(leaf: ke.Leaf, wheel: ke.Wheel) -> None:
    print("\nblocks and shifts (None: a sign is not on the ring)")
    for name, design, lines in leaf:
        for i in range(len(lines)):
            for j in range(i + 1, len(lines)):
                columns = sum(a is not None and b is not None for a, b in zip(lines[i][1], lines[j][1]))
                shifts = "  ".join(f"{d} {wheel.shift(d, lines[i][0], lines[j][0])}" for d in ke.DISTANCES[1:])
                print(f"   {name:<7}{' design' if design else '       '} {lines[i][0]:>4} > {lines[j][0]:<4} columns {columns:>2}   {shifts}")


def all_names() -> list[str]:
    names = ke.cheap_names() + [f"MS:{unit}:{distance}" for unit in ke.MS_UNITS for distance in ke.MS_DISTANCES]
    names.remove(ke.PRIMARY)
    return [ke.PRIMARY] + names


def ms_scores(pairs: list[tuple], wheel: ke.Wheel, rng: random.Random) -> dict[str, float]:
    return {f"MS:{unit}:{distance}": ke.placed(ke.constraints(pairs, wheel, unit, distance), ke.MODULUS[distance], rng, ke.MS_RESTARTS)[0] for unit in ke.MS_UNITS for distance in ke.MS_DISTANCES}


def design(leaf: ke.Leaf, wheel: ke.Wheel, rng: random.Random, draws: int = DRAWS, ms_draws: int = MS_DRAWS, quiet: bool = False) -> tuple[str, dict]:
    began = time.time()
    part = [block for block in leaf if block[1]]
    pairs = ke.pairs_of(part)
    real = ke.cheap(pairs, wheel, False) | ms_scores(pairs, wheel, rng)
    nulls = {"a": [], "b": [], "c": []}
    for at in range(draws):
        with_ms = at < ms_draws
        for kind in "abc":
            dealt_pairs = ke.pairs_of(ke.shuffled(part, rng, True)) if kind == "a" else ke.pairs_of(ke.signs_dealt(part, rng, True)) if kind == "b" else pairs
            dealt_wheel = wheel.dealt(rng) if kind == "c" else wheel
            row = ke.cheap(dealt_pairs, dealt_wheel, False)
            if with_ms:
                row |= ms_scores(dealt_pairs, dealt_wheel, rng)
            nulls[kind].append(row)
    table = shares(real, nulls)
    chosen = min(all_names(), key=lambda name: (table[name]["a"], all_names().index(name)))
    if not quiet:
        print(f"\nDESIGN (blocks rary, qor): {len(pairs)} columns of pairs of lines; {draws} draws of every null ({ms_draws} for MS); {time.time() - began:.0f} s")
        show(table)
        print(f"\nvariants counted on the design blocks: {len(all_names())}")
        print(f"CHOSEN on the design blocks: {chosen}  (share a {table[chosen]['a']:.3f}, b {table[chosen]['b']:.3f}, c {table[chosen]['c']:.3f})")
    return chosen, table[chosen]


def heldout(leaf: ke.Leaf, wheel: ke.Wheel, rng: random.Random) -> None:
    began = time.time()
    pairs = ke.pairs_of(leaf)
    real = ke.cheap(pairs, wheel, True) | ms_scores(pairs, wheel, rng)
    learned = {}
    for unit in ke.MS_UNITS:
        for distance in ke.MS_DISTANCES:
            size = ke.MODULUS[distance]
            hits, told, places = ke.learned_hits(ke.constraints(pairs, wheel, unit, distance, True), ke.constraints(pairs, wheel, unit, distance, False), size, rng)
            learned[(unit, distance)] = places
            real[f"DL:{unit}:{distance}"] = hits
            print(f"   DL:{unit}:{distance}: best placings of the design {len(places)}; held-out columns predicted {told}, right {hits}")
    nulls = {"a": [], "b": [], "c": []}
    for at in range(DRAWS):
        with_ms = at < MS_DRAWS
        for kind in "abc":
            dealt_pairs = ke.pairs_of(ke.shuffled(leaf, rng, False)) if kind == "a" else ke.pairs_of(ke.signs_dealt(leaf, rng, False)) if kind == "b" else pairs
            dealt_wheel = wheel.dealt(rng) if kind == "c" else wheel
            row = ke.cheap(dealt_pairs, dealt_wheel, True)
            if with_ms:
                row |= ms_scores(dealt_pairs, dealt_wheel, rng)
                for (unit, distance), places in learned.items():
                    size = ke.MODULUS[distance]
                    outside = ke.constraints(dealt_pairs, dealt_wheel, unit, distance, False)
                    if kind == "c":
                        row[f"DL:{unit}:{distance}"] = ke.learned_hits(ke.constraints(dealt_pairs, dealt_wheel, unit, distance, True), outside, size, rng)[0]
                    else:
                        row[f"DL:{unit}:{distance}"] = ke.told_by(places, outside, size)[0]
            nulls[kind].append(row)
        if at % 100 == 99:
            print(f"   ... {at + 1} draws, {time.time() - began:.0f} s", file=sys.stderr, flush=True)
    names = all_names() + [f"DL:{unit}:{distance}" for unit in ke.MS_UNITS for distance in ke.MS_DISTANCES]
    print(f"\nHELD-OUT (design blocks kept as known text): {sum(not row[0] for row in pairs)} held-out columns of pairs of lines; {DRAWS} draws of every null ({MS_DRAWS} for MS and DL); {time.time() - began:.0f} s")
    table = shares(real, nulls, names)
    show(table, names)
    print(f"\nvariants counted on the held-out blocks: {len(names)}")
    for kind in "abc":
        best_of_variants(real, nulls[kind], names, kind)


def frozen(leaf: ke.Leaf, wheel: ke.Wheel, rng: random.Random, name: str, draws: int | None = None, quiet: bool = False) -> dict:
    began = time.time()
    pairs = ke.pairs_of(leaf)
    kind_of, unit, distance = name.split(":")
    draws = draws or (FROZEN_DRAWS if kind_of != "MS" else 2000)

    def score(dealt_pairs: list[tuple], dealt_wheel: ke.Wheel) -> float:
        if kind_of == "SA":
            return ke.same_shift(dealt_pairs, dealt_wheel, unit, distance, None) - ke.same_shift(dealt_pairs, dealt_wheel, unit, distance, True)
        if kind_of == "MS":
            return ke.placed(ke.constraints(dealt_pairs, dealt_wheel, unit, distance), ke.MODULUS[distance], rng, ke.MS_RESTARTS)[0]
        return ke.cheap(dealt_pairs, dealt_wheel, True)[name]

    real = score(pairs, wheel)
    result = {"score": real}
    if not quiet:
        print(f"\nFROZEN variant {name} on the held-out blocks: score {real}; {draws} draws of every null")
    for kind, title in (("a", "cells of the later lines shuffled among the columns"), ("b", "signs dealt anew among the held-out lines"), ("c", "signs of the row and marks of ring 4 dealt anew among their places")):
        found = []
        for _ in range(draws):
            dealt_pairs = ke.pairs_of(ke.shuffled(leaf, rng, False)) if kind == "a" else ke.pairs_of(ke.signs_dealt(leaf, rng, False)) if kind == "b" else pairs
            found.append(score(dealt_pairs, wheel.dealt(rng) if kind == "c" else wheel))
        over = sum(f >= real for f in found)
        seen = Counter(found)
        result[kind] = over / draws
        result[kind + " mean"] = sum(found) / draws
        if distance == "D0" and kind != "a":
            result[kind] = None
        if not quiet:
            print(f"   null ({kind}) {title}: mean {sum(found) / draws:.2f}, largest {max(found)}, at least as high as the leaf in {over} of {draws} = {over / draws:.5f}   [{', '.join(f'{v}: {n}' for v, n in sorted(seen.items())[:12])}]")
    if not quiet:
        print(f"   {time.time() - began:.0f} s")
    return result


def shares(real: dict[str, float], nulls: dict[str, list[dict]], names: list[str] | None = None) -> dict[str, dict]:
    table = {}
    for name in names or all_names():
        row = {"real": real[name]}
        for kind in "abc":
            found = [draw[name] for draw in nulls[kind] if name in draw]
            row[kind] = sum(f >= real[name] for f in found) / len(found)
            row[kind + " mean"] = sum(found) / len(found)
        table[name] = row
    return table


def show(table: dict[str, dict], names: list[str] | None = None) -> None:
    print(f"   {'variant':<22}{'leaf':>6}{'mean a':>9}{'share a':>9}{'mean b':>9}{'share b':>9}{'mean c':>9}{'share c':>9}")
    for name in names or all_names():
        row = table[name]
        free = name.endswith(":D0")
        told = "".join(f"{row[k + ' mean']:>9.2f}{row[k]:>9.3f}" if not (free and k != "a") else f"{'':>9}{'n/a':>9}" for k in "abc")
        print(f"   {name:<22}{row['real']:>6.0f}{told}")


def best_of_variants(real: dict[str, float], draws: list[dict], names: list[str], kind: str) -> None:
    """
    The largest distance from the mean of the null, in spreads, over all variants: the leaf against every draw.
    """
    usable = [name for name in names if all(name in draw for draw in draws[: min(len(draws), MS_DRAWS)]) and not (kind != "a" and name.endswith(":D0"))]
    part = draws[: MS_DRAWS]
    spread = {}
    for name in usable:
        found = [draw[name] for draw in part]
        mean = sum(found) / len(found)
        deviation = (sum((f - mean) ** 2 for f in found) / len(found)) ** 0.5
        spread[name] = (mean, deviation)
    height = lambda row: max(((row[name] - spread[name][0]) / spread[name][1], name) for name in usable if spread[name][1] > 0)
    top, top_name = height(real)
    over = sum(height(draw)[0] >= top for draw in part)
    print(f"   best of {len(usable)} variants against null ({kind}): the leaf stands highest in {top_name} ({top:.2f} spreads); a draw has a variant at least as high in {over} of {len(part)} = {over / len(part):.3f}")


if __name__ == "__main__":
    main()
