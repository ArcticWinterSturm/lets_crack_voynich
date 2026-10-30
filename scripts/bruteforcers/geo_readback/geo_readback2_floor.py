"""
The verdict of wave 2 (geo_readback2): a registration of its own over the checkpoints of geo_readback2's jobs, which
it reads under their registration and does not change (as geo_readback_floor over wave 1), so that a fix of this
report does not invalidate the pool's checkpoints.

Rule      geo_readback2's measure (imported): per null family the excess of every machine over its draws' mean, G,
          the leave-one-out null G; in the wheel family every machine's excess less its own floor F(m) = its largest
          excess over the dealt wheels on Timm's five seeds; excess = the smallest margin; above floor = excess - 50
          bits; (a) also needs the best machine's read >= 0.15. (a) / (b) / (c) as geo_readback2.MEANING, the class power as registered there (power plants: their
          machine's excess less its floor against T + 50).
Checks    geo_readback2's registration (RULE.checks) but one: the full plants above their dealt wheels, their best
          machine their batch but for the unit, a thread for a ruler (geo_readback2: but for the unit), read back >= 0.15,
          above their machines' floors + 50; every Timm seed held out below the other four's floor + 50.
Changes   as registered in geo_readback2 before any pool run (its CHANGES): the floor per machine from Timm's five
          seeds, the plants above it + 50 instead of 'Timm at the null', 10 power plants a class, 'no' for a nearly
          complete cipher only; after phase B2's controls (SHAPE_CHANGES): the plants' check takes a thread winner of
          a ruler plant (and back), a ruler-written plant being a thread-written one (Wheel.write_cell writes the
          first line of a ruler); every other shape must be equal. Before phase A2 (POWER_CHANGES): the power of
          2aq is read under the anchor when its checkpoints are given, phase A's beside without a word. Before phase
          A3 (QONLY_CHANGES): the power of 2aq under qonly (q / piece), a table per value, A2's beside. Before
          input 4 (INPUT_CHANGES): --space 2aq4, the letter on ring 4, its verdict on its own under its own
          registration, the input 2 twin of every plant beside.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback2_floor.py checkpoints/geo_readback2b_2a_power_* checkpoints/geo_readback2b_2b_power_* checkpoints/geo_readback2b_*_sieve_* checkpoints/geo_readback2b2_2aq_plant* checkpoints/geo_readback2b2_2aq_timm* > geo_readback2b2_floor2_run.txt
  (the controls alone; with phase C2's checkpoints of 2aq, manuscript and beside, f66r is reported; with phase A2's
  checkpoints/geo_readback2c_2aq_power_* the power of 2aq is the anchored one, POWER_CHANGES)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback2_floor.py checkpoints/geo_readback2b_2a_power_* checkpoints/geo_readback2b_2b_power_* checkpoints/geo_readback2b_*_sieve_* checkpoints/geo_readback2c_* > geo_readback2c_run.txt
  (phases A2, B2 and C2 under the canon of 26 Oct, sh a bench with s, r, d or y: jobs geo_readback2c_*; the
  checkpoints of geo_readback2b2_* were read under the nine readings of sh and are refused, require_sources)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback2_floor.py checkpoints/geo_readback2b_2a_power_* checkpoints/geo_readback2b_2b_power_* checkpoints/geo_readback2b_*_sieve_* checkpoints/geo_readback2c_* checkpoints/geo_readback2d_2aq_power_* > geo_readback2d_run.txt
  (phase A3, the power of 2aq under both values of qonly, beside C2: QONLY_CHANGES)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback2_floor.py --space 2aq4 checkpoints/geo_readback2e_2aq_*.json > geo_readback2e_run.txt
  (the letter entered on ring 4, its verdict on its own: INPUT_CHANGES)
"""

from __future__ import annotations

import sys
import json
import math
import argparse
import functools
import dataclasses
import numpy as np
from pathlib import Path
from box.wheel import readback
from collections import Counter
from box.plaintext import latin17
from box.score import search_result
from box.wheel import machine_spaces
from bruteforcers.geo_readback import geo_readback2 as g2

