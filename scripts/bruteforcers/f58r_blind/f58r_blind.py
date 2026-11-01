"""
The blind reading of f58r's first paragraph on VM2: every program VM2 runs today (README.md, "Prostor"), each under
every setting of the paragraph, read back under every period language; no plain text guessed (no plant name, no
Pater noster, no crib), only the language decides (RemoteFox 1 Nov 2026: "zbruteforcil jí že nebude vědět jak se
jmenuje ... prvně první odstavec, všechny možné algoritmy, posuny whatever, langdetect + pool").

Question  Does some program of the wheel, set once for the paragraph (the key changes between paragraphs), read
          f58r.1-15 back into a period language better than it reads the same paragraph's units dealt among its words?
Text      his reading of f58r (box.sources, READ_BY_REMOTEFOX), every reading of every word (readings.py).
Measure   per program and variant: every setting of the paragraph read back under the pooled model of the 75
          languages (search.py: log2 P(letters | model) P(units | machine) / P(units | book units), best path of
          core.decode), the 2 best keys (beak [and D2], program 0's rotation) under all 17 starts read again, their
          letters scored under every language: log-likelihood ratio of L against the pooled model, the best of the
          candidates. The language's gain over the null (search.lift) = that ratio on the paragraph minus on the null,
          same program, variant and code. The raw gain (pooled score of the paragraph minus the null's) beside: it is
          mostly the fit of the words to the wheel's pieces and big for any program with those views (probe 1 Nov:
          +1534 bits for the negative plant's neighbour). Verdict (f58r_blind_floor.py): per language the lift's z
          against the family (median / MAD over its programs), the best language of a program = its largest z; a
          program holds when z >= 3 there, then on the second paragraph under a new setting.
Null      the paragraph's atoms (a place of a word with its alternatives) dealt among its words (paragraph.null_page),
          one draw per job (NULL_SEED + the part), searched exactly as the paragraph.
Control   plants in the paragraph's shape (plant.py): Latin (held out of its model) and Early New High German (held
          out), written by a random program of the wave with a random setting, cut to f58r.1-15's words, 4 % local
          slips and F 0.1 foreign units (box.control.scribe); the negative = the same with a step of +3 letters (no
          such step in the space). Run through this very job (`--text plant_latin` ...) on a chunk of the wave.
Merges    the 17 classes of the row (latin17.fold: f/p, i/j, u/v, k/q/c; y -> i, w -> u, x z -> s); the profile legacy
          of the units (ch = e e, sh = a bench of s r d y: the code's reading until T139).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/f58r_blind/f58r_blind.py cost
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/f58r_blind/f58r_blind.py run --wave 1 --part 0 --parts 400 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/f58r_blind/f58r_blind.py run --text plant_latin --chunk 8 --checkpoint p.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/f58r_blind/f58r_blind.py jobs --wave 1 > f58r_blind_w1_jobs.txt
"""

from __future__ import annotations

import sys
import json
import random
import argparse
from pathlib import Path

import numpy as np

from box import job
from vm2 import trace
from box import report
from box import control
from box import sources
from box.wheel import readback
from box.plaintext import latin17
from box.score import search_result
from bruteforcers.f58r_blind import plant
from bruteforcers.f58r_blind import space
from bruteforcers.f58r_blind import search
from bruteforcers.f58r_blind import languages
from bruteforcers.f58r_blind import paragraph

PAGE = "f58r"
PARAGRAPH = 0
SEED = 5801
NULL_SEED = 2611
TEXTS = ("manuscript", "plant_latin", "plant_enhg", "plant_negative")
PLANT_SEEDS = {"plant_latin": SEED, "plant_enhg": SEED + 2, "plant_negative": SEED + 3}
TRACE_LIMIT = 1500
POOL_CORES = 100
PREDICTION = """\
Measure: the language's gain over the null (lift, bits: log-likelihood ratio against the pooled model of the letters
  read, paragraph minus null), z over the family by language.
Plants (chunk of the wave around the plant's program, programs with the plant's views): plant_latin's program first by
  its best language's lift, the language latin or a Romance one, letters back >= 0.4 at the setting found;
  plant_enhg's program first, its language a German one (enhg, mhg, mnd, mdu), letters back >= 0.3; plant_negative
  (step +3, not in the space): no program reads it, letters back of the best < 0.15. The raw gain of plant_negative's
  neighbour stays large (the pieces' fit), its lift near 0.
Null: a program with no signal has a lift near 0 under every language, the sharpest model included.
f58r.1-15 (first wave, cheap programs): no program with z >= 3 under its best language (previous waves read nothing
  on f66r); a candidate, if any, must read f58r.16-25 under a new setting above its own nulls."""
