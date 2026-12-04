"""
Does the sequence of adjustments have the structure of a text? Hypothesis "carrier stem and adjustment": the stem of
a word is the carrier and the message sits in the adjustment (prefix, runs of `e`, ending). stem_edit_capacity found
the adjustment free of its surroundings; free is not carrying, a memoryless choice gives the same. This asks whether
the chain of adjustments along a line, the stems thrown away, knows the adjustments before it.

Measure   chain_common.window_gains: held-out bits per symbol that the adjustments 1, 2 and 3 words back take off a
          base that knows the stem, the place in the line, the seam and the stem one back. Main value: `window 3` on
          the chain S1 = (runs of e, ending), lines that are not the first of a paragraph, all words.
Nulls     the same code on the text with a  the adjustments dealt among the words of the same stem within the page,
          b  within the line, s  as a but only among words of the same place and seam (DRAWS times); p = (1 +
          nulls at or over the value) / (1 + draws).
Control   box.control, registered before the manuscript is measured. Planted texts on the words and stems of a hand
          (chain_common.planted): `message` (Latin as ternary digits of e x ending, a letter over three words,
          stateless), `memoryless`, `environment` and `previous` (the adjustment from place and seam,
          edit_common.planted); beside `reduced` (a class of the letter per word), also thinned.
Verdict   written before, per unit (B hand 2, B hand 3), from the range of `window 3` of the 20 `message` texts of
          the hand: NOT A STATELESS MESSAGE IN ORDER when the unit is under the range and p a and p b are both over
          0.05; ORDER LIKE THE PLANTED TEXT when it is in the range; UNDECIDED otherwise, and always when the
          control failed (then the range cannot be told from the nulls and says nothing).
Parts     plants-1 .. plants-5, manuscript (--unit), beside (--unit); every part prints the same registration and
          keeps its rows in rows_<part>.json, read by later parts only under the same registration.
Merged    as chain_common.

Run from data/ (see README of the result for every part):
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_retez OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part plants-1 > results/2026-12-04_edit_sequence/plants_1_run.txt
"""

from __future__ import annotations

import math
import random
import argparse
import statistics
import collections
from pathlib import Path
from dataclasses import dataclass

import numpy as np

import edit_common as edit
import chain_common as chains
import edit_capacity as capacity
from box import control
from box import sources

SEED = 120402
ROWS_DIR = "results/2026-12-04_edit_sequence"
MAIN = "window 3"
KEYS = ("window 1", "window 2", "window 3", "beyond 3")
DRAWS = 200
PLANT_DRAWS = 100
PLANTS = 20
SEEN = "window 3 p a <= 0.01"
LIKE_NULL = 0.05
MATCHED_SETS = 30
MATCHED_DRAWS = 20
HANDS = {"B hand 2": ("B", "2"), "B hand 3": ("B", "3")}
BESIDE = {"A hand 1": ("A", "1"), "B hands 2 and 3": ("B", "23")}
UNITS = (*HANDS, *BESIDE, "f66r")
MESSAGE_ROW = {"B hand 2": "message", "B hand 3": "message hand 3"}
PARTS = ("plants-1", "plants-2", "plants-3", "plants-4", "plants-5", "manuscript", "beside")
PLANT_ROWS = tuple(f"rows_{part}.json" for part in PARTS[:5])
LINES = ("other lines", "first lines", "all lines")


