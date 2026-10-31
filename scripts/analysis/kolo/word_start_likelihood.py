"""
Which ring generates the starts of words best: a pointer landing on its items at random.

Question  RemoteFox (26 Oct 2026): the start of every word comes from ring 1 (`ok` begins 5 of ring 1's items of 3 or
          more glyphs, 1 of ring 3's, none of ring 4's). word_start_ring took whether a ring offers a start at all
          and so could not see density; this takes density: a pointer lands on an item of the ring uniformly, and
          the word's start is what the item begins with.
Measure   for every word of a hand (canon readings with every alternative; words under 2 units out; q as a sign =
          dropped, or as a piece = kept): start = its first two units. P(start | source) = (the number of the
          source's items whose first two units read as one of the word's readings + ALPHA) / (the number of items
          + ALPHA x the number of distinct starts in the hand). bits(source) = mean log2 P over the words. value =
          mean over words of log2 P(ring 1) - max(log2 P(ring 3), log2 P(ring 4)): bits per word for ring 1 over
          the better of the other rings. Beside (the controller's addition): the stretches of ring 1 between the
          beaks as sole sources, U3 (from the beak at 195.5 degrees) and U2 (from 332.4): bits(U3) - bits(ring 1)
          and bits(U2) - bits(ring 1), the pointer held near `qokar`.
Null      the items dealt between rings 1, 3, 4 at random, the counts held (DRAWS deals; the stretches stay what
          they are): z of value; beside, every item's "start" taken from inside it at a random offset.
Control   plant: hand 2 with PLANT_SHARE of its words given the start of a random item of ring 1 (q kept as it
          was); its value above the dealt rings with z >= 3.
Prediction (written before the run) the plant as the control says. value near 0 in every hand (|z| < 2): ring 1
          offers `ok` five times, but ring 3 offers `daiin`, `ke`, `che` and ring 4 `ot`, `dar`, `she` with five
          items, so per item ring 4 is as dense in the book's starts as ring 1; the inside-items null will sit at
          the same place. The stretches: U3 under ring 1 (it has `ok` twice but loses `ot`, `so`, `sa`, `d`
          starts), U2 near ring 1.
Changes   30 Oct 2026 (battery, phase 3a): the text from the battery's setting (transcription and alphabet), every row,
          its null and the plant from their own stream (box.control streams="row"; before, one stream through the
          rows in their order).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/word_start_likelihood.py > word_start_likelihood_run.txt
"""

from __future__ import annotations

import sys
import math
import random
import argparse
import statistics

from box import result
from box import control
from box import sources
from box.sources import wheel

from analysis.kolo import word_start_ring as wsr

COST = "heavy"
SEED = 2610
DRAWS = 200
ALPHA = 0.5
RINGS = (1, 3, 4)
STRETCHES = {"U3": (195.5, 308.25), "U2": (332.35, 195.5)}
HOLDS = "z >= 3"
RULE = control.Rule(
    holds=HOLDS,
    checks=(control.Check("plant above the dealt rings", "plant", HOLDS, "every"),),
    power=control.Power(effect="excess", sd="null sd", reference="plant", share=0.25),
    show=("bits 1", "bits 3", "bits 4", "bits U3", "bits U2", "value", "null mean", "null sd", "excess", "z"),
    prediction=__doc__.split("Prediction (written before the run) ")[1].split("\nChanges")[0],
    changes=__doc__.split("Changes   ")[1].split("\n\nRun from")[0],
)

Sources = dict[str, list[frozenset[str]]]


def main() -> None:
    measure_all(sources.using(), parse_args().draws)