from box import control
from box import sources
from box.score import floor
from box.wheel.machine_spaces import Wheel
from box.wheel.machine_spaces import SPACES
from box.wheel.machine_spaces import Machine
from box.wheel.machine_spaces import GEOMETRIES
from box.wheel.machine_spaces import equivalents
from box.wheel.machine_spaces import space_batches
from box.wheel.machine_spaces import SPACE_GEOMETRIES
from bruteforcers.geo_readback.geo_readback2 import TIMMS
from bruteforcers.geo_readback.geo_readback2 import MARGIN
from bruteforcers.geo_readback.geo_readback2 import PLANTS
from bruteforcers.geo_readback.geo_readback2 import Reader
from bruteforcers.geo_readback.geo_readback2 import MEANING
from bruteforcers.geo_readback.geo_readback2 import FAMILIES
from bruteforcers.geo_readback.geo_readback2 import READ_TOP
from bruteforcers.geo_readback.geo_readback2 import make_text
from bruteforcers.geo_readback.geo_readback2 import EDGE_FLOOR
from bruteforcers.geo_readback.geo_readback2 import POWER_LINE
from bruteforcers.geo_readback.geo_readback2 import machine_at
from bruteforcers.geo_readback.geo_readback2 import space_size
from bruteforcers.geo_readback.geo_readback2 import power_classes
from bruteforcers.geo_readback.geo_readback2 import sieve_writers

PLANT_NAMES = tuple(name for space in SPACES for name in PLANTS[space])
TRUTH_KEYS = ("same but unit", "same but unit, ruler as thread", "true rank", "true gap", "read back")
LINE_SHAPES = {"thread", "ruler"}
UNIT_CHECK = "best machine is the plant's batch but for the unit"
SHAPE_CHECK = control.Check("best machine is the plant's batch but for the unit, a thread for a ruler", ("plantA1", "plantA2", "plantA3"), "same but unit, ruler as thread >= 1", "every")
SHAPE_CHANGES = """\
after phase B2's control table, before any look at f66r (B2 controls seen 27 Oct 2026; the f66r rows of phase C2 not
  seen at this registration): 4 of the 5 checks passed; plantA2 failed 'best machine is the plant's batch but for the
  unit' on the shape alone: its machine letter ruler before step one T4 out alt31 | block ring4 lone reset ccw, the
  winner the same machine with the shape thread (read 0.992), the true machine ranked 213. The cause, from the code:
  Wheel.write_cell writes psis[0], the first line of a ruler, which is the thread's line, so a ruler-written plant is
  letter for letter a thread-written plant (plantA2's batch: equal in all 2312 cells of rings 1 and 3, sigma 0-67 x
  offset 0-16, on the real wheel and its 10 dealt wheels); Cells.of reads every line of the shape, so the ruler
  reader is a superset of the thread reader (every cell's cores contain the thread's) and explains more on the dealt
  wheels too, which lowers its excess (plantA2's checkpoints: ruler above thread by +284 bits on the real wheel and
  +1558 to +2195 on the 10 dealt wheels; raw excess ruler +1304, thread +2926). The check was unwinnable for ruler
  plants by construction. Replaced in this registration by 'best machine is the plant's batch but for the unit, a
  thread for a ruler': the batches equal once the unit is the winner's, and the shape too unless both shapes are
  thread or ruler. Only this pair: a ruler writes its first line, the thread's (psis[0]); the shape beak is another
  scribe (the other ring's beak), a beak winner of a thread plant is a miss. 'same but unit' stays beside.
  geo_readback2 (its RULE, registration and checkpoints) is unchanged."""
POWER_CHANGES = """\
before phase A2 ran (the power of 2aq under the anchor, geo_readback2 power --space 2aq, jobs
  geo_readback2c_2aq_power_*: none of its plants seen), after phase C2's report under 5ad18b1c (I238: f66r 2aq not
  (a); the verdict 'weak': the power was phase A's, read without the anchor) and before wave 2 runs again under the
  canon of sh of 26 Oct (main 32c3bd06, jobs geo_readback2c_*): RemoteFox (27 Oct) "hoď tam tu sílu pod kotvou".
  The checkpoints are told apart by kind, no longer by registration alone: phase A = the power and sieve of 2a / 2b
  and the runs under their registration (Timm of 2a / 2b), phase A2 = the power of 2aq, phases B / C = every other
  run (2aq's plants, Timm and f66r; they may share phase A2's registration), each phase under one registration.
  When phase A2's checkpoints are given, the power of 2aq is theirs: a class's share of power plants whose excess
  over its conditioned dealt wheels less the machine's floor under the anchor (Timm of 2aq) clears the same T + 50;
  the classes are 2aq's; phase A's q-writer table stays beside without a word. Nothing else changes: the checks, the
  rows of the plants, of Timm and of f66r, T, the sieve, the structure column and the eyes are 5ad18b1c's (on C2's
  checkpoints the report is line for line the same but for the power). The power of a class drawing ruler plants
  is a lower bound (a ruler writes the thread's line; geo_readback2's CHANGES). The box's verdict word stays the
  rule's (it declares no control.Power); 'no' is said per class in the power table."""