@dataclass(frozen=True)
class Case:
    """
    A chain of a text to measure.

    lines: one of LINES; shape: `chain` (the words of the line in order), `runs`, `across`; keep: only these words
    make the chain; nulls: of `a`, `b`, `s`, `c`; reference: the range (low, high) of the main value of the planted
    message.
    """

    words: chains.Words
    chain: str = chains.MAIN_CHAIN
    lines: str = "other lines"
    shape: str = "chain"
    keep: np.ndarray | None = None
    nulls: tuple[str, ...] = ("a", "b")
    draws: int = DRAWS
    reference: tuple[float, float] | None = None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--part", choices=PARTS, required=True)
    parser.add_argument("--unit", choices=UNITS, default="B hand 2", help="the unit of --part manuscript / beside")
    parser.add_argument("--rows-dir", default=ROWS_DIR, help="where the rows of the parts are kept")
    args = parser.parse_args()

    texts = {
        name: sources.pages(language=language, hands=hands) for name, (language, hands) in {**HANDS, **BESIDE}.items()
    }
    texts["f66r"] = sources.page("f66r")
    latin = sources.corpora.texts("latin")[:PLANTS]
    run = control.Control("edit_sequence", registered_rule(), measure, seed=SEED, script=__file__, streams="row")
    print(sources.banner(*texts.values(), *(text.source for text in latin)))
    print(
        run.header(
            f"family modules: chain_common.py sha256 {capacity.sha(chains.__file__)}, edit_common.py sha256"
            f" {capacity.sha(edit.__file__)}"
        )
    )
    own = args.part if args.part.startswith("plants") else f"{args.part}_{args.unit.replace(' ', '_')}"
    print(f"\nPART {own}")

    rows_dir = Path(args.rows_dir)
    earlier = PLANT_ROWS[: PARTS.index(args.part)] if args.part.startswith("plants") else PLANT_ROWS
    for name in earlier:
        run.rows.extend(capacity.kept_rows(rows_dir / name, run.sha))
    if args.part == "manuscript":
        for other in HANDS:
            path = rows_dir / f"rows_manuscript_{other.replace(' ', '_')}.json"
            if other != args.unit and path.exists():
                run.rows.extend(capacity.kept_rows(path, run.sha))
    known = len(run.rows)

    if args.part.startswith("plants"):
        plants_part(run, args.part, texts, latin)
    else:
        unit_part(run, args.unit, texts[args.unit], verdict=args.part == "manuscript")

    capacity.keep_rows(rows_dir / f"rows_{own}.json", run.sha, run.rows[known:])
    verdict = run.verdict()
    print(run.report(verdict))
    print(gate(run, verdict))


