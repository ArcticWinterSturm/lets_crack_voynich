"""
A gate: is it worth building the whole flow "a plain letter = a step along ring 1"? Do the starts of consecutive
words of a line of f66r stand on items of ring 1 of the wheel of f57v that are neighbours more often than on a wheel
with the same items elsewhere?

Question  RemoteFox, 25 Nov 2026 (the wheel agent's chat): the scribe may copy `qo` or `qok` out of `qokar` several
          times because he does not jump over ring 1 at random. The wheel agent's reading of it (not his): the scribe
          walks ring 1 item by item and the plain letter is the step.
Measure   order_common.py: per word the set of items of ring 1 that start as the word does (main: at least 2 units
          in common, words with no item skipped); per pair of consecutive words of a line the smallest step between
          the two sets; the value is the share of steps of 1 or 2 among the steps of at least 1. Steps of 0 are
          counted apart.
Nulls     by the same code: N1 the wheel dealt matched (box.wheel.dealt_items), N2 the items of ring 1 in a random
          order, N3 the words dealt within the line. The verdict stands on N1 and N2 only.
Control   box.control, registered before the manuscript is measured. Planted texts of the shape of f66r: P1 a finger
          walking ring 1 by -2 to +2 items per word (must be found), P2 the finger jumping at random (must not be),
          and a walk at a half, a third and a fifth of the words (how weak a walk the measure still sees).
Text      f66r from the paper transcript (box.sources.f66r.lines("paper"), the lines of text only), and beside it
          the paragraph text of f80r, f85r1, f85r2, f58r, f49v as box.sources gives them (the source of each page is
          printed).
Merged    nothing (order_common.py).

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-25_poradi/order_walk.py > results/2026-11-25_ring1_word_order/walk_run.txt
"""

from __future__ import annotations

import random
import hashlib
import argparse
import collections
from pathlib import Path

import numpy as np

import order_common as order
from box import control
from box import sources
from box.sources import f66r

