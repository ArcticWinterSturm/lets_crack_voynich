"""
The two stages of the protocol on one leaf, the real one or a planted one.

design:  every variant of the grid on the blocks 'rary' and 'qor'. The 100 variants with the
         highest excess over null (a) are also measured against 100 wheels dealt anew (distance
         of their bits from the dealt wheels, in spreads). The variant whose smaller of the two
         numbers is highest is frozen: its agreement must sit in the columns AND belong to this
         wheel. Nothing outside the two blocks is looked at.
heldout: the frozen variant on the blocks it has not seen, against three nulls:
         (a) the cells of the lower line dealt anew among its places,
         (b) the signs before the lines dealt anew among all lines of the leaf,
         (c) the wheel dealt anew: the marks of ring4 among its mark places, its words among its
             word places, and the 17 signs of the row among the 17 places.
         Correction for the size of the grid: under null (a) every draw is scored by every
         variant, and the share is taken of draws whose BEST variant reaches the excess of the
         frozen one.

Measure: bits of agreement of the two lines of a pair, column by column (core.weight); excess =
(bits - shuffled mean) / sqrt(shuffled variance + 16). Null (b) is read by the excess only: signs
dealt anew give a setting in more pairs, so their plain sum of bits grows with no cipher at all.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> design|heldout real|<plant>
"""

from __future__ import annotations

import sys
import json
import time
import numpy
import contextlib
import core
from core import Variant

DRAWS = 1000
WHEEL_DRAWS = 500
INNER_DRAWS = 300
SHOWN = 25
CANDIDATES = 100
DESIGN_WHEELS = 100
PLANTS = {
    "plant_same_a": (Variant("same-A-S1", "angle", "item", "first", "any", "all", "none"), 0.15, "all", 11),
    "plant_same_a17": (Variant("same-A-S1", "first17", "item", "first", "first", "all", "none"), 0.15, "all", 12),
    "plant_same_b": (Variant("same-B-S1", "cells", "item", "nearest", "any", "all", "none"), 0.15, "all", 13),
    "plant_same_b_first": (Variant("same-B-S1", "angle", "item", "first", "first", "all", "none"), 0.15, "all", 14),
    "plant_thru_b": (Variant("thru-B-S1", "bar", "item", "first", "first", "all", "none"), 0.15, "all", 15),
    "plant_autokey": (Variant("same-A-S1", "angle", "item", "first", "any", "all", "autokey"), 0.15, "all", 16),
    "plant_step": (Variant("thru-A-S2", "cells", "item", "first", "first", "all", "step+"), 0.15, "all", 17),
    "plant_push_row": (Variant("push-row+", "places", "item", "-", "first", "all", "none"), 0.15, "all", 18),
    "plant_ends": (Variant("same-B-S1", "angle", "item", "first", "first", "ends", "none"), 0.15, "ends", 19),
    "plant_thru_ends": (Variant("thru-B-S2", "angle", "item", "nearest", "first", "ends", "none"), 0.15, "ends", 20),
    "plant_step_e40": (Variant("thru-A-S2", "cells", "item", "first", "first", "all", "step+"), 0.40, "all", 21),
    "plant_step_e60": (Variant("thru-A-S2", "cells", "item", "first", "first", "all", "step+"), 0.60, "all", 22),
    "plant_same_b_first_e40": (Variant("same-B-S1", "angle", "item", "first", "first", "all", "none"), 0.40, "all", 23),
    "plant_same_b_first_e60": (Variant("same-B-S1", "angle", "item", "first", "first", "all", "none"), 0.60, "all", 24),
}


def main() -> None:
    stage = sys.argv[1]
    variants = core.all_variants()
    for name in sys.argv[2:]:
        started = time.time()
        engine = core.Engine(core.Wheel(core.PACK["row"], core.PACK["ring4"]))
        with open(core.HERE / f"{name}_{stage}.txt", "w") as report, contextlib.redirect_stdout(report):
            blocks = leaf_named(name, engine)
            summary = design(name, engine, blocks, variants) if stage == "design" else held_out(name, engine, blocks, variants)
            print(f"seconds: {time.time() - started:.0f}")

        print(f"{name} {stage} ({time.time() - started:.0f} s): {summary}", flush=True)


