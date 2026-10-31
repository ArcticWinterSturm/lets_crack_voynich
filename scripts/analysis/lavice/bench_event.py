"""
The bench as an event (T2 of the bench readings, Fable, vlna 2 "Lavice: vyklady a testy"; RemoteFox's readings 3 and
4): does the word with a benched high sign mark the moment the wheel was turned ("v tuhle chvili jsem otocil kolo",
3), or a jump to the next quarter or across the centre (4)? Known before: after a benched high sign only signs of the
row follow, the first from the row's ends (I215); transition against position is indistinguishable by the page
(T1b, I216).

Question  Around every word with a high sign (the middle) the pair (word before, word after) in the same line. A
          middle with a bench (bench_neighbours.occurrences: some high sign benched) against a middle with the same
          core and no bench on the same page (core as bench_shape_page.parse registers it: the first high sign with
          the e, ch and sh touching it replaced by the bare sign, qockhy qokchy qokeey -> qoky). Strata = (page,
          core) holding both kinds; only those enter.
Measure   per pair, then bench minus plain (mean over the triples of each kind):
          alike   (a) the two neighbours nearly the same: edit distance 1 or 2 in units of the wheel's alphabet,
                  every reading per occurrence (neighbour_wheel_steps.pair_distance, the measure of I213); beside it
                  repeat (distance 0).
          (b) the angles of the pieces of the two words. Every word is cut into pieces by the atlas of the wheel
              (wheel_atlas: PathTable over every canon reading, the decompositions with the fewest pieces and,
              among them, the least cost, every tie kept); a piece that is not a single letter (no mark, no sign of
              the row, not one unit inside an item) and stands on ring 1, 3 or 4 gives every place with its best
              cost; its angle is the middle of its units' arc from box.sources.wheel.glyphs (measured on the scan).
              A word is a weighted cloud of angles (decompositions alike, pieces alike within one, places alike
              within one piece); a pair is every angle of the one against every angle of the other, weights
              multiplied, the difference folded to 0..180 degrees. Words without such a piece leave the pair out
              of (b).
          same    the pair's weight at a difference under 2 degrees (the same place: no turn);
          step    3 to 16 degrees (one sign or one item further: reading 3, a turn by about 5 degrees; a piece is
                  up to ~15 degrees wide, so a 5 degree turn spreads over this window);
          quarter 75 to 105 degrees (reading 4, the next quarter);
          half    165 to 180 degrees (reading 4, across the centre);
          ring    the weight on another ring (readings 1 / 2: a crossing between rings, any angle).
Null      the bench flag dealt anew among the triples of every stratum (same page, same core), DRAWS draws; null
          mean, sd, excess and z of every value. What is tested is whether the bench, given the core and the page,
          changes the neighbours. The atlas composes anything; a single decomposition (okeey / okey opposite) is one
          point, the decision is the distribution against this null.
Control   box.control, one registration per value, all printed before anything is measured. The plant is a
          machine on the manuscript's own layout and vocabulary, hand by hand: every word of the hand keeps its
          class (benched high sign / plain high sign / no high sign), lines, paragraphs and pages; the machine
          holds a pointer angle theta (uniform at the start of a paragraph) and a ring, and writes in each slot a
          word of that class drawn by its frequency in the hand among the words with a piece whose arc covers theta
          (1 degree margin; another word of the class when none does); 4 % of the words are scribal slips (any
          word of the class, local, the state goes on). After a benched word the machine turns: "turn 5", "turn
          90", "turn 180" (theta + that), "turn any" (theta drawn anew), "ring" (the same theta, another of rings
          1 3 4; only words with a covering piece on that ring), "no turn" (negative). One plant text = the three
          hands each rewritten by the machine, pooled; REPLICATES texts per machine. The plants are measured by
          the same code as the manuscript. Every rule asks its plant to be found and
          "no turn" to stay under |z| 3; the angle windows also ask the other plants to stay under (told apart).
          A window whose plant is not found is below resolution, not "no".
Reading   box.sources, his reading where he read the page, ZL elsewhere; hands 1, 2, 3, paragraph text (layer
          noise), the first SIZE tokens cut at whole lines; the written EVA form for the bench and the core, the
          canon units for distance and atlas. The verdict unit is the three hands pooled (strata stay inside a
          hand): one hand has ~110 to 150 balanced bench triples, too few for any plant. The neighbours are not
          the first or last word of the line (rule "vazba slov", skill voynich). Beside, without a verdict: with
          them (edges in), rs_hook (r and s read both ways), every hand alone.
Merges    nothing in the bench or the core beyond bench_shape_page (an sh next to a bare sign joins its run); k t
          and f p apart; r and s apart (rs_hook beside); in (b) the pieces of ring 2, marks and single letters are
          left out (every sign stands on the wheel five times and more), so are the centre and dairal.
Develop   --develop measures the plants only (no registration, no manuscript): the look the windows were set by.
Changes   30 Oct 2026 (battery, phase 3a): the text from the battery's setting (its transcription, rs_hook beside from
          the same); the angles come from the atlas of the written form in its fixed reading, so the battery leaves the
          analysis out under another alphabet profile; every row, its null and every plant (per plant, replicate and
          hand) from their own stream (box.control streams="row"; before, one stream for the plants and one per
          registration through the rows in their order).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/lavice/bench_event.py > bench_event_run.txt
"""