def registered_rule() -> control.Rule:
    return control.Rule(
        holds="in range >= 1",
        checks=(
            control.Check("message seen", ("message",), SEEN, "at least 0.9"),
            control.Check("memoryless silent", ("memoryless",), SEEN, "at most 0.1"),
            control.Check("surroundings silent", ("environment", "previous"), "window 3 p s <= 0.01", "at most 0.1"),
        ),
        power=None,
        show=(
            "symbols",
            "base",
            "window 1",
            "window 2",
            "window 3",
            "window 3 mean a",
            "window 3 p a",
            "window 3 p b",
            "beyond 3",
        ),
        prediction=(
            "window w = held-out bits per symbol that the adjustments 1..w words back in the line take off a base"
            " that knows the stem of the word, its place in the line, the seam (last unit of the word before) and"
            " the stem one back (chain_common.py). Registered: windows 1, 2 and 3 on S1 = (runs of e, ending),"
            " lines other than the first of a paragraph, all words; main value window 3. Nulls by the same code:"
            " a = adjustments dealt among words of the same stem within the page, b = within the line, s = as a"
            " but only among words of the same place in the line and the same seam before (shown beside for the"
            " manuscript; the check of texts made from place and seam stands on it); p = (1 +"
            " nulls >= value) / (1 + draws), 200 draws for the manuscript, 100 for planted texts. The cheaper"
            " explanation to be excluded first: the scribe picks the run of e and the ending without memory."
            " Planted main message: Latin as ternary digits of e x ending without state, a letter over three"
            " words, in order, 5 % local slips, on the words and stems of the hand. Verdict per unit (B hand 2, B"
            " hand 3) from the range [min, max] of window 3 of the 20 planted messages of that hand: NOT A"
            " STATELESS MESSAGE IN ORDER when the unit is under the range and p a > 0.05 and p b > 0.05; ORDER"
            " LIKE THE PLANTED TEXT when in the range; UNDECIDED otherwise. A word only with the control passed:"
            " the planted message over null a at p <= 0.01 in 18 of 20 texts, memoryless texts over null a and"
            " texts made from place and seam over null s in at most 1 of 10. Beside, no verdict: the same with p of the first brief ("
            "'has order' when window 3 is over nulls a and b at p < 0.01 in both hands; 'memoryless' when p >"
            " 0.1), chains S2 to S5, first lines, words with the stem of an item of the wheel against random sets"
            " of stems of the same frequencies, runs of words of one stem, the step over the line break against"
            " the lines of the page dealt (null c), A, f66r. beyond 3 = window 3 minus what 'the same symbol as"
            " k back' alone gives: repetition (I394) is known and is not a text. Expected before the run: the"
            " stream of ternary digits of Latin has 0.009 to 0.014 bits between two digits at any lag (measured"
            " on the plain text, no manuscript), so the stateless digit message is expected to be nearly"
            " invisible in order and the control check 'message seen' to FAIL; then the verdict is UNDECIDED by"
            " construction and what remains is the comparison of the manuscript with nulls a and b and with the"
            " planted class-per-word message (`reduced`, 0.124 bits at lag 1 in the plain stream)."
        ),
        changes=(
            "built on planted texts only; no order of the manuscript was measured by this code before (only the"
            " counts of symbols per unit and the stem inventories the plants are drawn from). Looks at planted"
            " texts on B hand 2 changed the tool three times: the smoothing of the tables went from 1 to 20 and"
            " the sweeps from 3 to 2 (a class-per-word message stood at z 6 over null a, then at 18); one table"
            " [place and seam][symbol] shared by all stems was added to the base after texts made from place and"
            " seam stood at z 15 to 69 over null a; they still stood at 11 to 70, tables by the shape of the stem"
            " helped little (seam 0.073 to 0.062 bits) and were taken out again, and null s (what place and seam"
            " decide stays where it is) was added instead: the measure does report a rule of place or seam that"
            " holds across stems, so a value over nulls a and b is read together with null s. The"
            " brief was made sharper before the registration: windows 1 to 3 registered instead of lag 1 alone,"
            " the main planted message is the stateless digit message, the verdict comes from its range instead"
            " of a fixed p."
        ),
    )


def measure(case: Case, rng: random.Random) -> dict:
    words = case.words
    chain = chains.chain_of(words, case.chain)
    found = layout_of(case)
    out = chains.window_gains(words, chain, found)
    out["lag 2"] = out["window 2"] - out["window 1"]
    out["lag 3"] = out["window 3"] - out["window 2"]
    draws = np.random.default_rng(rng.getrandbits(64))
    for null in case.nulls:
        nulls = [null_gains(case, chain, found, null, draws) for _ in range(case.draws)]
        for key in KEYS:
            values = [one[key] for one in nulls]
            out[f"{key} mean {null}"] = statistics.fmean(values)
            out[f"{key} sd {null}"] = statistics.stdev(values)
            out[f"{key} p {null}"] = chains.p_value(out[key], values)
    out["in range"] = math.nan
    if case.reference:
        low, high = case.reference
        out.update({"low": low, "high": high, "in range": float(low <= out[MAIN] <= high)})
    return out


def layout_of(case: Case, rng: np.random.Generator | None = None) -> chains.Layout:
    """
    Raises:
        ValueError: Lines or a shape that are not known.
    """
    words = case.words
    if case.lines not in LINES or case.shape not in ("chain", "runs", "across"):
        raise ValueError(f"lines {case.lines!r}, shape {case.shape!r}")

    if case.shape == "across":
        return chains.across_layout(words, rng)

    keep = {
        "other lines": ~words.first_line,
        "first lines": words.first_line,
        "all lines": np.ones(len(words.stem), dtype=bool),
    }[case.lines]
    if case.keep is not None:
        keep = keep & case.keep
    return chains.layout(words, keep, runs=case.shape == "runs")