def run(setting: sources.Sources) -> result.Result:
    """The battery: per hand the bits of ring 1, 3, 4 and the value with its z (q as a sign: the verdict; as a piece), the plant."""
    control_run, verdict, banner = measure_all(setting, DRAWS)
    numbers = []
    for label, short in (("q as a sign", "sign"), ("q as a piece", "piece")):
        words = "`q` jako značka" if short == "sign" else "`q` jako kus"
        for hand in wsr.HANDS:
            row = f"{label} | hand {hand}"
            numbers += [result.Number(f"bits {ring} {short} {hand}", result.row_value(control_run, row, f"bits {ring}"), "bitu na slovo", f"prstenec {ring}, {words}, ruka {hand}") for ring in RINGS]
            numbers += [
                result.Number(f"value {short} {hand}", result.row_value(control_run, row, "value"), "bitu na slovo", f"prstenec 1 nad lepším z 3 a 4, {words}, ruka {hand}"),
                result.Number(f"z {short} {hand}", result.row_value(control_run, row, "z"), "", f"z, {words}, ruka {hand}"),
            ]
    values = " / ".join(result.czech(result.row_value(control_run, f"q as a sign | hand {h}", "value")) for h in wsr.HANDS)
    zs = " / ".join(result.czech(result.row_value(control_run, f"q as a sign | hand {h}", "z")) for h in wsr.HANDS)
    bits = "; ".join(f"ruka {h} " + " / ".join(result.czech(result.row_value(control_run, f"q as a sign | hand {h}", f"bits {ring}")) for ring in RINGS) for h in wsr.HANDS)
    plant_z = result.row_value(control_run, "plant", "z")
    passed = result.control_passed(verdict)
    return result.Result(
        name="word_start_likelihood",
        title="Který prstenec nejlíp rodí začátky slov",
        question="Když ukazatel padá na položky prstence náhodně, vysvětlí prstenec 1 začátky slov (první dvě jednotky) lépe než prstence 3 a 4?",
        sentence=f"Prstenec 1 nad lepším z prstenců 3 a 4 o {values} bitu na slovo (ruce 1 / 2 / 3, `q` jako značka; z {zs} proti prstencům rozdaným náhodně); bity na slovo prstenců 1 / 3 / 4: {bits}.",
        numbers=tuple(numbers),
        null=f"položky rozdané mezi prstence 1, 3, 4 při stejných počtech ({DRAWS} losů)",
        check=result.Check(passed, f"ruka 2 s 30 % slov se začátkem položky prstence 1 má vyjít se z ≥ 3 (z {result.czech(plant_z)})" + (", prošla." if passed else ", neprošla."), (result.Number("plant z", plant_z, "", "z zasazeného textu"),), bounds=result.control_bounds(control_run)),
        verdict=result.from_control(verdict.word),
        reads="jednotky abecedy kola se všemi čteními (prvních 64 čtení začátku), text odstavců po rukou; kolo f57v jeho čtením",
        banner=banner,
    )


def measure_all(setting: sources.Sources, draws: int) -> tuple[control.Control, control.Verdict, str]:
    hands = {hand: setting.pages(hands=hand) for hand in wsr.HANDS}
    run = control.Control("word_start_likelihood", RULE, measure, SEED, None, __file__, alphabet=setting.alphabet, streams="row")
    banner = sources.banner(*(text.provenance for text in hands.values()))
    print(run.header(banner))
    items = {ring: [item for item in wheel.glyphs(ring) if len(item.units) >= wsr.START] for ring in RINGS}
    stretches = {name: [item for item in items[1] if in_stretch(item, lo, hi)] for name, (lo, hi) in STRETCHES.items()}
    fixed = {name: [wsr.item_starts([item], 0) for item in found] for name, found in stretches.items()}
    real = ring_sources(items) | fixed
    print(describe(hands, items, stretches))

    words = {hand: [wsr.word_units(word) for word in text.words() if len(word.units) >= wsr.START + 1 or (len(word.units) == wsr.START and word.units[0][0] != ("q",))] for hand, text in hands.items()}
    types = {hand: len({min(wsr.head(word, True)) for word in found}) for hand, found in words.items()}
    plant = [wsr.head(word, True) for word in wsr.plant_words(words["2"], items[1], run.stream("plant"))]
    row = run.candidate("plant", "hand 2, 30 % starts of ring 1", (plant, real, types["2"]))
    null_rng = run.stream("dealt", row.name)
    run.null(row, ((plant, ring_sources(dealt(items, null_rng)) | fixed, types["2"]) for _ in range(draws)), "value")
    for hand, found in words.items():
        for label, drop in (("q as a sign", True), ("q as a piece", False)):
            heads = [wsr.head(word, drop) for word in found]
            row = run.manuscript(f"{label} | hand {hand}", (heads, real, types[hand]))
            null_rng = run.stream("dealt", row.name)
            run.null(row, ((heads, ring_sources(dealt(items, null_rng)) | fixed, types[hand]) for _ in range(draws)), "value")
            row = run.manuscript(f"{label}, starts from inside the items | hand {hand}", (heads, real, types[hand]), verdict=False)
            null_rng = run.stream("inside", row.name)
            run.null(row, ((heads, inside_starts(items, null_rng) | fixed, types[hand]) for _ in range(draws)), "value")
            for name in STRETCHES:
                row = run.manuscript(f"{label}, {name} over ring 1 | hand {hand}", (heads, real, types[hand]), verdict=False)
                null_rng = run.stream("dealt", row.name)
                run.null(row, ((heads, ring_sources(dealt(items, null_rng)) | fixed, types[hand]) for _ in range(draws)), f"{name} over 1")
        print(f"  hand {hand} measured", file=sys.stderr, flush=True)
    verdict = run.verdict()
    print(run.report(verdict))
    return run, verdict, banner