from __future__ import annotations

import sys
import math
import random
import argparse
import itertools
import numpy as np
from box import result
from box import control
from box import sources
from box.control import streams
from box.wheel.atlas import RINGS
from dataclasses import dataclass
from box.wheel.atlas import PathTable
from functools import cached_property
from box.wheel.atlas import PieceIndex
from box.wheel.atlas import load_wheel
from box.wheel.atlas import word_readings
from analysis.lavice import bench_neighbours as bench
from analysis.lavice import bench_shape_page as shape
from analysis.lavice import neighbour_wheel_steps as steps

COST = "light"
ALPHABET_AWARE = False
NAME = "bench_event"
SEED = 26102031
SIZE = 10000
HANDS = ("1", "2", "3")
DRAWS = 200
REPLICATES = 5
ERRORS = 0.04
MARGIN = 1.0
PATHS = 200
ANGLED_RINGS = ("1", "3", "4")
RING_NUMBERS = (1, 3, 4)
WINDOWS = {"same": (0.0, 2.0), "step": (3.0, 16.0), "quarter": (75.0, 105.0), "half": (165.0, 180.1)}
STATS = ("alike", "repeat", *WINDOWS, "ring")
TURNS = {"turn 5": 5.0, "turn 90": 90.0, "turn 180": 180.0}
PLANTS = ("turn 5", "turn 90", "turn 180", "turn any", "ring", "no turn")
REGISTERED = {
    "alike": ("turn any", "<="),
    "same": ("turn any", "<="),
    "step": ("turn 5", ">="),
    "quarter": ("turn 90", ">="),
    "half": ("turn 180", ">="),
    "ring": ("ring", ">="),
}
TOLD_APART = ("step", "quarter", "half")
PREDICTION = """\
Controller and RemoteFox ask whether the bench is an event (readings 3, 4; 1 / 2 as a ring crossing). Mine, from
I215 / I216 (the bench sits inside the build of the word: after it only row signs follow) and from the plants'
power: no event seen. Per value on the pooled hands:
  alike   z > -3 (the neighbours around a bench are as alike as around the same core without one);
  same    z > -3; quarter z < 3; half z < 3;
  step    K1 fails (the 5 degree plant is found at z ~1.8): below resolution, whatever the manuscript gives;
  ring    K1 fails (the ring plant z ~2.5): below resolution.
Decision table (READING at the end, over the registered words; a value whose control failed does not enter):
  step holds and neither quarter nor half      -> reading 3 (a turn by about one sign)
  quarter or half holds                        -> reading 4 (next quarter / across the centre)
  ring holds and same does not                 -> readings 1 / 2 (another ring, no turn)
  only same or alike holds                     -> an event, its kind not told
  nothing holds                                -> no event seen (for the values whose control passed)"""
