"""
Two cheap checks before items 4 and 5 of the wheel thread's plan are written down as "no" (asked by the wheel's analyst
6 Nov 2026 after step 0, instructions_coverage.py).

positional  Does the best of `sign_ring` (at an instruction the letter copied from a ring of the scribe's choice; the
            only operation above the bare family's coverage) read f58r or f66r better than texts whose units were
            dealt within their place in the word?
  Measure   flat dW: the words the flat reading reads (reading.read, best setting per paragraph, no key) on the text
            minus on the text's own units dealt within their place in the word (reading.positional_dealt).
  Null      the family null: NULLS texts, each the page dealt positionally, through the same SAMPLE, each against its
            own positional deal; the statistic is the sample's best dW per text.
  Control   `--text plant`: a plant of the page's shape written by the first program of the sample (valid draw, 4 %
            slips, no filler, instructions.write); the true program must be the sample's best and above every null
            text's best.
calibrate   How far does the true program's coverage fall when the plant is read the way a reader reads the
            manuscript? The bound of the necessary condition (coverage) for every item of the plan.
  Measure   instructions_coverage.StateCoverage of the true program's machine on its own plant (f58r's shape), the
            plant clean, with 4 % slips, and with the slips and a reader's noise on top.
  Noise     from his reading against ZL (box.sources diff): word spaces joined 18 of 658 boundaries (f58r 8 / 372, f66r
            10 / 286), words split 6 of 660 (3 / 373, 3 / 287), r and s told apart differently 3 of 93 (f66r; f58r 2 of
            145, both left as alternatives): level `readers` joins 0.027 per boundary, splits 0.009 per word, swaps r
            and s 0.03. Level `uncertain`: as many wrong spaces as he marks uncertain on f58r (40 of 372 boundaries,
            0.108), joins and splits 3 : 1 as observed, r and s 0.03.
Merges    the wheel's units; latin in 17 classes for the plant.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/instructions_check.py positional --page f58r > results/<dir>/instructions_positional_f58r_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/instructions_check.py positional --page f58r --text plant > results/<dir>/instructions_positional_plant_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/instructions_check.py calibrate > results/<dir>/instructions_calibrate_run.txt
"""

from __future__ import annotations

import json
import random
import argparse

import numpy as np

from box import report
from box import sources
from vm2 import lattices
from box.control import streams
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import instructions as ins
from bruteforcers.short_programs import instructions_coverage as ic

SEED = 6111
NULLS = 4
ERRORS = 0.04
PLAIN_LETTERS = 8000
SAMPLE = (
    "q2+find4+thread2+next2+sign",
    "q3+find3+above+next2+sign",
    "q3+find4+thread2+prev2+sign",
    "q3+find4+thread2+opposite2+sign",
    "q1+find4+thread2+opposite2+sign",
    "q4+find4+thread2+prev2+sign",
    "q3+find1+find4+thread2+sign",
    "q4+find4+find3+above+sign",
    "q1+find4+thread2+prev2+sign",
    "q1+opposite2+find4+thread2+sign",
    "q1+find3+above+next2+sign",
    "q3+find4+thread2+next2+sign",
)
PREDICTION = """\
Prediction and bands (written before the run):
- plant: the true program the sample's best, dW over its positional deal >= +0.2, above every null text's best;
  otherwise the measure cannot see the operation and the manuscript's numbers say nothing.
- manuscript: dW >= +0.2 and above every null text's best: a candidate (pool, full record); +0.1 to +0.2 above the
  nulls: a trace; below +0.1 or not above the nulls: nothing. Expected: nothing (I281: the bare `sign` family dW <= +0.16
  over the free atoms, the positional null is stricter)."""
PREDICTION_DV = """\
Prediction and bands for dV (written before the run; flat dW is blind to `sign` programs: a letter is one sign, so any
deal of the units is written as well, the plant gave the true program dW 0.000):
- dV: the straightened reading's value in bits (the 17-class language through the key) on the text minus on its
  positional deal; I281's band of the truth over the free atoms +3 092 to +8 685.
- plant: the true program first, dV >= +1 500 and above every null text's best; otherwise the measure is blind here.
- manuscript: dV >= +1 500 and above every null text's best: a candidate; +500 to +1 500 above the nulls: a trace;
  otherwise nothing. Expected: nothing."""
