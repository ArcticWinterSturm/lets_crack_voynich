"""
The test that does not read the signs before the lines: is the lower line of a pair the upper
line moved along one alphabet by ANY constant distance?

If two lines are one text read through two settings of the two sign rings, then whatever the
settings are, a unit of the lower line stands a constant distance from the unit of the upper line
(along ring4 when the text is found on ring4, along the row when it is found on the row; the
row repeats every 17 places, so along ring4 the distance counts within a quarter). The scan takes,
for every pair of lines, the best distance, and sums the bits of agreement at that distance over
the pairs. Every reading of the setting from the signs is one entry of this scan.

Systems: row (17 places), row~ (one place of tolerance), cells (ring4 as n cells), bar (with the
start bar), first17 (the first 17 cells), quarter (the cell within its quarter of 9, start bar
counted), quarter~ (one cell of tolerance). Frame: absolute, or relative to the last unit of the
word before in the same line (a setting renewed by every word). Units, tokens, copies as in core.

Stages as in stages.py: design on 'rary' and 'qor' (the scan with the highest excess is frozen),
then the held-out blocks. Null (a): the cells of the lower line dealt anew among its places, the
best distance taken anew in every draw. Null (c): the wheel dealt anew. Null (b) does not apply:
the signs are not read. Correction: the best of all scans, draw by draw.

Planted leaves: every lower line written from the line above it at a random distance, 15 % errors.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> design|heldout real|<plant> ...
"""

from __future__ import annotations

import sys
import json
import time
import numpy
import contextlib
import core
import stages
from dataclasses import dataclass

DRAWS = 1000
WHEEL_DRAWS = 500
INNER_DRAWS = 200
SHOWN = 20
SYSTEMS = ("row", "row~", "cells", "bar", "first17", "quarter", "quarter~")


@dataclass(frozen=True)
class Scan:
    system: str
    tokens: str
    copy: str
    unit: str
    frame: str

    def label(self) -> str:
        return f"{self.system}|{self.tokens}|{self.copy}|{self.unit}|{self.frame}"


PLANTS = {
    "scanplant_row": (Scan("row", "item", "first", "all", "absolute"), 0.15, 31),
    "scanplant_cells": (Scan("cells", "item", "first", "all", "absolute"), 0.15, 32),
    "scanplant_quarter": (Scan("quarter", "item", "any", "all", "absolute"), 0.15, 33),
    "scanplant_first17": (Scan("first17", "item", "first", "all", "absolute"), 0.15, 34),
    "scanplant_relative": (Scan("cells", "item", "first", "all", "relative"), 0.15, 35),
    "scanplant_ends": (Scan("row", "item", "first", "ends", "absolute"), 0.15, 36),
}


def main() -> None:
    stage = sys.argv[1]
    scans = all_scans()
    for name in sys.argv[2:]:
        started = time.time()
        wheel = core.Wheel(core.PACK["row"], core.PACK["ring4"])
        with open(core.HERE / f"{name}_scan_{stage}.txt", "w") as report, contextlib.redirect_stdout(report):
            blocks = leaf_named(name, wheel)
            summary = design(name, wheel, blocks, scans) if stage == "design" else held_out(name, wheel, blocks, scans)
            print(f"seconds: {time.time() - started:.0f}")

        print(f"{name} scan {stage} ({time.time() - started:.0f} s): {summary}", flush=True)


def all_scans() -> list[Scan]:
    return [Scan(system, tokens, copy, unit, frame) for system in SYSTEMS for tokens in core.TOKENS for copy in ("first", "any") for unit in core.UNITS for frame in ("absolute", "relative")]


def leaf_named(name: str, wheel: core.Wheel) -> list[core.Block]:
    blocks = core.leaf()
    if name == "real":
        return blocks

    if name in PLANTS:
        scan, error, seed = PLANTS[name]
        written = planted(wheel, scan, blocks, error, numpy.random.default_rng(seed))
        print(f"planted leaf {name}: {scan.label()}, errors {error}")
    else:
        variant, error, scope, seed = stages.PLANTS[name]
        written = core.planted(core.Engine(wheel), variant, blocks, error, scope, numpy.random.default_rng(seed))
        print(f"planted leaf {name} of the grid: {variant.label()}, errors {error}, scope {scope}")

    for block in written:
        for line in block.lines:
            print(f"  {block.name:>7} {line.sign:>4}  " + " | ".join(" ".join(cell) for cell in line.cells))

    return written