CHANGES = """\
Two development looks on the plants only (--develop; the manuscript was not measured before this run):
1. per hand, windows same 0-2.5, step 2.5-12, quarter 78-102, half 168-180 degrees, 2 plants per hand: the
   90 degree plant found at quarter z median 3.0, 180 at half 4.1, 5 degrees at step 0.5; ~90 bench triples per
   hand. Hence the verdict unit is the three hands pooled (and the plant one text of the three hands pooled).
2. the plants' bench-minus-plain histogram of the angle differences (1 degree bins, 4 plants x 3 hands): a 5
   degree turn takes weight from 0-2 degrees and spreads it over 4-16, a 90 degree turn puts it at 75-105. The
   windows moved to same 0-2, step 3-16, quarter 75-105, half 165-180; replicates 2 -> 5. With these, pooled:
   quarter z 6.2 on the 90 degree plant, half 7.3 on 180, same -5.5 on "turn any", step 1.8 on 5 degrees, ring
   2.5 on the ring plant, alike -3.2 [-5.1 -1.2] on 90 and -3.8 [-4.1 -2.6] on "turn any"; alike's plant moved
   from "turn 90" to "turn any" (the question of (a) is a turn of any size)."""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--develop", action="store_true", help="measure the plants only, no registration, no manuscript")
    args = parser.parse_args()
    measure_all(sources.using(), args.develop)


def run(setting: sources.Sources) -> result.Result:
    """The battery: every registered value on the pooled hands (z), the decision table as the verdict."""
    runs, verdicts = measure_all(setting, False)
    numbers = []
    for stat, control_run in runs.items():
        numbers.append(result.Number(f"{stat} z", result.row_value(control_run, "hands pooled", f"{stat} z"), "", f"z, {stat}, ruce spojené"))
        numbers.append(result.Number(f"{stat} plant z", result.row_value(control_run, REGISTERED[stat][0], f"{stat} z"), "", f"z zasazeného textu ({REGISTERED[stat][0]}), {stat}"))
    alike = runs["alike"]
    numbers += [
        result.Number("alike bench", result.row_value(alike, "hands pooled", "alike bench"), "", "podíl skoro stejných sousedů kolem lavice"),
        result.Number("alike plain", result.row_value(alike, "hands pooled", "alike plain"), "", "podíl skoro stejných sousedů kolem holého znaku"),
        result.Number("bench triples", result.row_value(alike, "hands pooled", "bench"), "", "trojic s lavicí"),
    ]
    failed = [stat for stat, v in verdicts.items() if v.failed]
    usable = {v.word for stat, v in verdicts.items() if stat not in failed}
    word = "control failed" if not usable else "holds" if "holds" in usable else "no" if usable == {"no"} else "weak" if "weak" in usable else "undecided"

    def z(stat: str) -> str:
        return result.czech(result.row_value(runs[stat], "hands pooled", f"{stat} z"))

    return result.Result(
        name="bench_event",
        title="Lavice jako událost na kole",
        question="Otočí se kolo kolem slova s lavicí (o znak, o čtvrtinu, přes střed) nebo přejde na jiný prstenec, proti témuž jádru bez lavice na téže stránce?",
        sentence=f"Ruce spojené, lavice minus holý znak proti nule: skok o čtvrtinu z {z('quarter')}, přes střed z {z('half')}, otočení o znak z {z('step')}, otočení vůbec (same) z {z('same')}, jiný prstenec z {z('ring')}, podobnost sousedů z {z('alike')}.",
        numbers=tuple(numbers),
        null=f"příznak lavice rozdaný uvnitř vrstev (stránka, jádro), {DRAWS} losů",
        check=result.Check(len(failed) < len(verdicts), f"každá hodnota má svůj zasazený stroj; kontrola neprošla u {', '.join(failed) or 'žádné'} ze {len(verdicts)} (ty jsou pod rozlišením a do verdiktu nejdou)", tuple(result.Number(f"{stat} control", float(not verdicts[stat].failed), "", f"kontrola {stat} prošla") for stat in verdicts), bounds=tuple(found for stat, registered in runs.items() for found in result.control_bounds(registered, stat, grouped=True))),
        verdict=result.from_control(word),
        facts=("I217",),
        reads="zapsané EVA pro lavici a jádro, úhly z atlasu kola v pevném čtení zapsaného slova (profil abecedy se neuplatní), jednotky abecedy kola pro podobnost sousedů; 10 000 tokenů na ruku (vrstva noise)",
        banner=sources.banner(*(setting.pages(hands=h, layers=("noise",)) for h in HANDS)),
    )