def leaf_named(name: str, engine: core.Engine) -> list[core.Block]:
    if name == "real_project":
        return core.leaf("project")

    blocks = core.leaf()
    if name == "real":
        return blocks

    variant, error, scope, seed = PLANTS[name]
    written = core.planted(engine, variant, blocks, error, scope, numpy.random.default_rng(seed))
    print(f"planted leaf {name}: {variant.label()}, errors {error}, scope {scope}")
    for block in written:
        for line in block.lines:
            print(f"  {block.name:>7} {line.sign:>4}  " + " | ".join(" ".join(cell) for cell in line.cells))

    rng = numpy.random.default_rng(seed)
    for group, names in (("design", core.DESIGN), ("held out", core.HELD_OUT)):
        tables = [engine.table(variant, block, at) for block, at in core.pairs_of(written, names)]
        agreeing = sum(core.real_score(table) for table in tables)
        shuffled = sum(core.shuffled_scores(table, core.permutations(table.shape[1], INNER_DRAWS, rng)) for table in tables)
        best = sum(float(table[:, :, 0].max(axis=1).sum()) for table in tables)
        print(f"  the planted variant on its own leaf, {group}: {agreeing:.1f} bits of agreement (cells dealt anew {numpy.mean(shuffled):.1f} +- {numpy.std(shuffled):.1f}; at most {best:.1f} if every column met its best cell); pairs with a setting: {sum(bool(table.any()) for table in tables)} of {len(tables)}")

    return written


def design(name: str, engine: core.Engine, blocks: list[core.Block], variants: list[Variant]) -> str:
    pairs = core.pairs_of(blocks, core.DESIGN)
    orders = core.orders_for(pairs, DRAWS, numpy.random.default_rng(5701))
    real, null = core.evaluate(engine, variants, pairs, orders)
    excess, null_excess = core.excesses(real, null)
    top = int(numpy.argmax(excess))
    best_of_draws = null_excess.max(axis=1)
    share = float((best_of_draws >= excess[top] - 1e-9).mean())
    print(f"design pairs: {[(block.name, block.lines[at].sign, block.lines[at + 1].sign) for block, at in pairs]}")
    print(f"variants: {len(variants)}; with any agreement possible here: {int((null.max(axis=0) > 0).sum())}; draws of null (a): {DRAWS}")
    show_top(variants, real, null, excess)
    print(f"\nhighest excess: {variants[top].label()}  {excess[top]:.2f}")
    print(f"share of draws whose own best of {len(variants)} variants reaches that excess: {share:.4f}")
    print(f"best of variants under the null: median {numpy.median(best_of_draws):.2f}, 95th {numpy.quantile(best_of_draws, 0.95):.2f}, 99th {numpy.quantile(best_of_draws, 0.99):.2f}")
    show_by_field(variants, excess)
    ranked = [int(number) for number in numpy.argsort(-excess, kind="stable")[:CANDIDATES]]
    distance, dealt = wheel_specificity([variants[number] for number in ranked], pairs)
    both = numpy.minimum(excess[ranked], distance)
    chosen = int(numpy.argmax(both))
    best = ranked[chosen]
    print(f"\nthe {CANDIDATES} variants with the highest excess against {DESIGN_WHEELS} wheels dealt anew; the 15 with the highest smaller number:")
    for place in numpy.argsort(-both, kind="stable")[:15]:
        print(f"  smaller {both[place]:5.2f}  excess {excess[ranked[place]]:5.2f}  from dealt wheels {distance[place]:5.2f} (share of dealt wheels as high {dealt[place]:4.2f})  {variants[ranked[place]].label()}")

    print(f"\nfrozen: {variants[best].label()}  excess {excess[best]:.2f}, distance from dealt wheels {distance[chosen]:.2f}")
    frozen = {"variant": vars(variants[best]), "label": variants[best].label(), "design_excess": float(excess[best]), "design_real": float(real[best]), "design_null_mean": float(null[:, best].mean()), "design_null_sd": float(null[:, best].std()), "design_share_uncorrected": float((null[:, best] >= real[best] - 1e-9).mean()), "design_share_best_of_variants": float((best_of_draws >= excess[best] - 1e-9).mean()), "design_top": variants[top].label(), "design_top_excess": float(excess[top]), "design_top_share_best_of_variants": share, "design_share_dealt_wheels": float(dealt[chosen]), "design_distance_from_dealt_wheels": float(distance[chosen]), "variants": len(variants), "draws": DRAWS}
    (core.HERE / f"{name}_frozen.json").write_text(json.dumps(frozen, indent=1))
    summary = f"frozen {variants[best].label()} excess {excess[best]:.2f}, from dealt wheels {distance[chosen]:.2f}; top excess {excess[top]:.2f} best-of-variants share {share:.4f}"
    if name in PLANTS:
        own = variants.index(PLANTS[name][0])
        rank = int((excess > excess[own]).sum()) + 1
        print(f"the planted variant {variants[own].label()}: excess {excess[own]:.2f}, rank {rank} of {len(variants)}")
        summary += f"; planted variant excess {excess[own]:.2f} rank {rank}"

    return summary