CHANGES = """\
After a probe of 20 settings (1 Nov): the raw gain over the null is mostly the pieces' fit (+1534 bits for the negative
  plant's neighbour), so the measure is the language's gain over the null. After the first full plants (2 Nov, both
  failed: the true program first by raw gain +2665 bits, its Latin below its null): the language is no longer a best
  path under each language (a sharp model wins the slips' free letters on any text) but the log-likelihood ratio of
  the letters read under the pooled model; stage 2 = the 2 best beaks under all 17 starts (the pooled model found the
  beak, not the start). The plants were drawn again with a seed of their own (enhg had Latin's program)."""
RULE = control.Rule(
    holds="z >= 3",
    checks=(),
    power=None,
    show=("lift", "gain", "z", "language", "letters back"),
    prediction=PREDICTION,
    changes=CHANGES,
)
WAVES = {1: "cost <= 4, discs 12|34 or 1|2|34, unit letter (human); every wave1 and program0 program of cost <= 3"}


def main() -> None:
    args = parse_args()
    {"run": run, "cost": cost, "jobs": jobs}[args.command](args)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("run", "cost", "jobs"))
    p.add_argument("--text", choices=TEXTS, default="manuscript")
    p.add_argument("--wave", type=int, default=1)
    p.add_argument("--part", type=int, default=0)
    p.add_argument("--parts", type=int, default=1)
    p.add_argument("--chunk", type=int, default=8, help="plants: programs of the wave around the plant's")
    p.add_argument("--limit", type=int, default=0, help="only the first N programs of the part (a probe)")
    p.add_argument("--settings", type=int, default=0, help="probe: only the first N settings of a program")
    p.add_argument("--top", type=int, default=search.TOP)
    p.add_argument("--checkpoint")
    p.add_argument("--job")
    p.add_argument("--hours", type=float, default=0.5, help="jobs: core-hours a job")
    return p.parse_args()


def control_box() -> control.Control:
    return control.Control("f58r_blind", RULE, search.search_program, seed=SEED, script=__file__)


def wave(number: int) -> list[space.Program]:
    """The wave's programs in the order of the jobs: grouped by views (one reader a job), cheapest first inside."""
    if number != 1:
        raise ValueError(f"wave {number}: only wave 1 is defined ({WAVES[1]})")
    chosen = []
    for p in space.human_programs():
        a = space.human_axes(p)
        if p.cost <= 4 and a["discs"] != "1|2|3|4" and a["unit"] == "letter":
            chosen.append(p)
    chosen += [p for p in space.wave1_programs() + space.program0_programs() if p.cost <= 3]
    return sorted(chosen, key=lambda p: (p.family, p.views_key, p.cost, p.index))


def seconds(program: space.Program) -> float:
    """
    Estimated core seconds (x86) of one program on f58r.1-15, both pages and stages: 17 to 34 ms a decode on the
    probe of 2 Nov (human:6336 39 s, human:38412 26 s, human:2778 161 s with both variants), 25 ms on average.
    """
    per = {"letter": 0.025, "verbose": 0.012}.get(program.views_key[0], 0.004)
    stage1 = program.settings * per * len(search.variants(program)) * 2
    stage2 = search.TOP * space.NPLACE * per * len(search.variants(program)) * 2
    return stage1 + stage2


def parts_of(programs: list[space.Program], parts: int) -> list[list[space.Program]]:
    """Contiguous parts of about equal estimated time."""
    total = sum(seconds(p) for p in programs)
    out, at, acc = [[] for _ in range(parts)], 0, 0.0
    for p in programs:
        if acc >= total * (at + 1) / parts and at < parts - 1:
            at += 1
        out[at].append(p)
        acc += seconds(p)
    return out


def run(args: argparse.Namespace) -> None:
    box = control_box()
    lines = paragraph.words(PAGE, PARAGRAPH)
    print(box.header(sources.banner(sources.page(PAGE))), flush=True)
    world = readback.World.build()
    truth = None
    if args.text == "manuscript":
        programs = parts_of(wave(args.wave), args.parts)[args.part]
        text = paragraph.text_page(lines)
        null = paragraph.null_page(lines, random.Random(NULL_SEED + args.part))
    else:
        made = plant.make(args.text, lines, world, wave(args.wave), args.chunk, random.Random(PLANT_SEEDS[args.text]))
        programs, text, truth = made.programs, made.page, made.truth
        null = plant.null_page(text, random.Random(NULL_SEED))
    if args.limit:
        programs = programs[: args.limit]
    ctx = search.Context(world, languages.load(), {"text": text, "null": null}, top=args.top, limit=args.settings)
    print(
        f"{PAGE} paragraph {PARAGRAPH + 1}: {paragraph.describe(lines)}; text {args.text}; {len(programs)} programs; {len(ctx.languages.names)} languages",
        flush=True,
    )
    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, box.sha, args.job) or {
        "registration": box.sha,
        "sources": box.registration["sources"],
        "text": args.text,
        "wave": args.wave,
        "part": args.part,
        "parts": args.parts,
        "programs": [p.name for p in programs],
        "languages": ctx.languages.names,
        "top": args.top,
        "truth": truth,
        "records": [],
    }
    by_name = {p.name: p for p in programs}

    def checkpoint() -> None:
        if path is not None:
            search_result.save(path, record, push=args.job is not None)

    work = sum(len(search.variants(p)) * 2 for p in programs)
    done = sum(len(search.variants(by_name[r["program"]])) * 2 for r in record["records"])
    progress = report.Progress(
        report.job_name(path), total=work, part=f"w{args.wave}", unit="search", done=done, checkpoint=checkpoint
    )
    reader = search.Reader(ctx)
    for p in programs[len(record["records"]) :]:
        got = search.search_program(ctx, reader, p, lambda p=p: progress.advance(1, p.name))
        if truth is not None:
            got["letters_back"] = plant.letters_back(ctx, reader, p, got, truth)
        record["records"].append(got)
        print(summary_line(ctx, got), flush=True)
    record["best"] = best_trace(ctx, reader, by_name, record)
    record["finished"] = True
    progress.finish()
    checkpoint()


