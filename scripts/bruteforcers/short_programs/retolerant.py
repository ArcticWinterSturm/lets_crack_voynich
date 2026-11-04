"""
The second stage of the short programs as a step of its own (tolerance.py): over the finished records of any wave (1, 2,
3 state cuts, 3 e / i clocks), without computing them again, and its practical test on plants with the scribe's slips.

Why a step   a wave's registration is the sha of its entry point's file and of scoring.score_program: a new option in
             either would refuse every checkpoint of the waves done and of the one running. The stage needs only what a
             record keeps (the key, the settings), costs ~0.3 s a program against minutes of the search, and the order of
             the programs stays the exact reading's: so it runs after the pool, on what the floor reads out.

`run`        per checkpoint its wave by the registration (each wave's floor reads it, another registration is refused);
             the --top programs by exact V (input `any` aside, as the floor), the candidates and with --families the best
             of every family: the exact reading again (its V checked against the record), then the second stage. Per
             program the exact and the second reading, V, words, how many words the tolerance rescued and by which edits,
             C before and after; the rescued share's z over the programs read here (median / MAD); paragraph 1 both ways
             in Latin for the first --read by exact V, the candidates and the first by z.
Question     does the tolerance turn any of these readings into a readable text? A false reading gets words rescued as
             well (the tolerance writes most words one unit off), so the count alone says nothing; the Latin does.
`practical`  the plants of practical.py (q1+next2+thread4+item, the same draws and seeds), the fixed quarter's space through
             the cascade, readable as practical.py (threshold unchanged): the screen by exact V, every program shown read
             exactly and by the second stage; the program given; the true key and settings; the reserve of the truth
             V(true) - V(found) exactly and tolerantly. TRIAL: the scribe's slips of the plant (4 % of the words one local
             error, F 0.1 foreign units) are our model, not a measurement of the manuscript.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/retolerant.py run 'checkpoints/short_programs_w1*.json' 'checkpoints/short_programs_w2*.json' --results results/2026-11-04_short_programs_tolerance/retolerant_w1w2_rows.jsonl --families > results/2026-11-04_short_programs_tolerance/retolerant_w1w2_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/retolerant.py practical --workers 3 --results results/2026-11-04_short_programs_tolerance/practical_rows.jsonl > results/2026-11-04_short_programs_tolerance/practical_run.txt
"""

from __future__ import annotations

import sys
import glob
import json
import time
import argparse
import functools
import multiprocessing
from pathlib import Path
from dataclasses import dataclass
from collections.abc import Callable

import numpy as np

from box import report
from box import control
from box import sources
from box.battery import models
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import ei_step as ei
from bruteforcers.short_programs import cascade as cs
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import straighten as sg
from bruteforcers.short_programs import tolerance as tl
from bruteforcers.short_programs import practical as pr
from bruteforcers.short_programs import state_cuts as sx
from bruteforcers.short_programs import short_programs as lamac
from bruteforcers.short_programs import short_programs_ei as wave2
from bruteforcers.short_programs import short_programs_statecut as wave3cut
from bruteforcers.short_programs import short_programs_eiclock as wave3ei
from bruteforcers.short_programs import short_programs_floor as floor
from bruteforcers.short_programs import short_programs_ei_floor as floor2
from bruteforcers.short_programs import short_programs_statecut_floor as floor3cut
from bruteforcers.short_programs import short_programs_eiclock_floor as floor3ei

TOP = 100
READ = 10
BY_Z = 5
PREDICTION = """\
Plants (practical): with slips the exact reading reads ~0.70 of the letters (I261) and the second stage, under the key the
  exact search found, ~0.85 to 0.95 up to duplicates: readable on the screen where the exact screen had the true program
  first; clean plants unchanged (a word read exactly keeps its reading, so the letters can only rise).
Manuscript (run): the tolerance rescues words under every program; nothing of waves 1 and 2 turns readable."""


@dataclass(frozen=True)
class Wave:
    """How a wave's checkpoints are read and its programs read again."""

    name: str
    read_checkpoints: Callable
    program_named: Callable
    context: Callable