def held_out(name: str, engine: core.Engine, blocks: list[core.Block], variants: list[Variant]) -> str:
    frozen = json.loads((core.HERE / f"{'real' if name == 'real_project' else name}_frozen.json").read_text())
    chosen = Variant(**frozen["variant"])
    at_chosen = variants.index(chosen)
    report = {"leaf": name, "frozen": chosen.label(), "design_excess": frozen["design_excess"], "design_share_best_of_variants": frozen["design_share_best_of_variants"], "variants": len(variants)}
    groups = {"held_out": core.HELD_OUT, "held_out_transcript": core.HELD_OUT_TRANSCRIPT, "held_out_project": core.HELD_OUT_PROJECT}
    scored = evaluate_groups(engine, variants, blocks, groups)
    for group, names in groups.items():
        pairs = core.pairs_of(blocks, names)
        real, null = scored[group]
        excess, null_excess = core.excesses(real, null)
        best_of_draws = null_excess.max(axis=1)
        best = int(numpy.argmax(excess))
        applicable = [f"{block.name} {block.lines[at].sign}/{block.lines[at + 1].sign}" for block, at in pairs if engine.table(chosen, block, at).any()]
        report[group] = {
            "pairs": len(pairs),
            "pairs_with_a_setting": applicable,
            "real": float(real[at_chosen]),
            "null_mean": float(null[:, at_chosen].mean()),
            "null_sd": float(null[:, at_chosen].std()),
            "excess": float(excess[at_chosen]),
            "share_a": float((null[:, at_chosen] >= real[at_chosen] - 1e-9).mean()),
            "share_a_best_of_variants": float((best_of_draws >= excess[at_chosen] - 1e-9).mean()),
            "best_variant": variants[best].label(),
            "best_variant_excess": float(excess[best]),
            "best_variant_share_best_of_variants": float((best_of_draws >= excess[best] - 1e-9).mean()),
            "null_best_of_variants_median": float(numpy.median(best_of_draws)),
            "null_best_of_variants_99th": float(numpy.quantile(best_of_draws, 0.99)),
        }
        print(f"\n{group}: {len(pairs)} pairs, the frozen variant has a setting in {len(applicable)}: {applicable}")
        print(f"  frozen {chosen.label()}: bits {real[at_chosen]:.1f}, shuffled {null[:, at_chosen].mean():.2f} +- {null[:, at_chosen].std():.2f}, excess {excess[at_chosen]:.2f}")
        print(f"  null (a) share: {report[group]['share_a']:.4f}; corrected by the best of {len(variants)} variants: {report[group]['share_a_best_of_variants']:.4f}")
        print(f"  best variant on these blocks: {variants[best].label()} excess {excess[best]:.2f}; share of draws whose best variant is as high: {report[group]['best_variant_share_best_of_variants']:.4f}")
        print(f"  best of variants under the null: median {numpy.median(best_of_draws):.2f}, 99th {numpy.quantile(best_of_draws, 0.99):.2f}")
        if group == "held_out":
            show_top(variants, real, null, excess)
            show_pairs(engine, chosen, pairs)

    pairs = core.pairs_of(blocks, core.HELD_OUT)
    report["signs_dealt_anew"] = signs_dealt_anew(engine, chosen, blocks)
    report["wheel_dealt_anew"] = wheel_dealt_anew(chosen, pairs)
    worst = max(report["held_out"]["share_a_best_of_variants"], report["signs_dealt_anew"]["share"], report["wheel_dealt_anew"]["share"])
    report["heldout_null_share"] = max(report["held_out"]["share_a"], report["signs_dealt_anew"]["share"], report["wheel_dealt_anew"]["share"])
    report["corrected_null_share"] = worst
    report["found"] = worst <= 0.01
    print(f"\nworst of the three null shares, uncorrected: {report['heldout_null_share']:.4f}; with (a) corrected for the grid: {worst:.4f}; found: {report['found']}")
    (core.HERE / f"{name}_heldout.json").write_text(json.dumps(report, indent=1))
    summary = f"frozen {chosen.label()} held-out excess {report['held_out']['excess']:.2f}, share (a) {report['held_out']['share_a']:.4f}, corrected {report['held_out']['share_a_best_of_variants']:.4f}, (b) {report['signs_dealt_anew']['share']:.4f}, (c) {report['wheel_dealt_anew']['share']:.4f}, found {report['found']}; best variant on held-out {report['held_out']['best_variant']} excess {report['held_out']['best_variant_excess']:.2f} share {report['held_out']['best_variant_share_best_of_variants']:.4f}"
    if name in PLANTS:
        own = variants.index(PLANTS[name][0])
        real, null = scored["held_out"]
        excess, null_excess = core.excesses(real, null)
        rank = int((excess > excess[own]).sum()) + 1
        share = float((null_excess.max(axis=1) >= excess[own] - 1e-9).mean())
        print(f"the planted variant {variants[own].label()} on the held-out blocks: excess {excess[own]:.2f}, rank {rank} of {len(variants)}, share of draws whose best variant is as high {share:.4f}")
        summary += f"; planted variant held-out excess {excess[own]:.2f} rank {rank} corrected share {share:.4f}"

    return summary


