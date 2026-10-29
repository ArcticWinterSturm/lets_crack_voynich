"""
The battery: every variant of the literal ways (ways.py) on a set of blocks, with three nulls.

Score: agreeing units column by column, summed over all pairs of lines of the blocks.
Null a: the units of the second line of every pair shuffled among its columns.
Null b: the signs of the leaf dealt anew among all its text lines.
Null c: the items of the ring the way reads dealt anew among its places (marks among mark places,
        words among word places); for way R the order of the row dealt anew.
Share = draws that score at least as high as the real leaf.

Run: python3 battery.py design [draws]
     python3 battery.py heldout [draws] [variant ...]
"""

from __future__ import annotations

import sys
import json
import random
from common import all_blocks, DESIGN
from wheel import Wheel, PLACE, ROW_ORDER
from ways import variants, name, decoded, agreements, score

HELD_TRANSCRIPT = ("sals", "dary", "ykeol", "saly")


def chosen(which: str) -> list[dict]:
    blocks = all_blocks()
    if which == "design":
        return [block for block in blocks if block["word"] in DESIGN]
    if which == "heldout":
        return [block for block in blocks if block["word"] not in DESIGN]
    if which == "heldout_transcript":
        return [block for block in blocks if block["word"] in HELD_TRANSCRIPT]
    if which == "heldout_project":
        return [block for block in blocks if block["word"] not in DESIGN and block["word"] not in HELD_TRANSCRIPT]
    return blocks


def null_a(pairs: list[tuple[list, list]], rng: random.Random, variant: dict | None = None) -> float:
    mixed_pairs = []
    for left, right in pairs:
        mixed = right[:]
        rng.shuffle(mixed)
        mixed_pairs.append((left, mixed))
    return score(mixed_pairs, variant or {})


def dealt_signs(rng: random.Random) -> dict:
    keys = [(block["word"], at) for block in all_blocks() for at in range(len(block["lines"]))]
    signs = [block["lines"][at]["sign"] for block in all_blocks() for at in range(len(block["lines"]))]
    rng.shuffle(signs)
    return dict(zip(keys, signs))


def dealt_variant(variant: dict, wheel: Wheel, rng: random.Random) -> tuple[dict, Wheel]:
    if variant["way"] == "R":
        order = list(range(17))
        rng.shuffle(order)
        places = {sign: order[place] for sign, place in PLACE.items()}
        return {**variant, "places": places}, wheel
    ring = "ring3" if variant["way"] == "G" else "ring4"
    return variant, wheel.dealt(rng, (ring,))


def measured(variant: dict, blocks: list[dict], draws: int, seed: int) -> dict:
    wheel = Wheel()
    rng = random.Random(seed)
    pairs = decoded(wheel, variant, blocks)
    agree, usable = agreements(pairs)
    real = score(pairs, variant)
    shares = {}
    means = {}
    scores = [null_a(pairs, rng, variant) for _ in range(draws)]
    shares["a"], means["a"] = sum(value >= real - 1e-9 for value in scores) / draws, sum(scores) / draws
    scores = [score(decoded(wheel, variant, blocks, dealt_signs(rng)), variant) for _ in range(draws)]
    shares["b"], means["b"] = sum(value >= real - 1e-9 for value in scores) / draws, sum(scores) / draws
    scores = []
    for _ in range(draws):
        new_variant, new_wheel = dealt_variant(variant, wheel, rng)
        scores.append(score(decoded(new_wheel, new_variant, blocks), new_variant))
    shares["c"], means["c"] = sum(value >= real - 1e-9 for value in scores) / draws, sum(scores) / draws
    return {"variant": name(variant), "agree": agree, "usable": usable, "score": real, "shares": shares, "means": means}


def main() -> None:
    which = sys.argv[1] if len(sys.argv) > 1 else "design"
    draws = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
    wanted = sys.argv[3:]
    blocks = chosen(which)
    occurrences = ("all",) if "all" in wanted else ("first",)
    wanted = [item for item in wanted if item != "all"]
    listed = [variant for variant in variants(occurrences) if not wanted or name(variant) in wanted]
    print(f"blocks: {[block['word'] for block in blocks]}; {draws} draws per null; {len(listed)} variants")
    print(f"{'variant':24s} agree usable  score   null a (mean)   null b (mean)   null c (mean)   worst share")
    results = []
    for at, variant in enumerate(listed):
        result = measured(variant, blocks, draws, 1000 + at)
        results.append(result)
        shares, means = result["shares"], result["means"]
        worst = max(shares.values())
        print(f"{result['variant']:24s} {result['agree']:5d} {result['usable']:6d} {result['score']:6.1f}   {shares['a']:5.3f} ({means['a']:5.1f})   {shares['b']:5.3f} ({means['b']:5.1f})   {shares['c']:5.3f} ({means['c']:5.1f})   {worst:5.3f}", flush=True)
    half = max(result["usable"] for result in results) / 2
    results.sort(key=lambda result: (result["usable"] < half, max(result["shares"].values()), -result["score"]))
    print(f"\nbest by the worst of the three shares (ways that read fewer than half of the columns, {half:.0f}, go last):")
    for result in results[:8]:
        print(f"  {result['variant']:24s} agree {result['agree']} of {result['usable']}  shares a {result['shares']['a']:.3f} b {result['shares']['b']:.3f} c {result['shares']['c']:.3f}")
    with open(f"battery_{which}_{occurrences[0]}.json", "w") as target:
        json.dump({"blocks": [block["word"] for block in blocks], "draws": draws, "results": results}, target, indent=1)


if __name__ == "__main__":
    main()