def design(name: str, wheel: core.Wheel, blocks: list[core.Block], scans: list[Scan]) -> str:
    pairs = core.pairs_of(blocks, core.DESIGN)
    real, null = evaluate(wheel, scans, pairs, numpy.random.default_rng(5702), {"design": core.DESIGN})["design"]
    excess, null_excess = core.excesses(real, null)
    best = int(numpy.argmax(excess))
    best_of_draws = null_excess.max(axis=1)
    share = float((best_of_draws >= excess[best] - 1e-9).mean())
    print(f"design pairs: {[(block.name, block.lines[at].sign, block.lines[at + 1].sign) for block, at in pairs]}")
    print(f"scans: {len(scans)}; draws of null (a): {DRAWS}")
    show_top(scans, real, null, excess)
    print(f"\nfrozen: {scans[best].label()}  excess {excess[best]:.2f}")
    print(f"share of draws whose own best of {len(scans)} scans reaches that excess: {share:.4f}")
    print(f"best of scans under the null: median {numpy.median(best_of_draws):.2f}, 95th {numpy.quantile(best_of_draws, 0.95):.2f}, 99th {numpy.quantile(best_of_draws, 0.99):.2f}")
    show_distances(wheel, scans[best], pairs)
    frozen = {"scan": vars(scans[best]), "label": scans[best].label(), "design_excess": float(excess[best]), "design_share_uncorrected": float((null[:, best] >= real[best] - 1e-9).mean()), "design_share_best_of_scans": share, "scans": len(scans)}
    (core.HERE / f"{name}_scan_frozen.json").write_text(json.dumps(frozen, indent=1))
    summary = f"frozen {scans[best].label()} excess {excess[best]:.2f}, best-of-scans share {share:.4f}"
    if name in PLANTS:
        own = scans.index(PLANTS[name][0])
        summary += f"; planted scan excess {excess[own]:.2f} rank {int((excess > excess[own]).sum()) + 1}"

    return summary