def null_gains(
    case: Case, chain: chains.Chain, found: chains.Layout, null: str, rng: np.random.Generator
) -> dict[str, float]:
    if null == "c":
        return chains.window_gains(case.words, chain, layout_of(case, rng))
    within = {"a": "page", "b": "line", "s": "page"}[null]
    return chains.window_gains(case.words, chain, found, chains.dealt_source(case.words, within, rng, held=null == "s"))


def plants_part(run: control.Control, part: str, texts: dict, latin: list) -> None:
    hand_2 = chains.words_of(edit.manuscript_corpus("B hand 2", texts["B hand 2"]))
    stream = [chains.latin_letters(next(sources.corpora.words("latin", only=text.name))) for text in latin]
    print(
        f"PLANTS on the words and stems of a hand; S1, lines other than the first of a paragraph. B hand 2:"
        f" {len(hand_2.stem)} words, {chains.digit_values(hand_2)[1][hand_2.stem].mean():.3f} of them of a carrying stem,"
        f" plug-in H(S1 | stem) {entropy_s1(hand_2):.3f} bits per word"
    )
    if part in ("plants-1", "plants-2"):
        for k in range(10 * (part == "plants-2"), 10 + 10 * (part == "plants-2")):
            plant = chains.planted(hand_2, chains.message_digits(stream[k]), plant_rng(run, "message", "B hand 2", k))
            show_plant(run.candidate("message", f"B hand 2, {latin[k].name}", Case(plant, draws=PLANT_DRAWS)), plant)
    elif part == "plants-3":
        for k in range(PLANTS):
            plant = chains.planted(hand_2, [], plant_rng(run, "memoryless", "B hand 2", k))
            show_plant(
                run.candidate("memoryless", f"B hand 2, draw {k}", Case(plant, nulls=("a",), draws=PLANT_DRAWS)), plant
            )
        corpus = edit.manuscript_corpus("B hand 2", texts["B hand 2"])
        for kind in ("environment", "previous"):
            for k in range(2):
                plant = chains.words_of(edit.planted(kind, corpus, run.stream("plant", kind, k))[0])
                show_plant(
                    run.candidate(kind, f"B hand 2, draw {k}", Case(plant, nulls=("a", "s"), draws=PLANT_DRAWS)), plant
                )
    elif part == "plants-4":
        hand_3 = chains.words_of(edit.manuscript_corpus("B hand 3", texts["B hand 3"]))
        print(f"B hand 3: {len(hand_3.stem)} words, plug-in H(S1 | stem) {entropy_s1(hand_3):.3f}")
        for k in range(PLANTS):
            plant = chains.planted(hand_3, chains.message_digits(stream[k]), plant_rng(run, "message", "B hand 3", k))
            show_plant(run.candidate("message hand 3", f"B hand 3, {latin[k].name}", Case(plant, nulls=())), plant)
        for k in range(5):
            plant = chains.planted(hand_2, chains.reduced_digits(stream[k]), plant_rng(run, "reduced", "B hand 2", k))
            show_plant(run.candidate("reduced", f"B hand 2, {latin[k].name}", Case(plant, draws=PLANT_DRAWS)), plant)
    else:
        for share in (0.7, 0.5, 0.35):
            for k in range(5):
                rng = plant_rng(run, f"reduced {share}", "B hand 2", k)
                plant = chains.planted(hand_2, chains.reduced_digits(stream[k]), rng, share=share)
                row = run.candidate(
                    f"reduced {share}", f"B hand 2, {latin[k].name}", Case(plant, nulls=("a",), draws=PLANT_DRAWS)
                )
                show_plant(row, plant)


def plant_rng(run: control.Control, kind: str, unit: str, k: int) -> np.random.Generator:
    return np.random.default_rng(run.stream("plant", kind, unit, k).getrandbits(64))


def entropy_s1(words: chains.Words) -> float:
    return chains.conditional_entropy(words.stem, chains.chain_of(words, chains.MAIN_CHAIN).sym)