QONLY_CHANGES = """\
before phase A3 ran (the power of 2aq under qonly, geo_readback2 power --space 2aq --qonly q / piece, jobs
  geo_readback2d_2aq_power_qq_* and _qp_*: none of its plants seen), after phase A2's power (geo_readback2c_2aq_power_*,
  a piece that is q alone written as nothing: empty verbose words) and RemoteFox's answer of 28 Oct ("mno, nevím. buď
  opíše q, nebo opíše kus"; geo_readback2's CHANGES). Phase A3 is a kind of its own: the power records of 2aq that carry
  qonly, under one registration (geo_readback2's, after the change; it need not be B / C's). Each value of qonly gets
  a power table of its own with its words ('no' where f66r is not (a) and the power >= 0.8), told against the same T +
  50 and the same floors as A2 (C2's f66r and B2's plants and Timm, under their registration). When A3 is given, A2's
  table stays beside without a word. Nothing else changes (checks, rows, T, sieve, structure, eyes: as before). Bound,
  registered with the axis: the readers of qonly read f66r and Timm otherwise than C2's legacy reader only in the
  batches with the piece before (and under "q" Timm in verbose; geo_readback_qonly_probe section 4: a machine's f66r
  excess by up to 37 bits, its Timm floor by up to 65), far inside f66r's distance to T + 50 (excess -665 bits, above
  floor -715 under C2); a power plant within ~65 bits of T + 50 may fall the other way under its value's own floor."""
INPUT_CHANGES = """\
before wave 2 with the letter entered on ring 4 ran (geo_readback2 --space 2aq4, jobs geo_readback2e_2aq_*: no text of
  input 4 read in the pool, no f66r number of input 4 seen; geo_readback2's CHANGES of 28 Oct, his words of TODO T120).
  --space 2aq4: the verdict of input 4 on its own, under a registration of its own (the box named geo_readback2_floor
  2aq4), over 2aq4's checkpoints only (any other space refused; and 2aq's verdict refuses input 4's): no phase A (the
  floor is Timm's under the anchor, as 2aq's), the runs one phase under one registration, the power under qonly q and
  piece one table each, as phase A3. Beside, never a check (his „spíš na 2“): every full plant read by its batch and
  key with the letter on the row (input 2), its excess over that batch's first 3 conditioned dealt wheels against
  its own machine's over its first 3, and per power class the share told apart (gap > 50 bits, or input 2 cannot
  pick qokar; geo_readback2.told_apart). Nothing else changes: measure, checks, T, floors and words as for 2aq.
  Fixed after the controls of geo_readback2e_2aq_* came home (352 checkpoints), before any f66r number of 2aq4 was
  seen: without power checkpoints of 2aq4 the power section read phase A's floors of 2a4, which has no phase A
  (KeyError); it now says 'power not run' and the controls and their checks are reported."""


def measure(data, rng) -> dict[str, object]:
    """
    geo_readback2.measure and, for a plant, whether the best machine is its batch but for the unit, a thread for a
    ruler and back (a ruler-written plant is a thread-written one; beak is another scribe); a plant whose machine
    lies outside a --limit run gets NaN where its truth would stand.
    """
    out = g2.measure(data, rng)
    found, truth, floor, space, _ = data
    if truth is None:
        return out
    if "same but unit" in out:
        best = machine_at(space, int((found["real"] - found["wheel"].mean(0) - floor).argmax())).batch
        shape = best.shape if {best.shape, truth.batch.shape} <= LINE_SHAPES else truth.batch.shape
        out["same but unit, ruler as thread"] = int(best == dataclasses.replace(truth.batch, unit=best.unit, shape=shape))
    for key in TRUTH_KEYS:
        out.setdefault(key, math.nan)
    return out


RULE = control.Rule(
    holds=g2.RULE.holds,
    checks=tuple(SHAPE_CHECK if check.name == UNIT_CHECK else check for check in g2.RULE.checks),
    power=None,
    show=tuple(key for shown in g2.RULE.show for key in ((shown, "same but unit, ruler as thread") if shown == "same but unit" else (shown,))),
    prediction=g2.RULE.prediction,
    changes=g2.RULE.changes + "\n" + SHAPE_CHANGES + "\n" + POWER_CHANGES + "\n" + QONLY_CHANGES + "\n" + INPUT_CHANGES,
)


def space_of(space: str) -> floor.Space:
    """Wave 2's machine space for the floor: the printout names it, a word's units joined without a dot."""
    return floor.Space(
        name=space,
        label=space,
        used_size=functools.partial(g2.used_size, space),
        shard_machines=functools.partial(g2.shard_machines, space),
        machine_at=functools.partial(machine_at, space),
        machine_index=functools.partial(g2.machine_index, space),
        decode=g2.decode,
        null_wheel=g2.null_wheel,
        timm_data=lambda found, timm_floor: (found, None, timm_floor, space, None),
    )