def measure_all(setting: sources.Sources, develop: bool) -> tuple[dict, dict]:
    hands = {f"hand {h}": hand_text(h, setting) for h in HANDS}
    runs = {stat: control.Control(f"{NAME} {stat}", rule_of(stat), measure, SEED + k, None, __file__, alphabet=setting.alphabet, streams="row") for k, stat in enumerate(REGISTERED)}
    first = next(iter(runs.values()))
    if not develop:
        banner = sources.banner(*(raw for raw, _ in hands.values()))
        for k, run in enumerate(runs.values()):
            print(run.header(banner) if k == 0 else "\n" + run.header())
        print(f"\ntokens per hand: {', '.join(f'{name} {sum(len(line) for line in text.lines)}' for name, (_, text) in hands.items())}; null draws {DRAWS}; plants {REPLICATES} per hand")

    angles = Angles()
    vocabs = {name: Vocab.of(text, angles) for name, (_, text) in hands.items()}
    for name, vocab in vocabs.items():
        print(f"{name}: vocabulary {len(vocab.tokens)} types, {vocab.angled_share:.0%} of the tokens with an angled piece", file=sys.stderr)
    plant_rows: dict[str, list[dict]] = {p: [] for p in PLANTS}
    for plant_name in PLANTS:
        for r in range(REPLICATES):
            triples, misses = [], []
            for name, (_, text) in hands.items():
                written, missed = plant(text, vocabs[name], plant_name, first.stream("plant", plant_name, r, name))
                triples.extend(t for t in triples_of(written, angles, False) if not t.edge)
                misses.append(f"{missed:.1%}")
            print(f"  {plant_name} #{r + 1}: no covering word in {' / '.join(misses)} of the slots", file=sys.stderr)
            if develop:
                plant_rows[plant_name].append(measure(triples, random.Random(streams.salted_seed(r))))
                continue
            for run in runs.values():
                run.candidate(plant_name, f"hands pooled #{r + 1}", triples)

    if develop:
        print_development(plant_rows)
        return runs, {}

    found = {name: (triples_of(text, angles, False), triples_of(text, angles, True)) for name, (_, text) in hands.items()}
    pooled = [t for canon, _ in found.values() for t in canon]
    for run in runs.values():
        run.manuscript("hands pooled", [t for t in pooled if not t.edge])
        run.manuscript("hands pooled edges in", pooled, verdict=False)
        run.manuscript("hands pooled rs_hook", [t for _, hook in found.values() for t in hook if not t.edge], verdict=False)
        for name, (canon, hook) in found.items():
            run.manuscript(name, [t for t in canon if not t.edge], verdict=False)
            run.manuscript(f"{name} edges in", canon, verdict=False)
            run.manuscript(f"{name} rs_hook", [t for t in hook if not t.edge], verdict=False)
    print(f"words without a reading of the atlas: {angles.unread}")

    verdicts = {}
    for stat, run in runs.items():
        verdicts[stat] = run.verdict()
        print(run.report(verdicts[stat]))
    print(describe(runs["alike"]))
    print(reading_of(verdicts))
    return runs, verdicts


def hand_text(hand: str, setting: sources.Sources = sources.using()) -> tuple[sources.Text, Text]:
    """The paragraph text of a hand, the first SIZE tokens cut at whole lines, every word in the setting and with rs_hook."""
    canon = setting.pages(hands=hand, layers=("noise",))
    hook = setting.hooked().pages(hands=hand, layers=("noise",))
    lines, pages, paragraphs = [], [], []
    left = SIZE
    for paragraph_id, (page, paragraph, paragraph_hook) in enumerate((p, a, b) for p, q in zip(canon, hook) for a, b in zip(p.paragraphs, q.paragraphs)):
        for line, line_hook in zip(paragraph, paragraph_hook):
            if left <= 0:
                return canon, Text(f"hand {hand}", lines, pages, paragraphs)

            kept = list(zip(line, line_hook))[:left]
            if any(a.written != b.written for a, b in kept):
                raise ValueError(f"hand {hand}: the canon and the rs_hook text differ in {page.name}")
            lines.append([Token(a.written, a.readings(), b.readings()) for a, b in kept])
            pages.append(page.name)
            paragraphs.append(paragraph_id)
            left -= len(line)
    return canon, Text(f"hand {hand}", lines, pages, paragraphs)