CALIBRATED = (
    ("sign", "none", "q1+next2+above+thread3+sign"),
    ("sign", "sign_ring", "q2+find4+thread2+next2+sign"),
    ("sign", "bench_ring3", "q1+next2+above+sign"),
    ("cut", "none", "q3+thread4+find3+find4+unit"),
    ("item", "none", "q2+thread4+item"),
)
NOISE = {
    "clean": (0.0, 0.0, 0.0, 0.0),
    "slips": (ERRORS, 0.0, 0.0, 0.0),
    "slips+readers": (ERRORS, 0.027, 0.009, 0.03),
    "slips+uncertain": (ERRORS, 0.081, 0.027, 0.03),
}
CALIBRATION_SEEDS = 3
CALIBRATION_PAGE = "f58r"


def main() -> None:
    args = parse_args()
    if args.command == "positional":
        positional(args.page, args.text, args.measure, args.nulls)
    else:
        calibrate()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    commands = p.add_subparsers(dest="command", required=True)
    one = commands.add_parser("positional", help="flat dW of the sign_ring sample against the positional null")
    one.add_argument("--page", default="f58r")
    one.add_argument("--text", choices=("page", "plant"), default="page")
    one.add_argument("--measure", choices=("flat", "dV"), default="flat")
    one.add_argument("--nulls", type=int, default=NULLS)
    commands.add_parser("calibrate", help="the true program's coverage on its plant under a reader's noise")
    return p.parse_args()


def positional(page: str, text: str, measure: str, nulls: int) -> None:
    wheel = st.Wheel()
    sections, lines = rd.manuscript_sections(page), rd.manuscript_lines(page)
    ctx = sc.Context.of(sections, wheel=wheel, lines=lines)
    print(sources.banner(sources.page(page)), flush=True)
    print((PREDICTION if measure == "flat" else PREDICTION_DV) + "\n", flush=True)
    books = {name: ins.book_of(ctx.composer, program_named(name), "sign_ring") for name in SAMPLE}
    if text == "plant":
        machine = ins.machine_of(ctx.composer, program_named(SAMPLE[0]), "sign_ring")
        made, draw = plant_of(ctx.universe, machine, sections, lines)
        sections = made.sections
        print(json.dumps({"plant": SAMPLE[0], "draw": draw, "left_out": made.left_out}), flush=True)

    rng = streams.rng(SEED, "positional", page, text)
    texts = [sections] + [[rd.positional_dealt(s, rng) for s in sections] for _ in range(nulls)]
    pairs = [(t, [rd.positional_dealt(s, rng) for s in t]) for t in texts]
    progress = report.Progress(report.job_name(), total=len(SAMPLE), unit="program")
    key = "dW" if measure == "flat" else "dV"
    rows = []
    for name, book in books.items():
        progress.advance(1, name)
        diffs, values = [], []
        for k, (one, dealt) in enumerate(pairs):
            a = value_of(ctx, book, one, measure, SEED + 2 * k)
            b = value_of(ctx, book, dealt, measure, SEED + 2 * k + 1)
            diffs.append(None if a is None or b is None else round(a - b, 4))
            values.append(a)
        rows.append({"program": name, key: diffs, "text": values})
        print(json.dumps(rows[-1]), flush=True)
    progress.finish()

    def at(row: dict, k: int) -> float:
        return row[key][k] if row[key][k] is not None else -np.inf

    best = max(rows, key=lambda r: at(r, 0))
    null_best = [max(at(r, k) for r in rows) for k in range(1, nulls + 1)]
    summary = {"page": page, "text": text, "measure": key, "best": best["program"], f"best_{key}": best[key][0]}
    summary |= {"null_texts_best": null_best, "above_every_null": at(best, 0) > max(null_best)}
    print(json.dumps(summary), flush=True)


def value_of(ctx: sc.Context, book: np.ndarray, sections: list, measure: str, seed: int) -> float | None:
    """flat: the share of words the flat reading reads; dV: the straightened reading's value in bits (None: too few letters)."""
    if measure == "flat":
        return rd.read(ctx.universe, book, rd.page_of(ctx.universe, sections, lines=ctx.lines)).words_read
    page = rd.page_of(ctx.universe, sections, lines=ctx.lines)
    return sc.score_page(ctx, book, page, seed, {}).numbers["V"]