def show_plant(row, plant: chains.Words) -> None:
    print(f"  {row.name:16s} {row.text:60s} H(S1 | stem) {entropy_s1(plant):.3f}  {gains_line(row.values)}", flush=True)


def gains_line(values: dict) -> str:
    out = (
        f"symbols {values['symbols']:.0f}, base {values['base']:.3f}; window 1 / 2 / 3 {values['window 1']:+.4f} /"
        f" {values['window 2']:+.4f} / {values['window 3']:+.4f}, same 3 {values['same 3']:+.4f}, beyond 3"
        f" {values['beyond 3']:+.4f}"
    )
    for null in ("a", "b", "s", "c"):
        if f"{MAIN} mean {null}" not in values:
            continue
        cells = ", ".join(
            f"{key} {values[f'{key} mean {null}']:+.4f} sd {values[f'{key} sd {null}']:.4f} p {values[f'{key} p {null}']:.3f}"
            for key in KEYS
        )
        out += f"\n      null {null}: {cells}"
    return out


def message_range(run: control.Control, name: str) -> tuple[float, float]:
    """
    The range of the main value over the planted messages of a hand.

    Raises:
        ValueError: No such rows (the plants were not run).
    """
    found = [row.values[MAIN] for row in run.rows if row.kind == "candidate" and row.name == name]
    if not found:
        raise ValueError(f"no rows of {name!r}: run the plants first")
    return min(found), max(found)


def unit_part(run: control.Control, unit: str, text, verdict: bool) -> None:
    if verdict and unit not in HANDS:
        raise ValueError(f"the verdict stands on {', '.join(HANDS)}; {unit} is measured with --part beside")

    words = chains.words_of(edit.manuscript_corpus(unit, text))
    reference = message_range(run, MESSAGE_ROW[unit]) if unit in MESSAGE_ROW else None
    print(
        f"UNIT {unit}: {len(words.stem)} words, {len(set(words.page.tolist()))} pages, {len(set(words.line.tolist()))} lines,"
        f" {len(set(words.stem.tolist()))} stems; plug-in H(S1 | stem) {entropy_s1(words):.3f} bits per word"
        + (
            f"; range of window 3 of the planted message [{reference[0]:+.4f}, {reference[1]:+.4f}]"
            if reference
            else ""
        )
    )
    if unit == "f66r":
        show(run, unit, "S1 all lines (one page: folds are lines)", Case(words, lines="all lines"))
        return

    if unit == "B hands 2 and 3":
        show(run, unit, "S1 runs of one stem", Case(words, lines="all lines", shape="runs"))
        show(run, unit, "S1 words with the stem of an item", Case(words, keep=words.wheel))
        matched_stems(run, unit, words)
        return

    row = run.manuscript(unit, Case(words, nulls=("a", "b", "s"), reference=reference), verdict=verdict)
    print(f"  MAIN {unit} S1 other lines, all words\n    {gains_line(row.values)}", flush=True)
    for chain in ("S2", "S3", "S4", "S5"):
        show(run, unit, f"{chain} other lines", Case(words, chain=chain))
    show(run, unit, "S1 first lines", Case(words, lines="first lines"))
    show(run, unit, "S1 words with the stem of an item", Case(words, keep=words.wheel))
    matched_stems(run, unit, words)
    show(run, unit, "S1 runs of one stem", Case(words, lines="all lines", shape="runs"))
    show(run, unit, "S1 over the line break", Case(words, lines="all lines", shape="across", nulls=("c", "a")))


def show(run: control.Control, unit: str, title: str, case: Case) -> None:
    row = run.manuscript(f"{unit} {title}", case, verdict=False)
    print(f"  {title}\n    {gains_line(row.values)}", flush=True)