RING = 1
MAIN = ("min2", "skip")
OTHER_PAGES = ("f80r", "f85r1", "f85r2", "f58r", "f49v")
SHOWN_IF_HOLDS = ("f66r.50", "f66r.51", "f66r.52", "f66r.53", "f66r.54", "f66r.55")
SHOWN_IF_NOT = ("f66r.54", "f66r.55")
HOLDS = "p max <= 0.01"
P1 = "P1 walk"
P2 = "P2 jumps"
WEAKER = {"P3 walk at a half": 1 / 2, "P3 walk at a third": 1 / 3, "P3 walk at a fifth": 1 / 5}
NULLS: dict[tuple[int, str], np.ndarray] = {}
LINE_DRAWS = 200


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--draws", type=int, default=500, help="wheels per null N1 and N2")
    parser.add_argument("--plants", type=int, default=20, help="planted texts of each kind")
    parser.add_argument("--only-plants", action="store_true", help="the probe of power: nothing of the manuscript")
    args = parser.parse_args()

    paper = f66r.lines("paper")
    page = order.manuscript_text("f66r", paper)
    others = {name: sources.page(name) for name in OTHER_PAGES}
    rule = control.Rule(
        holds=HOLDS,
        checks=(
            control.Check("walk found", P1, HOLDS, "at least 0.9"),
            control.Check("jumps not found", P2, HOLDS, "at most 0.1"),
        ),
        power=None,
        show=("value", "moved", "zero", "N1 mean", "p N1", "N2 mean", "p N2", "N3 mean", "p N3", "forward", "backward"),
        prediction=(
            "p max is the larger of the tail p against N1 (ring 1 dealt matched) and N2 (its items in a random"
            " order). P1 (every word a step of -2 to +2 items) holds in at least 0.9 of the plants, P2 (jumps) in at"
            " most 0.1; the walks at a half, a third and a fifth of the words are shown without a check: they say"
            " how weak a walk is still seen. The gate, in words: YES when f66r holds (value above both nulls, p max"
            " <= 0.01) and at least two of the other pages have their value above the means of both nulls; WEAK"
            " when f66r holds and the other pages do not follow; NO when f66r does not hold and the control passed"
            " (a NO reaches only as weak a walk as the plants show is seen); UNDECIDED when the control fails."
            " Expected: NO. Most words of f66r start with `qok`, `ok`, `ch`, `sh`, `ot`, `d`; the items of ring 1"
            " that start so are few and scattered, so most pairs share an item (a step of 0) or stand far apart."
        ),
        changes=(
            "nothing of the manuscript was measured by this code before. A probe with --only-plants ran first (P1"
            " found in 20 of 20, P2 in 0 of 20, the walk at a half in 18, at a third in 6, at a fifth in 3 of 20);"
            " after it only the printed lines of the gate were extended to name every weaker walk"
        ),
    )
    run = control.Control("ring1_word_order f66r", rule, measure, seed=1125, script=__file__, streams="row")
    print(sources.banner(paper[0][0], *others.values(), list(sources.wheel.glyphs(RING))))
    print(run.header(f"family module: order_common.py sha256 {sha(order.__file__)}"))
    print(
        f"main variant: ring {RING}, sets {MAIN[0]}, gaps {MAIN[1]}; N1 and N2 {args.draws} wheels each, N3 {LINE_DRAWS} draws"
    )

    for ring in (1, 3):
        NULLS[ring, "N1"] = order.dealt_places(ring, args.draws, 1125)
        NULLS[ring, "N2"] = order.shuffled_places(ring, args.draws, 1125)

    shape = tuple(len(line) for line in page.lines)
    kinds = {P1: 1.0, P2: 0.0, **WEAKER}
    plants = {
        kind: [order.planted(f"{kind} {k}", shape, walk, run.stream(kind, k)) for k in range(args.plants)]
        for kind, walk in kinds.items()
    }
    for kind, texts in plants.items():
        rows = [run.candidate(kind, text.name, text) for text in texts]
        found = sum(row.values["p max"] <= 0.01 for row in rows)
        print(
            f"  {kind}: found in {found} of {len(rows)}; value {span([row.values['value'] for row in rows])}, N1 mean {span([row.values['N1 mean'] for row in rows])}",
            flush=True,
        )
    if args.only_plants:
        print(run.report())
        return

    row = run.manuscript("f66r", page)
    print(f"  f66r: {brief(row.values)}")
    beside = {}
    for name, text in others.items():
        lines = [[word for word in line if word.kind == "P"] for line in text.lines()]
        beside[name] = run.manuscript(name, order.manuscript_text(name, lines), verdict=False)
        print(f"  {name} ({reading_of(text)}): {brief(beside[name].values)}")
    verdict = run.verdict()
    print(run.report(verdict))
    print(gate(run, row.values, {name: found.values for name, found in beside.items()}, verdict))

    show_axes(page)
    show_steps(page, plants[P1][0])
    held = row.values["p max"] <= 0.01
    show_lines(page, SHOWN_IF_HOLDS if held else SHOWN_IF_NOT)
    show_lines(plants[P1][0], plants[P1][0].loci[:2])


def measure(text: order.Text, rng: random.Random, ring: int = RING, rule: str = MAIN[0], gaps: str = MAIN[1]) -> dict:
    walk = order.walk_of(text, order.items_of(ring), rule, gaps)
    steps = order.steps_of(walk.pairs, order.drawn_places(ring))
    value = float(order.near_share(steps)[0])
    n1 = order.against(value, order.near_share(order.steps_of(walk.pairs, NULLS[ring, "N1"])))
    n2 = order.against(value, order.near_share(order.steps_of(walk.pairs, NULLS[ring, "N2"])))
    n3 = order.against(value, order.line_shuffled_values(walk.sets, gaps, order.drawn_places(ring), LINE_DRAWS, rng))
    near = steps[0][(np.abs(steps[0]) >= 1) & (np.abs(steps[0]) <= order.NEAR)]
    return {
        "value": value,
        "moved": float((steps[0] != 0).sum()),
        "zero": float((steps[0] == 0).sum()),
        "words with an item": float(sum(bool(found) for line in walk.sets for found in line)),
        "N1 mean": n1[0],
        "N1 sd": n1[1],
        "p N1": n1[2],
        "N2 mean": n2[0],
        "N2 sd": n2[1],
        "p N2": n2[2],
        "p max": max(n1[2], n2[2]),
        "excess": value - max(n1[0], n2[0]),
        "N3 mean": n3[0],
        "N3 sd": n3[1],
        "p N3": n3[2],
        "forward": float((near > 0).sum()),
        "backward": float((near < 0).sum()),
    }