def held_out(name: str, wheel: core.Wheel, blocks: list[core.Block], scans: list[Scan]) -> str:
    frozen = json.loads((core.HERE / f"{name}_scan_frozen.json").read_text())
    chosen = Scan(**frozen["scan"])
    at_chosen = scans.index(chosen)
    report = {"leaf": name, "frozen": chosen.label(), "design_excess": frozen["design_excess"], "design_share_best_of_scans": frozen["design_share_best_of_scans"], "scans": len(scans)}
    groups = {"held_out": core.HELD_OUT, "held_out_transcript": core.HELD_OUT_TRANSCRIPT, "held_out_project": core.HELD_OUT_PROJECT}
    scored = evaluate(wheel, scans, core.pairs_of(blocks, core.HELD_OUT), numpy.random.default_rng(6604), groups)
    for group, names in groups.items():
        pairs = core.pairs_of(blocks, names)
        real, null = scored[group]
        excess, null_excess = core.excesses(real, null)
        best_of_draws = null_excess.max(axis=1)
        best = int(numpy.argmax(excess))
        report[group] = {
            "pairs": len(pairs),
            "real": float(real[at_chosen]),
            "null_mean": float(null[:, at_chosen].mean()),
            "null_sd": float(null[:, at_chosen].std()),
            "excess": float(excess[at_chosen]),
            "share_a": float((null[:, at_chosen] >= real[at_chosen] - 1e-9).mean()),
            "share_a_best_of_scans": float((best_of_draws >= excess[at_chosen] - 1e-9).mean()),
            "best_scan": scans[best].label(),
            "best_scan_excess": float(excess[best]),
            "best_scan_share_best_of_scans": float((best_of_draws >= excess[best] - 1e-9).mean()),
            "null_best_of_scans_median": float(numpy.median(best_of_draws)),
            "null_best_of_scans_99th": float(numpy.quantile(best_of_draws, 0.99)),
        }
        print(f"\n{group}: {len(pairs)} pairs")
        print(f"  frozen {chosen.label()}: bits {real[at_chosen]:.1f}, shuffled {null[:, at_chosen].mean():.1f} +- {null[:, at_chosen].std():.1f}, excess {excess[at_chosen]:.2f}")
        print(f"  null (a) share: {report[group]['share_a']:.4f}; corrected by the best of {len(scans)} scans: {report[group]['share_a_best_of_scans']:.4f}")
        print(f"  best scan on these blocks: {scans[best].label()} excess {excess[best]:.2f}; share of draws whose best scan is as high: {report[group]['best_scan_share_best_of_scans']:.4f}")
        print(f"  best of scans under the null: median {numpy.median(best_of_draws):.2f}, 99th {numpy.quantile(best_of_draws, 0.99):.2f}")
        if group == "held_out":
            show_top(scans, real, null, excess)
            show_distances(wheel, chosen, pairs)
            if name in PLANTS:
                own = scans.index(PLANTS[name][0])
                report["planted_scan"] = {"excess": float(excess[own]), "rank": int((excess > excess[own]).sum()) + 1, "share_best_of_scans": float((best_of_draws >= excess[own] - 1e-9).mean())}
                print(f"  the planted scan {scans[own].label()}: excess {excess[own]:.2f}, rank {report['planted_scan']['rank']}, corrected share {report['planted_scan']['share_best_of_scans']:.4f}")

    report["wheel_dealt_anew"] = wheel_dealt_anew(chosen, core.pairs_of(blocks, core.HELD_OUT))
    worst = max(report["held_out"]["share_a_best_of_scans"], report["wheel_dealt_anew"]["share"])
    report["heldout_null_share"] = max(report["held_out"]["share_a"], report["wheel_dealt_anew"]["share"])
    report["corrected_null_share"] = worst
    report["found"] = worst <= 0.01
    print(f"\nworst null share, uncorrected: {report['heldout_null_share']:.4f}; with (a) corrected for the scans: {worst:.4f}; found: {report['found']}")
    (core.HERE / f"{name}_scan_heldout.json").write_text(json.dumps(report, indent=1))
    return f"frozen {chosen.label()} held-out excess {report['held_out']['excess']:.2f}, share (a) {report['held_out']['share_a']:.4f}, corrected {report['held_out']['share_a_best_of_scans']:.4f}, (c) {report['wheel_dealt_anew']['share']:.4f}, found {report['found']}; best scan {report['held_out']['best_scan']} excess {report['held_out']['best_scan_excess']:.2f} share {report['held_out']['best_scan_share_best_of_scans']:.4f}"


def evaluate(wheel: core.Wheel, scans: list[Scan], pairs: list[tuple[core.Block, int]], rng: numpy.random.Generator, groups: dict[str, tuple[str, ...]]) -> dict[str, tuple[numpy.ndarray, numpy.ndarray]]:
    """
    Every scan on the pairs: the sum over pairs of the bits at the best distance, on the leaf and
    in every draw of null (a). All scans see the same draws. The pairs are summed into the groups
    of blocks they belong to.
    """
    orders = core.orders_for(pairs, DRAWS, rng)
    scored = {group: (numpy.zeros(len(scans)), numpy.zeros((DRAWS, len(scans)))) for group in groups}
    for number, scan in enumerate(scans):
        for (block, at), order in zip(pairs, orders):
            support = support_of(wheel, scan, block.lines[at], block.lines[at + 1])
            real = best_distance(support)[1]
            null = shuffled_best(support, order)
            for group, names in groups.items():
                if block.name in names:
                    scored[group][0][number] += real
                    scored[group][1][:, number] += null

    return scored


def support_of(wheel: core.Wheel, scan: Scan, upper: core.Line, lower: core.Line) -> numpy.ndarray:
    """
    Bits of agreement of column c of the upper line with cell j of the lower line at distance d,
    when the cell before j is x. Shape (columns, cells, cells + 1, period).
    """
    period = period_of(wheel, scan)
    columns = min(len(upper.cells), len(lower.cells))
    cells = len(lower.cells)
    support = numpy.zeros((columns, cells, cells + 1, period))
    relative = scan.frame == "relative"
    lasts: list[str | None] = [None] * (cells + 1)
    if relative:
        lasts = [None] + [core.word_tokens(cell[-1], scan.tokens, wheel.word_cells)[-1] for cell in lower.cells]

    above = [standing(wheel, scan, upper.cells[column], core.word_tokens(upper.cells[column - 1][-1], scan.tokens, wheel.word_cells)[-1] if relative and column else None, False) for column in range(columns)]
    for last in dict.fromkeys(lasts):
        places = [place for place, other in enumerate(lasts) if other == last]
        below = [standing(wheel, scan, lower.cells[cell], last, scan.system.endswith("~")) for cell in range(cells)]
        for column in range(columns):
            for cell in range(cells):
                bits = agreements(scan.unit, above[column], below[cell], period)
                if bits is not None:
                    support[column, cell, places] = bits

    return support