def measure(data, rng) -> dict[str, float]:
    """bits per word of every source and the value (ring 1 over the better of 3 and 4); data = (heads, sources, types)."""
    heads, found, types = data
    bits = {name: [log_p(head, starts, types) for head in heads] for name, starts in found.items()}
    out = {f"bits {name}": statistics.fmean(xs) for name, xs in bits.items()}
    out["value"] = statistics.fmean(a - max(b, c) for a, b, c in zip(bits["1"], bits["3"], bits["4"]))
    for name in STRETCHES:
        out[f"{name} over 1"] = out[f"bits {name}"] - out["bits 1"]
    return out


def log_p(head: frozenset[str], starts: list[frozenset[str]], types: int) -> float:
    count = sum(bool(head & item) for item in starts)
    return math.log2((count + ALPHA) / (len(starts) + ALPHA * types))


def ring_sources(items: dict[int, list[wheel.GlyphItem]]) -> Sources:
    return {str(ring): [wsr.item_starts([item], 0) for item in found] for ring, found in items.items()}


def dealt(items: dict[int, list[wheel.GlyphItem]], rng: random.Random) -> dict[int, list[wheel.GlyphItem]]:
    pool = [item for ring in RINGS for item in items[ring]]
    rng.shuffle(pool)
    out = {}
    at = 0
    for ring in RINGS:
        out[ring] = pool[at : at + len(items[ring])]
        at += len(items[ring])
    return out


def in_stretch(item: wheel.GlyphItem, lo: float, hi: float) -> bool:
    """The item lies inside the arc from lo to hi, clockwise."""
    width = (hi - lo) % 360
    a = (item.start - lo) % 360
    b = (item.end - lo) % 360
    return a <= width and b <= width and a <= b


def inside_starts(items: dict[int, list[wheel.GlyphItem]], rng: random.Random) -> Sources:
    """Every item's "start" taken from inside it at a random offset, the rings kept."""
    out: Sources = {}
    for ring in RINGS:
        found = []
        for item in items[ring]:
            offsets = range(1, len(item.units) - wsr.START + 1)
            found.append(frozenset(wsr.unit_readings(item.units[rng.choice(offsets) :][: wsr.START])) if offsets else frozenset())
        out[str(ring)] = found
    return out


def describe(hands: dict[str, sources.Text], items: dict[int, list[wheel.GlyphItem]], stretches: dict[str, list[wheel.GlyphItem]]) -> str:
    lines = [f"start = the first {wsr.START} units; smoothing alpha {ALPHA} per start type of the hand; items of >= {wsr.START} units: " + ", ".join(f"ring {ring} {len(items[ring])}" for ring in RINGS)]
    for name, found in stretches.items():
        lines.append(f"  {name} ({STRETCHES[name][0]} to {STRETCHES[name][1]} degrees): {len(found)} items of ring 1: " + " ".join(item.text for item in found))
    for hand, text in hands.items():
        lines.append(f"  hand {hand}: {len(text.words())} words")
    lines.append(f"plant: hand 2 with {wsr.PLANT_SHARE:.0%} of its words given the start of a random item of ring 1; seed {SEED}")
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--draws", type=int, default=DRAWS)
    return parser.parse_args()


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