def wave1_context(program: st.Program) -> tuple:
    return wave1_world(lamac.has_fixed_cuts([program]))


@functools.cache
def wave1_world(fixed_cuts: bool) -> tuple:
    wheel = st.Wheel(fixed_cuts=fixed_cuts)
    universe = rd.Universe.of(wheel)
    page = rd.page_of(universe, rd.manuscript_sections(), lines=rd.manuscript_lines())
    return universe, st.Composer(wheel).codebook, page, rd.reader_of, "language"


@functools.cache
def context_world(name: str) -> tuple:
    ctx = {"wave2": wave2.context, "wave3cut": sx.context}[name]()
    return ctx.universe, ctx.book, ctx.page, ctx.reader, ctx.ties


@functools.cache
def waves() -> dict[str, Wave]:
    """By registration: wave 1, wave 2 (e / i by paragraph), wave 3 state cuts, wave 3 e / i clocks."""
    return {
        lamac.control_box().sha: Wave("w1", floor.read_checkpoints, lamac.program_named, wave1_context),
        wave2.control_box().sha: Wave(
            "w2", floor2.read_checkpoints, ei.program_named, lambda p: context_world("wave2")
        ),
        wave3cut.control_box().sha: Wave(
            "w3cut", floor3cut.read_checkpoints, sx.program_named, lambda p: context_world("wave3cut")
        ),
        wave3ei.control_box().sha: Wave(
            "w3ei", floor3ei.read_checkpoints, ei.program_named, lambda p: context_world("wave2")
        ),
    }


def control_box() -> control.Control:
    return control.Control(
        "short_programs_retolerant",
        control.Rule(holds="readable_second <= 0", checks=(), power=None, show=(), prediction=PREDICTION),
        tl.second_stage,
        seed=lamac.SEED,
        script=__file__,
    )


def main() -> None:
    args = parse_args()
    box = control_box()
    print(box.header(sources.banner(sources.page(rd.PAGE))), flush=True)
    if args.command == "practical":
        print(pr.THRESHOLD, flush=True)
        run_practical(args, box.sha)
    else:
        run_checkpoints(args, box.sha)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("run", "practical"))
    p.add_argument("checkpoints", nargs="*", help="run: checkpoint patterns of finished waves")
    p.add_argument("--top", type=int, default=TOP, help="run: programs by exact V per wave, `any` aside")
    p.add_argument("--read", type=int, default=READ, help="run: of them read out in Latin, by exact V")
    p.add_argument("--families", action="store_true", help="run: also the best by exact V of every family")
    p.add_argument("--results", required=True, help="one JSON line per program or plant: a rerun goes on from it")
    p.add_argument("--workers", type=int, default=3, help="practical: processes")
    p.add_argument("--only", default="", help="practical: plants by label:seed, comma separated")
    return p.parse_args()


def load_done(path: str, registration: str) -> dict[str, dict]:
    """The rows of an earlier run of the same registration; another registration is refused."""
    if not Path(path).exists():
        return {}
    rows = [json.loads(line) for line in Path(path).read_text().splitlines() if line]
    for row in rows:
        if row.get("registration") != registration:
            raise ValueError(f"{path}: a row of registration {str(row.get('registration'))[:12]}, not {registration[:12]}")
    return {row["name"]: row for row in rows}


def by_registration(patterns: list[str]) -> dict[str, list[str]]:
    groups: dict[str, list[str]] = {}
    for f in sorted({f for pattern in patterns for f in glob.glob(pattern)}):
        groups.setdefault(json.loads(Path(f).read_text()).get("registration"), []).append(f)
    return groups


def selected(rows: list[floor.Row], top: int, families: bool) -> list[floor.Row]:
    """The first `top` by exact V (`any` aside), every candidate, with `families` the best of every family."""
    best = sorted((r for r in rows if not floor.is_any(r)), key=lambda r: -r.value)
    for rank, r in enumerate(best):
        r.rank = rank + 1
    shown = best[:top] + [r for r in rows if r.candidate and r not in best[:top]]
    if families:
        for family in sorted({r.family for r in rows}):
            leader = max((r for r in rows if r.family == family), key=lambda r: r.value)
            if leader not in shown:
                shown.append(leader)
    return shown