def period_of(wheel: core.Wheel, scan: Scan) -> int:
    count = len(wheel.rings[scan.tokens])
    return {"row": core.PLACES, "row~": core.PLACES, "cells": count, "bar": count + 1, "first17": core.PLACES, "quarter": (count + 1) // 4, "quarter~": (count + 1) // 4}[scan.system]


def positions(wheel: core.Wheel, scan: Scan, token: str) -> list[int]:
    key = (id(wheel), scan.system, scan.tokens, scan.copy, token)
    if key in POSITION_CACHE:
        return POSITION_CACHE[key]

    if scan.system.startswith("row"):
        found = [wheel.place_of[token]] if token in wheel.place_of else []
    else:
        found = [at for at, cell in enumerate(wheel.rings[scan.tokens]) if cell.name == token]
        if scan.system == "first17":
            found = [at for at in found if at < core.PLACES]
        elif scan.system == "bar":
            found = [at + 1 for at in found]
        elif scan.system.startswith("quarter"):
            found = list(dict.fromkeys((at + 1) % period_of(wheel, scan) for at in found))

        if scan.copy == "first":
            found = found[:1]

    POSITION_CACHE[key] = found
    return found


def standing(wheel: core.Wheel, scan: Scan, words: tuple[str, ...], last: str | None, widened: bool) -> list[tuple[str, frozenset]]:
    """
    Where the units of one cell stand on the alphabet: absolutely, or counted from the last unit
    of the word before (a word with no usable word before it has no place then).
    """
    period = period_of(wheel, scan)
    relative = scan.frame == "relative"
    found = []
    for role, word, token in core.units_of(words, scan.tokens, scan.unit, wheel.word_cells):
        own = positions(wheel, scan, token)
        if relative:
            before = last if word == 0 else core.word_tokens(words[word - 1], scan.tokens, wheel.word_cells)[-1]
            origins = positions(wheel, scan, before) if before is not None else []
            own = sorted({(place - origin) % period for place in own for origin in origins})

        if widened:
            own = sorted({(place + nudge) % period for place in own for nudge in (-1, 0, 1)})

        found.append((role, frozenset(own)))

    return found


def agreements(unit: str, above: list[tuple[str, frozenset]], below: list[tuple[str, frozenset]], period: int) -> numpy.ndarray | None:
    """
    The bits of agreement of two cells at every distance at once (a vector over the distances):
    for units with a role the sum over the pairs of equal role, for all signs of a word the
    heaviest common subsequence, computed for all distances in one pass.
    """
    if unit != "all":
        found = [weights(first, second, period) for role, first in above for other_role, second in below if role == other_role and first and second]
        return sum(found) if found else None

    first_row = [values for _, values in above if values]
    second_row = [values for _, values in below if values]
    if not first_row or not second_row:
        return None

    previous = [numpy.zeros(period) for _ in range(len(second_row) + 1)]
    for mine in first_row:
        current = [numpy.zeros(period)]
        for at, other in enumerate(second_row):
            current.append(numpy.maximum(numpy.maximum(previous[at] + weights(mine, other, period), previous[at + 1]), current[at]))

        previous = current

    return previous[-1]


def weights(first: frozenset, second: frozenset, period: int) -> numpy.ndarray:
    """
    core.weight of two units for every distance the first may be moved by.
    """
    key = (first, second, period)
    if key not in WEIGHT_CACHE:
        common = numpy.bincount([(there - here) % period for here in first for there in second], minlength=period)
        with numpy.errstate(divide="ignore"):
            WEIGHT_CACHE[key] = numpy.where(common > 0, numpy.maximum(0.0, numpy.log2(period * common / (len(first) * len(second)))), 0.0)

    return WEIGHT_CACHE[key]


def best_distance(support: numpy.ndarray) -> tuple[int, float]:
    columns = support.shape[0]
    total = sum(support[column, column, column] for column in range(columns))
    return int(numpy.argmax(total)), float(numpy.max(total))


def shuffled_best(support: numpy.ndarray, orders: numpy.ndarray) -> numpy.ndarray:
    columns = support.shape[0]
    total = numpy.zeros((orders.shape[0], support.shape[3]))
    for column in range(columns):
        before = orders[:, column - 1] + 1 if column else numpy.zeros(orders.shape[0], dtype=numpy.int64)
        total += support[column, orders[:, column], before]

    return total.max(axis=1)


def wheel_dealt_anew(chosen: Scan, pairs: list[tuple[core.Block, int]]) -> dict:
    """
    Null (c): the marks of ring4 dealt anew among its mark places, its words among its word
    places, and the 17 signs of the row among the 17 places.
    """
    rng = numpy.random.default_rng(6605)
    real = pair_scores(core.Wheel(core.PACK["row"], core.PACK["ring4"]), chosen, pairs, rng)
    draws = []
    for _ in range(WHEEL_DRAWS):
        items = [dict(item) for item in core.PACK["ring4"]]
        for kind in ("mark", "word"):
            places = [at for at, item in enumerate(items) if item["kind"] == kind]
            for place, text in zip(places, rng.permutation([items[at]["text"] for at in places])):
                items[place]["text"] = str(text)

        order = rng.permutation(core.PLACES)
        row = [dict(cell, sign=core.PACK["row"][cell["quarter"] * core.PLACES + int(order[cell["place"]])]["sign"]) for cell in core.PACK["row"]]
        draws.append(pair_scores(core.Wheel(row, items), chosen, pairs, rng))

    bits = numpy.array([value for value, _ in draws])
    excess = numpy.array([value for _, value in draws])
    by_bits = float((bits >= real[0] - 1e-9).mean())
    by_excess = float((excess >= real[1] - 1e-9).mean())
    print(f"\nnull (c) wheel dealt anew, {WHEEL_DRAWS} draws:")
    print(f"  bits at the best distances: real {real[0]:.1f}, draws {bits.mean():.1f} +- {bits.std():.1f}, share at least as high {by_bits:.4f}")
    print(f"  excess over shuffled cells: real {real[1]:.2f}, draws {excess.mean():.2f} +- {excess.std():.2f}, share at least as high {by_excess:.4f}")
    return {"real_bits": real[0], "real_excess": real[1], "bits_mean": float(bits.mean()), "excess_mean": float(excess.mean()), "share_by_bits": by_bits, "share_by_excess": by_excess, "share": max(by_bits, by_excess)}


def pair_scores(wheel: core.Wheel, chosen: Scan, pairs: list[tuple[core.Block, int]], rng: numpy.random.Generator) -> tuple[float, float]:
    real = 0.0
    null = numpy.zeros(INNER_DRAWS)
    for block, at in pairs:
        support = support_of(wheel, chosen, block.lines[at], block.lines[at + 1])
        real += best_distance(support)[1]
        null += shuffled_best(support, core.permutations(support.shape[1], INNER_DRAWS, rng))

    return real, core.excess(real, null)


def planted(wheel: core.Wheel, scan: Scan, blocks: list[core.Block], error: float, rng: numpy.random.Generator) -> list[core.Block]:
    """
    Every lower line written from the line above it: each unit after the start of a word that
    stands on the alphabet is moved by one distance drawn for the pair of lines; 15 % of the
    written units are replaced by a random sign; the start is that of the real word of the lower
    line and a sign that does not stand on the alphabet becomes a filler drawn anew. With the
    unit 'ends' only the first unit after the start and the last unit of the real word are written.
    """
    period = period_of(wheel, scan)
    names_at: dict[int, list[str]] = {}
    alphabet = sorted(wheel.place_of) if scan.system.startswith("row") else sorted({cell.name for cell in wheel.rings[scan.tokens]})
    for name in alphabet:
        if core.embeddable(name):
            for place in positions(wheel, replace_copy(scan), name):
                names_at.setdefault(place, []).append(name)

    usable = sorted(name for names in names_at.values() for name in names)
    written = []
    for block in blocks:
        lines = [block.lines[0]]
        for at in range(1, len(block.lines)):
            real = block.lines[at]
            upper = lines[at - 1]
            if not real.cells or not upper.cells:
                lines.append(real)
                continue

            distance = int(rng.integers(1, period))
            cells: list[tuple[str, ...]] = []
            for column, real_cell in enumerate(real.cells):
                if column >= len(upper.cells):
                    cells.append(real_cell)
                    continue

                cells.append(planted_cell(wheel, scan, upper.cells, cells, column, real_cell, distance, period, names_at, usable, error, rng))

            lines.append(core.Line(real.sign, tuple(cells)))

        written.append(core.Block(block.name, tuple(lines), "planted"))

    return written


def planted_cell(wheel: core.Wheel, scan: Scan, upper: tuple[tuple[str, ...], ...], lower: list[tuple[str, ...]], column: int, real: tuple[str, ...], distance: int, period: int, names_at: dict[int, list[str]], usable: list[str], error: float, rng: numpy.random.Generator) -> tuple[str, ...]:
    def last_place(cells, before: int) -> int | None:
        if before < 0:
            return None

        found = positions(wheel, scan, core.word_tokens(cells[before][-1], scan.tokens, wheel.word_cells)[-1])
        return found[0] if found else None

    relative = scan.frame == "relative"
    origin_upper = last_place(upper, column - 1) if relative else 0
    origin_lower = last_place(lower, column - 1) if relative else 0
    if origin_upper is None or origin_lower is None:
        return real

    def image(token: str) -> str | None:
        found = positions(wheel, scan, token)
        if not found or origin_upper is None or origin_lower is None:
            return None

        target = (int(rng.choice(found)) - origin_upper + distance + origin_lower) % period
        if target not in names_at:
            return None

        return str(rng.choice(usable)) if rng.random() < error else str(rng.choice(names_at[target]))

    if scan.unit == "ends":
        bodies = [list(core.word_tokens(word, scan.tokens, wheel.word_cells)) for word in real]
        targets = {"first": (0, core.start_length(tuple(bodies[0]))), "last": (len(bodies) - 1, len(bodies[-1]) - 1)}
        kept = {role for role, _, _ in core.units_of(real, scan.tokens, "ends", wheel.word_cells)}
        for role, _, token in core.units_of(upper[column], scan.tokens, "ends", wheel.word_cells):
            if role in kept:
                word, place = targets[role]
                bodies[word][place] = image(token) or bodies[word][place]

        return tuple(core.spelled(tokens) for tokens in bodies)

    words = []
    outside = set(usable)
    for at, word in enumerate(upper[column]):
        tokens = core.word_tokens(word, scan.tokens, wheel.word_cells)
        own = core.word_tokens(real[min(at, len(real) - 1)], scan.tokens, wheel.word_cells)
        words.append(core.spelled(list(own[: core.start_length(own)]) + [image(token) or core.filler(outside, rng) for token in tokens[core.start_length(tokens) :]]))

    return tuple(words)


def replace_copy(scan: Scan) -> Scan:
    return Scan(scan.system, scan.tokens, "any", scan.unit, scan.frame)


def show_top(scans: list[Scan], real: numpy.ndarray, null: numpy.ndarray, excess: numpy.ndarray) -> None:
    print(f"\n{'excess':>7} {'bits':>6} {'mean':>6} {'sd':>5} {'share':>7}  scan")
    for number in numpy.argsort(-excess, kind="stable")[:SHOWN]:
        share = float((null[:, number] >= real[number] - 1e-9).mean())
        print(f"{excess[number]:7.2f} {real[number]:6.1f} {null[:, number].mean():6.1f} {null[:, number].std():5.1f} {share:7.4f}  {scans[number].label()}")


def show_distances(wheel: core.Wheel, scan: Scan, pairs: list[tuple[core.Block, int]]) -> None:
    print(f"\nbest distance pair by pair, scan {scan.label()} (period {period_of(wheel, scan)}):")
    for block, at in pairs:
        support = support_of(wheel, scan, block.lines[at], block.lines[at + 1])
        distance, bits = best_distance(support)
        print(f"  {block.name:>7} {block.lines[at].sign:>4}/{block.lines[at + 1].sign:<4} distance {distance:3d}  bits {bits:6.1f}  (all placings of the lower cells, mean at this distance {support[:, :, 0, distance].mean(axis=1).sum():6.1f})")


POSITION_CACHE: dict[tuple, list[int]] = {}
WEIGHT_CACHE: dict[tuple, numpy.ndarray] = {}


if __name__ == "__main__":
    main()