def rule_of(stat: str) -> control.Rule:
    plant_name, op = REGISTERED[stat]
    holds = f"{stat} z {op} {'-3' if op == '<=' else '3'}"
    checks = [
        control.Check("K1 plant", plant_name, holds, "at least 0.8"),
        control.Check("K2 no turn", "no turn", f"|{stat} z| >= 3", "at most 0.1"),
    ]
    if stat in TOLD_APART:
        others = tuple(p for p in PLANTS if p not in (plant_name, "no turn"))
        checks.append(control.Check("K3 apart", others, f"{stat} z >= 3", "at most 0.1"))
    return control.Rule(
        holds=holds,
        checks=tuple(checks),
        power=control.Power(effect=f"{stat} excess", sd=f"{stat} sd", reference=plant_name, share=0.5),
        show=(stat, f"{stat} excess", f"{stat} z", "bench", "plain", "strata", "angled"),
        prediction=PREDICTION,
        changes=CHANGES + "\n" + __doc__.split("Changes   ")[1].split("\n\nRun from")[0],
    )


def triples_of(text: Text, angles: Angles, hook: bool) -> list[Triple]:
    """Every (before, middle, after) of a line whose middle has a high sign, in the strata holding both kinds."""
    found = []
    for line, page in zip(text.lines, text.pages):
        for i in range(1, len(line) - 1):
            middle = line[i]
            if "?" in middle.written:
                continue

            parsed = shape.parse(middle.written)
            if parsed is None:
                continue

            before, after = line[i - 1], line[i + 1]
            values = pair_values(before, after, angles, hook)
            found.append(Triple((text.name, page, parsed[3]), middle.benched, i == 1 or i == len(line) - 2, values))
    return found


PAIRS: dict[tuple[str, str, bool], tuple[float, ...]] = {}


def pair_values(before: Token, after: Token, angles: Angles, hook: bool) -> tuple[float, ...]:
    """alike, repeat, the window weights and the weight on another ring of one pair (NaN without angles)."""
    key = (before.written, after.written, hook)
    if key in PAIRS:
        return PAIRS[key]

    d, _ = steps.pair_distance(before.readings_of(hook), after.readings_of(hook))
    a, b = angles.of(before.written, hook), angles.of(after.written, hook)
    if a is None or b is None:
        geometric = (math.nan,) * (len(WINDOWS) + 1)
    else:
        diff = np.abs((b.mid[None, :] - a.mid[:, None] + 180) % 360 - 180)
        weight = a.weight[:, None] * b.weight[None, :]
        windows = tuple(float(weight[(diff >= lo) & (diff < hi)].sum()) for lo, hi in WINDOWS.values())
        geometric = (*windows, float(weight[a.ring[:, None] != b.ring[None, :]].sum()))
    PAIRS[key] = (float(1 <= d <= steps.NEAR), float(d == 0), *geometric)
    return PAIRS[key]


def measure(triples: list[Triple], rng: random.Random) -> dict[str, float]:
    """Bench minus plain of every value over the balanced strata, against the bench flag dealt within the strata."""
    kept = balanced(triples)
    labels = np.array([t.bench for t in kept], dtype=bool)
    values = np.array([t.values for t in kept], dtype=float).reshape(len(kept), len(STATS))
    groups = [np.array(g) for g in strata_of(kept).values()]
    real = contrast(values, labels)
    draws = []
    for _ in range(DRAWS):
        shuffled = labels.copy()
        for g in groups:
            order = list(g)
            rng.shuffle(order)
            shuffled[g] = labels[order]
        draws.append(contrast(values, shuffled))
    draws = np.array(draws)

    out: dict[str, float] = {}
    for k, stat in enumerate(STATS):
        column = draws[:, k]
        finite = column[~np.isnan(column)]
        mean = float(finite.mean()) if len(finite) else math.nan
        sd = float(finite.std(ddof=1)) if len(finite) > 1 else math.nan
        x = float(real[k])
        out.update({stat: x, f"{stat} null": mean, f"{stat} sd": sd, f"{stat} excess": x - mean, f"{stat} z": (x - mean) / sd if sd else math.nan})
    angled = ~np.isnan(values[:, STATS.index("same")])
    out.update({"bench": int(labels.sum()), "plain": int((~labels).sum()), "strata": len(groups), "angled": float(angled.mean()) if len(kept) else math.nan})
    for k, stat in enumerate(("alike", "repeat")):
        out[f"{stat} bench"] = float(values[labels, k].mean()) if labels.any() else math.nan
        out[f"{stat} plain"] = float(values[~labels, k].mean()) if (~labels).any() else math.nan
    return out