def run_checkpoints(args: argparse.Namespace, registration: str) -> None:
    groups = by_registration(args.checkpoints)
    known = waves()
    unknown = [sha for sha in groups if sha not in known]
    if unknown:
        raise ValueError(f"checkpoints of no known wave: registrations {[str(s)[:12] for s in unknown]}")
    done = load_done(args.results, registration)
    latin = models.latin()
    rows: list[dict] = list(done.values())
    with open(args.results, "a") as out:
        for sha, files in groups.items():
            wave = known[sha]
            table, _ = wave.read_checkpoints(files, sha)
            floor.judge(table.rows)
            chosen = selected(table.rows, args.top, args.families)
            print(
                f"\n{wave.name}: {len(files)} checkpoints, {len(table.rows)} programs straightened; read here {len(chosen)} "
                f"(top {args.top} by exact V, candidates {sum(r.candidate for r in chosen)}, families {args.families})",
                flush=True,
            )
            progress = report.Progress(report.job_name(), total=len(chosen), part=wave.name, unit="prog")
            started = time.perf_counter()
            for r in chosen:
                name = f"{wave.name}|{r.program}"
                if name not in done:
                    row = second_row(wave, r, latin) | {"name": name, "registration": registration}
                    out.write(json.dumps(row) + "\n")
                    out.flush()
                    rows.append(row)
                progress.advance(1, r.program)
            progress.finish()
            print(f"{wave.name}: {time.perf_counter() - started:.0f} s for the programs not read before", flush=True)
    judge_rescue(rows)
    for name in sorted({row["wave"] for row in rows}):
        print_wave(name, [row for row in rows if row["wave"] == name], args.read)


def stage_of(wave: Wave, name: str, mapping: list[int], settings: list[int], latin: models.Latin, value: float):
    """The exact reading of a record again (its V checked) and the second stage under it."""
    program = wave.program_named(name)
    universe, book_of, page, reader_of, ties = wave.context(program)
    book, reader, key = book_of(program), reader_of(program), np.array(mapping)
    exact = sg.read_under(universe, book, page, key, settings, latin, ties, reader)
    if abs(exact.value - value) > floor.VALUE_TOLERANCE:
        raise ValueError(f"{name}: the value read here {exact.value:.2f} is not the job's {value:.2f}")
    return program, page, tl.second_stage(universe, book, page, key, settings, latin, ties, reader, exact)


def second_row(wave: Wave, r: floor.Row, latin: models.Latin) -> dict:
    _, _, stage = stage_of(wave, r.program, r.mapping, r.settings, latin, r.value)
    mapping = np.array(r.mapping)
    return {
        "wave": wave.name,
        "program": r.program,
        "family": r.family,
        "rank": getattr(r, "rank", None),
        "candidate": r.candidate,
        "mapping": r.mapping,
        "settings": r.settings,
        "value": r.value,
        "second": stage.numbers(mapping, latin),
        "rescued_words": [
            {
                "paragraph": x.paragraph + 1,
                "word": x.word + 1,
                "page": x.page,
                "written": x.written,
                "edits": list(x.edits),
                "latin": tl.latin_word(x.places, mapping),
                "taken": len(x.edits) <= tl.MAX_EDITS,
            }
            for x in stage.rescued
        ],
    }


def judge_rescue(rows: list[dict]) -> None:
    """z of the rescued share of the words not read exactly, over the programs of the same wave read here."""
    for name in {row["wave"] for row in rows}:
        members = [row for row in rows if row["wave"] == name]
        shares = np.array([rescued_share(row) for row in members])
        z = floor.band_z(shares) if len(members) >= floor.MIN_FAMILY else np.full(len(members), np.nan)
        for row, value in zip(members, z):
            row["z_rescued"] = float(value)


def rescued_share(row: dict) -> float:
    s = row["second"]
    missing = s["words"] * (1 - s["words_exact"])
    return s["rescued"] / missing if missing >= 1 else 0.0