def evaluate_groups(engine: core.Engine, variants: list[Variant], blocks: list[core.Block], groups: dict[str, tuple[str, ...]]) -> dict[str, tuple[numpy.ndarray, numpy.ndarray]]:
    """
    Every variant on every held-out pair once; the pairs are summed into the groups they belong to.
    """
    pairs = core.pairs_of(blocks, core.HELD_OUT)
    orders = core.orders_for(pairs, DRAWS, numpy.random.default_rng(6601))
    scored = {group: (numpy.zeros(len(variants)), numpy.zeros((DRAWS, len(variants)))) for group in groups}
    for number, variant in enumerate(variants):
        for (block, at), order in zip(pairs, orders):
            scores = engine.table(variant, block, at)
            if not scores.any():
                continue

            real = core.real_score(scores)
            null = core.shuffled_scores(scores, order)
            for group, names in groups.items():
                if block.name in names:
                    scored[group][0][number] += real
                    scored[group][1][:, number] += null

    return scored


def wheel_specificity(candidates: list[Variant], pairs: list[tuple[core.Block, int]]) -> tuple[numpy.ndarray, numpy.ndarray]:
    """
    For every candidate: how far its bits on the wheel as drawn stand above its bits on wheels
    dealt anew (in spreads, with the floor of one exact agreement), and the share of dealt wheels
    that give at least as many bits.
    """
    rng = numpy.random.default_rng(5703)
    real = bits_on(core.Engine(core.Wheel(core.PACK["row"], core.PACK["ring4"])), candidates, pairs)
    draws = numpy.array([bits_on(core.Engine(dealt_wheel(rng)), candidates, pairs) for _ in range(DESIGN_WHEELS)])
    return (real - draws.mean(axis=0)) / numpy.sqrt(draws.var(axis=0) + core.VARIANCE_FLOOR), (draws >= real - 1e-9).mean(axis=0)


def bits_on(engine: core.Engine, candidates: list[Variant], pairs: list[tuple[core.Block, int]]) -> numpy.ndarray:
    return numpy.array([sum(core.real_score(engine.table(variant, block, at)) for block, at in pairs) for variant in candidates])


def dealt_wheel(rng: numpy.random.Generator) -> core.Wheel:
    """
    The wheel dealt anew: the marks of ring4 among its mark places, its words among its word
    places, and the 17 signs of the row among the 17 places (the same in every quarter).
    """
    items = [dict(item) for item in core.PACK["ring4"]]
    for kind in ("mark", "word"):
        places = [at for at, item in enumerate(items) if item["kind"] == kind]
        for place, text in zip(places, rng.permutation([items[at]["text"] for at in places])):
            items[place]["text"] = str(text)

    order = rng.permutation(core.PLACES)
    row = [dict(cell, sign=core.PACK["row"][cell["quarter"] * core.PLACES + int(order[cell["place"]])]["sign"]) for cell in core.PACK["row"]]
    return core.Wheel(row, items)


def signs_dealt_anew(engine: core.Engine, chosen: Variant, blocks: list[core.Block]) -> dict:
    """
    Null (b): the signs of all lines of the leaf dealt anew among the lines.
    """
    rng = numpy.random.default_rng(6602)
    real = leaf_scores(engine, chosen, blocks, rng)
    pool = [line.sign for block in blocks for line in block.lines]
    draws = []
    for _ in range(WHEEL_DRAWS):
        dealt = iter(rng.permutation(pool))
        draws.append(leaf_scores(engine, chosen, [core.Block(block.name, tuple(core.Line(str(next(dealt)), line.cells) for line in block.lines), block.source) for block in blocks], rng))

    found = shares("(b) signs dealt anew among the lines", real, draws)
    return found | {"share": found["share_by_excess"]}