def readings_of(paths: list[str]) -> str:
    """
    The reading of the words the checkpoints were read under (T135: legacy where a checkpoint does not say, the
    waves before it), read one file at a time.

    Raises:
        ValueError: Checkpoints read under more than one reading.
    """
    found: dict[str, str] = {}
    for path in paths:
        found.setdefault(json.loads(Path(path).read_text()).get("readings", "legacy"), path)
    if len(found) > 1:
        raise ValueError(f"checkpoints read under {len(found)} readings of the words: {', '.join(f'{k} ({p})' for k, p in found.items())}")
    return next(iter(found), "legacy")


def rule_of(readings: str) -> control.Rule:
    """The floor's registration: RULE, under readings all with geo_readback2's READINGS_CHANGES."""
    return RULE if readings == "legacy" else dataclasses.replace(RULE, changes=RULE.changes + "\n" + g2.READINGS_CHANGES)


def index_files(paths: list[str], verdict: str = "2aq") -> tuple[dict, dict, dict, dict | None]:
    """
    The checkpoints by kind: searches {(space, text): {search: {shard: path}}}, power and sieve records, beside.
    By kind: phase A = the power and sieve of 2a / 2b and the runs under their registration (Timm of 2a / 2b);
    phase A2 = the power of 2aq under the anchor; phase A3 = the power of 2aq under qonly (power_records[(space,
    qonly)], both values); phases B / C = every other run (under the anchor, Timm of 2aq among them; they may share
    phase A2's registration). Each phase under one registration; phases A2, A3 and B / C read under the current
    sources (require_sources). Phase A's sources are printed, not required: it ran before they were recorded, under
    the alphabet of its own day. The input 4 verdict (2aq4) takes its own checkpoints only, 2aq's none of them.

    Raises:
        ValueError: A checkpoint not finished, of another verdict's space, or phases under several registrations.
    """
    searches: dict = {}
    power_records: dict = {space: [] for space in g2.ALL_SPACES}
    sieve_records: dict = {space: [] for space in g2.ALL_SPACES}
    beside_record = None
    registration_of: dict[str, str] = {}
    sources_of: dict[str, dict | None] = {}
    phase_of: dict[str, str] = {}
    for path in paths:
        record = json.loads(Path(path).read_text())
        if not record.get("finished"):
            raise ValueError(f"{path}: not finished")
        space = record.get("space")
        if (space in machine_spaces.SPACE_INPUT) != (verdict in machine_spaces.SPACE_INPUT) or (verdict in machine_spaces.SPACE_INPUT and space != verdict):
            raise ValueError(f"{path}: a checkpoint of space {space}, not of the verdict {verdict}'s (input {machine_spaces.SPACE_INPUT.get(verdict, 2)})")
        registration_of[path] = str(record.get("registration"))
        sources_of[path] = record.get("sources")
        mode = record.get("mode", "run")
        if mode == "power":
            qonly = record.get("qonly")
            phase_of[path] = "A" if record["space"] not in machine_spaces.SUBSPACES else "A2" if qonly is None else "A3"
            power_records.setdefault(record["space"] if qonly is None else (record["space"], qonly), []).extend(record["plants"])
        elif mode == "sieve":
            phase_of[path] = "A"
            sieve_records[record["space"]] += record["writers"]
        elif mode == "beside":
            beside_record = record
        else:
            for search in record["searches"]:
                searches.setdefault((record["space"], record["text"]), {}).setdefault(search, {})[(record["shard"], record["shards"], record.get("limit", 0))] = path
    registration_a = {registration_of[path] for path, phase in phase_of.items() if phase == "A"}
    registrations: dict[str, dict[str, str]] = {"A": {}, "A2": {}, "A3": {}, "B/C": {}}
    for path, sha in registration_of.items():
        phase_of.setdefault(path, "A" if sha in registration_a else "B/C")
        registrations[phase_of[path]].setdefault(sha, path)
    for phase, found in registrations.items():
        if len(found) > 1:
            raise ValueError(f"phase {phase} checkpoints of {len(found)} registrations: {', '.join(f'{sha[:12]} ({p})' for sha, p in found.items())}")
    for path, phase in phase_of.items():
        if phase != "A":
            floor.require_sources(path, sources_of[path])
    for phase, found in registrations.items():
        first = next(iter(found.values()), None)
        print(f"geo_readback2 registration of phase {phase}: {next(iter(found), 'none')}; sources {floor.described(sources_of[first]) if first else 'none'}")
    return searches, power_records, sieve_records, beside_record