def print_wave(name: str, rows: list[dict], read: int) -> None:
    by_v = sorted(rows, key=lambda row: -row["value"])
    print(f"\n{name}: {len(rows)} programs by exact V (rank among the wave's programs without `any`; second = exact where it read, tolerant elsewhere)")
    print_rows(by_v)
    shares = [rescued_share(row) for row in rows]
    words = [(row["second"]["words_exact"], row["second"]["words_second"]) for row in rows]
    print(
        f"  rescued share of the words not read exactly: median {np.median(shares):.3f}, min {min(shares):.3f}, max {max(shares):.3f}; "
        f"words read median {np.median([a for a, _ in words]):.3f} -> {np.median([b for _, b in words]):.3f}"
    )
    by_z = sorted(rows, key=lambda row: -np.nan_to_num(row.get("z_rescued", np.nan), nan=-np.inf))
    print(f"\n{name}: by z of the rescued share")
    print_rows(by_z[:10])
    shown = by_v[:read] + [row for row in rows if row["candidate"] and row not in by_v[:read]]
    shown += [row for row in by_z[:BY_Z] if row not in shown]
    print_readouts(name, shown)


def print_rows(rows: list[dict]) -> None:
    print(
        f"  {'rank':>5s} {'program':48s} {'V exact':>9s} {'V tol':>9s} {'words':>13s} {'loose':>5s} {'rescued':>7s} {'z':>6s} {'changed':>7s} {'C':>15s} sub/out/in  cand"
    )
    for row in rows:
        s = row["second"]
        print(
            f"  {str(row['rank']):>5s} {row['program'][:48]:48s} {s['V_exact']:9.1f} {s['V_tolerant']:9.1f} "
            f"{s['words_exact']:.3f}->{s['words_second']:.3f} {s['words_loose']:.2f} {s['rescued']:7d} {row.get('z_rescued', float('nan')):6.2f} {s['changed']:7d} "
            f"{s['C_exact']:.3f}->{s['C_second']:.3f} {s['kinds']['sub']}/{s['kinds']['out']}/{s['kinds']['in']}  {'YES' if row['candidate'] else ''}"
        )


def print_readouts(name: str, rows: list[dict]) -> None:
    """Paragraph 1 exactly and by the second stage, in Latin, read again from the rows' key and settings."""
    wave = next(w for w in waves().values() if w.name == name)
    latin = models.latin()
    for row in rows:
        program, page, stage = stage_of(wave, row["program"], row["mapping"], row["settings"], latin, row["value"])
        print(f"\n#{row['rank']} {row['program']} ({row['family']}): {describe(program)}")
        print("  sign -> letter: " + " ".join(f"{row_signs()[k]}:{models.LATIN[x]}" for k, x in enumerate(row["mapping"])))
        tl.print_second(page.words[0], stage, np.array(row["mapping"]), latin)


@functools.cache
def row_signs() -> list[str]:
    return st.Wheel().row


def describe(program) -> str:
    inner = getattr(program, "program", None)
    return f"{inner.describe()}; e / i {program.variation}" if inner is not None else program.describe()


def run_practical(args: argparse.Namespace, registration: str) -> None:
    cases = practical_cases()
    if args.only:
        wanted = set(pr.only_of(args.only))
        cases = [c for c in cases if (c.label, str(c.seed)) in wanted]
    print(PREDICTION.split("Manuscript")[0], flush=True)
    print(
        "TRIAL: the plants `+slips` carry our model of the scribe's slips (4 % of the words one local error, F 0.1), not a "
        f"measurement of the manuscript. Plants: {len(cases)}; space: the fixed quarter ({pr.SHOW} rows of the screen read).",
        flush=True,
    )
    done = load_done(args.results, registration)
    todo = [c for c in cases if pr.case_name(c) not in done]
    rows = list(done.values())
    with (
        multiprocessing.Pool(args.workers, pr.init_worker, (1,), maxtasksperchild=4) as pool,
        open(args.results, "a") as out,
    ):
        for row in pool.imap_unordered(practical_case, todo):
            row["registration"] = registration
            rows.append(row)
            out.write(json.dumps(row) + "\n")
            out.flush()
            print_plant(row)
    print_practical_summary(rows)