def balanced(triples: list[Triple]) -> list[Triple]:
    both = {key for key, group in strata_of(triples).items() if len({triples[k].bench for k in group}) == 2}
    return [t for t in triples if t.stratum in both]


def strata_of(triples: list[Triple]) -> dict[tuple, list[int]]:
    out: dict[tuple, list[int]] = {}
    for k, t in enumerate(triples):
        out.setdefault(t.stratum, []).append(k)
    return out


def contrast(values: np.ndarray, labels: np.ndarray) -> np.ndarray:
    """Mean over the bench rows minus mean over the plain rows, column by column, NaN left out."""
    finite = ~np.isnan(values)
    filled = np.where(finite, values, 0.0)

    def mean(mask: np.ndarray) -> np.ndarray:
        n = (finite & mask[:, None]).sum(axis=0)
        s = (filled * mask[:, None]).sum(axis=0)
        return np.divide(s, n, out=np.full(s.shape, np.nan), where=n > 0)

    return mean(labels) - mean(~labels)


def plant(base: Text, vocab: Vocab, mode: str, rng: random.Random) -> tuple[Text, float]:
    """The base text rewritten by the pointer machine: (text, share of slots with no covering word)."""
    lines = []
    current, theta, ring = None, 0.0, RING_NUMBERS[0]
    misses = slots = 0
    for line, paragraph in zip(base.lines, base.paragraphs):
        if paragraph != current:
            current, theta, ring = paragraph, rng.uniform(0, 360), rng.choice(RING_NUMBERS)
        out = []
        for token in line:
            drawn, missed = vocab.draw(token.kind, theta, ring if mode == "ring" else None, rng)
            out.append(drawn)
            misses += missed
            slots += 1
            if token.kind == "B":
                theta, ring = turned(mode, theta, ring, rng)
        lines.append(out)
    return Text(base.name, lines, base.pages, base.paragraphs), misses / slots if slots else math.nan


def turned(mode: str, theta: float, ring: int, rng: random.Random) -> tuple[float, int]:
    if mode in TURNS:
        return (theta + TURNS[mode]) % 360, ring
    if mode == "turn any":
        return rng.uniform(0, 360), ring
    if mode == "ring":
        return theta, rng.choice([r for r in RING_NUMBERS if r != ring])
    if mode == "no turn":
        return theta, ring
    raise ValueError(f"unknown plant {mode!r}")


def print_development(rows: dict[str, list[dict]]) -> None:
    print("DEVELOPMENT LOOK: plants only, no manuscript, nothing registered; median [min max] over the texts")
    keys = [k for stat in STATS for k in (stat, f"{stat} z")] + ["bench", "plain", "strata", "angled"]
    print(f"  {'plant':10}" + "".join(f"{k:>24}" for k in keys))
    for name, found in rows.items():
        print(f"  {name:10}" + "".join(f"{control.run.cell([r[k] for r in found]):>24}" for k in keys))


def describe(run: control.Control) -> str:
    """The raw shares beside the contrast: neighbours nearly the same / the same around a bench and around a plain sign."""
    out = ["", "=" * 110, "NEIGHBOURS AROUND THE MIDDLE (bench / plain, balanced strata; I213: near neighbouring pairs 0.18 to 0.21)"]
    for row in run.rows:
        if row.kind in ("manuscript", "beside"):
            v = row.values
            out.append(f"  {row.name:28} alike {v['alike bench']:.3f} / {v['alike plain']:.3f}   repeat {v['repeat bench']:.3f} / {v['repeat plain']:.3f}   triples {v['bench']} / {v['plain']} in {v['strata']} strata, angled {v['angled']:.0%}")
    return "\n".join(out)