def merge(args: argparse.Namespace) -> None:
    """
    Phase A per space (2a, 2b): Timm's five seeds and every machine's floor, the power plants, the sieve. The verdict
    over 2aq (the q writers of 2a; P-C excludes 2b): the full plants, f66r, the power of the q-writing power plants,
    the sieve of the q writers, the winner's structure column, the eyes.
    """
    page = readback.Page.of_f66r()
    entered = args.space in machine_spaces.SPACE_INPUT
    readings = readings_of(args.files)
    box = control.Control("geo_readback2_floor" + (f" {args.space}" if entered else ""), rule_of(readings), measure, seed=g2.SEED, script=__file__)
    searches, power_records, sieve_records, beside_record = index_files(args.files, args.space)
    sizes = f"{args.space} {space_size(args.space)} (the letter on ring 4)" if entered else f"2a {space_size('2a')}, 2b {space_size('2b')}, 2aq {space_size('2aq')}"
    print(box.header(sources.banner(*page.provenance) + f"\nwave 2 checkpoints: {len(args.files)} files, phase A and phases B / C each under one geo_readback2 registration; machines {sizes}; floor margin {MARGIN} bits; limit {args.limit or 'none'}"))
    print(MEANING + "\n")
    world = readback.World.build()
    reader = Reader(world, args.tol, anchor=True, readings=readings)
    real = Wheel(world.real)
    dealt = g2.DealtWheels(real)
    floors, timm_null = {}, {}
    for space in () if entered else SPACES:
        print(f"\n{'=' * 30} PHASE A {space}: {len(space_batches(space))} batches, {space_size(space)} machines {'=' * 30}")
        print(describe_space(space))
        space_floor, timm_null[space] = None, []
        for name in TIMMS:
            found = floor.assemble(space_of(space), name, searches.get((space, name), {}), args.limit)
            if found is None:
                continue
            floor.require_finite(space, name, found, 0.0)
            row = box.candidate(f"{name} {space}", name, (found, None, 0.0, space, None))
            timm_null[space].append(row.values["null G max wheel"])
            own = found["real"] - found["wheel"].mean(0)
            space_floor = own if space_floor is None else np.maximum(space_floor, own)
            print(f"{space} {name}: " + ", ".join(f"{k} {search_result.fmt(v)}" for k, v in row.values.items()))
        floors[space] = 0.0 if space_floor is None else space_floor
        if space_floor is None:
            print(f"{space}: no Timm checkpoints, the floor is 0 for every machine")
        else:
            print(floor.feeders(f"{space} floor per machine = its largest excess over the Timm seeds", space_floor, space_of(space).machine_at))
        threshold = (max(timm_null[space]) if timm_null[space] else math.nan) + MARGIN
        print(f"{space} power before phases B and C (T from Timm's null G only: optimistic):")
        print(power_report(space, power_records[space], threshold, None, floors[space]))
        print(sieve_report(space, sieve_records[space], None))
    for space in (args.space,):
        base = machine_spaces.SUBSPACES[space]
        verdict = space_of(space)
        print(f"\n{'=' * 30} VERDICT {space}: the q writers of {base}, {len(space_batches(space))} batches, {space_size(space)} machines {'=' * 30}")
        floor_used, null_max = floor.anchor_floor(box, verdict, {text: got for (at, text), got in searches.items() if at == space}, args.limit, TIMMS)
        print(floor.feeders(f"{space} floor per machine (Timm under the anchor) = its largest excess over the five seeds", floor_used, verdict.machine_at))
        plant_excess = {}
        for name, machine in PLANTS[base].items():
            found = floor.assemble(verdict, name, searches.get((space, name), {}), args.limit)
            if found is None:
                continue
            floor.require_finite(space, name, found, floor_used)
            text, truth = make_text(name, space, page, world, readings)
            back = latin17.letters_back(g2.decode(text, reader, real, machine), truth.plain)
            row = box.candidate(name, name, (found, machine, floor_used, space, back))
            null_max.append(row.values["null G max wheel"])
            plant_excess[name] = (verdict.machine_index(machine), found["real"] - found["wheel"].mean(0) - floor_used)
            print(f"\n{space} {name} (true machine: {machine.describe()}): " + ", ".join(f"{k} {search_result.fmt(v)}" for k, v in row.values.items()))
            print(floor.top_table(found, verdict, machine, floor_used))
            if entered:
                print(twin_report(reader, text, real, dealt, machine))
        found = floor.assemble(verdict, "manuscript", searches.get((space, "manuscript"), {}), args.limit)
        manuscript_holds, winner = None, None
        if found is not None:
            floor.require_finite(space, "manuscript", found, floor_used)
            row = box.manuscript(f"f66r {space}", (found, None, floor_used, space, None))
            null_max += [row.values[f"null G max {f}"] for f in FAMILIES if f"null G max {f}" in row.values]
            manuscript_holds = row.values["candidate"] >= 1
            winner = int(np.argmax(found["real"] - found["wheel"].mean(0) - floor_used))
            print(f"\n{space} f66r: " + ", ".join(f"{k} {search_result.fmt(v)}" for k, v in row.values.items()))
            print(floor.top_table(found, verdict, None, floor_used))
            print(floor.languages_report(found, verdict))
        threshold = (max(null_max) if null_max else math.nan) + MARGIN
        q_plants = [p for p in power_records[base] if machine_spaces.writes_q(machine_at(base, p["machine"]).batch)]
        anchored = power_records[space]
        qonly_tables = {qonly: power_records[(space, qonly)] for qonly in g2.QONLY if power_records.get((space, qonly))}
        if qonly_tables:
            if anchored:
                print(f"{space} power beside (phase A2, a piece that is q alone written as nothing; no word): {len(anchored)} power plants of {space}")
                print(power_report(space, anchored, threshold, None, floor_used))
            for qonly, plants in qonly_tables.items():
                print(f"\n{space} power under the anchor, qonly {qonly} (phase A3, QONLY_CHANGES): {len(plants)} power plants of {space}, a piece that is q alone written {'as q' if qonly == 'q' else 'as the piece one glyph further on'}, each read as f66r is under that value, less its machine's floor under the anchor (Timm of {space}); a lower bound where ruler plants are drawn")
                print(power_report(space, plants, threshold, manuscript_holds, floor_used))
                if entered:
                    print(distinction_report(space, plants))
        elif entered:
            print(f"\n{space} power: not run (no power checkpoints of {space} given); no word per class")
        elif anchored:
            print(f"{space} power beside (phase A, read without the anchor; no word): the {len(q_plants)} of {len(power_records[base])} power plants of {base} whose machine writes q")
            print(power_report(base, q_plants, threshold, None, floors[base]))
            print(f"\n{space} power under the anchor (phase A2): {len(anchored)} power plants of {space}, each read as f66r is, less its machine's floor under the anchor (Timm of {space}); a lower bound where ruler plants are drawn")
            print(power_report(space, anchored, threshold, manuscript_holds, floor_used))
        else:
            print(f"{space} power: the {len(q_plants)} of {len(power_records[base])} power plants of {base} whose machine writes q")
            print(power_report(base, q_plants, threshold, manuscript_holds, floors[base]))
        q_writers = [w for w in sieve_records[base] if machine_spaces.writes_q(sieve_writers(base)[w["writer"]][0])]
        print(f"{space} sieve: the q writers of {base}")
        print(sieve_report(base, q_writers, found))
        if winner is not None:
            print(floor.structure_report(verdict, winner, plant_excess, threshold, manuscript_holds))
        if found is not None:
            print(floor.reading_report(found, verdict, page, reader, real, floor_used, dealt, READ_TOP, note=sieve_note(base, sieve_records[base])))
    if beside_record is not None:
        for space, got in beside_record["spaces"].items():
            print(f"\nf76r.3 {space}: written exactly by {got['real']} batches x directions on the real wheel; dealt wheels {sorted(got['dealt'])}")
            for line in got["machines"][:10]:
                print(f"  {line}")
    print(box.report())