def practical_cases() -> list[pr.Case]:
    """practical.py's fixed plants: favourable and valid draws, with the slips (the trial) and clean."""
    return [c for c in pr.cases_of_the_test(["fixed"], 5)]


def practical_case(case: pr.Case) -> dict:
    """One plant: the true key, the program given and the screen, each exactly and by the second stage."""
    started = time.perf_counter()
    row: dict = {"name": pr.case_name(case), "label": case.label, "program": case.program, "seed": case.seed}
    try:
        book, made = pr.make_plant(case)
    except ValueError as e:
        return row | {"no_draw": str(e)}
    ctx = pr._WORKER["ctx"].with_page(made.sections)
    latin = pr._WORKER["latin"]
    program = lamac.program_named(case.program)
    reader = ctx.reader(program)
    tables = sg.Tables.of(ctx.universe, book, ctx.page, reader)
    key = pl.true_key(made)
    settings = [pr.setting_kept(tables, k, book, t) for k, t in enumerate(made.settings)]
    true = tl.second_stage(
        ctx.universe, book, ctx.page, key, settings, latin, "language", reader, tables.read(key, settings, latin, "language")
    )
    given = sg.straighten(ctx.universe, book, ctx.page, 1, reader=reader)
    found = tl.second_stage(
        ctx.universe, book, ctx.page, given.solution.mapping, given.settings, latin, "language", reader, given.read
    )
    row |= {
        "written": made.written,
        "true": backs(key, true, made),
        "given": backs(given.solution.mapping, found, made),
        "reserve_exact": round(true.exact.value - found.exact.value, 1),
        "reserve_tolerant": round(true.tolerant.value - found.tolerant.value, 1),
        "truth": " ".join(pr.plain_word(made, word) for word in made.truth[0][:14]),
    }
    row["screen"] = screen_of(ctx, made, program, latin, case.seed)
    row["seconds"] = round(time.perf_counter() - started)
    return row


def backs(key: np.ndarray, stage: tl.SecondStage, made: pl.Plant) -> dict:
    """The plant's letters back from the exact, the second and the unrestricted tolerant reading; words read."""
    out = {}
    for name, read in (("exact", stage.exact), ("second", stage.merged), ("loose", stage.loose), ("tolerant", stage.tolerant)):
        back = pl.up_to_duplicates(key, read, made)
        out[name] = [round(back["up_to_duplicates"], 3), round(back["exact"], 3), round(read.words_read, 3)]
    out["rescued"] = [len(stage.taken), len(stage.rescued)]
    out["V"] = [round(stage.exact.value, 1), round(stage.tolerant.value, 1)]
    out["latin"] = " ".join(tl.latin_word(w, key) for w in stage.merged.reading.sections[0][:14])
    return out


def readable(back: list[float]) -> bool:
    return back[0] >= pr.READABLE_UP_TO_DUPLICATES and back[1] >= pr.READABLE_EXACT


def screen_of(ctx, made: pl.Plant, program: st.Program, latin: models.Latin, seed: int) -> dict:
    """The cascade's screen by exact V; each program shown read exactly and by the second stage."""
    result = cs.show_fixed(ctx, pr._WORKER["fixed"], seed)
    true_print = st.fingerprint(ctx.book(program))
    rows = []
    for shown in result.shown[: pr.SHOW]:
        if shown.got is None:
            continue
        book = ctx.book(shown.program)
        stage = tl.second_stage(
            ctx.universe,
            book,
            ctx.page,
            shown.got.solution.mapping,
            shown.got.settings,
            latin,
            "language",
            ctx.reader(shown.program),
            shown.got.read,
        )
        got = backs(shown.got.solution.mapping, stage, made)
        rows.append(
            {
                "program": shown.program.name,
                "true_book": st.fingerprint(book) == true_print,
                "stage": shown.stage,
                "value": round(shown.value, 1),
                **{name: got[name] for name in ("exact", "second", "loose", "tolerant", "rescued", "V")},
                "latin": got["latin"],
            }
        )
    place = {
        name: next((k + 1 for k, r in enumerate(rows) if readable(r[name])), None)
        for name in ("exact", "second", "loose", "tolerant")
    }
    return {
        "first_readable": place,
        "rows": rows[: max(pr.LEADING_ROWS, place["second"] or 0, place["exact"] or 0)],
        "seconds": {k: round(v, 1) for k, v in result.seconds.items()},
    }