def program_named(name: str) -> st.Program:
    parts = name.split("+")
    return st.Program(parts[0], tuple(parts[1:-1]), parts[-1])


def plant_of(
    universe: rd.Universe, machine: ins.Machine, sections: list, lines: list, seed: int = SEED, errors: float = ERRORS
) -> tuple[ins.Written, str]:
    """A plant of the page's shape written by the machine: a valid draw (a favourable one, then a random one, where none)."""
    plain = pl.latin_letters(PLAIN_LETTERS)
    shape = pl.lengths_of(sections)
    book = machine.union()
    try:
        trio, permutation = pl.valid_draw(book, plain, seed)
        draw = "valid"
    except ValueError:
        settings, permutation, draw = ic.plant_draw(machine, plain, seed, len(shape))
        trio = settings[:3]
    settings = [trio[k % len(trio)] for k in range(len(shape))]
    units = pl.UnitsOfPage.of(sections)
    return ins.write(universe, machine, settings, shape, plain, seed, permutation, errors, units), draw


def calibrate() -> None:
    wheel = st.Wheel(fixed_cuts=True)
    composer = st.Composer(wheel)
    universe = rd.Universe.of(wheel)
    page = ic.PageCoverage.of(universe, CALIBRATION_PAGE)
    print(sources.banner(sources.page(CALIBRATION_PAGE)), flush=True)
    print(f"noise levels (slips, joins per boundary, splits per word, r/s swaps): {json.dumps(NOISE)}\n", flush=True)
    progress = report.Progress(report.job_name(), total=len(CALIBRATED) * CALIBRATION_SEEDS, unit="plant")
    for group, op, name in CALIBRATED:
        machine = ins.machine_of(composer, program_named(name), op)
        got: dict[str, list[float]] = {level: [] for level in NOISE}
        for k in range(CALIBRATION_SEEDS):
            progress.advance(1, f"{op} {name}")
            seed = SEED + k
            made, _ = plant_of(universe, machine, page.sections, page.lines, seed, 0.0)
            for level, (slips, joins, splits, swaps) in NOISE.items():
                if slips:
                    made_level, _ = plant_of(universe, machine, page.sections, page.lines, seed, slips)
                else:
                    made_level = made
                rng = random.Random(seed * 31 + len(level))
                raw = read_with_noise(made_level.raw, joins, splits, swaps, rng)
                sections = [[[lattices.chain_of_units(word)] for word in paragraph] for paragraph in raw]
                planted = ic.PageCoverage.of_sections(universe, "plant", sections, [[0] * len(p) for p in sections])
                per = planted.state.machine(*machine.stay, *machine.move)
                got[level].append(round(float(per.max(0).sum() / planted.words), 4))
        row = {"group": group, "op": op, "program": name}
        row |= {level: {"mean": round(float(np.mean(v)), 4), "min": min(v), "seeds": v} for level, v in got.items()}
        print(json.dumps(row), flush=True)
    progress.finish()


def read_with_noise(
    raw: list[list[tuple[str, ...]]], joins: float, splits: float, swaps: float, rng: random.Random
) -> list[list[tuple[str, ...]]]:
    """
    The plant as a reader takes it down: a space lost (two words joined) per boundary, a space added (a word split
    between two units) per word, r and s read one for the other; inside a paragraph, never an empty word.
    """
    out = []
    for paragraph in raw:
        words = []
        for word in paragraph:
            word = tuple({"r": "s", "s": "r"}[u] if u in ("r", "s") and rng.random() < swaps else u for u in word)
            if len(word) > 1 and rng.random() < splits:
                cut = rng.randrange(1, len(word))
                words += [word[:cut], word[cut:]]
            else:
                words.append(word)
        joined = [words[0]] if words else []
        for word in words[1:]:
            if rng.random() < joins:
                joined[-1] = joined[-1] + word
            else:
                joined.append(word)
        out.append([word for word in joined if word])
    return out


if __name__ == "__main__":
    main()