def twin_report(reader: Reader, text, real: Wheel, dealt: g2.DealtWheels, machine: Machine) -> str:
    """Input 4, beside: the full plant read by its machine and by its twin with the letter on the row (input 2)."""
    own = float(reader.run(text, real, machine.batch, [machine.member])[0][0])
    null = [float(reader.run(text, dealt.draw(machine.batch, k), machine.batch, [machine.member])[0][0]) for k in range(1, g2.COUNTERPART_DRAWS + 1)]
    apart = g2.input2_distinction(reader, text, real, dealt, machine, own, null)
    twin = "cannot pick qokar on the real wheel" if not apart["input 2 writes q"] else f"{apart['input 2']:+.1f}, gap {apart['gap']:+.1f}"
    return f"  input 2 twin (beside; {g2.COUNTERPART_DRAWS} dealt wheels each): own {apart['own']:+.1f} bits, input 2 {twin}; told apart: {'yes' if g2.told_apart(apart) else 'NO'}"


def distinction_report(space: str, plants: list[dict]) -> str:
    """Input 4, beside the power: per class the share of power plants told apart from their input 2 twin (rows and columns as the power)."""
    classes = power_classes(space)
    by_class: dict[int, list[bool]] = {}
    for p in plants:
        by_class.setdefault(p["class"], []).append(g2.told_apart(p["distinction"]))
    share = {c: float(np.mean(v)) for c, v in by_class.items()}
    rows = list(dict.fromkeys(c[:6] for c in classes))
    columns = [(unit, step) for unit in readback.UNITS_IN for step in readback.STEPS]
    lines = [f"  told apart from input 2 (gap > {MARGIN:.0f} bits or input 2 cannot pick qokar; a share of the class's plants): {sum(v >= POWER_LINE for v in share.values())} of {len(share)} classes >= {POWER_LINE}; plants {sum(sum(v) for v in by_class.values())} of {len(plants)}"]
    lines.append("  " + f"{'geometry out':34}" + " ".join(f"{(u[0] + ':' + s)[:7]:>7}" for u, s in columns))
    for key in rows:
        cells = []
        for unit, step in columns:
            c = classes.index(key + (step, unit)) if key + (step, unit) in classes else None
            cells.append(f"{'-':>7}" if c is None or c not in share else f"{share[c]:7.1f}")
        geometry, r1beak, output = key[:3]
        lines.append("  " + f"{geometry + ('' if r1beak == 308 else f'/{r1beak}') + ' ' + output:34}" + " ".join(cells))
    return "\n".join(lines)


