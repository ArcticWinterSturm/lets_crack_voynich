"""
The gate before the pool: the round trip (RemoteFox 2 Nov 2026: "ověříme že když ten program dáme reverzně, leze z toho
původní text, tak do poolu"). A primitive program ("najdi na 2, první kvadrant, skoč na stejný znak v dalším kvadrantu,
opiš ze 4") writes a known Latin text; the same program backwards must give it back, and the search must find it in the
space of programs.

Question  Do composition, reading and straightener together give back a text and pick its program out of the space?
Measure   round trip: the letters back under the true settings (flat reading: exactly and up to signs that write one
          piece); blind: the settings and the letters the straightener returns; the space: rank by gain_order.
Null      the same plant's pieces dealt among its words (scoring.py); no program may stand out on them.
Control   this is the control. It must also fail where it should: the step switched off (q1+thread4+item), another
          output ring, other programs of the space; the same pieces out of order.
Merges    latin17's 17 classes for a letter back; programs with one code book are one program (the list).

Run from data/ (at most two processes, about half an hour):
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/gate.py > results/2026-11-02_short_programs/gate_run.txt
"""

from __future__ import annotations

import sys
import json
import time
import random
import argparse
import multiprocessing
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import control
from box import sources
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import straighten as sg
from bruteforcers.short_programs import short_programs as lamac

GATE_PROGRAM = st.Program("q1", ("next2", "thread4"), "item")
ANY_PROGRAM = st.Program("any", ("next2", "thread4"), "item")
SWITCHED_OFF = (
    st.Program("q1", ("thread4",), "item"),
    st.Program("q1", ("next2", "thread3"), "item"),
    st.Program("q1", ("prev2", "thread4"), "item"),
    st.Program("q1", ("opposite", "thread4"), "item"),
)
PREDICTION = """\
Round trip under the true settings: up to homophones 1.00.
Blind: the settings found (up to a table within 1 place), letters back >= 0.6 on the favourable draw.
Space: the gate program (or a program with its code book) first by gain_order, above the step switched off.
Pieces out of order: the gate program's gain_order near 0, no gain beside the plant's.
Slips (4 %, F 0.1): the gate program still first. Input any: expected to fail, signs collide too much (report only)."""
TOP_QUICK = 12
TOP_ANY = 3
WORDS_KEPT = 0.9
QUICK_CAP = 160
ERRORS = 0.04
FOREIGN = 0.1

_WORKER: dict = {}


@dataclass
class Rung:
    """One plant of the gate."""

    label: str
    made: pl.Plant
    ctx: sc.Context


def main() -> None:
    args = parse_args()
    box = control.Control(
        "short_programs_gate",
        control.Rule(holds="gate_checks_failed <= 0", checks=(), power=None, show=(), prediction=PREDICTION),
        measure_label,
        seed=lamac.SEED,
        script=__file__,
    )
    print(box.header(sources.banner(sources.page(rd.PAGE))), flush=True)
    base = sc.Context.of(rd.manuscript_sections())
    plain = pl.latin_letters(8000)
    shape = pl.lengths_of(base.sections)
    wave = [lamac.program_named(p["name"]) for p in lamac.wave_programs()]
    print(f"space: {len(wave)} programs (rule letter); page shape {[len(s) for s in shape]} words", flush=True)

    book = base.composer.codebook(GATE_PROGRAM)
    settings, permutation = pl.favourable_draw(book, plain, args.seed)
    made = pl.write(base.universe, book, settings, shape, plain, args.seed, permutation=permutation)
    rung = Rung("favourable", made, base.with_page(made.sections))
    describe_plant(rung, base, book)
    round_trip = report_round_trip(rung, book)
    blind = report_blind(rung, book)

    rows = search_space(rung, wave, args.workers, args.stages)
    passed = report_space(rung, rows, book, base)

    shuffled = shuffled_plant(base, rung, book, rows)
    slips = report_slips(base, plain, shape, book, settings, permutation, args.seed, rows)
    report_negative_draws(base, plain, shape, args.seed)
    report_any(base, plain, shape, args.seed)
    report_ties(base, rung, book)

    checks = {
        "round trip up to homophones is 1.00": round_trip["up_to_homophones"] == 1.0,
        "blind letters back >= 0.6": blind >= 0.6,
        "gate program first in the space": passed,
        "pieces out of order: gain under a quarter of the plant's": shuffled,
        "slips: gate program first": slips,
    }
    print("\ngate:")
    for name, ok in checks.items():
        print(f"  {'pass' if ok else 'FAIL'}  {name}")
    print(f"verdict: {'gate passed' if all(checks.values()) else 'gate FAILED'}", flush=True)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--seed", type=int, default=lamac.PLANT_SEED)
    p.add_argument("--workers", type=int, default=2)
    p.add_argument(
        "--stages", default="", help="a json of the cheap stages of an earlier run on this plant: not computed again"
    )
    return p.parse_args()