def print_plant(row: dict) -> None:
    head = f"{row['label']:16s} {row['seed']:3d}"
    if row.get("no_draw"):
        print(f"{head} no draw: {row['no_draw']}", flush=True)
        return
    t, g, s = row["true"], row["given"], row["screen"]
    print(
        f"{head} written {row['written']} | true key exact {t['exact'][0]:.3f}/{t['exact'][1]:.3f} second {t['second'][0]:.3f}/{t['second'][1]:.3f} "
        f"(tolerant {t['tolerant'][0]:.3f}/{t['tolerant'][1]:.3f}) | program given exact {g['exact'][0]:.3f}/{g['exact'][1]:.3f} "
        f"second {g['second'][0]:.3f}/{g['second'][1]:.3f} (loose {g['loose'][0]:.3f}/{g['loose'][1]:.3f}, tolerant {g['tolerant'][0]:.3f}/{g['tolerant'][1]:.3f}), "
        f"rescued {g['rescued'][0]} (loose {g['rescued'][1]}) | reserve exact {row['reserve_exact']:+.1f} tolerant {row['reserve_tolerant']:+.1f} | screen first readable "
        f"exact {s['first_readable']['exact']} second {s['first_readable']['second']} loose {s['first_readable']['loose']} tolerant {s['first_readable']['tolerant']} | {row['seconds']} s",
        flush=True,
    )
    print(f"    truth  {row['truth']}\n    second {g['latin']}", flush=True)
    for k, r in enumerate(s["rows"]):
        print(
            f"      #{k + 1} {r['program']:34s} {'(true book)' if r['true_book'] else '':11s} V {r['value']:9.1f} exact {r['exact'][0]:.3f}/{r['exact'][1]:.3f} "
            f"second {r['second'][0]:.3f}/{r['second'][1]:.3f} loose {r['loose'][0]:.3f}/{r['loose'][1]:.3f} words {r['exact'][2]:.2f}->{r['second'][2]:.2f} ({r['loose'][2]:.2f})",
            flush=True,
        )


def print_practical_summary(rows: list[dict]) -> None:
    print(
        f"\nsummary, readable = up to duplicates >= {pr.READABLE_UP_TO_DUPLICATES} and exactly >= {pr.READABLE_EXACT} (practical.py, unchanged):"
    )
    groups: dict[str, list[dict]] = {}
    for row in rows:
        groups.setdefault(row["label"], []).append(row)
    for label, group in sorted(groups.items()):
        drawn = [r for r in group if not r.get("no_draw")]
        parts = []
        for reading in ("exact", "second", "loose", "tolerant"):
            places = sorted(p for r in drawn if (p := r["screen"]["first_readable"][reading]) is not None)
            given = sum(readable(r["given"][reading]) for r in drawn)
            true = sum(readable(r["true"][reading]) for r in drawn)
            parts.append(f"{reading}: screen {len(places)}/{len(drawn)} {places}, given {given}, true key {true}")
        reserves = [(r["reserve_exact"], r["reserve_tolerant"]) for r in drawn]
        worse = sum(r["given"]["second"][k] < r["given"]["exact"][k] for r in drawn for k in (0, 1))
        print(f"  {label:16s} " + " | ".join(parts) + f" | no draw {len(group) - len(drawn)}", flush=True)
        print(
            f"  {'':16s} program given back exact -> second: "
            + ", ".join(f"{r['given']['exact'][0]:.3f}/{r['given']['exact'][1]:.3f}->{r['given']['second'][0]:.3f}/{r['given']['second'][1]:.3f}" for r in drawn)
            + f"; second below exact {worse}; reserve exact / tolerant {reserves}",
            flush=True,
        )


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