def reading_of(verdicts: dict[str, control.Verdict]) -> str:
    """The registered decision table over the units' words."""
    out = ["", "=" * 110, "READING (the decision table of the prediction, over the registered verdicts)"]
    failed = [stat for stat, v in verdicts.items() if v.failed]
    if failed:
        out.append(f"  below resolution (control failed): {', '.join(failed)}")
    for unit in sorted({u.unit for v in verdicts.values() for u in v.units}):
        word = {stat: next(u.word for u in v.units if u.unit == unit) for stat, v in verdicts.items()}
        usable = {stat: w for stat, w in word.items() if stat not in failed}
        if usable.get("step") == "holds" and "holds" not in (usable.get("quarter"), usable.get("half")):
            said = "reading 3 (a turn by about one sign)"
        elif "holds" in (usable.get("quarter"), usable.get("half")):
            said = "reading 4 (next quarter or across the centre)"
        elif usable.get("ring") == "holds" and usable.get("same") != "holds":
            said = "readings 1 / 2 (another ring, no turn)"
        elif usable.get("same") == "holds" or usable.get("alike") == "holds":
            said = "an event, its kind not told"
        else:
            said = "no event seen"
        out.append(f"  {unit}: {said}; " + ", ".join(f"{stat} {w}" for stat, w in word.items()))
    return "\n".join(out)


@dataclass(frozen=True)
class Token:
    written: str
    canon: tuple
    hook: tuple

    def readings_of(self, hook: bool) -> tuple:
        return self.hook if hook else self.canon

    @cached_property
    def benched(self) -> bool:
        return any(o.benched for o in bench.occurrences([self.written])[0])

    @cached_property
    def kind(self) -> str:
        """B a benched high sign, H a high sign and no bench, N no high sign."""
        if self.benched:
            return "B"
        return "H" if shape.parse(self.written) is not None else "N"


@dataclass(frozen=True)
class Text:
    name: str
    lines: list[list[Token]]
    pages: list[str]
    paragraphs: list[int]


@dataclass(frozen=True)
class Triple:
    stratum: tuple
    bench: bool
    edge: bool
    values: tuple[float, ...]


@dataclass(frozen=True)
class WordAngles:
    """A word as a weighted cloud of the angles of its pieces (weights sum to 1) and the arcs that give them."""

    mid: np.ndarray
    ring: np.ndarray
    weight: np.ndarray
    arcs: tuple[tuple[float, float, int], ...]


class Angles:
    """The atlas of the wheel with the measured arcs of every unit: the angle cloud of a word, cached."""

    def __init__(self) -> None:
        self.wheel = load_wheel()
        self.index = PieceIndex(self.wheel)
        self.arcs = unit_arcs(self.wheel)
        self.cache: dict[tuple[str, bool], WordAngles | None] = {}
        self.unread = 0

    def of(self, written: str, hook: bool) -> WordAngles | None:
        key = (written, hook)
        if key not in self.cache:
            self.cache[key] = self.compute(written, hook)
        return self.cache[key]

    def compute(self, written: str, hook: bool) -> WordAngles | None:
        try:
            readings = word_readings((written,), rs_hook=hook)
        except ValueError:
            self.unread += 1
            return None

        places = []
        for path in self.best_paths(readings):
            pieces = [tied for tied in (self.angled_places(piece) for piece in path.pieces) if tied]
            for tied in pieces:
                places.extend((p, 1 / len(pieces) / len(tied)) for p in tied)
        if not places:
            return None

        arcs = [self.arc(p) for p, _ in places]
        weight = np.array([w for _, w in places])
        mid = np.array([(start + (end - start) % 360 / 2) % 360 for start, end, _ in arcs])
        return WordAngles(mid, np.array([ring for _, _, ring in arcs]), weight / weight.sum(), tuple(dict.fromkeys(arcs)))

    def best_paths(self, readings: list) -> list:
        """The decompositions with the fewest pieces (fewest missing signs first) and, among them, the least cost."""
        tables = [table for table in (PathTable(r, self.index, False, True) for r in readings) if table.reachable]
        if not tables:
            return []

        least = min(table.least for table in tables)
        paths = [path for table in tables if table.least == least for path in table.paths(least[0], least[1], PATHS)]
        cost = min(path.cost for path in paths)
        return [path for path in paths if path.cost == cost]

    def angled_places(self, piece: tuple) -> list:
        places = self.index.places(piece, False)
        if not places:
            return []

        best = places[0].cost
        return [p for p in places if p.cost == best and not p.letter and p.item.ring in ANGLED_RINGS]

    def arc(self, place) -> tuple[float, float, int]:
        units = self.arcs[(place.item.ring, place.item.number, place.reading)]
        return units[place.start][0], units[place.end - 1][1], int(place.item.ring)