def measure_label(data, rng):
    return {"gate_checks_failed": 0.0}


def describe_plant(rung: Rung, base: sc.Context, book: np.ndarray) -> None:
    made = rung.made
    print(f"\nplant ({rung.label}): {GATE_PROGRAM.name}: {GATE_PROGRAM.describe()}")
    for s in made.settings:
        print(f"  setting {s}: {base.wheel.settings[s].describe()}; {pl.damage_text(book, s)}")
    print(
        f"  tables apart: {[pl.table_distance(book, a, b) for a, b in ((made.settings[0], made.settings[1]), (made.settings[0], made.settings[2]), (made.settings[1], made.settings[2]))]} places"
    )
    print(
        f"  letters written {made.written}, left out because their sign falls into a gap {made.left_out} ({made.left_out / (made.left_out + made.written):.3f}); places out per paragraph {made.letters_out}",
        flush=True,
    )


def report_round_trip(rung: Rung, book: np.ndarray) -> dict:
    """The program backwards under the true settings, the flat model: what the machinery alone gives back."""
    sections = [
        rd.read(rung.ctx.universe, book[t : t + 1], rung.ctx.page).reading.sections[p]
        for p, t in enumerate(rung.made.settings)
    ]
    got = pl.round_trip(rd.Read(rd.decrypt.Reading(sections), rung.made.settings, [], []), rung.made, book)
    print(
        f"\nround trip, true settings, flat model: letters {got['letters']}; exactly back {got['exact']:.3f}; up to signs that write one piece {got['up_to_homophones']:.3f}; words read {got['words_read']:.3f}",
        flush=True,
    )
    return got


def report_blind(rung: Rung, book: np.ndarray) -> float:
    """Nothing known: program given, settings, substitution and reading found; the settings against the plant's."""
    started = time.perf_counter()
    got = sg.straighten(rung.ctx.universe, book, rung.ctx.page, 1)
    back = pl.letters_back(got.solution, got.read, rung.made)
    near = [pl.table_distance(book, a, b) for a, b in zip(got.settings, rung.made.settings)]
    print(
        f"blind, program given: settings found {got.settings} against {rung.made.settings} (tables apart {near} places); C {got.solution.per_letter:.3f}; letters back {back:.3f} ({time.perf_counter() - started:.0f} s)",
        flush=True,
    )
    return back


def init_worker(sections: list) -> None:
    _WORKER["ctx"] = sc.Context.of(rd.manuscript_sections()).with_page(sections)


def flat_of(name: str) -> tuple[str, float, float]:
    """Stage 0 of a program on the plant."""
    ctx = _WORKER["ctx"]
    got = rd.read(ctx.universe, ctx.composer.codebook(lamac.program_named(name)), ctx.page)
    return name, got.words_read, got.value


def quick_of(name: str) -> tuple[str, float | None]:
    """The straightener's value of a program on the plant, the quick strength."""
    ctx = _WORKER["ctx"]
    got = sg.straighten(ctx.universe, ctx.composer.codebook(lamac.program_named(name)), ctx.page, 1, **sg.QUICK)
    return name, None if got is None else got.value


def full_of(name: str) -> dict:
    ctx = _WORKER["ctx"]
    record, _ = sc.score_program(ctx, lamac.program_named(name), ctx.composer.codebook(lamac.program_named(name)))
    return record


def search_space(rung: Rung, wave: list[st.Program], workers: int, stages: str) -> list[dict]:
    """
    The cascade over the whole space on the plant: every program's flat reading, the quick straightener on those that
    read nearly as many words as the best, the full score with both nulls on the top by value and on the negatives.
    Every fully scored program is printed when it ends.
    """
    started = time.perf_counter()
    with multiprocessing.Pool(workers, init_worker, (rung.made.sections,)) as pool:
        by_value = cheap_stages(pool, wave, stages, started)
        top = [r[0] for r in by_value if r[0].split("+")[0] != "any"][:TOP_QUICK] + [
            r[0] for r in by_value if r[0].split("+")[0] == "any"
        ][:TOP_ANY]
        wanted = list(dict.fromkeys(top + [p.name for p in SWITCHED_OFF]))
        rows = []
        for record in pool.imap_unordered(full_of, wanted):
            rows.append(record)
            print(f"  scored {lamac.summary_line(record)}", flush=True)
    print(f"space, full score on {len(rows)} programs ({time.perf_counter() - started:.0f} s)", flush=True)
    return rows