def wheel_dealt_anew(chosen: Variant, pairs: list[tuple[core.Block, int]]) -> dict:
    """
    Null (c): the items of ring4 dealt anew among places of their kind, and the row dealt anew.
    """
    rng = numpy.random.default_rng(6603)
    real = pair_scores(core.Engine(core.Wheel(core.PACK["row"], core.PACK["ring4"])), chosen, pairs, rng)
    draws = [pair_scores(core.Engine(dealt_wheel(rng)), chosen, pairs, rng) for _ in range(WHEEL_DRAWS)]
    return shares("(c) wheel dealt anew", real, draws)


def leaf_scores(engine: core.Engine, chosen: Variant, blocks: list[core.Block], rng: numpy.random.Generator) -> tuple[float, float]:
    return pair_scores(engine, chosen, core.pairs_of(blocks, core.HELD_OUT), rng)


def pair_scores(engine: core.Engine, chosen: Variant, pairs: list[tuple[core.Block, int]], rng: numpy.random.Generator) -> tuple[float, float]:
    """
    The agreements of one variant on the pairs, and their excess over the cells dealt anew.
    """
    real = 0.0
    null = numpy.zeros(INNER_DRAWS)
    for block, at in pairs:
        scores = engine.table(chosen, block, at)
        if not scores.any():
            continue

        real += core.real_score(scores)
        null += core.shuffled_scores(scores, core.permutations(scores.shape[1], INNER_DRAWS, rng))

    return real, core.excess(real, null)


def shares(title: str, real: tuple[float, float], draws: list[tuple[float, float]]) -> dict:
    counts = numpy.array([count for count, _ in draws])
    excess = numpy.array([value for _, value in draws])
    by_count = float((counts >= real[0] - 1e-9).mean())
    by_excess = float((excess >= real[1] - 1e-9).mean())
    print(f"\nnull {title}, {len(draws)} draws:")
    print(f"  bits of agreement: real {real[0]:.1f}, draws {counts.mean():.2f} +- {counts.std():.2f}, share at least as high {by_count:.4f}")
    print(f"  excess over shuffled cells: real {real[1]:.2f}, draws {excess.mean():.2f} +- {excess.std():.2f}, share at least as high {by_excess:.4f}")
    return {"real_count": real[0], "real_excess": real[1], "count_mean": float(counts.mean()), "excess_mean": float(excess.mean()), "share_by_count": by_count, "share_by_excess": by_excess, "share": max(by_count, by_excess)}


def show_top(variants: list[Variant], real: numpy.ndarray, null: numpy.ndarray, excess: numpy.ndarray) -> None:
    print(f"\n{'excess':>7} {'bits':>6} {'mean':>6} {'sd':>5} {'share':>7}  variant")
    for number in numpy.argsort(-excess, kind="stable")[:SHOWN]:
        share = float((null[:, number] >= real[number] - 1e-9).mean())
        print(f"{excess[number]:7.2f} {real[number]:6.1f} {null[:, number].mean():6.1f} {null[:, number].std():5.1f} {share:7.4f}  {variants[number].label()}")


def show_by_field(variants: list[Variant], excess: numpy.ndarray) -> None:
    print("\nbest excess by field:")
    for field in ("reading", "geometry", "tokens", "setting", "copy", "unit", "state"):
        best: dict[str, float] = {}
        for variant, value in zip(variants, excess):
            key = getattr(variant, field)
            best[key] = max(best.get(key, -99.0), float(value))

        print(f"  {field}: " + ", ".join(f"{key} {value:.2f}" for key, value in best.items()))


def show_pairs(engine: core.Engine, chosen: Variant, pairs: list[tuple[core.Block, int]]) -> None:
    print("\nthe frozen variant pair by pair (agreements on the leaf / mean over all placings of the lower cells):")
    for block, at in pairs:
        scores = engine.table(chosen, block, at)
        print(f"  {block.name:>7} {block.lines[at].sign:>4}/{block.lines[at + 1].sign:<4} {core.real_score(scores):6.1f} / {scores[:, :, 0].mean(axis=1).sum():6.1f}" + ("" if scores.any() else "   (no setting or no comparable unit)"))


if __name__ == "__main__":
    main()