def describe_space(space: str) -> str:
    merged = [f"{b.geometry} out {b.output} also {'/'.join(v[1:])}" for b, v in equivalents(space).items() if len(v) > 1]
    geometries = "; ".join(f"{g}: {GEOMETRIES[g].layouts}" for g in SPACE_GEOMETRIES[space])
    return f"geometries ({geometries})\nmerged as identical: {', '.join(sorted(set(merged))) or 'none'}"


def power_report(space: str, plants: list[dict], threshold: float, holds: bool | None, timm_floor) -> str:
    """
    Power per class = the share of its power plants above the threshold; the class's word: 'no' (f66r not (a), power
    >= POWER_LINE), 'below resolution', or 'candidate' (f66r is (a)). Rows: geometry x output x mechanism; columns:
    unit x step.
    """
    classes = power_classes(space)
    if not plants:
        return f"\npower {space}: no power checkpoints"
    power_of = floor.class_power(plants, threshold, timm_floor)
    rows = list(dict.fromkeys(c[:6] for c in classes))
    columns = [(unit, step) for unit in readback.UNITS_IN for step in readback.STEPS]
    lines = [f"\nPOWER {space}: {len(plants)} power plants over {len(power_of)} of {len(classes)} classes; threshold = T + {MARGIN:.0f} = {threshold:.1f} bits (power = share of a class's plants whose machine's excess less its Timm floor clears it)"]
    lines.append("  " + f"{'geometry out mechanism':34}" + " ".join(f"{(u[0] + ':' + s)[:7]:>7}" for u, s in columns))
    word_counts = Counter()
    no_list = []
    for key in rows:
        cells = []
        for unit, step in columns:
            c = classes.index(key + (step, unit)) if key + (step, unit) in classes else None
            if c is None or c not in power_of:
                cells.append(f"{'-':>7}")
                continue
            value = power_of[c]
            word = floor.class_word(holds, value, POWER_LINE)
            word_counts[word] += 1
            if word == "no":
                no_list.append(key + (step, unit))
            cells.append(f"{value:6.1f}{'*' if word == 'no' else ' '}")
        geometry, r1beak, output, e16, trigger, ivalue = key
        label = f"{geometry}{'' if r1beak == 308 else f'/{r1beak}'} {output}" + ("" if e16 == "none" and ivalue == "drawn" else f" {e16}@{trigger} i:{ivalue}")
        lines.append("  " + f"{label:34}" + " ".join(cells))
    lines.append(f"  * = 'no' (f66r not (a), power >= {POWER_LINE}); classes: " + ", ".join(f"{w} {n}" for w, n in word_counts.items()))
    lines.append("  'no' = no for a nearly complete cipher (F 0.1 foreign units, 4 % slips, as the plants); for a partial cipher (F 0.3-0.8) the power is not measured: below resolution there")
    shapes = Counter()
    hits = Counter()
    for p in plants:
        batch = machine_at(space, p["machine"]).batch
        shapes[(batch.shape, batch.piece)] += 1
        hits[(batch.shape, batch.piece)] += p["excess"] - floor.floor_at(timm_floor, p["machine"]) > threshold
    lines.append("  by shape x piece (drawn per plant): " + ", ".join(f"{s} {pc} {hits[(s, pc)] / n:.2f} of {n}" for (s, pc), n in sorted(shapes.items())))
    lines.append(f"  read back of the power plants: median {np.median([p['read back'] for p in plants]):.2f}; seconds a plant median {np.median([p['seconds'] for p in plants]):.0f}")
    if holds is not None:
        lines.append(f"  'no' holds for {len(no_list)} of {len(classes)} classes (geometry output mechanism step unit, shape and piece any); every other class is below resolution")
    return "\n".join(lines)