def cheap_stages(pool, wave: list[st.Program], stages: str, started: float) -> list[tuple[str, float]]:
    """Stage 0 and the quick straightener, the programs by value; kept in a json, read back when `stages` names one."""
    if stages and Path(stages).exists():
        data = json.loads(Path(stages).read_text())
        print(
            f"\nspace, stage 0: {data['kept']} of {data['space']} programs read >= {WORDS_KEPT} of the best {data['best_words']:.3f}; quick straightener from {stages}",
            flush=True,
        )
        return [tuple(row) for row in data["by_value"]]

    flat = pool.map(flat_of, [p.name for p in wave], chunksize=8)
    best_words = max(row[1] for row in flat)
    kept = sorted((r for r in flat if r[1] >= WORDS_KEPT * best_words), key=lambda r: -r[2])
    print(
        f"\nspace, stage 0: best words read {best_words:.3f}; {len(kept)} of {len(flat)} programs read >= {WORDS_KEPT} of that ({time.perf_counter() - started:.0f} s)",
        flush=True,
    )
    names = [r[0] for r in kept[:QUICK_CAP]]
    quick = [r for r in pool.map(quick_of, names, chunksize=2) if r[1] is not None]
    print(f"space, quick straightener on {len(names)} programs ({time.perf_counter() - started:.0f} s)", flush=True)
    by_value = sorted(quick, key=lambda r: -r[1])
    if stages:
        Path(stages).write_text(
            json.dumps({"space": len(flat), "kept": len(kept), "best_words": best_words, "by_value": by_value}) + "\n"
        )
    return by_value


def shown(gain: float | None) -> str:
    """A gain of the table; None where a null of a program writing few letters has no solution."""
    return f"{gain:8.3f}" if gain is not None else f"{'-':>8s}"


def report_space(rung: Rung, rows: list[dict], book: np.ndarray, base: sc.Context) -> bool:
    rows = sorted((r for r in rows if r["gain_order"] is not None), key=lambda r: -r["gain_order"])
    gate_print = st.fingerprint(book)
    print(
        f"\n{'rank':>4s} {'program':34s} {'gain_order':>10s} {'V':>9s} {'C':>7s} {'gC dealt':>8s} {'gC atoms':>8s} letters"
    )
    first = None
    for k, r in enumerate(rows):
        same = st.fingerprint(base.composer.codebook(lamac.program_named(r["program"]))) == gate_print
        first = k if first is None and same else first
        if k < 15 or same or lamac.program_named(r["program"]) in SWITCHED_OFF:
            mark = (
                " <- the gate program's code book"
                if same
                else (
                    " <- step switched off or other output" if lamac.program_named(r["program"]) in SWITCHED_OFF else ""
                )
            )
            print(
                f"{k + 1:4d} {r['program']:34s} {r['gain_order']:10.1f} {r['text']['V']:9.1f} {r['text']['C']:7.3f} {shown(r['gain_c_dealt'])} {shown(r['gain_c_atoms'])} {r['text']['letters']}{mark}"
            )
    values = np.array([r["gain_order"] for r in rows])
    if first is not None and len(rows) > 1:
        rival = values[0 if first else 1]
        print(
            f"gate program at rank {first + 1} of {len(rows)} fully scored; gain {values[first]:.1f} against the best rival {rival:.1f}",
            flush=True,
        )
    return first == 0


def shuffled_plant(base: sc.Context, rung: Rung, book: np.ndarray, rows: list[dict]) -> bool:
    """The plant's pieces out of order: the same program must have nothing to read."""
    stage = sg.straighten(rung.ctx.universe, book, rung.ctx.page, 1)
    dealt = rd.dealt_pieces(rung.ctx.sections, stage.read.pieces, random.Random(11))
    ctx = base.with_page(dealt)
    record, _ = sc.score_program(ctx, GATE_PROGRAM, book)
    gate_print = st.fingerprint(book)
    reference = next(
        (
            r["gain_order"]
            for r in rows
            if st.fingerprint(base.composer.codebook(lamac.program_named(r["program"]))) == gate_print
        ),
        None,
    )
    if reference is None:
        reference = sc.score_program(rung.ctx, GATE_PROGRAM, book)[0]["gain_order"]
    print(
        f"\npieces out of order, gate program: gain_order {record['gain_order']} against {reference:.1f} on the plant; C {record['text']['C']}",
        flush=True,
    )
    return record["gain_order"] is not None and record["gain_order"] < reference / 4