def unit_arcs(wheel) -> dict[tuple[str, int, int], list[tuple[float, float]]]:
    """
    For every reading of every item of rings 1 to 4 in the atlas, the measured arc of each letter's unit.

    Raises:
        ValueError: When the atlas and box.sources.wheel.glyphs disagree on an item or a reading.
    """
    glyph_items = sources.wheel.glyph_rings()
    out = {}
    for item in wheel.items:
        if item.ring not in RINGS:
            continue

        measured = glyph_items[int(item.ring)][item.number - 1]
        if measured.text != item.text:
            raise ValueError(f"ring {item.ring} item {item.number}: atlas {item.text!r}, glyphs {measured.text!r}")
        flat = {}
        for choice in itertools.product(*(unit.readings for unit in measured.units)):
            letters = tuple(letter for alternative in choice for letter in alternative)
            arcs = [(unit.start, unit.end) for unit, alternative in zip(measured.units, choice) for _ in alternative]
            flat.setdefault(letters, arcs)
        for r, (units, _) in enumerate(item.readings):
            if units not in flat:
                raise ValueError(f"ring {item.ring} item {item.number} {item.text!r}: atlas reading {units} not among the measured units")
            out[(item.ring, item.number, r)] = flat[units]
    return out


@dataclass
class Vocab:
    """The words of a hand by class with their frequencies, and per degree the words with a piece covering it."""

    tokens: dict[str, Token]
    kinds: dict[str, tuple[list[str], list[int]]]
    near: dict[tuple[str, int | None, int], tuple[list[str], list[int]]]
    angled_share: float

    @classmethod
    def of(cls, text: Text, angles: Angles) -> Vocab:
        counts: dict[str, int] = {}
        tokens: dict[str, Token] = {}
        for line in text.lines:
            for token in line:
                counts[token.written] = counts.get(token.written, 0) + 1
                tokens.setdefault(token.written, token)
        kinds: dict[str, tuple[list[str], list[int]]] = {}
        near: dict[tuple[str, int | None, int], dict[str, int]] = {}
        angled = 0
        for written, token in tokens.items():
            words, weights = kinds.setdefault(token.kind, ([], []))
            words.append(written)
            weights.append(counts[written])
            found = angles.of(written, False)
            if found is None:
                continue

            angled += counts[written]
            for start, end, ring in found.arcs:
                first = math.floor(start - MARGIN)
                for degree in range(first, first + math.ceil((end - start) % 360 + 2 * MARGIN) + 1):
                    for key in ((token.kind, None, degree % 360), (token.kind, ring, degree % 360)):
                        near.setdefault(key, {})[written] = counts[written]
        frozen = {key: (list(found), list(found.values())) for key, found in near.items()}
        return cls(tokens, kinds, frozen, angled / sum(counts.values()))

    def draw(self, kind: str, theta: float, ring: int | None, rng: random.Random) -> tuple[Token, bool]:
        """A word of the class covering theta (on the ring when given); a slip or no covering word: any of the class."""
        found = self.near.get((kind, ring, int(theta) % 360))
        if rng.random() < ERRORS or not found:
            words, weights = self.kinds[kind]
            return self.tokens[rng.choices(words, weights)[0]], not found

        words, weights = found
        return self.tokens[rng.choices(words, weights)[0]], False


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