def summary_line(ctx: search.Context, got: dict) -> str:
    parts = []
    for variant, e in got["variants"].items():
        lifts, gains = search.lift(e), search.gain(e)
        k = int(np.argmax(lifts))
        parts.append(f"{variant} {ctx.languages.names[k]} lift {lifts[k]:+.1f} (raw gain {gains:+.1f})")
    return f"{got['program']} ({got['seconds']:.0f} s): " + "; ".join(parts)


def best_trace(ctx: search.Context, reader: search.Reader, by_name: dict, record: dict) -> dict | None:
    """The part's best (program, variant, language) by the language's gain over the null, read again with the trace."""
    best = None
    for got in record["records"]:
        for variant, e in got["variants"].items():
            lifts = search.lift(e)
            k = int(np.argmax(lifts))
            if best is None or lifts[k] > best[0]:
                best = (float(lifts[k]), got["program"], variant, k, e["text"]["top"][e["text"]["arg"][k]])
    if best is None:
        return None
    gain, name, variant, k, setting = best
    program = by_name[name]
    side = reader.side(program, "text")
    bound = search.bind(program, side, variant)
    lattice = bound.shape.under(*ctx.pooled)
    text = bound.text(program, setting)
    from vm2 import core

    got = core.decode(bound.vm, lattice, text)
    canon = bound.shape.spans.canon
    types = side.page.type_of
    rows = list(trace.decode_records(bound.vm, text, got, latin17.LETTERS17, lambda t: canon[types[t]], ops=False))
    letters = ["~" if w is None else "".join(latin17.LETTERS17[x] for x in w) for w in got.letters]
    return {
        "program": name,
        "label": program.label,
        "variant": variant,
        "language": ctx.languages.names[k],
        "lift": round(gain, 3),
        "setting": setting,
        "setting_text": search.describe_setting(program, setting),
        "letters": letters,
        "trace": rows[:TRACE_LIMIT],
    }


def load(path: Path | None, registration: str, name: str | None) -> dict | None:
    """A checkpoint this job already wrote, only under the same registration (geo_readback2.load)."""
    if path is not None and name is not None:
        job.pull_checkpoint(path)
    if path is None or not path.exists():
        return None
    record = json.loads(path.read_text())
    if record.get("registration") != registration:
        print(
            f"{path}: registration {str(record.get('registration'))[:12]}, not {registration[:12]}: starts afresh",
            file=sys.stderr,
            flush=True,
        )
        return None
    return record


def cost(args: argparse.Namespace) -> None:
    """The space, its size and its price in core-hours (estimate from the probes), the waves cheapest first."""
    total = 0.0
    print(f"{'family':9s} {'cost':>4s} {'programs':>9s} {'settings':>13s} {'core-hours':>11s}")
    for family in space.FAMILIES:
        by_cost: dict[int, list] = {}
        for p in space.programs(family):
            by_cost.setdefault(p.cost, []).append(p)
        for c in sorted(by_cost):
            ps = by_cost[c]
            hours = sum(seconds(p) for p in ps) / 3600
            total += hours
            print(f"{family:9s} {c:4d} {len(ps):9d} {sum(p.settings for p in ps):13d} {hours:11.0f}")
    print(f"whole space: {total:.0f} core-hours = {total / POOL_CORES / 24:.1f} days of {POOL_CORES} cores")
    w = wave(1)
    hours = sum(seconds(p) for p in w) / 3600
    print(
        f"wave 1 ({WAVES[1]}): {len(w)} programs, {hours:.0f} core-hours = {hours / POOL_CORES:.1f} h of {POOL_CORES} cores"
    )


def jobs(args: argparse.Namespace) -> None:
    """The job lines of a wave: parts of about `--hours` core-hours each."""
    w = wave(args.wave)
    parts = max(1, round(sum(seconds(p) for p in w) / 3600 / args.hours))
    for k in range(parts):
        print(f"f58r_blind: run --wave {args.wave} --part {k} --parts {parts} --job f58r_blind_w{args.wave}_{k:04d}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