def gate(run: control.Control, page: dict, beside: dict[str, dict], verdict) -> str:
    following = [
        name
        for name, values in beside.items()
        if values["value"] > values["N1 mean"] and values["value"] > values["N2 mean"]
    ]
    lines = [
        f"other pages with the value above the means of both nulls: {len(following)} of {len(beside)} ({', '.join(following) or 'none'})"
    ]
    for kind in (P1, *WEAKER):
        found = [row.values["p max"] <= 0.01 for row in run.rows if row.name == kind]
        lines.append(f"{kind} is found in {sum(found)} of {len(found)} plants")
    if verdict.word == "control failed":
        word = "UNDECIDED (the control failed)"
    elif page["p max"] <= 0.01:
        word = "YES" if len(following) >= 2 else "WEAK (f66r holds, the other pages do not follow)"
    else:
        word = "NO (as far as the plants above are found)"
    return "\n".join([*lines, f"GATE: {word}"])


def show_axes(page: order.Text) -> None:
    print("\nAXES on f66r (beside the main variant, no verdict): value, pairs moved / at 0, the nulls as mean (p)")
    rng = random.Random(1125)
    for ring in (1, 3):
        for rule in order.RULES if ring == 1 else (MAIN[0],):
            for gaps in order.GAPS if ring == 1 else (MAIN[1],):
                found = measure(page, rng, ring, rule, gaps)
                print(
                    f"  ring {ring} {rule:7s} {gaps:5s}: {found['value']:.3f}  moved {found['moved']:.0f} zero {found['zero']:.0f}"
                    f"  N1 {found['N1 mean']:.3f} (p {found['p N1']:.3f})  N2 {found['N2 mean']:.3f} (p {found['p N2']:.3f})"
                    f"  N3 {found['N3 mean']:.3f} (p {found['p N3']:.3f})  forward {found['forward']:.0f} backward {found['backward']:.0f}"
                )


def show_steps(page: order.Text, plant: order.Text) -> None:
    print("\nSTEPS, main variant: pairs per signed step (+ along the order of reading); N1 and N2 the mean per wheel")
    print("  step        " + "".join(f"{step:>+8d}" if step else f"{step:>8d}" for step in range(-3, 4)) + "   beyond")
    for text in (page, plant):
        walk = order.walk_of(text, order.items_of(RING), *MAIN)
        for label, places in (
            (text.name, order.drawn_places(RING)),
            ("  on N1", NULLS[RING, "N1"]),
            ("  on N2", NULLS[RING, "N2"]),
        ):
            steps = order.steps_of(walk.pairs, places)
            counts = [(steps == step).sum() / len(steps) for step in range(-3, 4)]
            beyond = (np.abs(steps) > 3).sum() / len(steps)
            print(f"  {label:12s}" + "".join(f"{count:8.1f}" for count in counts) + f"{beyond:9.1f}")


def show_lines(text: order.Text, loci: tuple[str, ...]) -> None:
    items = order.items_of(RING)
    print(
        f"\nLINES of {text.name}: word -> the items of ring {RING} it may start from (place:item) -> step from the word before"
    )
    for locus in loci:
        at = text.loci.index(locus)
        print(f"  {locus}")
        before: tuple[int, ...] = ()
        for written, word in zip(text.written[at], text.lines[at]):
            found = order.item_set(word, items, MAIN[0])
            if not found:
                print(f"    {written:12s} -> no item")
                continue
            step = ""
            if before:
                step = f"{int(order.steps_of(((before, found),), order.drawn_places(RING))[0, 0]):+d}"
            named = " ".join(f"{place}:{''.join(items[place])}" for place in found)
            print(f"    {written:12s} -> {named:44s} -> {step or 'start'}")
            before = found


def brief(values: dict) -> str:
    return (
        f"value {values['value']:.3f} ({values['moved']:.0f} pairs moved, {values['zero']:.0f} at 0);"
        f" N1 {values['N1 mean']:.3f} +- {values['N1 sd']:.3f} p {values['p N1']:.3f};"
        f" N2 {values['N2 mean']:.3f} +- {values['N2 sd']:.3f} p {values['p N2']:.3f};"
        f" N3 {values['N3 mean']:.3f} p {values['p N3']:.3f}; forward {values['forward']:.0f} backward {values['backward']:.0f}"
    )


def span(xs: list[float]) -> str:
    counts = collections.Counter(round(x, 3) for x in xs)
    return f"{min(counts):.3f} to {max(counts):.3f}"


def reading_of(text) -> str:
    return "/".join(sorted({word.source.reading for line in text.lines() for word in line}))


def sha(path: str) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


if __name__ == "__main__":
    main()