def matched_stems(run: control.Control, unit: str, words: chains.Words) -> None:
    """
    The words with the stem of an item of the wheel against random sets of other stems of the same frequencies:
    window 3 of the chain of those words alone, over the mean of MATCHED_DRAWS draws of null a.
    """
    rng = np.random.default_rng(run.stream("matched stems", unit).getrandbits(64))
    counts = collections.Counter(words.stem.tolist())
    wheel = sorted({int(stem) for stem in words.stem[words.wheel]}, key=lambda stem: -counts[stem])
    others = sorted((stem for stem in counts if stem not in set(wheel)), key=lambda stem: -counts[stem])
    chain = chains.chain_of(words, chains.MAIN_CHAIN)

    def excess(keep: np.ndarray) -> tuple[int, float]:
        case = Case(words, keep=keep)
        found = layout_of(case)
        value = chains.window_gains(words, chain, found)[MAIN]
        nulls = [null_gains(case, chain, found, "a", rng)[MAIN] for _ in range(MATCHED_DRAWS)]
        return len(found.cur), value - statistics.fmean(nulls)

    own = excess(words.wheel)
    sets = []
    for _ in range(MATCHED_SETS):
        free = list(others)
        chosen = []
        for stem in wheel:
            near = sorted(free, key=lambda other: abs(math.log(counts[other] / counts[stem])))[:5]
            chosen.append(near[int(rng.integers(len(near)))])
            free.remove(chosen[-1])
        sets.append(excess(np.isin(words.stem, chosen)))
    values = sorted(found[1] for found in sets)
    over = sum(value >= own[1] for value in values)
    print(
        f"  MATCHED STEMS {unit}: {len(wheel)} stems of items, chain of {own[0]} symbols, window 3 over the mean of null a"
        f" {own[1]:+.4f}; {MATCHED_SETS} random sets of other stems of the nearest frequencies (chains of"
        f" {min(found[0] for found in sets)} to {max(found[0] for found in sets)} symbols): median {statistics.median(values):+.4f},"
        f" range [{values[0]:+.4f}, {values[-1]:+.4f}], {over} of {MATCHED_SETS} at or over the stems of items",
        flush=True,
    )


def gate(run: control.Control, verdict) -> str:
    lines = []
    for row in run.rows:
        if row.kind != "manuscript":
            continue
        values = row.values
        like_null = values[f"{MAIN} p a"] > LIKE_NULL and values[f"{MAIN} p b"] > LIKE_NULL
        if verdict.word == "control failed":
            word = "UNDECIDED (the control failed: the range of the planted message says nothing)"
        elif values["in range"] >= 1:
            word = "ORDER LIKE THE PLANTED TEXT"
        elif values[MAIN] < values["low"] and like_null:
            word = "NOT A STATELESS MESSAGE IN ORDER"
        else:
            word = "UNDECIDED"
        lines.append(
            f"GATE {row.name}: window 3 {values[MAIN]:+.4f}, planted message [{values['low']:+.4f}, {values['high']:+.4f}],"
            f" null a {values[f'{MAIN} mean a']:+.4f} (p {values[f'{MAIN} p a']:.3f}), null b {values[f'{MAIN} mean b']:+.4f}"
            f" (p {values[f'{MAIN} p b']:.3f}): {word}"
        )
    hands = [row.values for row in run.rows if row.kind == "manuscript"]
    for values in hands:
        lines.append(
            f"  beside, null s (place and seam held): {values[f'{MAIN} mean s']:+.4f}, p {values[f'{MAIN} p s']:.3f}"
        )
    if len(hands) == len(HANDS):
        worst = max(max(values[f"{MAIN} p a"], values[f"{MAIN} p b"]) for values in hands)
        best = min(min(values[f"{MAIN} p a"], values[f"{MAIN} p b"]) for values in hands)
        first = "HAS ORDER" if worst < 0.01 else "MEMORYLESS BY P" if best > 0.1 else "UNDECIDED BY P"
        lines.append(
            f"BESIDE, by the p of the first brief (both hands, nulls a and b): largest p {worst:.3f}, smallest {best:.3f}: {first}"
        )
    return "\n".join(lines)


if __name__ == "__main__":
    main()