def report_slips(
    base: sc.Context,
    plain: list[int],
    shape: list[list[int]],
    book: np.ndarray,
    settings: list[int],
    permutation: np.ndarray,
    seed: int,
    rows: list[dict],
) -> bool:
    """The same draw with 4 % local slips and F 0.1: the gate program against the top rivals of the clean plant."""
    units = pl.UnitsOfPage.of(base.sections)
    made = pl.write(
        base.universe,
        book,
        settings,
        pl.lengths_of(base.sections, FOREIGN),
        plain,
        seed,
        ERRORS,
        FOREIGN,
        units,
        permutation,
    )
    ctx = base.with_page(made.sections)
    gate_print = st.fingerprint(book)
    others = (
        r
        for r in rows
        if r["gain_order"] is not None
        and st.fingerprint(base.composer.codebook(lamac.program_named(r["program"]))) != gate_print
    )
    rivals = sorted(others, key=lambda r: -r["gain_order"])[:4]
    print(f"\nslips: errors {ERRORS}, foreign {FOREIGN}; letters {made.written}, left out {made.left_out}")
    values = {}
    for program in [GATE_PROGRAM] + [lamac.program_named(r["program"]) for r in rivals] + [SWITCHED_OFF[0]]:
        record, stage = sc.score_program(ctx, program, ctx.composer.codebook(program))
        back = pl.letters_back(stage.got.solution, stage.got.read, made) if stage.got else 0.0
        values[program.name] = record["gain_order"]
        print(
            f"  {program.name:34s} gain_order {record['gain_order']} words read {record['text'].get('words_read')} letters back {back:.3f}",
            flush=True,
        )
    return max(values, key=lambda k: -np.inf if values[k] is None else values[k]) == GATE_PROGRAM.name


def report_negative_draws(base: sc.Context, plain: list[int], shape: list[list[int]], seed: int) -> None:
    """Not a gate check (unit_test.py is): valid draws, random settings and permutation with the plant's bound on the gaps."""
    program = GATE_PROGRAM
    book = base.composer.codebook(program)
    print(
        f"\nvalid draws of settings and permutation (no gate check; at most {pl.LEFT_OUT_MAX} of a paragraph's letters in gaps):"
    )
    for k in range(3):
        settings, permutation = pl.valid_draw(book, plain, seed + 10 + k)
        made = pl.write(base.universe, book, settings, shape, plain, seed + 10 + k, permutation=permutation)
        ctx = base.with_page(made.sections)
        got = sg.straighten(ctx.universe, book, ctx.page, 1)
        back = pl.up_to_duplicates(got.solution.mapping, got.read, made, book)
        print(
            f"  settings {settings}: written {made.written}, left out {made.left_out}; found {got.settings}; exactly back {back['exact']:.3f}; up to duplicates {back['up_to_duplicates']:.3f}",
            flush=True,
        )


def report_any(base: sc.Context, plain: list[int], shape: list[list[int]], seed: int) -> None:
    """Input any, the scribe choosing the quarter: no gate check (the brief: try it)."""
    book = base.composer.codebook(ANY_PROGRAM)
    settings, permutation = pl.favourable_draw(book, plain, seed)
    made = pl.write(base.universe, book, settings, shape, plain, seed, permutation=permutation)
    ctx = base.with_page(made.sections)
    print(
        f"\ninput any: {ANY_PROGRAM.name}, settings {settings}, written {made.written}, left out {made.left_out}; {pl.damage_text(book, settings[0])}"
    )
    sections = [rd.read(ctx.universe, book[t : t + 1], ctx.page).reading.sections[p] for p, t in enumerate(settings)]
    rt = pl.round_trip(rd.Read(rd.decrypt.Reading(sections), settings, [], []), made, book)
    record, stage = sc.score_program(ctx, ANY_PROGRAM, book)
    back = pl.letters_back(stage.got.solution, stage.got.read, made) if stage.got else 0.0
    print(
        f"  true settings, flat: exactly back {rt['exact']:.3f}, up to one piece {rt['up_to_homophones']:.3f}; blind: settings {record['text'].get('settings')}, gain_order {record['gain_order']}, letters back {back:.3f}",
        flush=True,
    )


def report_ties(base: sc.Context, rung: Rung, book: np.ndarray) -> None:
    """Question 7: what the order of the letters decides under the flat model, and whether the straightener minds."""
    print("\nquestion 7, ties under the flat model:")
    plant_ties = rd.ties(rung.ctx.universe, book, rung.ctx.page)
    print(
        f"  plant, free setting: {plant_ties['changed']} of {plant_ties['words']} words change when the letters' order is reversed; same value {abs(plant_ties['value'] - plant_ties['value_reversed']) < 1e-6}"
    )
    page_ties = rd.ties(base.universe, book, base.page)
    print(
        f"  f58r, this program: {page_ties['changed']} of {page_ties['words']} words change; same value {abs(page_ties['value'] - page_ties['value_reversed']) < 1e-6}"
    )
    for ties in sg.TIES:
        got = sg.straighten(rung.ctx.universe, book, rung.ctx.page, 1, ties=ties)
        print(
            f"  plant, ties by {ties}: settings {got.settings}, C {got.solution.per_letter:.3f}, letters back {pl.letters_back(got.solution, got.read, rung.made):.3f}",
            flush=True,
        )


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