def sieve_report(space: str, writers: list[dict], found: dict | None) -> str:
    """sigma_e, sigma_i (given skeleton / word) and the edge of every writer against hands 2 and 3 (bands 0.5-2 x)."""
    if not writers:
        return f"\nsieve {space}: no sieve checkpoints"
    from box.score import sigma_bands

    hands = {h: sigma_bands.manuscript_sigmas(sigma_bands.manuscript_tokens(h)) for h in sigma_bands.HANDS}
    table = sieve_writers(space)

    def band(value: float, key: str) -> bool:
        return all(sigma_bands.in_band(value, hands[h][key]) == "in" for h in sigma_bands.HANDS)

    e = [band(w["e"], "e") for w in writers]
    i = [band(w["i"], "i") for w in writers]
    edge = [w["edge"] >= EDGE_FLOOR for w in writers]
    lines = [f"\nSIEVE {space} (a listing, never a cut): {len(writers)} of {len(table)} writers (batch x direction, key line place next, origin 0)",
             f"  hands 2 / 3: sigma_e {hands['2']['e']:.3f} / {hands['3']['e']:.3f}, sigma_i {hands['2']['i']:.3f} / {hands['3']['i']:.3f}; band 0.5-2 x both hands; edge >= {EDGE_FLOOR} bit (I214)",
             f"  in the band for e: {sum(e)}; for i: {sum(i)}; for e AND i: {sum(a and b for a, b in zip(e, i))}; edge >= {EDGE_FLOOR}: {sum(edge)}; all three: {sum(a and b and c for a, b, c in zip(e, i, edge))}"]
    groups: dict[tuple, list] = {}
    for w, ok_e, ok_i, ok_edge in zip(writers, e, i, edge):
        batch = table[w["writer"]][0]
        groups.setdefault((f"{batch.geometry}{'' if batch.r1beak == 308 else f'/{batch.r1beak}'}", batch.output, batch.e16, batch.trigger, batch.ivalue), []).append((ok_e, ok_i, ok_edge, w))
    lines.append(f"  {'geometry out mechanism':34} {'n':>5} {'e':>5} {'i':>5} {'e+i':>5} {'edge':>5} {'all':>5} {'sigma_e med':>11} {'sigma_i med':>11} {'edge med':>8}")
    for (geometry, output, e16, trigger, ivalue), got in sorted(groups.items()):
        label = f"{geometry} {output}" + ("" if e16 == "none" and ivalue == "drawn" else f" {e16}@{trigger} i:{ivalue}")
        lines.append(f"  {label:34} {len(got):5d} {sum(g[0] for g in got):5d} {sum(g[1] for g in got):5d} {sum(g[0] and g[1] for g in got):5d} {sum(g[2] for g in got):5d} {sum(g[0] and g[1] and g[2] for g in got):5d} {np.nanmedian([g[3]['e'] for g in got]):11.3f} {np.nanmedian([g[3]['i'] for g in got]):11.3f} {np.nanmedian([g[3]['edge'] for g in got]):8.3f}")
    return "\n".join(lines)


def sieve_note(space: str, records: list[dict]):
    """Beside a machine in the reading for the eyes: its writer's sieve (sigma_e, sigma_i, edge), if the sieve ran it."""
    writer_of = {(b, d): k for k, (b, d) in enumerate(sieve_writers(space))}
    by_writer = {r["writer"]: r for r in records}

    def note(machine: Machine) -> str:
        sieve = by_writer.get(writer_of.get((machine.batch, machine.member.direction)))
        return "" if sieve is None else f"; sigma_e {sieve['e']:.3f} sigma_i {sieve['i']:.3f} edge {sieve['edge']:.3f}"

    return note


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("files", nargs="+", help="the checkpoints of geo_readback2's jobs")
    p.add_argument("--space", choices=(*g2.VERDICT_SPACES, *g2.INPUT_VERDICT_SPACES), default="2aq", help="the verdict: 2aq (the letter on the row, with phase A) or 2aq4 (on ring 4, its own registration)")
    p.add_argument("--limit", type=int, default=0, help="the first LIMIT batches of a space only, as the jobs ran (0: all)")
    p.add_argument("--tol", type=float, default=search_result.TOL)
    return p.parse_args()


def main() -> None:
    merge(parse_args())


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
