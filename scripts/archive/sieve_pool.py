"""
The sieve of machines with every axis as a pool family (RemoteFox, 22 Oct 2026: "build something that tests all of
them, as several families if need be, put it into the pool and learn something"; every scribe may have used his own
setting and algorithm, so the conditions are judged PER HAND). The machine, readback and targets are sieve_axes.py.

Question  which values of which axes can the mechanism have, per hand: which cores (program x rule x cell x quarter
          automaton) survive floor 1, the readback and floors 2+3 for hand 1, 2, 3, and with which scribe.
Floors    in order, the cheapest first: floor 1 (static on the program with the core's output control,
          sieve_grammar.floor1 against the widest hand band), readback (sieve_axes.judge_readback: some of 3 keys
          reads back with amb2 <= 0.10; --readback: mark = floors 2+3 for every floor-1 survivor, cut = only for
          the cores that read back, complement = only for those that do not; cut + complement = mark, without a
          core run twice; RemoteFox 23 Oct: cut first, the complement after it), floors 2+3 per hand (sieve_axes.floors23: SCRIBES_PER_CORE scribe settings drawn from the 672
          of sieve_axes.SCRIBES by the core's seed, the same ones for every hand; a hand passes when some setting
          gives, in some language at some F of (0.14, 0.23, 0.32, 0.41, 0.5), ONE text with every kept condition
          inside the hand's band). A core that fails floor 1 is not tried further. The summary and the cost count
          survivors twice: without the readback and with it. Hands 4 and 5 have no targets (544 and 874 words):
          undecidable, never cut; a hand whose floors 2+3 cut under POWER is reported as undecidable too.
          MARK_ONLY (RemoteFox 23 Oct 2026: M11 for hand 2): a kept condition that marks the hand, never cuts it; the
          record keeps its value and the verdict with it as a cut ("full"), and the exception it was made under ("mo").
Kept      the conditions of floors 2+3 the check kept (scripts/sieve_pool_check.json via sieve_data, or --kept); run refuses without a passed check.
Space     a preset of SPACES: program lengths x rules (driver x k; l2x with the drivers of 23 Oct 2026, autokey,
          prevfirst and the word skip, sieve_axes.NEW_DRIVERS; l3k5 only k 0, 1, 3, 6, 10, the places of o l r k t
          on the row, row_shift_geometry.py) x cell/automaton (sieve_axes.automata: 4 without an
          automaton, 4 graphs x 3 triggers x 3 controls x 3 cell rules with one). The cores are visited in an affine
          permutation of their index, so the first shards are a uniform sample and the summary is valid at any point.
          l2xd (23 Oct 2026, RemoteFox: "optimalizaci udělej") = the cores of l2x under the same index; a rule-blind
          core (sieve_axes.rule_blind, 6 108 of the 21 504 classes program x cell x automaton) writes and is read
          the same under every rule but through a state marker, so its class runs as one: every member with the
          class's seed and a stream per hand x scribe, the readback and the scans shared by sieve_axes.text_group
          (evaluate, class mode); one record a rule block, "v" its distinct member records, "m" the variant of each
          rule; summary expands it into one record a core (expand), so counts and denominators stay those of l2x.
          Twins (24 Oct 2026): a core whose program writes exactly what a program with a lower number writes
          (twin_program: arc onto the input ring or a neighbouring one is spoke / below / above, out1above and
          out4below write nothing; 42 of the 192 programs, 15 when the automaton moves the output) is not run in
          l2xd; its record is its twin's (load_records), the twin core being the same machine.
Measure   (24 Oct 2026, sieve_axes.MEASURE 2: readback on letters, neutral nulls) every record carries "mv"; records
          and checkpoints of another measure never merge or resume; the l2xd jobs of measure 2 are sieve_pool_l2xd2_.
          The plants are readable under it: a key of 19 letters needs >= 19 cells, so no input of ring 2 and no
          sign input can be a plant (they fold letters, the readback cuts them).
          Measure 3 (24 Oct 2026, RemoteFox "asi to udělej"): the readback by a reader with the language
          (sieve_lmreader, lmcer <= TAU, every key read; the record keeps lm, lmk and rb), the key an axis
          (--key drawn / designed, Core.key; designed only where the input has as many cells as letters), the text
          and floors 2+3 as measure 2. The measure is the job's (--measure, default sieve_axes.MEASURE = 2): a job
          line of measure 2 names none and runs as before after the deploy; its check is sieve_pool_check.json,
          that of measure 3 sieve_pool_check_m3.json (CHECK_FILES); the jobs are sieve_pool_l2xd3<alphabet><des>_.
          Measure 4 (26 Oct 2026, the review of 25 Oct): measure 3 with the F grid of sieve_grammar.F_GRID (F = share
          of foreign pieces, up to the manuscript's 0.82 to 0.89, I140; measures 2 and 3 keep the grid they were
          checked on, sieve_axes.f_grid) without SKIP_CELLS (inside nulls at F 0.82 and 0.89: no word of the
          manuscript's length), the manuscript's bands from RemoteFox's reading of his pages (sieve_axes.band_readings)
          and STRATIFIED scribes (one per unit C); jobs sieve_pool_l2xd4_, check sieve_pool_check_m4.json. A check
          file carries its "f_grid", "skip" and "reading" (none: the old grid, nothing skipped, ZL) and check_record
          refuses a run, a selfcheck or a negative part whose code scans otherwise (fail-loud); the parts of a check
          carry "fg" and "rd" and a summary refuses a part of another grid or reading (the masks are laid out per F).
Check     (check) planted machines over every value of every new axis (cell, graph, trigger, control, in and out ring,
          out mode arc, every driver incl. those of 23 Oct, every marker setting, null, state, q, unit C), each a
          readable machine; a plant of a new driver (sieve_axes.NEW_DRIVERS) also has its text read with the turns of
          its twin without the axis (sieve_axes.twin_of): that must fail, or the sieve does not see the axis: floor 1
          against its own M19/M22; readback in >= 95 % of SEEDS seeds; floors 2+3 against the plant's OWN text (its hand's
          shape, its scribe, F drawn in [0.14, 0.5], a language drawn) +- tol: per condition P(pass) over DRAWS draws
          (a fresh key in each of the 9 languages x 5 F, as run scans them); a condition stays when every plant passes >= 95 %, then
          while some plant's joint P(pass) is under 95 % the condition whose removal raises the lowest joint most is
          dropped (sieve_grammar.check3). Negative control: a garbled machine (every cell a random o/l/d string) must
          fail the readback. Errors only local (sieve_axes). The bench (23 Oct 2026): the plant's own text is read
          with the bare bench as e e and as e (the wheel's pieces and the nulls, sieve_grammar.bench_reading), the
          band is the hull of the two (as the run's band over the manuscript's two readings, sieve_axes.bands); the
          summary prints the joint with the e e centre alone and the e centre alone beside it: the plant read with
          the bench as e must pass as with e e.
Check 3   (check --measure 3) check_variants: every plant under every value of the alphabet and key axes it can take
          (88 variants); the readback by lmcer in >= 95 % of SEEDS seeds; the null (the same texts read with a wrong
          key, null_readback) fails; garbled and blind machines fail; floors 2+3 of the kept conditions of measure 2
          jointly >= 95 % over --draws draws; fold with the drawn key is measure 2's text: draw 1 compared bit for
          bit with the check of measure 2 (check-summary --measure 3 --m2-parts).
Check 4   (check --measure 4) the variants of measure 3 whose plant fit_plant puts in the manuscript's shape (its
          own text has the manuscript's word length, PLANT_SHAPE; 6 of 29 plants have no such text and are left out),
          every variant with --draws draws on the grid of measure 4 (a skipped cell is a text that fails), the kept
          set chosen from every candidate (no regress, nothing taken from measure 2; check_summary_m4).
Negative  (negative --measure 4, negative-summary; blocker 4 of the review of 25 Oct 2026: every plant passed every
          condition and a core passes when any of its 216 texts does, so nothing showed the sieve can fail) machines
          that plainly do not write the manuscript (NEGATIVE_MACHINES: garbled, blind, substitution, noise) through
          the run's own scan (scan: floors23_m1 with scan_fs, the bands, marks and scribes of the measure) must fail
          against the manuscript's band of every hand; the manuscript's own text must pass it and its shuffles
          (symbols in the line, words over the text) fail; in a plant's frame (its own text as the manuscript, as the
          check) the plant must pass with its own scribe and the negatives fail; the other plants' machines with the
          plant's scribe are reported (the mechanism alone). The summary decides the check file's "passed".
Skip      (skip-pilot, 23 Oct 2026) whether the sieve sees the FULL periodic skip (every N letters, N 2..12): 240
          cores of l2 and each with a skip, cut mode, beside the twin with another seed as noise; if not, the axis
          belongs to the decryption, not to the sieve (skip-pilot-summary).
Summary   (summary) the records of the shards (checkpoints or RESULT lines): the share each floor cuts; per hand the
          survival share by every axis value (what the mechanism must have, by hand), the scribe values of the
          passing settings, the cores that survive for several hands; survivors to sieve_pool_survivors.txt.
          A record made under another MARK_ONLY is left out of the hands it concerns (redo-jobs lists their jobs).

Alphabet  (--alphabet merge / drop, RemoteFox 24 Oct 2026: the plain alphabet shrunk to the number of cells; the merges
          are the agent's, sieve_grammar Alphabet) run --space l2xd with every core in the alphabet fitted to its
          input's cells; a core whose input has >= 19 cells (FOLD_LETTERS) is left as an "na" placeholder (the
          alphabet would be fold itself). Records carry "ab" (merge16 ...), their core the "alphabet" part; records of
          one alphabet mode never merge with another (load_records alphabet=). Jobs: l2xd-jobs --alphabet (every l2x
          shard, the class units of inputs under 19 cells only, no class that fails floor 1: it fails it in any alphabet).

Span      (--space l2u / l2uo, measure 3 only; RemoteFox 24 Oct 2026: "from aiin on", the axes the agent's,
          sieve_grammar Span) the programs of sieve_axes.span_programs (input by unit, output from the unit entered:
          l2u on the input ring, 60 programs, 1 216 320 cores; l2uo on another ring, 180, 3 648 960) with every rule
          and automaton of l2xd, run as l2xd (run --l2x-shards over shards of CORES_PER_SHARD cores, --units over
          rule-blind classes; l2xd-jobs --space l2u); indices after those of l2xd (Space.base), records with "sp",
          summary --space l2u reads only them. The check: check --measure 3 --span (span_plants, every value of the
          span axes, the twin reader without the axis must fail), check-summary --measure 3 --span writes
          sieve_pool_check_m3u.json, the kept conditions the span spaces run with.

What RemoteFox said vs what the agent added: sieve_axes.py docstring; here the agent chose SCRIBES_PER_CORE (a
lower bound on survival: a core with an untried passing scribe is counted as cut), POWER, the order of floors.

Run from data/ (the check and the pilot in the pool by try, parts <= 1 h; the summaries locally):
~/voynich_venv/bin/python3 ../scripts/lamac_api.py try --timeout 3600 ../scripts/sieve_pool.py check --plants 0:5   (check-jobs lists the parts)
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py check-summary try/<part 1>.txt ... > sieve_pool_check_run.txt
~/voynich_venv/bin/python3 ../scripts/lamac_api.py try --timeout 3600 ../scripts/sieve_pool.py run --space l2 --shard 0 --shards 20000 --kept M3y,M4,...
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py jobs --space l2 --cores-per-job 100 > sieve_pool_jobs.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py summary [files] > sieve_pool_summary_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py redo-jobs sieve_pool_l2x_cut_jobs.txt > sieve_pool_l2x_cut_redo_jobs.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py l2xd-jobs --readback cut sieve_pool_l2x_cut_redo_jobs.txt <inflight list> > sieve_pool_l2xd_cut_jobs.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py check-jobs --measure 3 --draws 20 --plants-per-part 6   (the parts of the check of measure 3)
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py check-summary --measure 3 --m2-parts try/<part of measure 2>,... try/<part 1>.txt ... > sieve_pool_check_m3_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py l2xd-jobs --measure 3 --readback cut [--alphabet merge] [--key designed] > sieve_pool_l2xd3_cut_jobs.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py check-jobs --measure 3 --span --draws 20 --plants-per-part 2   (the parts of the check of the span plants)
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py check-summary --measure 3 --span try/<part 1>.txt ... > sieve_pool_check_m3u_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py l2xd-jobs --space l2u --measure 3 --readback cut [--alphabet merge] [--key designed] > sieve_pool_l2u3_cut_jobs.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py summary --space l2u --measure 3 [--alphabet merge] [--key designed]
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py check-jobs --measure 4 --draws 20 --plants-per-part 4   (the parts of the check of measure 4)
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py check-summary --measure 4 try/<part 1>.txt ... > sieve_pool_check_m4_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py negative-jobs --measure 4 --plants-per-part 4   (after check-summary: the negative parts read its kept set)
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py negative-summary --measure 4 try/<part 1>.txt ... > sieve_pool_negative_m4_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py l2xd-jobs --measure 4 --readback cut > sieve_pool_l2xd4_cut_jobs.txt
~/voynich_venv/bin/python3 ../scripts/lamac_api.py try --timeout 3600 ../scripts/sieve_pool.py skip-pilot --pairs 0:40
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py skip-pilot-summary try/<part 1>.txt ... > sieve_pool_skip_pilot_run.txt
"""

from __future__ import annotations

import sys
import json
import math
import time
import random
import argparse
import dataclasses
import statistics
from pathlib import Path
from collections import Counter, defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sieve_grammar as sg  # noqa: E402
import sieve_targets as st  # noqa: E402
import sieve_axes as sx  # noqa: E402
import sieve_data  # noqa: E402
import metrics  # noqa: E402
import corpus  # noqa: E402
import pool_outputs  # noqa: E402

SURVIVORS = Path("sieve_pool_survivors.txt")
STATUS_DIR = Path("lamac_status")
SCRIBES_PER_CORE = 4
POWER = 0.05
SEEDS = 20
DRAWS = 20
CHECK_LANGUAGES = len(sg.LANGUAGES)
KEEP = 0.95
SEED = 23
PERM_A = 2_654_435_761
CORE_SECONDS = 12.0
# Kept conditions that only mark, never cut, per hand. RemoteFox 23 Oct 2026: M11 (clustering of the 20 commonest
# words in blocks of 200) off as a cut for hand 2; after 126 jobs hand 2 had no survivor and 680 of the 934 cores that
# reached floors 2+3 failed M11 in every text. Natural texts 1.05 to 1.80, hand 2 2.2 to 2.7 (band hull 1.68 to 3.19):
# above every natural text, so the cut most likely measures the plain text (the content), not the machine.
MARK_ONLY = {"2": ("M11",)}
# The order floors 2+3 measure a text in (floors23_m1; it changes the time, never the result): greedy by P(fails |
# the ones before passed) / its cost net of its burned draws, per hand, from 960 texts of 16 cores of l2x cut that
# reached floors 2+3 (24 Oct 2026; per text: M27h+M27x 0.002 s and fail 49 / 39 %, M11 0.005 s 82 %, M7 0.002 s 31 %,
# M9e 0.014 s, M9a 0.017 s, M14b 0.024 s, M28 0.081 s; M1 0.046 s is measured in every text anyway).
FLOORS23_ORDER = {
    "1": ("M27h", "M27x", "M7", "M11", "M9e", "M14b", "M3y", "M28", "M13", "M2", "M3a", "M9a", "M6", "M4", "M15", "M8"),
    "2": ("M11", "M27h", "M27x", "M7", "M9a", "M14b", "M2", "M28", "M13", "M3y", "M3a", "M9e", "M6", "M4", "M15", "M8"),
    "3": ("M27h", "M27x", "M7", "M11", "M9a", "M3y", "M28", "M13", "M14b", "M2", "M3a", "M9e", "M6", "M4", "M15", "M8"),
}

SPACES = {
    "full": {"lengths": (2, 3, 4), "graphs": tuple(sx.GRAPHS), "drivers": sg.DRIVERS},
    "l23": {"lengths": (2, 3), "graphs": tuple(sx.GRAPHS), "drivers": sg.DRIVERS},
    "l2": {"lengths": (2,), "graphs": tuple(sx.GRAPHS), "drivers": sg.DRIVERS},
    "l3": {"lengths": (3,), "graphs": tuple(sx.GRAPHS), "drivers": sg.DRIVERS},
    "l3k5": {"lengths": (3,), "graphs": tuple(sx.GRAPHS), "drivers": sg.DRIVERS, "steps": (0, 1, 3, 6, 10)},
    "l2x": {"lengths": (2,), "graphs": tuple(sx.GRAPHS), "drivers": sx.DRIVERS},
    "l2xd": {"lengths": (2,), "graphs": tuple(sx.GRAPHS), "drivers": sx.DRIVERS},
    "l2u": {"lengths": (2,), "graphs": tuple(sx.GRAPHS), "drivers": sx.DRIVERS, "span": "same", "after": "l2xd"},
    "l2uo": {"lengths": (2,), "graphs": tuple(sx.GRAPHS), "drivers": sx.DRIVERS, "span": "other", "after": "l2u"},
}
# l2u / l2uo (Span, 24 Oct 2026): the programs of sieve_axes.span_programs with the rules and automata of l2xd, run
# as l2xd is (seeing cores by shard, rule-blind classes by rule block); their indices follow those of the space named
# by "after" (Space.base), so a record never shares "i" with one of l2xd, and the records carry "sp".
SPAN_SPACES = ("l2u", "l2uo")
CORES_PER_SHARD = 108
# l2xd = the cores of l2x with the same index (records of both merge by "i"); a core that is rule-blind
# (sieve_axes.rule_blind) is run in its class (program x cell x automaton, every rule) with one seed, see run_l2xd.
L2XD_SHARDS = {"cut": 36040, "complement": 299402}
BLOCK = 47


class Space:
    """The cores of a preset, by index; visited in an affine permutation (a uniform sample shard by shard)."""

    def __init__(self, name: str) -> None:
        spec = SPACES[name]
        self.name = name
        self.lengths = spec["lengths"]
        self.rules = [r for r in sx.rules(spec["drivers"]) if r[1] in spec.get("steps", range(sg.STEPS))]
        self.autos = [a for a in sx.automata() if a[1] in spec["graphs"]]
        self.listed = sx.span_programs(spec["span"]) if "span" in spec else None
        self.programs = len(self.listed) if self.listed is not None else sum(sx.program_count(n) for n in self.lengths)
        self.size = self.programs * len(self.rules) * len(self.autos)
        after = spec.get("after")
        self.base = Space(after).base + Space(after).size if after else 0
        self.a = PERM_A
        while math.gcd(self.a, self.size) != 1:
            self.a += 2

    def program(self, prog: int) -> sg.Program:
        return self.listed[prog] if self.listed is not None else sx.program_at(prog, self.lengths)

    def core(self, position: int) -> tuple[int, sx.Core]:
        index = (self.a * position + 7) % self.size
        rest, auto = divmod(index, len(self.autos))
        prog, rule = divmod(rest, len(self.rules))
        program = self.program(prog)
        return index, sx.Core(program, *self.rules[rule], *self.autos[auto])

    def shard(self, shard: int, shards: int) -> range:
        return range(shard * self.size // shards, (shard + 1) * self.size // shards)

    def index_of(self, prog: int, rule: int, auto: int) -> int:
        return (prog * len(self.rules) + rule) * len(self.autos) + auto

    def parts(self, index: int) -> tuple[int, int, int]:
        """index -> (program, rule, automaton) numbers."""
        rest, auto = divmod(index, len(self.autos))
        prog, rule = divmod(rest, len(self.rules))
        return prog, rule, auto

    def core_at(self, index: int) -> sx.Core:
        prog, rule, auto = self.parts(index)
        return sx.Core(self.program(prog), *self.rules[rule], *self.autos[auto])


_DEVICES: dict[sg.Program, sx.Device] = {}
_FLOOR1: dict[tuple, list[str]] = {}


def device_of(program: sg.Program) -> sx.Device:
    if program not in _DEVICES:
        if len(_DEVICES) > 64:
            _DEVICES.clear()
        _DEVICES[program] = sx.Device(sg.wheel(), program)
    return _DEVICES[program]


def floor1_of(core: sx.Core) -> list[str]:
    """Floor 1 of a core: a property of its program, cell rule and whether the automaton moves the output."""
    moves_output = core.graph != "none" and core.control in ("output", "both")
    key = (core.program, core.cell, moves_output)
    if key not in _FLOOR1:
        _FLOOR1[key] = sx.floor1(sx.static(device_of(core.program), core))
    return _FLOOR1[key]


# The check of each measure in its own file: a job of measure 2 keeps reading its check after measure 3 is deployed.
CHECK_FILES = {2: "sieve_pool_check", 3: "sieve_pool_check_m3", 4: "sieve_pool_check_m4"}
# The cells of the scan a measure leaves out, (null mode, F) (26 Oct 2026, blocker 3 of the review of 25 Oct: inside
# nulls at F >= 0.7 write words of 11 to 177 units). With inside nulls every letter's piece draws F/(1-F) null pieces,
# so a word of pieces of >= 1 coarse symbol has M22 >= 1/(1-F): 5.6 at F 0.82 and 9.1 at 0.89, above every hand's band
# (its top 3.86 to 3.97); over 120 floor-1 survivors 2 of 960 such texts lie in the band, at F 0.7 39 of 480 do and a
# plant fits there (sieve_word_length_gate_run.txt), so 0.7 stays. M22 as a fixed gate was tried and dropped: a fresh
# key moves the word length, plants hold it in 70 to 85 % of the draws (data/sieve_pool_check_m4_zl_run.txt).
SKIP_CELLS = {4: (("inside", 0.82), ("inside", 0.89))}
# The conditions a plant's own text must hold against the manuscript's band of its hand under the measure (fit_plant).
PLANT_SHAPE = {4: ("M22",)}
# Measures whose scan tries one scribe of every unit C (scribes_for).
STRATIFIED = (4,)


def scan_fs(measure: int, scribe: sx.Scribe) -> tuple[float, ...]:
    """The F the scan of the measure writes the scribe's texts at: its grid without SKIP_CELLS."""
    skip = SKIP_CELLS.get(measure, ())
    return tuple(f for f in sx.f_grid(measure) if (scribe.null, f) not in skip)
# The span spaces (measure 3 only) read the check of the span plants (check --measure 3 --span).
CHECK_SPAN = "sieve_pool_check_m3u"


def kept_conditions(for_run: bool = False, measure: int | None = None, space: str = "l2xd") -> list[str]:
    """
    The kept conditions of the passed check of the measure (default sieve_axes.MEASURE); for_run: the check must have
    run under that measure. A span space (SPAN_SPACES) reads CHECK_SPAN.
    """
    measure = sx.MEASURE if measure is None else measure
    name, data = check_record(measure, space)
    if not data.get("passed"):
        raise SystemExit(f"scripts/{name}.json: the check did not pass, nothing runs")
    if for_run and data.get("measure", 1) != measure:
        raise SystemExit(f"scripts/{name}.json: the check ran under measure {data.get('measure', 1)}, the job measures {measure}: run the check again")
    return data["kept"]


def check_record(measure: int, space: str = "l2xd") -> tuple[str, dict]:
    """
    The check file of the measure (CHECK_SPAN for a span space) and its content, refused (fail-loud) when it was made
    on another F grid, other skipped cells or another reading of the manuscript than the code scans now: a check
    without "f_grid" was made on sieve_axes.F_GRID_TO_25_OCT, one without "skip" with none, one without "reading" on ZL.
    """
    name = CHECK_SPAN if space in SPAN_SPACES else CHECK_FILES[measure]
    data = sieve_data.load(name)
    grid = tuple(data.get("f_grid", sx.F_GRID_TO_25_OCT))
    if grid != sx.f_grid(measure):
        raise SystemExit(f"scripts/{name}.json: its kept set was checked on the F grid {grid}, measure {measure} scans {sx.f_grid(measure)}: run its check again")
    skip = tuple(tuple(x) for x in data.get("skip", ()))
    if skip != SKIP_CELLS.get(measure, ()):
        raise SystemExit(f"scripts/{name}.json: checked with the cells {skip} left out, measure {measure} leaves out {SKIP_CELLS.get(measure, ())}: run its check again")
    reading = data.get("reading", "zl")
    if reading != sx.reading_of(measure):
        raise SystemExit(f"scripts/{name}.json: checked against the manuscript read as {reading!r}, measure {measure} reads {sx.reading_of(measure)!r}: run its check again")
    return name, data


def scribes_for(seed: int, n: int = SCRIBES_PER_CORE, measure: int | None = None) -> list[sx.Scribe]:
    """
    The scribe settings a core's floors 2+3 scan, drawn by the core's seed. Under a STRATIFIED measure one of every
    unit C (in a drawn order, cycled for n > 4): the unit C sets the word length (sieve_word_length_gate_run.txt),
    and 4 settings drawn from all 672 miss a given unit C with probability 0.32.
    """
    rng = random.Random(seed)
    if measure not in STRATIFIED:
        return rng.sample(sx.SCRIBES, n)
    units = list(sx.UNITS_OF_C)
    rng.shuffle(units)
    return [rng.choice([s for s in sx.SCRIBES if s.unit == units[k % len(units)]]) for k in range(n)]


READBACK_MODES = ("mark", "cut", "complement")


def mark_only(kept: list[str]) -> dict[str, list[str]]:
    """MARK_ONLY limited to the kept conditions, per hand with any: what the records carry as "mo"."""
    return {h: [c for c in cs if c in kept] for h, cs in MARK_ONLY.items() if any(c in kept for c in cs)}


def evaluate(index: int, core: sx.Core, kept: list[str], scribes: int = SCRIBES_PER_CORE, readback: str = "mark", seed_index: int | None = None, memo: dict | None = None, measure: int | None = None) -> dict:
    """
    Floor 1, readback, floors 2+3 per hand; the compact record of a core. The readback (rb, rbp) is not verified yet
    (FAKTA I158): mark runs floors 2+3 for every floor-1 survivor; cut only for a core that reads back; complement
    only for one that does not (the other cores of a complement run carry "in_cut": they are the cut run's).

    Class mode (memo given, l2xd): the seed is the class's (seed_index, recorded as "si"), and every hand x scribe
    scans with a stream of its own (seed, hand, scribe; "rs": "split") instead of one stream through the hands, so
    that the result of a scan is a function of its text alone. For a rule-blind core the readback and every scan
    are then shared by the rules of one sieve_axes.text_group: memo holds them, keyed by the group. The measurement
    is the one of the shared stream; only the random numbers differ.

    MARK_ONLY: for a hand with mark-only conditions the verdict p (and s, at, m1, fails) is over the other kept
    conditions; the scan runs as with every kept condition (the same texts and random draws, so the hands after it
    stay bit for bit), "full" says whether some text passed every kept condition (the verdict before the exception),
    "mk" per marked condition [its value in the passing text, inside the band there, texts inside of those measured].
    The record carries the exception it was made under as "mo".

    Measure 3: the readback passes on lmcer (sieve_axes.judge_readback_lm); the record keeps "lm" (the least lmcer of
    the keys) and "lmk" (per key) beside "rb" (the least amb2), so that the threshold can move without a recount;
    a designed key is "ky".
    """
    t0 = time.time()
    measure = sx.MEASURE if measure is None else measure
    seed = SEED * 1_000_003 + (index if seed_index is None else seed_index)
    out: dict = {"i": index, "core": str(core), "mv": measure}
    if seed_index is not None:
        out["si"] = seed_index
    if memo is not None:
        out["rs"] = "split"
    device = device_of(core.program)
    if core.alphabet != "fold":
        out["ab"] = sg.alphabet_name(core.alphabet, len(device.cells))
    if core.key != "drawn":
        out["ky"] = core.key
    out["f1"] = floor1_of(core)
    if out["f1"]:
        out["sec"] = round(time.time() - t0, 2)
        return out
    if memo is None:
        rb = sx.judge_readback(device, core, seed, measure=measure)
    else:
        key = ("rb", sx.text_group(core, sx.Scribe()))
        if key not in memo:
            memo[key] = sx.judge_readback(device, core, seed, measure=measure)
        rb = memo[key]
    out["rb"] = round(rb["amb2"], 3)
    if measure in sx.LM_MEASURES:
        out["lm"] = round(rb["lmcer"], 4)
        out["lmk"] = [round(x, 4) for x in rb["lmk"]]
    out["lost"] = round(rb["lost"], 3)
    out["rbp"] = rb["passed"]
    out["rb_sec"] = round(time.time() - t0, 2)
    if (readback == "cut" and not rb["passed"]) or (readback == "complement" and rb["passed"]):
        out["sec"] = out["rb_sec"]
        if readback == "complement":
            out["in_cut"] = True
        return out
    rng = random.Random(seed)
    mo = mark_only(kept)
    ms_bands = sx.bands(sx.band_readings(measure))
    hands = {}
    for hand in sx.HANDS:
        marks = mo.get(hand, [])
        fails: set[str] | None = None
        rec = {"p": False, "t": 0}
        mk = {c: [None, False, 0, 0] for c in marks}
        for scribe in scribes_for(seed, scribes, measure):
            if memo is None:
                r = floors23_m1(device, core, scribe, hand, kept, rng, marks, scan_fs(measure, scribe), ms_bands[hand])
            else:
                key = ("f23", hand, str(scribe), sx.text_group(core, scribe))
                if key not in memo:
                    memo[key] = floors23_m1(device, core, scribe, hand, kept, random.Random(f"{seed}/{hand}/{scribe}"), marks, scan_fs(measure, scribe), ms_bands[hand])
                r = memo[key]
            rec["t"] += r["texts"]
            if marks:
                for c in marks:
                    mk[c][2] += r["mk"][c][0]
                    mk[c][3] += r["mk"][c][1]
                if r["cut"]["passed"] and not rec["p"]:
                    rec.update(p=True, s=str(scribe), at=r["cut"]["at"], m1=r["cut"]["m1"])
                    for c in marks:
                        mk[c][:2] = r["cut"]["mk"][c]
                elif not rec["p"]:
                    fails = set(r["cut"]["fails"]) if fails is None else fails & set(r["cut"]["fails"])
            elif r["passed"]:
                rec.update(p=True, s=str(scribe), at=r["at"], m1=r["m1"])
            else:
                fails = set(r["fails"]) if fails is None else fails & set(r["fails"])
            if r["passed"]:
                break
        if not rec["p"]:
            rec["fails"] = sorted(fails or ())
        if marks:
            rec["full"] = r["passed"]
            rec["mk"] = mk
        hands[hand] = rec
    if mo:
        out["mo"] = mo
    out["hands"] = hands
    out["sec"] = round(time.time() - t0, 2)
    return out


def floors23_m1(device: sx.Device, core: sx.Core, scribe: sx.Scribe, hand: str, kept: list[str], rng: random.Random, marks: list[str] = (), fs: tuple[float, ...] | None = None, band: dict | None = None) -> dict:
    """
    sieve_axes.floors23, and whether the seam M1 is inside the hand's band in SOME text of the scan (M1 on its own,
    not jointly: the check kept it at 95 % alone and dropped it from the joint set over one plant). Once the kept
    conditions pass, the scan goes on for M1 alone until found.

    marks (MARK_ONLY of the hand): the scan, its texts and its random draws stay those of every kept condition (the
    return without "cut" is the verdict with them); "cut" is the verdict over the kept conditions but the marks, taken
    at its first passing text of the same scan, with the marks' [value, inside] there; "mk" counts per mark the texts
    it was inside of those measured.

    A text is measured only until it is decided (sieve_targets.Lazy, in the order FLOORS23_ORDER of the hand): M1, the
    marks and every condition that failed in every text of the scan so far are always measured, the rest stops at
    the first failing condition (with marks, while the cut has not passed, at the first failing condition that is
    not a mark). Lazy leaves rng where a full measure leaves it, so the next text, scribe and hand draw the same
    numbers; the verdict, "fails" (failing in every text), "mk" and "texts" are those of measuring every condition.

    fs: the F of the scan (scan_fs of the measure; None: sieve_axes.AXIS_F). band: the band of every condition
    (default the manuscript's of the hand from the ZL text, sieve_axes.bands(); a measure reading otherwise passes its
    own, band_readings; the negative control passes a plant's own text's).
    """
    band = sx.bands()[hand] if band is None else band
    fs = sx.AXIS_F if fs is None else fs
    want = set(kept) | {"M1"}
    cut = [c for c in kept if c not in marks]
    order = list(sg.LANGUAGES)
    rng.shuffle(order)
    fails_every: set[str] | None = None
    cut_fails: set[str] | None = None
    cut_at = None
    cut_mk: dict[str, list] = {}
    mk = {c: [0, 0] for c in marks}
    texts = 0
    passed_at = None
    m1 = False

    def result(passed: bool, at: str | None = None) -> dict:
        r = {"passed": True, "texts": texts, "at": at, "m1": m1} if passed else {"passed": False, "texts": texts, "fails": sorted(fails_every or ())}
        if marks:
            r["mk"] = mk
            r["cut"] = {"passed": True, "at": cut_at, "m1": m1, "mk": cut_mk} if cut_at else {"passed": False, "fails": sorted(cut_fails or ())}
        return r

    rank = {c: j for j, c in enumerate(FLOORS23_ORDER[hand])}
    by_rank = sorted(kept, key=lambda c: rank.get(c, len(rank)))
    for group in order:
        key_seed = rng.randrange(2**31)
        for f in fs:
            pages, _ = sx.generate(device, core, scribe, group, f, random.Random(key_seed), hand)
            texts += 1
            if passed_at is not None:
                m1 = m1 or sg.inside(st.measures(pages, rng, {"M1"})["M1"], *band["M1"])
            else:
                values = st.Lazy(pages, rng, want)
                m1 = m1 or sg.inside(values.value("M1"), *band["M1"])
                fails = set()
                must = set(marks) | (set(kept) if fails_every is None else fails_every) | (cut_fails if marks and cut_at is None and cut_fails is not None else set())
                stop = set(cut) if marks and cut_at is None else set(kept)
                for c in by_rank:
                    if (c in must or not fails & stop) and not sg.inside(values.value(c), *band[c]):
                        fails.add(c)
                values.finish()
                fails_every = fails if fails_every is None else fails_every & fails
                if not fails:
                    passed_at = f"{group} F {f}"
                if marks:
                    for c in marks:
                        mk[c][0] += c not in fails
                        mk[c][1] += 1
                    if cut_at is None:
                        cf = fails - set(marks)
                        cut_fails = cf if cut_fails is None else cut_fails & cf
                        if not cf:
                            cut_at = f"{group} F {f}"
                            cut_mk = {c: [round(values.value(c), 4), c not in fails] for c in marks}
            if passed_at is not None and m1:
                return result(True, passed_at)
    return result(passed_at is not None, passed_at)


class Progress:
    """The status head in the form lamac_view.PROGRESS reads (as solver_kolo.Progress)."""

    def __init__(self, name: str, total: int, done: int) -> None:
        self.name, self.total, self.done, self.start_done = name, total, done, done
        self.started = time.time()

    def put(self, what: str, force: bool = False) -> None:
        import lamac

        elapsed = time.time() - self.started
        speed = (self.done - self.start_done) / max(elapsed, 1e-9)
        left = f"{(self.total - self.done) / speed / 60:.0f} min" if speed > 0 else "?"
        pct = 100 * self.done / self.total if self.total else 100.0
        head = f"{self.name} @{lamac.machine_name()}  sieve {self.done}/{self.total} {what}  {pct:.0f}%  {speed:,.3f} conf/s  left {left}  running {elapsed / 60:.0f} min  {time.strftime('%H:%M:%S')}"
        lamac.put_status(self.name, head + "\n", STATUS_DIR, force=force)


def save(path: Path, state: dict, force: bool) -> None:
    import lamac

    data = json.dumps(state).encode()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_bytes(data)
    tmp.replace(path)
    lamac.push_checkpoint_bytes(path.stem, data, force=force)


def run(args: argparse.Namespace) -> None:
    import lamac

    measure = getattr(args, "measure", sx.MEASURE)
    kept = args.kept.split(",") if args.kept else kept_conditions(for_run=True, measure=measure)
    space = Space(args.space)
    positions = space.shard(args.shard, args.shards)
    if args.limit:
        positions = positions[: args.limit]
    name = status_name(args) or f"sieve_pool_{args.space}_{args.shard}of{args.shards}"
    state = {"space": args.space, "shard": args.shard, "shards": args.shards, "kept": kept, "mark_only": mark_only(kept), "measure": measure, "records": [], "finished": False}
    if args.checkpoint:
        lamac.pull_checkpoint(args.checkpoint)
        if args.checkpoint.exists():
            old = json.loads(args.checkpoint.read_text())
            if old.get("mark_only", {}) == state["mark_only"] and old.get("measure", 1) == measure:
                state = old
            else:
                print(f"checkpoint made under mark-only {old.get('mark_only', {})} and measure {old.get('measure', 1)}, now {state['mark_only']} and {measure}: {len(old['records'])} records dropped, the shard starts afresh", flush=True)
    lamac.install_stop()
    print(__doc__.split("\n\n")[0].strip())
    print(f"space {space.name}: {space.size:,} cores; shard {args.shard}/{args.shards}: {len(positions)} cores, {len(state['records'])} done; kept {', '.join(kept)}", flush=True)
    progress = Progress(name, len(positions), len(state["records"]))
    for position in positions[len(state["records"]) :]:
        if lamac.stop_requested():
            if args.checkpoint:
                save(args.checkpoint, state, force=True)
            progress.put("stopped", force=True)
            sys.exit(lamac.STOPPED)
        index, core = space.core(position)
        rec = evaluate(index, core, kept, readback=args.readback, measure=measure)
        state["records"].append(rec)
        print("RESULT " + json.dumps(rec), flush=True)
        progress.done += 1
        progress.put("cores")
        if args.checkpoint:
            save(args.checkpoint, state, force=False)
    state["finished"] = True
    if args.checkpoint:
        save(args.checkpoint, state, force=True)
    progress.put("done", force=True)
    report(state["records"])


_BLIND: dict[tuple, bool] = {}


def blind(core: sx.Core) -> bool:
    """sieve_axes.rule_blind, cached by what it reads (not the rule, not the automaton's graph or trigger)."""
    key = (core.program, core.cell, core.graph != "none", core.control if core.graph != "none" else "")
    if key not in _BLIND:
        _BLIND[key] = sx.rule_blind(device_of(core.program), core)
    return _BLIND[key]


def twin_program(program: sg.Program, moves_output: bool) -> sg.Program | None:
    """
    The program of length 2 that writes exactly what this one writes (or None): the representative of its class,
    the one with the lower number. Why: Device.compute in arc mode writes the glyphs of the output ring R lying over
    the arc of the input item (ring r), which for R = r is the whole item (spoke), for R = r - 1 and r + 1 what
    Wheel.emit's proj_above and proj_below of the item write; out1above and out4below project onto rings 0 and 5,
    which do not exist, and write nothing. The cells, places and quarters are those of the input (the same in both),
    so every call of Device returns the same and a core with the twin program writes the same text from the same
    seed. When the automaton moves the output (a quarter shift) arc and the projections shift apart and only ring
    2 (the row, 17 items a quarter) keeps arc = spoke. Exhaustive check over every position x turn x quarter:
    tests/test_sieve_twins.py.
    """
    if program.mids:
        return None
    (r, grain), (ring, mode) = program.vin, program.vout
    twin = None
    if (ring, mode) == (4, "below"):
        twin = (1, "above")
    elif moves_output:
        twin = (2, "spoke") if r == ring == 2 and mode == "arc" else None
    elif mode == "arc" and ring == r:
        twin = (r, "spoke")
    elif mode == "arc" and ring == r + 1:
        twin = (r, "below")
    elif mode == "above" and ring == r and r > 1:
        twin = (r - 1, "arc")
    return sg.Program(program.vin, (), twin) if twin else None


_PROGRAM_NO: dict[str, int] = {}


def twin_index(space: Space, index: int) -> int | None:
    """The l2xd index of the core's twin (same rule and automaton, the twin program), or None."""
    _, rule, auto = space.parts(index)
    core = space.core_at(index)
    twin = twin_program(core.program, core.graph != "none" and core.control in ("output", "both"))
    if twin is None:
        return None
    if not _PROGRAM_NO:
        _PROGRAM_NO.update({str(sx.program_at(p, (2,))): p for p in range(space.programs)})
    return space.index_of(_PROGRAM_NO[str(twin)], rule, auto)


def parse_units(text: str) -> list[tuple[int, int, int, int]]:
    """'p.a.lo.hi,...' -> class units: program and automaton numbers of l2xd, rules lo:hi."""
    return [tuple(int(x) for x in u.split(".")) for u in text.split(",")]


def class_add(rec: dict, member: dict) -> None:
    """Append a member's record to a class record: its variant (the record without index, core and times) by number."""
    v = {k: x for k, x in member.items() if k not in ("i", "core", "sec", "rb_sec", "si", "rs")}
    key = json.dumps(v, sort_keys=True)
    keys = [json.dumps(x, sort_keys=True) for x in rec["v"]]
    if key not in keys:
        rec["v"].append(v)
        keys.append(key)
    rec["m"].append(keys.index(key))
    rec["sec"] = round(rec["sec"] + member["sec"], 2)
    rec["rb_sec"] = round(rec["rb_sec"] + member.get("rb_sec", 0.0), 2)


_SPACE: dict[str, Space] = {}


def space_of(name: str) -> Space:
    if name not in _SPACE:
        _SPACE[name] = Space(name)
    return _SPACE[name]


def expand(r: dict):
    """A class record -> one record a member (index and core of l2x, its variant, the class's time split evenly)."""
    if "cls" not in r:
        if not r.get("blind"):
            yield r
        return
    space = space_of(r.get("sp", "l2xd"))
    prog, auto = r["cls"]
    if "tw" in r:
        for rule in range(r["a"], r["a"] + r["n"]):
            yield {"i": space.index_of(prog, rule, auto), "tw": space.index_of(r["tw"], rule, auto)}
        return
    n = len(r["m"])
    tag = {"sp": r["sp"]} if "sp" in r else {}
    for j, vid in enumerate(r["m"]):
        index = space.index_of(prog, r["a"] + j, auto)
        core = with_axes(space.core_at(index), r.get("al", "fold"), r.get("ky", "drawn"))
        out = {"i": space.base + index, "core": str(core), **r["v"][vid], "si": r["si"], "rs": "split", "sec": r["sec"] / n, **tag}
        if "rb" in out:
            out["rb_sec"] = r["rb_sec"] / n
        yield out


def alphabet_applies(program: sg.Program, alphabet: str) -> bool:
    """A shrunk alphabet changes the machine only when the input has fewer cells than the folded letters."""
    return alphabet == "fold" or len(device_of(program).cells) < sg.FOLD_LETTERS


def axes_apply(program: sg.Program, alphabet: str, key: str) -> bool:
    """The alphabet changes the machine (alphabet_applies) and a designed key exists (sieve_axes.key_applies)."""
    return alphabet_applies(program, alphabet) and (key == "drawn" or sx.key_applies(len(device_of(program).cells), alphabet, key))


def with_axes(core: sx.Core, alphabet: str, key: str = "drawn") -> sx.Core:
    return core if (alphabet, key) == ("fold", "drawn") else dataclasses.replace(core, alphabet=alphabet, key=key)


def alphabet_mode(r: dict) -> str:
    """The alphabet mode of a record: fold, merge or drop ("ab" merge16 -> merge)."""
    return r.get("ab", "fold").rstrip("0123456789")


def run_l2xd(args: argparse.Namespace) -> None:
    """
    l2xd: --l2x-shards s,... (of --shards, the l2x sharding of the readback mode): the cores of those l2x shards
    that see the turn, one by one exactly as l2x (a rule-blind core leaves a placeholder: its class runs it);
    --units p.a.lo.hi,...: rule-blind classes (program p, automaton a of l2xd), rules lo:hi, every member with the
    seed of the class (the index of rule 0) in class mode (evaluate); one class record a unit. A checkpoint made
    for other shards or units, or under another MARK_ONLY, is dropped.
    """
    import lamac

    measure = getattr(args, "measure", sx.MEASURE)
    space = space_of(getattr(args, "space", "l2xd"))
    if space.name in SPAN_SPACES and measure < 3:
        raise SystemExit(f"--space {space.name} runs under measure 3 only (--measure 3)")
    kept = args.kept.split(",") if args.kept else kept_conditions(for_run=True, measure=measure, space=space.name)
    what = {"l2x_shards": args.l2x_shards, "shards": args.shards} if args.l2x_shards else {"units": args.units}
    name = status_name(args) or f"sieve_pool_{space.name}"
    alphabet = getattr(args, "alphabet", "fold")
    key = getattr(args, "key", "drawn")
    if key != "drawn" and measure < 3:
        raise SystemExit("--key designed is an axis of measure 3")
    tag = {} if space.name == "l2xd" else {"sp": space.name}
    state = {"space": space.name, **what, "kept": kept, "mark_only": mark_only(kept), "readback": args.readback, "measure": measure, **({"alphabet": alphabet} if alphabet != "fold" else {}), **({"key": key} if key != "drawn" else {}), "records": [], "finished": False}
    defaults = {"measure": 1, "alphabet": "fold", "key": "drawn", "space": "l2xd"}
    if args.checkpoint:
        lamac.pull_checkpoint(args.checkpoint)
        if args.checkpoint.exists():
            old = json.loads(args.checkpoint.read_text())
            if all(old.get(k, defaults.get(k)) == state.get(k, defaults.get(k)) for k in (*what, "space", "mark_only", "readback", "measure", "alphabet", "key")):
                state = old
            else:
                print(f"checkpoint made for other work or under another mark-only: {len(old['records'])} records dropped", flush=True)
    lamac.install_stop()
    print(__doc__.split("\n\n")[0].strip())
    records = state["records"]

    def stop(progress: Progress) -> None:
        if lamac.stop_requested():
            if args.checkpoint:
                save(args.checkpoint, state, force=True)
            progress.put("stopped", force=True)
            sys.exit(lamac.STOPPED)

    def keep(progress: Progress) -> None:
        progress.put("cores")
        if args.checkpoint:
            save(args.checkpoint, state, force=False)

    if args.l2x_shards:
        positions = [p for s in args.l2x_shards.split(",") for p in space.shard(int(s), args.shards)]
        print(f"space {space.name}: l2x shards {args.l2x_shards} of {args.shards}: {len(positions)} cores, {len(records)} done; kept {', '.join(kept)}", flush=True)
        progress = Progress(name, len(positions), len(records))
        for position in positions[len(records) :]:
            stop(progress)
            index, core = space.core(position)
            twin = twin_index(space, index)
            if not axes_apply(core.program, alphabet, key):
                rec = {"i": space.base + index, "na": 1}
            elif twin is not None:
                rec = {"i": index, "tw": twin}
            elif blind(core):
                rec = {"i": space.base + index, "blind": 1}
            else:
                rec = evaluate(space.base + index, with_axes(core, alphabet, key), kept, readback=args.readback, measure=measure)
            rec.update(tag)
            records.append(rec)
            if "blind" not in rec and "tw" not in rec and "na" not in rec:
                print("RESULT " + json.dumps(rec), flush=True)
            progress.done += 1
            keep(progress)
    else:
        units = parse_units(args.units)
        total = sum(hi - lo for _, _, lo, hi in units)
        done = sum(r["n"] if "tw" in r else len(r["m"]) for r in records)
        print(f"space {space.name}: {len(units)} class units, {total} cores, {done} done; kept {', '.join(kept)}", flush=True)
        progress = Progress(name, total, done)
        for u, (prog, auto, lo, hi) in enumerate(units):
            if not axes_apply(space.program(prog), alphabet, key):
                raise SystemExit(f"class unit {prog}.{auto}: alphabet {alphabet} with key {key} does not apply to its input (fold there, or fewer cells than letters)")
            seed_index = space.base + space.index_of(prog, 0, auto)
            twin = twin_index(space, space.index_of(prog, 0, auto))
            if u == len(records) and twin is not None:
                records.append({"cls": [prog, auto], "a": lo, "n": hi - lo, "tw": space.parts(twin)[0]})
                progress.done += hi - lo
                keep(progress)
            if u == len(records):
                records.append({"cls": [prog, auto], "a": lo, "si": seed_index, "v": [], "m": [], "sec": 0.0, "rb_sec": 0.0, **({"al": alphabet} if alphabet != "fold" else {}), **({"ky": key} if key != "drawn" else {}), **tag})
            rec = records[u]
            if "tw" in rec:
                continue
            if len(rec["m"]) == hi - lo:
                continue
            memo: dict = {}
            for rule in range(lo + len(rec["m"]), hi):
                stop(progress)
                index = space.index_of(prog, rule, auto)
                core = space.core_at(index)
                if not blind(core):
                    raise SystemExit(f"class unit {prog}.{auto}: {core} is not rule-blind, a class runs only rule-blind cores")
                class_add(rec, evaluate(space.base + index, with_axes(core, alphabet, key), kept, readback=args.readback, seed_index=seed_index, memo=memo, measure=measure))
                progress.done += 1
                keep(progress)
            print("RESULT " + json.dumps(rec, separators=(",", ":")), flush=True)
    state["finished"] = True
    if args.checkpoint:
        save(args.checkpoint, state, force=True)
    progress.put("done", force=True)
    report([x for r in records for x in expand(r) if "tw" not in x and "na" not in x])


VARIANTS =(("kept conditions", "plain"), ("+ readback as a cut", "readback"), ("+ M1 on its own", "m1"), ("+ marked as a cut", "full"))


def stale(r: dict, hand: str) -> bool:
    """A record whose floors 2+3 for the hand ran under another MARK_ONLY than now (records before it carry no "mo")."""
    return "hands" in r and r.get("mo", {}).get(hand, []) != list(MARK_ONLY.get(hand, ()))


def alive(r: dict, hand: str, variant) -> bool:
    """
    variant: plain / readback (also the readback mark) / m1 (also M1 inside in some text; None when not recorded) /
    full (also the MARK_ONLY conditions as a cut, the verdict before the exception). A stale record is never alive.
    """
    if variant is True:
        variant = "readback"
    elif variant is False:
        variant = "plain"
    ok = "hands" in r and not stale(r, hand) and r["hands"][hand]["p"]
    if variant == "readback":
        return ok and r.get("rbp", False)
    if variant == "m1":
        return ok and r["hands"][hand].get("m1", False)
    if variant == "full":
        return ok and r["hands"][hand].get("full", True)
    return ok


def cost(records: list[dict]) -> None:
    """
    Core-seconds a core and the cores left for each variant, from the same records: a readback cut skips floors 2+3;
    M1 on its own is scanned for in the run (records without it, from before, cannot say: counted apart).
    """
    f23 = [r["sec"] - r["rb_sec"] for r in records if "hands" in r]
    rb = [r["rb_sec"] for r in records if "rb_sec" in r]
    with_m1 = [r for r in records if "hands" not in r or any("m1" in r["hands"][h] or not r["hands"][h]["p"] for h in sx.HANDS)]
    print(f"\n  COST from {len(records)} cores: floor 1 + readback {statistics.fmean(rb) if rb else 0:.2f} s a floor-1 survivor, floors 2+3 {statistics.fmean(f23) if f23 else 0:.1f} s a core that reaches them")
    for label, variant in VARIANTS:
        rows = with_m1 if variant == "m1" else records
        if variant == "full":
            continue
        secs = [r["rb_sec"] if variant == "readback" and "rb_sec" in r and not r.get("rbp", False) else r["sec"] for r in rows]
        if not secs:
            print(f"   {label}: no records that hold it")
            continue
        mean = statistics.fmean(secs)
        left = statistics.fmean(any(alive(r, h, variant) for h in sx.HANDS) for r in rows)
        print(f"   {label} (n {len(rows)}): {mean:.2f} core-s a core (median {statistics.median(secs):.2f}, max {max(secs):.0f}); a job of {max(1, int(1200 / mean))} cores ~ 20 min; left for some hand {left:.2%}")
        for name in SPACES:
            space = Space(name)
            core_s = space.size * mean
            print(f"     space {name:5}: {space.size:>15,} cores x {mean:.2f} s = {core_s / 3600:,.0f} core-h = {core_s / 86400 / 60:,.1f} days of a 60-slot pool; {space.size * left:,.0f} cores left")


def report(records: list[dict]) -> None:
    n = len(records)
    if not n:
        print("  no records")
        return
    f1 = [r for r in records if not r["f1"]]
    reached = [r for r in f1 if "hands" in r]
    rbp = [r for r in f1 if r.get("rbp")]
    print(f"\n  floor 1 cuts {n - len(f1)} of {n} = {(n - len(f1)) / n:.1%}; reasons " + ", ".join(f"{k} {v}" for k, v in Counter(x for r in records for x in r["f1"]).most_common()))
    print(f"  readback (a mark, not verified, FAKTA I158) would cut {len(f1) - len(rbp)} of {len(f1)} floor-1 survivors = {(len(f1) - len(rbp)) / max(1, len(f1)):.1%}")
    for hand in sx.HANDS:
        old = [r for r in reached if stale(r, hand)]
        if old:
            print(f"  hand {hand}: {len(old)} records that reached floors 2+3 under another mark-only (before {', '.join(MARK_ONLY.get(hand, ())) or 'it'} was lifted) LEFT OUT of this hand (its cores counted as not surviving; send their jobs again)")
        fresh = [r for r in reached if not stale(r, hand)]
        if reached and not fresh:
            print(f"  hand {hand}: no record under today's mark-only reached floors 2+3")
            continue
        ok = [r for r in fresh if r["hands"][hand]["p"]]
        cut = 1 - len(ok) / max(1, len(fresh))
        power = "" if cut >= POWER or not fresh else "  UNDECIDABLE (no power)"
        fails = Counter(c for r in fresh if not r["hands"][hand]["p"] for c in r["hands"][hand].get("fails", ()))
        alive_n = {v: sum(alive(r, hand, v) for r in records) for _, v in VARIANTS}
        print(f"  hand {hand}: floors 2+3 cut {len(fresh) - len(ok)} of {len(fresh)} = {cut:.1%}{power}; survive of {n}: " + ", ".join(f"{label} {alive_n[v]} = {alive_n[v] / n:.2%}" for label, v in VARIANTS) + "; failing in every text: " + ", ".join(f"{c} {k}" for c, k in fails.most_common(8)))
        for c in MARK_ONLY.get(hand, ()):
            mk = [r["hands"][hand]["mk"][c] for r in fresh]
            out_there = sum(not r["hands"][hand]["mk"][c][1] for r in ok)
            print(f"    {c} only marks hand {hand}: of its {len(ok)} floors-2+3 survivors {c} is outside the band in the passing text of {out_there}, and {len(ok) - sum(r['hands'][hand]['full'] for r in ok)} pass no text with {c} as a cut; {c} inside in {sum(m[2] for m in mk)} of {sum(m[3] for m in mk)} measured texts")
    print(f"  hands {', '.join(sx.UNDECIDABLE_HANDS)}: undecidable (no targets), never cut")


def summary(args: argparse.Namespace) -> None:
    measure = getattr(args, "measure", sx.MEASURE)
    space = args.space if getattr(args, "space", "l2xd") in SPAN_SPACES else "l2xd"
    records = load_records(args.files, measure=measure, alphabet=getattr(args, "alphabet", "fold"), key=getattr(args, "key", "drawn"), space=space)
    if measure in sx.LM_MEASURES:
        lm_rejudge(records, getattr(args, "lm_tau", None))
    print("SUMMARY of the sieve pool: survivors per hand and axis value (share of all cores of the value that survive")
    print("every floor for the hand; n = cores with the value). A lower bound: SCRIBES_PER_CORE scribe settings a core.")
    report(records)
    if not records:
        return
    cost(records)
    axes = defaultdict(lambda: defaultdict(lambda: Counter()))
    for r in records:
        values = sx.axis_values(sx.parse_core(r["core"]))
        for axis, v in values.items():
            axes[axis][v]["n"] += 1
            for hand in sx.HANDS:
                for _, with_rb in VARIANTS:
                    axes[axis][v][hand, with_rb] += alive(r, hand, with_rb)
    print("\n  SURVIVAL BY AXIS VALUE, % of the value's cores, hand 1 / 2 / 3, " + " || ".join(label for label, _ in VARIANTS) + " (- = none)")
    for axis in ("length", "in_ring", "in", "out_ring", "out_mode", "driver", "cell", "graph", "trigger", "control"):
        print(f"   {axis}:")
        for v, c in sorted(axes[axis].items()):
            cols = [" / ".join(f"{100 * c[h, w] / c['n']:5.2f}" if c[h, w] else "    -" for h in sx.HANDS) for _, w in VARIANTS]
            print(f"     {v:14} n {c['n']:6}  " + "  ||  ".join(cols))
    print("\n  SCRIBE VALUES of the passing settings, per hand (counts):")
    for hand in sx.HANDS:
        sc = defaultdict(Counter)
        for r in records:
            if alive(r, hand, False):
                s = r["hands"][hand]["s"].split()
                vals = {"unit": s[0], "null": s[2], "nullstate": s[4], "q": s[6], "marker": " ".join(s[8:])}
                for k, v in vals.items():
                    sc[k][v] += 1
        print(f"   hand {hand}: " + "; ".join(f"{k} " + ", ".join(f"{v} {c}" for v, c in cs.most_common()) for k, cs in sc.items()))
    for label, w in VARIANTS:
        combos = Counter(tuple(h for h in sx.HANDS if alive(r, h, w)) for r in records)
        print(f"\n  CORES BY THE SET OF HANDS THEY SURVIVE FOR, {label}: " + ", ".join(f"{'+'.join(k) or 'none'} {v}" for k, v in sorted(combos.items(), key=lambda x: (-len(x[0]), x[0]))))
    kept_rows = [r for r in records if any(alive(r, h, False) for h in sx.HANDS)]
    survivors = survivors_file(measure, getattr(args, "alphabet", "fold"), getattr(args, "key", "drawn"), space)
    survivors.write_text("\n".join(f"{r['core']} | hands {'+'.join(h for h in sx.HANDS if alive(r, h, False))} | readback amb2 {r.get('rb')} {'pass' if r.get('rbp') else 'FAIL'}" for r in kept_rows) + "\n")
    print(f"\n  survivors without readback (any hand) listed in {survivors} with the readback mark: {len(kept_rows)}")


def survivors_file(measure: int, alphabet: str, key: str, space: str = "l2xd") -> Path:
    """SURVIVORS for measure 2 (as before); measures 3 and 4 a file of their own per alphabet and key (and span space)."""
    if measure < 3:
        return SURVIVORS
    return Path(f"sieve_pool_survivors_m{measure}{'' if space == 'l2xd' else '_' + space}{'' if alphabet == 'fold' else '_' + alphabet}{'' if key == 'drawn' else '_designed'}.txt")


LM_THRESHOLDS = (0.02, 0.05, 0.10, 0.15, 0.20, 0.30)


def lm_rejudge(records: list[dict], tau: float | None) -> None:
    """
    Measure 3: the lmcer of the floor-1 survivors at several thresholds; with tau, the readback mark re-judged as
    lm <= tau (the records keep lm, so a lower threshold needs no recount; a higher one finds cores without floors
    2+3 under a cut run: they stay without a hand until a complement run measures them).
    """
    lms = [r["lm"] for r in records if not r["f1"] and "lm" in r]
    if not lms:
        print("  measure 3: no floor-1 survivor with lmcer")
        return
    print(f"  measure 3: lmcer of {len(lms)} floor-1 survivors, median {statistics.median(lms):.4f}; read back at " + ", ".join(f"<= {x}: {sum(v <= x for v in lms) / len(lms):.1%}" for x in LM_THRESHOLDS))
    if tau is None:
        return
    lacking = 0
    for r in records:
        if "lm" in r:
            r["rbp"] = r["lm"] <= tau
            lacking += r["rbp"] and "hands" not in r and not r["f1"]
    print(f"  measure 3: the readback re-judged at lmcer <= {tau}" + (f"; {lacking} cores pass it but have no floors 2+3 (a cut run at {sx.TAU}): counted as not surviving" if lacking else ""))


def load_records(files: list[str], measure: int | None = None, alphabet: str = "fold", key: str = "drawn", space: str = "l2xd") -> list[dict]:
    """
    One record a core from the checkpoints or RESULT lines; a cut run and its complement are merged: the record where
    floors 2+3 ran wins, a complement's "in_cut" placeholder never does, one under today's MARK_ONLY beats a stale one.
    l2xd: a class record counts as its members (expand), a rule-blind placeholder as nothing; l2x and l2xd share the
    index, so a core run by both is one record. A twin placeholder (twin_program: the core writes what the core "tw"
    writes) takes, when the core has no record of its own, the record of its twin under its own index and core, with
    "tw" and no time (it cost nothing); without the twin's record it counts as not run. Only the records of the
    measurement `measure` (sieve_axes.MEASURE; a record without "mv" is of measure 1): measures never merge; and only
    those of the alphabet mode `alphabet` (alphabet_mode; an "na" placeholder is nothing) and the key `key` ("ky");
    and only those of the space `space` ("sp" of a span space, SPAN_SPACES; a record without it is of l2xd or before).
    """
    measure = sx.MEASURE if measure is None else measure
    best: dict[int, dict] = {}
    twins: dict[int, int] = {}
    paths = [Path(f) for f in files] if files else sorted(Path("checkpoints").glob("sieve_pool_*.json")) + pool_outputs.glob("lamac_sieve_pool_*_run.txt")
    for path in paths:
        if path.suffix == ".json":
            recs = json.loads(path.read_text()).get("records", [])
        else:
            recs = (json.loads(line[7:]) for line in path.read_text().splitlines() if line.startswith("RESULT "))
        for r in (x for rec in recs for x in expand(rec)):
            if r.get("sp", "l2xd") != space:
                continue
            if r.get("na") or ("tw" not in r and (r.get("mv", 1) != measure or alphabet_mode(r) != alphabet or r.get("ky", "drawn") != key)):
                continue
            if "tw" in r:
                twins[r["i"]] = r["tw"]
                continue
            old = best.get(r["i"])
            if old is None or ("hands" in r and "hands" not in old) or (old.get("in_cut") and not r.get("in_cut")) or (any(stale(old, h) for h in sx.HANDS) and "hands" in r and not any(stale(r, h) for h in sx.HANDS)):
                best[r["i"]] = r
    space = space_of("l2xd")
    for i, t in twins.items():
        if i not in best and t in best:
            best[i] = {**best[t], "i": i, "core": str(with_axes(space.core_at(i), alphabet, key)), "tw": t, "sec": 0.0, **({"rb_sec": 0.0} if "rb_sec" in best[t] else {})}
    return [r for r in best.values() if not r.get("in_cut")]


JOB_TAG = {"mark": "", "cut": "cut_", "complement": "compl_"}


def redo_jobs(jobs_file: str) -> list[str]:
    """
    The lines of a job file whose checkpoint in checkpoints/ (run from data/) was made under another MARK_ONLY than
    now and holds a core that reached floors 2+3 (a shard where none did reads the same under any MARK_ONLY).
    """
    out = []
    for line in Path(jobs_file).read_text().splitlines():
        if "--job" not in line.split():
            continue
        words = line.split()
        path = Path("checkpoints") / f"{words[words.index('--job') + 1]}.json"
        if path.exists():
            state = json.loads(path.read_text())
            if state.get("mark_only", {}) != mark_only(state["kept"]) and any("hands" in x for r in state["records"] for x in expand(r)):
                out.append(line)
    return out


def job_lines(space_name: str, shards: int, readback: str = "mark") -> list[str]:
    tag = JOB_TAG[readback]
    return [f"sieve_pool: run --space {space_name} --readback {readback} --shard {i} --shards {shards} --job sieve_pool_{space_name}_{tag}{i}of{shards}" for i in range(shards)]


# Job sizes of l2xd per readback mode, for ~10 to 20 min a job in C (measure 2, 24 Oct 2026: sieve_fix_impact.py and
# the native times of l2xd cut; measure 1 had 3 and 1 l2x shards and one rule block a job, ~1 min in C).
# data/sieve_fix_impact_cost_run.txt: cut 40.5 s an l2x cut shard (of 36 040) and 53.1 s a class block, complement
# 2 808 s an l2x cut shard (~338 s a complement shard of 299 402) and 492 s a class block.
SINGLES_PER_JOB = {"cut": 22, "complement": 3}
BLOCKS_PER_JOB = {"cut": 17, "complement": 2}
FLOOR1_CLASSES_PER_JOB = 100
# Measure 3 cut (l2x shards a seeing job, rule blocks a class job) per alphabet x key, for ~13 to 15 min a job (24 Oct
# 2026, x86 pool by try: a seeing core 0.14 s floor 1 + readback and 12.5 s floors 2+3 when it reads back, a rule block
# 59 s; 74 seeing cores an l2x shard, 26 of them on inputs of >= 19 cells; read back fold 39 % (>= 19 cells) / 21 %
# (< 19), designed 55 %, merge 34 / 42 %, drop 29 / 41 % drawn / designed, 240 random floor-1 survivors). One real line
# of every file by try: 9 to 16 min, but 15 rule blocks of merge / drop with the drawn key 33 to 37 min: 8 blocks there.
PER_JOB_M3 = {("fold", "drawn"): (3, 15), ("fold", "designed"): (5, 10), ("merge", "drawn"): (4, 8), ("merge", "designed"): (3, 12), ("drop", "drawn"): (5, 8), ("drop", "designed"): (3, 12)}
L2X_JOBS_PER_HOUR = 99


def taken_shards(readback: str, files: list[str]) -> set[int]:
    """
    The l2x shards of the readback mode that l2xd leaves to l2x: a finished checkpoint under checkpoints/ (any depth)
    and every job name in the files (redo jobs still queued, jobs in flight).
    """
    import re

    tag, n = JOB_TAG[readback].rstrip("_"), L2XD_SHARDS[readback]
    name = re.compile(rf"sieve_pool_l2x_{tag}_(\d+)of{n}\b")
    out = {int(name.search(p.stem)[1]) for p in Path("checkpoints").rglob(f"sieve_pool_l2x_{tag}_*of{n}.json") if json.loads(p.read_text()).get("finished")}
    for f in files:
        out |= {int(m[1]) for m in name.finditer(Path(f).read_text())}
    return out


def rule_blocks(space_name: str = "l2xd") -> list[tuple[int, int]]:
    """Runs of rules with one readback group (text_group under the plain scribe), split into parts of <= BLOCK."""
    space = space_of(space_name)
    groups = [sx.text_group(sx.Core(NEW_AXIS_PROGRAM, d, k), sx.Scribe()) for d, k in space.rules]
    out, lo = [], 0
    for r in range(1, len(groups) + 1):
        if r == len(groups) or groups[r] != groups[lo]:
            parts = math.ceil((r - lo) / BLOCK)
            out += [(lo + (r - lo) * j // parts, lo + (r - lo) * (j + 1) // parts) for j in range(parts)]
            lo = r
    return out


def blind_classes(space_name: str = "l2xd") -> list[tuple[int, int, bool]]:
    """Every rule-blind class of l2xd (or of a span space): (program, automaton, passes floor 1)."""
    space = space_of(space_name)
    out = []
    for prog in range(space.programs):
        for auto in range(len(space.autos)):
            core = space.core_at(space.index_of(prog, 0, auto))
            if blind(core):
                out.append((prog, auto, not floor1_of(core)))
    return out


def shards_of(space_name: str, readback: str) -> int:
    """The shards of a space for a readback mode: L2XD_SHARDS for l2xd, a span space as many cores a shard as l2xd cut."""
    if space_name == "l2xd":
        return L2XD_SHARDS[readback]
    return math.ceil(space_of(space_name).size / CORES_PER_SHARD) * L2XD_SHARDS[readback] // L2XD_SHARDS["cut"]


def l2xd_jobs(readback: str, files: list[str], alphabet: str = "fold", measure: int | None = None, key: str = "drawn", space_name: str = "l2xd") -> list[str]:
    """
    The jobs of l2xd for a readback mode, in place of the l2x jobs not taken: the seeing cores of every untaken
    l2x shard (SINGLES_PER_JOB shards a job) and every rule-blind class (BLOCKS_PER_JOB rule blocks a job, shuffled,
    when it passes floor 1, FLOOR1_CLASSES_PER_JOB whole classes a job when it does not), interleaved evenly. Members
    of a class in a taken shard run again (a second record of the core; load_records keeps one). Under a measure
    above 1 the family is named after it (sieve_pool_l2xd2_...) and nothing is taken: every result of measure 1
    is measured again. The cost, from the finished l2x cut checkpoints (measure 1), goes to stderr. A shrunk alphabet
    (--alphabet merge / drop) names the family sieve_pool_l2xd<measure><alphabet>_ and keeps only the class units
    of programs whose input has fewer cells than FOLD_LETTERS, no floor-1 classes, no cost model.

    Measure 3 names the measure in every line (--measure 3: a job line without it is of measure 2, so the jobs of
    measure 2 still queued run as before after a deploy) and in the family (sieve_pool_l2xd3...); the designed key
    (--key designed) adds "des" to the family and, like a shrunk alphabet, keeps only the class units whose input
    it applies to (axes_apply) and no floor-1 classes. Job sizes: PER_JOB_M3.

    A span space (space_name l2u / l2uo, measure 3 only): the same jobs over its cores (sieve_pool_l2u3..., shards of
    CORES_PER_SHARD cores, shards_of); no twins; its floor-1 classes with the fold alphabet and the drawn key as l2xd.
    """
    measure = sx.MEASURE if measure is None else measure
    if space_name in SPAN_SPACES and measure < 3:
        raise SystemExit(f"{space_name}: the span spaces run under measure 3 only")
    n = shards_of(space_name, readback)
    head = f"sieve_pool: run --space {space_name}" + ("" if measure == sx.MEASURE else f" --measure {measure}") + f" --readback {readback}" + ("" if alphabet == "fold" else f" --alphabet {alphabet}") + ("" if key == "drawn" else f" --key {key}")
    tag = f"sieve_pool_{space_name}{measure if measure > 1 else ''}{'' if alphabet == 'fold' else alphabet}{'' if key == 'drawn' else 'des'}_{JOB_TAG[readback]}"
    taken = taken_shards(readback, files) if measure == 1 else set()
    left = [s for s in range(n) if s not in taken]
    per = PER_JOB_M3[alphabet, key][0] if measure in sx.LM_MEASURES else SINGLES_PER_JOB[readback]
    singles = [left[j : j + per] for j in range(0, len(left), per)]
    single_lines = [f"{head} --shards {n} --l2x-shards {','.join(map(str, ss))} --job {tag}s{ss[0]}n{len(ss)}" for ss in singles]
    classes = blind_classes(space_name)
    blocks = rule_blocks(space_name)
    space = space_of(space_name)
    twins = {(p, a) for p, a, f1 in classes if f1 and twin_index(space, space.index_of(p, 0, a)) is not None}
    units = [(p, a, lo, hi) for p, a, f1 in classes if f1 and (p, a) not in twins and axes_apply(space.program(p), alphabet, key) for lo, hi in blocks]
    per_block = PER_JOB_M3[alphabet, key][1] if measure in sx.LM_MEASURES else BLOCKS_PER_JOB[readback]
    if per_block == 1:
        class_lines = [f"{head} --units {p}.{a}.{lo}.{hi} --job {tag}c{p}_{a}_{lo}" for p, a, lo, hi in units]
    else:
        random.Random(SEED).shuffle(units)
        class_lines = []
        for j in range(0, len(units), per_block):
            part = units[j : j + per_block]
            p, a, lo, _ = part[0]
            class_lines.append(f"{head} --units {','.join(f'{x}.{y}.{l}.{h}' for x, y, l, h in part)} --job {tag}c{p}_{a}_{lo}n{len(part)}")
    print(f"{readback}: {len(twins)} rule-blind classes passing floor 1 are twins of another (twin_program), left out: {len(twins) * len(blocks)} jobs; the cost below still counts them", file=sys.stderr)
    cut1 = [(p, a) for p, a, f1 in classes if not f1] if (alphabet, key) == ("fold", "drawn") else []
    rules = len(space.rules)
    for j in range(0, len(cut1), FLOOR1_CLASSES_PER_JOB):
        part = cut1[j : j + FLOOR1_CLASSES_PER_JOB]
        class_lines.append(f"{head} --units {','.join(f'{p}.{a}.0.{rules}' for p, a in part)} --job {tag}f{part[0][0]}_{part[0][1]}n{len(part)}")
    random.Random(SEED).shuffle(class_lines)
    lines = interleave(single_lines, class_lines)
    if alphabet == "fold" and measure < 3 and space_name == "l2xd":
        l2xd_cost(readback, n, len(taken), len(single_lines), classes, blocks, len(class_lines))
    return lines


def interleave(a: list[str], b: list[str]) -> list[str]:
    """Both lists in their order, merged by the fraction of each done (a uniform mix at any point of the queue)."""
    keyed = [((i + 0.5) / len(a), 0, x) for i, x in enumerate(a)] + [((i + 0.5) / len(b), 1, x) for i, x in enumerate(b)]
    return [x for _, _, x in sorted(keyed)]


def l2xd_cost(readback: str, n: int, taken: int, singles: int, classes: list, blocks: list, class_jobs: int) -> None:
    """
    Core-seconds of what is left: l2x as queued against l2xd, a model from the finished l2x cut checkpoints. Per core:
    floor 1 pass share, readback seconds, P(reads back), floors 2+3 seconds, for rule-blind and seeing cores apart;
    a class block of m members in one readback group costs the readback once and, when it goes on, floors 2+3 once
    for the scans shared by its group and m times for the share OWN of the scans whose scribe has a group of its own
    (a word_first / word_last state marker). Complement: floors 2+3 of a core that does not read back cost as those
    of one that does (no l2x complement checkpoint to measure). Days: the pool's rate on l2x cut (L2X_JOBS_PER_HOUR
    jobs an hour) times the mean core-seconds of a finished l2x cut job.
    """
    space = space_of("l2xd")
    stats = {True: [], False: []}
    job_secs = []
    for p in Path("checkpoints").rglob("sieve_pool_l2x_cut_*of36040.json"):
        state = json.loads(p.read_text())
        if state.get("finished"):
            job_secs.append(sum(r["sec"] for r in state["records"]))
            for r in state["records"]:
                stats[blind(space.core_at(r["i"]))].append(r)
    if not stats[True] or not stats[False]:
        print("cost: no finished l2x cut checkpoint with both kinds of core under checkpoints/, no estimate", file=sys.stderr)
        return
    own = statistics.fmean(sx.text_group(sx.Core(NEW_AXIS_PROGRAM, "word", 1), s) == "word k1" for s in sx.SCRIBES)
    m = {}
    for b, recs in stats.items():
        f1 = [r for r in recs if not r["f1"]]
        f23 = [r["sec"] - r["rb_sec"] for r in f1 if "hands" in r]
        m[b] = {"f1": len(f1) / len(recs), "rb": statistics.fmean(r["rb_sec"] for r in f1), "p": statistics.fmean(bool(r.get("rbp")) for r in f1), "f23": statistics.fmean(f23)}
    go = (lambda x: x["p"]) if readback == "cut" else (lambda x: 1 - x["p"])
    per_core = {b: x["f1"] * (x["rb"] + go(x) * x["f23"]) for b, x in m.items()}
    beta = len(classes) * len(space.rules) / space.size
    cores_left = space.size * (n - taken) / n
    l2x = cores_left * (beta * per_core[True] + (1 - beta) * per_core[False])
    b = m[True]
    block = sum(b["rb"] + go(b) * ((1 - own) * b["f23"] + (hi - lo) * own * b["f23"]) for lo, hi in blocks)
    passing = sum(f1 for _, _, f1 in classes)
    l2xd_seeing = cores_left * (1 - beta) * per_core[False]
    l2xd = l2xd_seeing + passing * block
    rate = L2X_JOBS_PER_HOUR * statistics.fmean(job_secs)
    print(f"cost model from {len(job_secs)} finished l2x cut jobs ({sum(map(len, stats.values()))} cores): " + "; ".join(f"{'blind' if k else 'seeing'} floor 1 {x['f1']:.1%}, readback {x['rb']:.2f} s, reads back {x['p']:.1%}, floors 2+3 {x['f23']:.0f} s" for k, x in m.items()) + f"; scans of a scribe with a group of its own {own:.1%}", file=sys.stderr)
    print(f"{readback}: l2x shards taken {taken} of {n}; rule-blind classes {len(classes)} ({passing} pass floor 1) = {beta:.1%} of the cores; blocks {blocks}", file=sys.stderr)
    print(f"{readback}: l2x left {n - taken} jobs, {l2x / 3600:,.0f} core-h = {l2x / rate / 24:.1f} days; l2xd {singles} seeing jobs + {class_jobs} class jobs = {singles + class_jobs}, {l2xd / 3600:,.0f} core-h (seeing {l2xd_seeing / 3600:,.0f}, classes {passing * block / 3600:,.0f}) = {l2xd / rate / 24:.1f} days; saved {1 - l2xd / l2x:.0%}", file=sys.stderr)


NEW_AXIS_PROGRAM = sg.Program((3, "item"), (), (1, "arc"))
NEW_AXIS_PLANTS = (("autokey", 3), ("prevfirst", 2), ("letter/w1+1", 2), ("letter/w1-1", 5), ("letter/w1+k", 4), ("letter/w1-k", 6))
NOT_CANDIDATES = ("M28c", "M28w")


# Plants that cannot read 19 letters back (measure 2): the automaton moves the output and no program of length 2
# with >= 19 cells reads a key of 19 letters back under it (24 Oct 2026, every input of rings 1, 3, 4 by item and
# ring 1 by unit tried with every output); they stay for floors 2+3 on their own text, their readback must fail.
LOSSY_PLANTS = (4, 5, 7, 8, 9, 11, 13, 14, 15)


def plants() -> list[tuple[sx.Core, sx.Scribe, str]]:
    """
    Planted machines over every value of every new axis; the scribe axes cycled over them. Readable (>= 95 % of the
    seeds read back on letters) but LOSSY_PLANTS. Measure 2 (24 Oct 2026): the plants with fewer cells than the 19
    letters (sign inputs, ring 2) took a readable program with the same rule, cell rule, automaton and scribe.
    """
    P = sg.Program
    cores = [
        (sx.Core(P((1, "item"), (), (1, "spoke")), "none", 0, "any"), "ring 1 writes its own item, no turn"),
        (sx.Core(P((1, "item"), (), (1, "spoke")), "page", 0, "beak"), "ring 1 item, beak, page"),
        (sx.Core(P((1, "item"), (), (1, "spoke")), "line", 1, "quarter"), "ring 1 item from quarter 1"),
        (sx.Core(P((1, "item"), (), (1, "spoke")), "word", 3, "one", "inscriptions", "char", "input"), "ring 1 item, inscriptions after a letter on the input"),
        (sx.Core(P((2, "item"), (), (2, "spoke")), "letter", 2, "one", "inscriptions", "word", "output"), "the row, inscriptions after a word on the output"),
        (sx.Core(P((2, "item"), (), (2, "arc")), "prevword", 1, "one", "inscriptions", "line", "both"), "the row's arc, inscriptions after a line on both"),
        (sx.Core(P((3, "item"), (), (1, "arc")), "indicator", 2, "any", "hands", "char", "input"), "ring 3 item -> ring 1 arc, hands after a letter"),
        (sx.Core(P((2, "sign"), (), (2, "arc")), "word", 1, "beak", "hands", "word", "output"), "the row's arc, hands after a word on the output"),
        (sx.Core(P((2, "sign"), (), (2, "arc")), "line", 2, "one", "hands", "line", "both"), "the row's arc, hands after a line on both"),
        (sx.Core(P((2, "item"), ("cut>aiin",), (2, "spoke")), "letter", 2, "one", "views", "word", "output"), "the row cut at aiin, views after a word"),
        (sx.Core(P((3, "item"), (), (1, "arc")), "page", 0, "any", "views", "char", "input"), "ring 3 item -> ring 1 arc, views after a letter"),
        (sx.Core(P((2, "unit"), (), (2, "spoke")), "word", 5, "one", "views", "line", "both"), "the row by unit, views after a line"),
        (sx.Core(P((1, "item"), (), (1, "spoke")), "prevword", 0, "beak", "free", "char", "input"), "ring 1 item, free after a letter"),
        (sx.Core(P((2, "sign"), (), (2, "spoke")), "indicator", 1, "one", "free", "word", "output"), "the row, free after a word on the output"),
        (sx.Core(P((2, "item"), (), (2, "arc")), "line", 4, "beak", "free", "line", "both"), "the row's arc, free after a line on both"),
        (sx.Core(P((2, "sign"), (), (2, "spoke")), "word", 2, "any", "inscriptions", "char", "both"), "the row, inscriptions after a letter on both"),
        (sx.Core(P((1, "item"), (), (1, "spoke")), "letter", 1, "quarter"), "ring 1 item, quarter 1"),
        (sx.Core(P((3, "item"), (), (1, "arc")), "page", 0, "beak"), "ring 3 item -> ring 1 arc, beak, page"),
        (sx.Core(P((3, "item"), (), (1, "arc")), "line", 3, "one"), "ring 3 item -> ring 1 arc, line"),
        (sx.Core(P((3, "item"), (), (1, "arc")), "word", 1, "one"), "ring 3 item -> ring 1 arc, word"),
        (sx.Core(P((1, "item"), (), (1, "arc")), "prevword", 2, "beak"), "ring 1 item, its arc"),
        (sx.Core(P((1, "item"), (), (1, "spoke")), "letter", 2, "one", "inscriptions", "word", "input"), "ring 1 item, inscriptions after a word on the input"),
        (sx.Core(P((4, "sign"), (), (4, "arc")), "line", 2, "one", "hands", "line", "input"), "ring 4 arc, hands after a line on the input"),
    ] + [(sx.Core(NEW_AXIS_PROGRAM, d, k, "one"), f"new axis {d} on ring 3 item -> ring 1 arc (sees the turn)") for d, k in NEW_AXIS_PLANTS]
    out = []
    for i, (core, name) in enumerate(cores):
        marker, mode = sx.MARKER_SETTINGS[i % len(sx.MARKER_SETTINGS)]
        scribe = sx.Scribe(sx.UNITS_OF_C[i % 4], sx.NULLS[i % 3], sx.NULLSTATES[(i // 3) % 2], sx.QS[(i // 2) % len(sx.QS)], marker, mode)
        out.append((core, scribe, name))
    return out


SPAN_BASE = 1000


def span_plants() -> list[tuple[sx.Core, sx.Scribe, str]]:
    """
    Planted machines of the output from the unit entered (Span, sieve_grammar), every value of its axes: direction,
    length (1, 2, 3, to the item's end), end of the item (stop, run, fit), the output on the input ring and on
    another, every input ring, cell rules, automata on the input and on both, drivers seeing the turn and blind to
    it; the scribe axes cycled as in plants(). Each reads back by lmcer (tried locally, 4 of 4 seeds, 24 Oct 2026);
    two unreadable candidates (in1unit out2fw1, in3unit out1fw1 under merge) are not plants. Rings 2 and 4 hold
    mostly one-unit items: a span that stays in its item writes there what the whole item writes (the row by unit
    fw2stop differs from out2spoke in one item of 68), the reader without the axis reads it (check of 24 Oct 2026:
    in4unit out4fwx and in2unit out2fw2stop, lmcer 0.000 to 0.037), so their plants run on into the next item.
    Their numbers in the check are SPAN_BASE + k (plant_at), so their seeds are their own.
    """
    P = sg.Program
    cores = [
        (sx.Core(P((1, "unit"), (), (1, "fw2run")), "word", 1, "any"), "RemoteFox: from aiin on, two units, on into the next item"),
        (sx.Core(P((1, "unit"), (), (1, "fwx")), "none", 0, "any"), "from the unit to the end of its item"),
        (sx.Core(P((1, "unit"), (), (1, "fw1")), "page", 0, "one"), "the unit entered alone"),
        (sx.Core(P((1, "unit"), (), (1, "fw3stop")), "letter", 2, "beak"), "three units, stop at the item's end, beak (sees the turn)"),
        (sx.Core(P((1, "unit"), (), (1, "fw2fit")), "prevword", 1, "one"), "two units only where the item holds them"),
        (sx.Core(P((1, "unit"), (), (1, "bw2run")), "line", 1, "any"), "the unit before and the unit"),
        (sx.Core(P((1, "unit"), (), (1, "bw3stop")), "word", 2, "quarter"), "up to the unit, three, quarter 1"),
        (sx.Core(P((1, "unit"), (), (1, "bwx")), "indicator", 2, "one"), "from the item's start to the unit"),
        (sx.Core(P((1, "unit"), (), (1, "fw3run")), "autokey", 3, "one", "inscriptions", "char", "input"), "three on, inscriptions after a letter on the input"),
        (sx.Core(P((1, "unit"), (), (1, "bw2fit")), "letter/w1+1", 2, "any", "hands", "word", "input"), "two up to the unit, hands after a word"),
        (sx.Core(P((1, "unit"), (), (1, "fw2stop")), "prevfirst", 2, "one", "views", "line", "both"), "two on, views after a line on both (the output moved)"),
        (sx.Core(P((1, "unit"), (), (3, "fw2run")), "word", 1, "one"), "ring 1 unit -> ring 3 from the unit's angle (sees the turn)"),
        (sx.Core(P((3, "unit"), (), (3, "fw2run")), "letter", 3, "any"), "ring 3 from the unit on"),
        (sx.Core(P((4, "unit"), (), (4, "fw2run")), "word", 1, "one"), "ring 4 two units on into the next item"),
        (sx.Core(P((2, "unit"), (), (2, "fw2run")), "line", 2, "one"), "the row, two signs from the unit on"),
        (sx.Core(P((4, "unit"), (), (3, "fw2run")), "line", 1, "one"), "ring 4 unit -> ring 3 from its angle"),
    ]
    out = []
    for k, (core, name) in enumerate(cores):
        marker, mode = sx.MARKER_SETTINGS[k % len(sx.MARKER_SETTINGS)]
        scribe = sx.Scribe(sx.UNITS_OF_C[k % 4], sx.NULLS[k % 3], sx.NULLSTATES[(k // 3) % 2], sx.QS[(k // 2) % len(sx.QS)], marker, mode)
        out.append((core, scribe, name))
    return out


def plant_at(i: int, measure: int = 3) -> tuple[sx.Core, sx.Scribe, str]:
    """
    Plant i of the check: plants() below SPAN_BASE, span_plants() from it. Under a measure with a PLANT_SHAPE its
    scribe's unit C is the one fit_plant found (the plant in the manuscript's shape).
    """
    core, scribe, name = plants()[i] if i < SPAN_BASE else span_plants()[i - SPAN_BASE]
    if PLANT_SHAPE.get(measure):
        fit = fit_plant(i, measure)
        if fit is not None:
            scribe = dataclasses.replace(scribe, unit=fit["unit"])
    return core, scribe, name


FIT_TRIES = 16
_FIT: dict[tuple[int, int], dict | None] = {}


def fit_plant(i: int, measure: int) -> dict | None:
    """
    A plant in the manuscript's shape (skill voynich-dev: the plant in the shape of the manuscript): its own
    'manuscript' (draw 0) must hold every condition of PLANT_SHAPE (the word length) against the manuscript's band of
    its hand, or the check tests a text the manuscript is not (until 26 Oct the plants' own texts had 4.7 to 73
    symbols a word against the manuscript's 2.4 to 4.0, sieve_f_regime_check_run.txt). Tried in order: the
    plant's own unit C, then the next ones of UNITS_OF_C, each with FIT_TRIES draws of language and F (uniform in the
    hull of the measure's grid); the first that holds. None: no unit C of the plant's machine writes words of the
    manuscript's length (the plant is left out of the check and reported).
    """
    if (i, measure) in _FIT:
        return _FIT[i, measure]
    core, scribe, _ = plants()[i] if i < SPAN_BASE else span_plants()[i - SPAN_BASE]
    device = device_of(core.program)
    hand = sx.HANDS[i % 3]
    band = sx.bands(sx.band_readings(measure))[hand]
    grid = sx.f_grid(measure)
    units = list(sx.UNITS_OF_C)
    start = units.index(scribe.unit)
    out = None
    tries = 0
    for unit in units[start:] + units[:start]:
        for t in range(FIT_TRIES):
            tries += 1
            seed = SEED * 7919 + i + 100_003 * (1 + t + FIT_TRIES * units.index(unit))
            pick = random.Random(seed)
            group, f = pick.choice(sg.LANGUAGES), pick.uniform(grid[0], grid[-1])
            pages, _ = sx.generate(device, core, dataclasses.replace(scribe, unit=unit), group, f, random.Random(seed), hand)
            values = st.measures(pages, random.Random(seed), set(PLANT_SHAPE[measure]))
            if all(sg.inside(values[g], *band[g]) for g in PLANT_SHAPE[measure]):
                out = {"unit": unit, "group": group, "f": round(f, 4), "seed": seed, "tries": tries}
                break
        if out:
            break
    _FIT[i, measure] = out
    return out


def spoke_twin(core: sx.Core) -> sx.Core:
    """The core of a span with the output of the whole item on the spoke of the same ring: the machine without the axis."""
    p = core.program
    return dataclasses.replace(core, program=sg.Program(p.vin, p.mids, (p.vout[0], "spoke")))


class Garbled(sx.Device):
    """Every cell writes a fixed random string of 1 or 2 units over o, l, d: must not read back."""

    def compute(self, pos, turn, quarter=None):
        cell = next(i for i, ps in enumerate(self.cells) if pos in ps)
        r = random.Random(cell * 1000 + turn)
        return tuple(r.choice("old") for _ in range(r.choice((1, 2))))


def candidates() -> list[str]:
    """
    Every condition of floors 2 and 3 in sieve_targets.json but NOT_CANDIDATES: the check decides which stay
    (M28 in, decided 23 Oct 2026; M28c and M28w not decided).
    """
    return [c for c, v in sg.load_targets()["conditions"].items() if v["floor"] in (2, 3) and c not in NOT_CANDIDATES]


def centre_of(i: int, measure: int = 3) -> tuple[str, float]:
    """
    The language and F of plant i's own 'manuscript' (F anywhere in the hull of the measure's grid, not on the grid);
    under a measure with a PLANT_SHAPE the fit of fit_plant.
    """
    if PLANT_SHAPE.get(measure):
        fit = fit_plant(i, measure)
        if fit is None:
            raise ValueError(f"plant {i} has no text of the manuscript's shape under measure {measure} (fit_plant)")
        return fit["group"], fit["f"]
    grid = sx.f_grid(measure)
    rng = random.Random(SEED * 7919 + i)
    return rng.choice(sg.LANGUAGES), rng.uniform(grid[0], grid[-1])


def centre_seed(i: int, measure: int = 3) -> int:
    return fit_plant(i, measure)["seed"] if PLANT_SHAPE.get(measure) else SEED * 7919 + i


def draw_languages(i: int, d: int) -> list[str]:
    """The languages of draw d: the plant's own first, then CHECK_LANGUAGES - 1 others (all 9 = what run scans)."""
    own = centre_of(i)[0]
    others = random.Random(SEED * 31 + i * 1009 + d).sample([g for g in sg.LANGUAGES if g != own], CHECK_LANGUAGES - 1)
    return [own] + others


def check_text(i: int, d: int, l: int, fi: int, device: sx.Device | None = None, core: sx.Core | None = None, measure: int = 3) -> dict[str, float]:
    """
    Plant i, draw d (0 = its own 'manuscript'), language l of the draw, F index fi of the measure's grid: the values
    of every candidate. device: another Device of the plant's program (one built under
    sieve_grammar.bench_reading for the bench as e). core: the plant's core under other axes (check_variants), the
    plant's scribe and seeds.
    """
    plant, scribe, _ = plant_at(i, measure)
    core = core or plant
    device = device or device_of(core.program)
    if d == 0:
        rng = random.Random(centre_seed(i, measure))
        group, f = centre_of(i, measure)
    else:
        rng = random.Random(SEED * 1_000_003 + i * 10007 + d * 101 + l)
        group, f = draw_languages(i, d)[l], sx.f_grid(measure)[fi]
    pages, _ = sx.generate(device, core, scribe, group, f, rng, sx.HANDS[i % 3])
    return st.measures(pages, rng, set(candidates()))


def status_name(args: argparse.Namespace) -> str | None:
    """--job in the pool, else the checkpoint's name; a try runs the script as <try name>.py, so its stem is the job."""
    if args.job:
        return args.job
    if args.checkpoint:
        return args.checkpoint.stem
    stem = Path(sys.argv[0]).stem
    return stem if stem.startswith("try_") else None


def bench_centre(i: int, core: sx.Core | None = None, measure: int = 3) -> dict[str, float]:
    """Plant i's own 'manuscript' read with the bare bench as e: the wheel's pieces and the nulls (same seed, fresh Device)."""
    core = core or plant_at(i)[0]
    with sg.bench_reading("e"):
        return check_text(i, 0, 0, 0, sx.Device(sg.wheel(), core.program), core, measure)


def hull(a: tuple[float | None, float | None], b: tuple[float | None, float | None]) -> tuple[float | None, float | None]:
    return (None if a[0] is None else min(a[0], b[0]), None if a[1] is None else max(a[1], b[1]))


def pack_masks(*lists: list[int]) -> str:
    """Equal lists of bit masks (< 2**32) as one zlib-compressed base85 string (~4 to 5 characters a text for three)."""
    import zlib
    import base64

    data = b"".join(x.to_bytes(4, "little") for xs in lists for x in xs)
    return base64.b85encode(zlib.compress(data, 9)).decode()


def unpack_masks(packed: str, parts: int = 3) -> list[list[int]]:
    import zlib
    import base64

    data = zlib.decompress(base64.b85decode(packed))
    xs = [int.from_bytes(data[k : k + 4], "little") for k in range(0, len(data), 4)]
    n = len(xs) // parts
    return [xs[k * n : (k + 1) * n] for k in range(parts)]


def check_part(args: argparse.Namespace) -> None:
    """
    The plants a:b (--plants), one process: per plant one RESULT line with floor 1, the SEEDS readback judgements and,
    for every text of the draws, a bit mask of the candidates inside the plant's band (compact: a try's output is cut
    at ~40 kB). check-summary joins the parts.

    The band (23 Oct 2026, bench): the plant's own text read with the bare bench as e e (the canon, centre) and as e
    (bench_centre), each +- its reading's tol (sieve_targets plain / plain_bench_e), the hull of the two, as the
    run's band is the hull over the manuscript's two readings (sieve_axes.bands). masks = inside the hull (the
    verdict); xee / xe = the bits inside the hull but outside the band of the e e / e centre alone (mostly 0).
    The draws are the machine as the run writes it (canonical reading).
    """
    tg = sg.load_targets()
    conditions, targets = tg["conditions"], tg["targets"]
    targets_e = sieve_data.load("sieve_targets")["variants"][st.BENCH_VARIANTS["plain"]]["targets"]
    ps = plants()
    a, b = (int(x) for x in args.plants.split(":"))
    b = min(b, len(ps))
    codes = candidates()
    if len(codes) > 32:
        raise ValueError(f"{len(codes)} candidates do not fit the 32-bit masks of pack_masks")
    name = status_name(args)
    print(f"CHECK PART plants {a}:{b} of {len(ps)}; candidates {' '.join(codes)}", flush=True)
    per_plant = SEEDS + 1 + DRAWS * CHECK_LANGUAGES * len(sx.f_grid(2))
    progress = Progress(name, (b - a) * per_plant, 0) if name else None
    if a == 0:
        garbled_core = sx.Core(sg.Program((2, "sign"), (), (2, "spoke")), "line", 1, "one")
        g = sx.judge_readback(Garbled(sg.wheel(), garbled_core.program), garbled_core, 1)
        print("RESULT " + json.dumps({"kind": "garbled", "amb2": round(g["amb2"], 3), "passed": g["passed"]}), flush=True)
    for i in range(a, b):
        core, scribe, label = ps[i]
        device = device_of(core.program)
        rb = []
        for s_ in range(SEEDS):
            r = sx.judge_readback(device, core, 1000 * i + s_)
            rb.append([round(r["amb2"], 3), r["passed"], round(r["lost"], 3)])
            if progress:
                progress.done += 1
                progress.put(f"plant {i} readback")
        twin = sx.twin_of(core)
        tw = []
        for s_ in range(SEEDS if twin else 0):
            r = sx.judge_readback(device, core, 1000 * i + s_, twin=twin)
            tw.append([round(r["wrong"], 3), r["passed"]])
        centre = check_text(i, 0, 0, 0)
        centre_e = bench_centre(i)
        f1 = sg.floor1(sx.static(device, core), max(centre["M19"], centre_e["M19"]), max(centre["M22"], centre_e["M22"]))
        nan = [c for c in codes if centre[c] != centre[c] or centre_e[c] != centre_e[c]]
        band_ee = {c: sg.band_around(centre, targets, conditions, c) for c in codes if c not in nan}
        band_e = {c: sg.band_around(centre_e, targets_e, conditions, c) for c in codes if c not in nan}
        bands = {c: hull(band_ee[c], band_e[c]) for c in band_ee}
        masks, xee, xe = [], [], []
        for d in range(1, DRAWS + 1):
            for l in range(CHECK_LANGUAGES):
                for fi in range(len(sx.f_grid(2))):
                    v = check_text(i, d, l, fi)
                    bits = sum(1 << k for k, c in enumerate(codes) if c in nan or sg.inside(v[c], *bands[c]))
                    out_ee = sum(1 << k for k, c in enumerate(codes) if c not in nan and not sg.inside(v[c], *band_ee[c]))
                    out_e = sum(1 << k for k, c in enumerate(codes) if c not in nan and not sg.inside(v[c], *band_e[c]))
                    masks.append(bits)
                    xee.append(bits & out_ee)
                    xe.append(bits & out_e)
                    if progress:
                        progress.done += 1
                        progress.put(f"plant {i} texts")
        print(f"  plant {i}: {core} || {scribe} ({label})", flush=True)
        shift = {c: round(centre_e[c] - centre[c], 4) for c in codes if c not in nan}
        print("RESULT " + json.dumps({"kind": "plant", "i": i, "core": str(core), "fg": list(sx.f_grid(2)), "f1": f1, "rb": rb, "tw": tw, "nan": nan, "codes": codes, "packed": pack_masks(masks, xee, xe), "shift": shift}), flush=True)
    if progress:
        progress.put("done", force=True)


def check_summary(args: argparse.Namespace) -> None:
    conditions = sg.load_targets()["conditions"]
    ps = plants()
    recs: dict[int, dict] = {}
    garbled = None
    for path in args.files:
        for line in Path(path).read_text().splitlines():
            if not line.startswith("RESULT "):
                continue
            r = json.loads(line[7:])
            if r["kind"] == "plant" and tuple(r.get("fg", sx.F_GRID_TO_25_OCT)) != sx.f_grid(2):
                raise SystemExit(f"{path}: a part on the F grid {r['fg']}, the check of measure 2 scans {sx.f_grid(2)}")
            if r["kind"] == "garbled":
                garbled = r
            elif r["core"] == str(ps[r["i"]][0]):
                if "packed" in r:
                    r["masks"], r["xee"], r["xe"] = unpack_masks(r.pop("packed"))
                else:
                    r["masks"] = [int(x, 16) for x in r["masks"]]
                recs[r["i"]] = r
    missing = [i for i in range(len(ps)) if i not in recs]
    codes = candidates()
    print("CHECK of the sieve pool: planted machines over every value of every new axis must pass every floor >= 95 %.")
    print(f"  {len(ps)} plants; plant i in the shape of hand {', '.join(sx.HANDS)}[i % 3]; scribe axes cycled; errors only local ({sx.ERRORS:.0%}:")
    print("  a wrong piece or a copy error inside a piece, never a slipped state). Parts run in the pool (check --plants a:b).")
    print(f"  floor 1 against the plant's own M19/M22; readback over {SEEDS} seeds (3 keys each); floors 2+3 against the")
    print(f"  plant's own text +- tol over {DRAWS} draws x {CHECK_LANGUAGES} languages (its own + {CHECK_LANGUAGES - 1} drawn) x F {sx.f_grid(2)}; candidates {', '.join(codes)}.")
    print(PREDICTION)
    for i, (core, scribe, name) in enumerate(ps):
        print(f"  plant {i:2} hand {sx.HANDS[i % 3]}: {core} || {scribe}   ({name})")
    if missing or garbled is None:
        print(f"  INCOMPLETE: plants missing {missing}, garbled {'missing' if garbled is None else 'present'}")
        return
    texts = DRAWS * CHECK_LANGUAGES * len(sx.f_grid(2))
    per_draw = CHECK_LANGUAGES * len(sx.f_grid(2))

    def p_pass(i: int, cs: list[str], alone: str | None = None) -> float:
        """alone: None the hull (the verdict), "xee" / "xe" the band of the e e / e centre alone."""
        need = sum(1 << codes.index(c) for c in cs)
        m = recs[i]["masks"]
        if alone:
            m = [a & ~x for a, x in zip(m, recs[i][alone])]
        return statistics.fmean(any(m[d * per_draw + k] & need == need for k in range(per_draw)) for d in range(texts // per_draw))

    print("\n  FLOOR 1 and READBACK per plant:")
    f1_ok = rb_ok = True
    rb_rates = []
    for i, (_, _, name) in enumerate(ps):
        r = recs[i]
        rate = statistics.fmean(x[1] for x in r["rb"])
        rb_rates.append(rate)
        f1_ok &= not r["f1"]
        lossy = i in LOSSY_PLANTS
        rb_ok &= lossy or rate >= KEEP
        print(f"   plant {i:2}: floor 1 {'pass' if not r['f1'] else 'FAIL ' + ','.join(r['f1'])}; readback {rate:.0%} (amb2 median {statistics.median(x[0] for x in r['rb']):.3f}, lost {statistics.median(x[2] for x in r['rb']):.3f}){'  LOSSY: floors 2+3 only' if lossy else ''}  {name}")
    print(f"   garbled machine (must fail): amb2 {garbled['amb2']:.3f} -> {'FAILS, OK' if not garbled['passed'] else 'PASSES, CHECK BROKEN'}")
    print("\n  FLOORS 2+3, P(pass) per condition and plant (some language x F of a draw inside the plant's own value +- tol; . = not computable on the plant's own text):")
    print("  cond  " + " ".join(f"{i:>4}" for i in range(len(ps))) + "   min  verdict")
    keep = []
    for c in codes:
        rates = [float("nan") if c in recs[i]["nan"] else p_pass(i, [c]) for i in range(len(ps))]
        finite = [r for r in rates if r == r]
        low = min(finite) if finite else float("nan")
        if finite and low >= KEEP:
            keep.append(c)
        print(f"  {c:5} " + " ".join("   ." if r != r else f"{100 * r:4.0f}" for r in rates) + f"  {low:4.0%}  {'KEEP' if low >= KEEP else 'DROP'}  [floor {conditions[c]['floor']}]")
    joint = [p_pass(i, keep) for i in range(len(ps))]
    print(f"\n  joint of the {len(keep)} kept in one text: " + " ".join(f"{100 * j:.0f}" for j in joint) + f"; min {min(joint):.0%}")
    while min(joint) < KEEP and keep:
        low_plants = [i for i in range(len(ps)) if joint[i] < KEEP]

        def misses(c: str) -> int:
            bit = 1 << codes.index(c)
            return sum(not x & bit for i in low_plants for x in recs[i]["masks"])

        def gain(c: str) -> tuple[float, float, int]:
            after = [p_pass(i, [k for k in keep if k != c]) for i in range(len(ps))]
            return min(after), statistics.fmean(after), misses(c)

        worst = max(keep, key=gain)
        keep.remove(worst)
        joint = [p_pass(i, keep) for i in range(len(ps))]
        print(f"  joint under {KEEP:.0%}: dropped {worst}; joint min now {min(joint):.0%}")
    bench = None
    if all("xe" in recs[i] for i in range(len(ps))):
        print("\n  BENCH (23 Oct 2026): the plant's own text read with the bare bench as e e and as e, the band the hull of both")
        print("  (as the run's band over the manuscript's two readings); joint of the kept per plant, hull / e e alone / e alone:")
        j_ee = [p_pass(i, keep, "xee") for i in range(len(ps))]
        j_e = [p_pass(i, keep, "xe") for i in range(len(ps))]
        for i in range(len(ps)):
            moved = sorted(recs[i]["shift"].items(), key=lambda kv: -abs(kv[1]))[:3]
            print(f"   plant {i:2}: {100 * joint[i]:4.0f} / {100 * j_ee[i]:4.0f} / {100 * j_e[i]:4.0f}   centre e - e e, largest: " + ", ".join(f"{c} {v:+.3f}" for c, v in moved))
        print(f"   min: hull {min(joint):.0%}, e e alone {min(j_ee):.0%}, e alone {min(j_e):.0%} -> the plant read with the bench as e "
              + ("passes as with e e" if min(j_e) >= KEEP else "passes only through the hull"))
        bench = {"joint_min_ee": min(j_ee), "joint_min_e": min(j_e)}
    else:
        print("\n  BENCH: parts from before 23 Oct 2026 (masks without the bench): the band is the e e centre alone, no bench check")

    print("\n  NEW AXES (23 Oct 2026): the plant of every new driver value must pass floor 1, read back >= 95 %, pass floors 2+3")
    print(f"  jointly >= 95 % on its own text, and its text read by a reader WITHOUT the axis (sieve_axes.twin_of) must fail the")
    print(f"  readback (share of letters not read exactly > {sx.TAU}) in >= 95 % of {SEEDS} seeds; else the sieve does not see the axis.")
    axes = {}
    for i, (core, _, _) in enumerate(ps):
        if core.driver not in sx.NEW_DRIVERS:
            continue
        r = recs[i]
        twin_fail = statistics.fmean(not x[1] for x in r["tw"]) if r.get("tw") else 0.0
        ok = {"floor 1": not r["f1"], "readback": rb_rates[i] >= KEEP, "floors 2+3": joint[i] >= KEEP, "twin fails": twin_fail >= KEEP}
        axes[core.driver] = all(ok.values())
        wrong = statistics.median(x[0] for x in r["tw"]) if r.get("tw") else float("nan")
        print(f"   {core.driver:12} plant {i:2} ({sx.twin_of(core).driver} as the twin): readback {rb_rates[i]:.0%}, floors 2+3 joint {joint[i]:.0%}, twin fails {twin_fail:.0%} (wrong median {wrong:.3f}) -> {'INCLUDE' if axes[core.driver] else 'EXCLUDE: ' + ', '.join(k for k, v in ok.items() if not v)}")
    for hand, marks in MARK_ONLY.items():
        own = [i for i in range(len(ps)) if sx.HANDS[i % 3] == hand]
        lifted = [p_pass(i, [c for c in keep if c not in marks]) for i in own]
        print(f"\n  MARK ONLY for hand {hand} ({', '.join(marks)} marks, never cuts): joint of its plants without it "
              + " ".join(f"{100 * x:.0f}" for x in lifted) + f" (with it {' '.join(f'{100 * joint[i]:.0f}' for i in own)}); a subset of the kept conditions passes at least as often")
    overall = [rb_rates[i] * joint[i] for i in range(len(ps))]
    readable = [o for i, o in enumerate(overall) if i not in LOSSY_PLANTS]
    print("\n  ALL FLOORS per plant (readback x floors 2+3): " + " ".join(f"{100 * o:.0f}" for o in overall) + f"; min over the readable plants {min(readable):.0%} (lossy {', '.join(map(str, LOSSY_PLANTS))} left out)")
    passed = f1_ok and not garbled["passed"] and min(joint) >= KEEP and bool(keep)
    print(f"  kept: {', '.join(keep)}")
    print(f"  dropped: {', '.join(c for c in codes if c not in keep)}")
    print(f"  CHECK {'PASSED' if passed else 'FAILED'} (floor 1 {f1_ok}, garbled fails {not garbled['passed']}, floors 2+3 joint min {min(joint):.0%}; readback >= {KEEP:.0%} for every readable plant {rb_ok}: a mark, not a floor, FAKTA I158)")
    sieve_data.put("sieve_pool_check", {"measure": sx.MEASURE, "kept": keep, "passed": passed, "joint_min": min(joint), "readback_ok": rb_ok, "floor1_ok": f1_ok, "new_axes": axes, "bench": bench})


PREDICTION = """PREDICTION (written before the numbers of this run, 24 Oct 2026, measure 2: readback on letters, neutral
  nulls; the run before, measure 1, kept M2 M3a M3y M4 M6 M7 M8 M9e M9a M11 M13 M14b M15 M27h M27x M28): 29 plants,
  11 of them on a new readable program (fewer cells than the 19 letters before: sign inputs, ring 2), 9 LOSSY
  (the automaton moves the output; no program of length 2 reads 19 letters back there) kept for floors 2+3 only.
  Readable plants read back on letters >= 95 % (locally 20 of 20 seeds each, amb2 median 0.000 to 0.066); the lossy
  ones mostly fail (locally 10 to 45 %); the new-axis twins fail 100 %. Floors 2+3 against the plant's own text:
  the nulls are now pieces of the plant's own wheel, so the draw's text is the machine's through and through and
  the joint should hold at >= 95 % with the same kept set, perhaps one condition fewer (the nulls no longer pull
  every draw towards the same manuscript words, so draws of other languages and F scatter more). Floor 1 all,
  garbled fails."""


# Measure 3 check (24 Oct 2026): the plants of plants() over the axes of measure 3, nulls, draws of floors 2+3.
NULL_SEEDS = 5
DRAWS_M3 = 6


def check_variants(span: bool = False, measure: int = 3) -> list[tuple[int, sx.Core]]:
    """
    (plant, core) for every value of the axes of measure 3 a plant can take: fold with the drawn key always; with the
    designed key where the input has >= FOLD_LETTERS cells; merge and drop, each with both keys, where it has fewer.
    span: the span plants (SPAN_BASE + k), fold only where the input has >= FOLD_LETTERS cells (a plant must read
    back, and 19 letters on 16 cells do not), else merge and drop with both keys. A measure with a PLANT_SHAPE leaves out the
    plants fit_plant finds no text of the manuscript's shape for.
    """
    if span:
        out = []
        for k, (core, _, _) in enumerate(span_plants()):
            if len(device_of(core.program).cells) >= sg.FOLD_LETTERS:
                out += [(SPAN_BASE + k, core), (SPAN_BASE + k, with_axes(core, "fold", "designed"))]
            else:
                out += [(SPAN_BASE + k, with_axes(core, alphabet, key)) for alphabet in ("merge", "drop") for key in sx.KEY_MODES]
        return out
    out = []
    for i, (core, _, _) in enumerate(plants()):
        if PLANT_SHAPE.get(measure) and fit_plant(i, measure) is None:
            continue
        out.append((i, core))
        if len(device_of(core.program).cells) >= sg.FOLD_LETTERS:
            out.append((i, with_axes(core, "fold", "designed")))
        else:
            out += [(i, with_axes(core, alphabet, key)) for alphabet in ("merge", "drop") for key in sx.KEY_MODES]
    return out


def null_readback(device: sx.Device, core: sx.Core, seed: int) -> dict:
    """
    The NULL of measure 3: the texts of judge_readback (same seed, keys and languages), each read by the reader with
    the language but a wrong key: the letters of the text dealt to the reader's cells at random (a permutation of
    the true letter sets). It must fail: what the trigram reads without the key.
    """
    return read_by(device, core, seed, device, core, deal=True)


def twin_readback(device: sx.Device, core: sx.Core, seed: int) -> dict:
    """
    Span: the texts of judge_readback read with the true key and the language by the reader of the same machine
    without the axis (spoke_twin: the whole item on the spoke). It must fail, or the sieve does not see the axis.
    """
    twin = spoke_twin(core)
    twin_device = device_of(twin.program)
    if len(twin_device.cells) != len(device.cells):
        raise ValueError(f"{core}: the twin {twin} has {len(twin_device.cells)} cells, the span {len(device.cells)}")
    return read_by(device, core, seed, twin_device, twin, deal=False)


def read_by(device: sx.Device, core: sx.Core, seed: int, reader_device: sx.Device, reader_core: sx.Core, deal: bool) -> dict:
    """The texts of judge_readback (seed) read by the reader with the language of reader_device; deal: a wrong key."""
    rng = random.Random(seed)
    best = None
    for group in rng.sample(sg.LANGUAGES, sx.KEYS):
        walk_rng = random.Random(rng.randrange(2**31))
        lines: list[list] = [[]]
        for kind, value in sx.walk(device, core, sx.Scribe(), group, walk_rng, sx.shape("2")[: sx.READ_PAGES], 0.0, 0.0, clean=True):
            if kind == "word":
                lines[-1].append(value)
            elif kind == "line":
                lines.append([])
        lines = [x for x in lines if x]
        on_cell: dict[int, set[str]] = {}
        for w in (w for line in lines for w in line):
            for (c, _), ch in zip(w.cut, w.chars):
                on_cell.setdefault(c, set()).add(ch)
        reader = sx.Reader(reader_device, reader_core, set(on_cell), {c: len(chs) for c, chs in on_cell.items()})
        cells = sorted(on_cell)
        dealt = cells[:]
        if deal:
            random.Random(seed * 31 + len(cells)).shuffle(dealt)
        wrong = {c: sorted(on_cell[d]) for c, d in zip(cells, dealt)}
        letters = sum(len(w.cut) for line in lines for w in line)
        alphabet = sg.alphabet_name(core.alphabet, len(device.cells))
        lm = sx.lmr.lmcer_errors(lines, reader, wrong, sx.lmr.trigram(group, alphabet), check_truth=False) / max(1, letters)
        best = lm if best is None else min(best, lm)
    return {"lmcer": best, "passed": best <= sx.TAU}


def variant_masks(i: int, core: sx.Core, draws: int, codes: list[str], measure: int = 3) -> tuple[list[str], list[int]]:
    """
    As check_part for one plant under the variant's core: the candidates without a value and the masks of draws
    1..draws over the measure's grid; a cell of SKIP_CELLS for the plant's scribe is not written (mask 0, as the run
    never writes it).
    """
    tg = sg.load_targets()
    conditions, targets = tg["conditions"], tg["targets"]
    targets_e = sieve_data.load("sieve_targets")["variants"][st.BENCH_VARIANTS["plain"]]["targets"]
    centre = check_text(i, 0, 0, 0, core=core, measure=measure)
    centre_e = bench_centre(i, core, measure)
    nan = [c for c in codes if centre[c] != centre[c] or centre_e[c] != centre_e[c]]
    bands = {c: hull(sg.band_around(centre, targets, conditions, c), sg.band_around(centre_e, targets_e, conditions, c)) for c in codes if c not in nan}
    scribe = plant_at(i, measure)[1]
    written = scan_fs(measure, scribe)
    masks = []
    for d in range(1, draws + 1):
        for l in range(CHECK_LANGUAGES):
            for fi, f in enumerate(sx.f_grid(measure)):
                if f not in written:
                    masks.append(0)
                    continue
                v = check_text(i, d, l, fi, core=core, measure=measure)
                masks.append(sum(1 << k for k, c in enumerate(codes) if c in nan or sg.inside(v[c], *bands[c])))
    return nan, masks


def check_part_m3(args: argparse.Namespace) -> None:
    """
    The variants a:b (--plants, of check_variants) under measure 3, one RESULT line each: floor 1, SEEDS judgements
    of the readback by lmcer [lm, passed, lost, amb2], NULL_SEEDS null readbacks [lm, passed], and the masks of the
    candidates for floors 2+3 over --draws draws (fold with the drawn key: draw 1 only, the regress against the
    check of measure 2, whose text it is; --draws 0: none). Part 0 also the garbled and the blind machine.
    --span: the variants of the span plants (check_variants(span=True)), every one with --draws draws, and also
    NULL_SEEDS readbacks by the reader without the axis (twin_readback) [lm, passed].
    """
    span = getattr(args, "span", False)
    measure = getattr(args, "measure", 3)
    if measure == 4 and span:
        raise SystemExit("--span: the span plants are checked under measure 3 only")
    variants = check_variants(span, measure)
    a, b = (int(x) for x in args.plants.split(":"))
    b = min(b, len(variants))
    codes = candidates()
    if len(codes) > 32:
        raise ValueError(f"{len(codes)} bits do not fit the 32-bit masks of pack_masks")
    name = status_name(args)
    print(f"CHECK PART measure {measure}{' span' if span else ''}, variants {a}:{b} of {len(variants)}; draws {args.draws}; F grid {sx.f_grid(measure)}; candidates {' '.join(codes)}", flush=True)
    progress = Progress(name, b - a, 0) if name else None
    if a == 0:
        core = sx.Core(sg.Program((2, "sign"), (), (2, "spoke")), "line", 1, "one")
        for kind, device in (("garbled", Garbled(sg.wheel(), core.program)), ("blind", Blind(sg.wheel(), core.program))):
            g = sx.judge_readback(device, core, 1, measure=measure)
            print("RESULT " + json.dumps({"kind": kind, "lm": round(g["lmcer"], 4), "amb2": round(g["amb2"], 3), "passed": g["passed"]}), flush=True)
    for j in range(a, b):
        i, core = variants[j]
        device = device_of(core.program)
        rb = []
        for s_ in range(SEEDS):
            r = sx.judge_readback(device, core, 1000 * i + s_, measure=measure)
            rb.append([round(r["lmcer"], 4), r["passed"], round(r["lost"], 3), round(r["amb2"], 3)])
        null = []
        for s_ in range(NULL_SEEDS):
            r = null_readback(device, core, 1000 * i + s_)
            null.append([round(r["lmcer"], 4), r["passed"]])
        twin = [[round(r["lmcer"], 4), r["passed"]] for r in (twin_readback(device, core, 1000 * i + s_) for s_ in range(NULL_SEEDS))] if span else None
        draws = min(1, args.draws) if (core.alphabet, core.key) == ("fold", "drawn") and not span and measure == 3 else args.draws
        nan, masks = variant_masks(i, core, draws, codes, measure) if draws else ([], [])
        centre = check_text(i, 0, 0, 0, core=core, measure=measure)
        f1 = sg.floor1(sx.static(device, core), centre["M19"], centre["M22"])
        fit = {"fit": fit_plant(i, measure)} if PLANT_SHAPE.get(measure) else {}
        print("RESULT " + json.dumps({"kind": "variant", "j": j, "i": i, "core": str(core), "mv": measure, "fg": list(sx.f_grid(measure)), "rd": sx.reading_of(measure), **fit, "f1": f1, "rb": rb, "null": null, **({"twin": twin} if span else {}), "draws": draws, "codes": codes, "nan": nan, "packed": pack_masks(masks) if masks else ""}), flush=True)
        if progress:
            progress.done += 1
            progress.put(f"variant {j}")
    if progress:
        progress.put("done", force=True)


def check_summary_m3(args: argparse.Namespace) -> None:
    """
    The summary of the check of measure 3 (sieve_pool_check_m3.json). --span: of the span plants against the kept
    conditions of measure 3 (sieve_pool_check_m3.json, which must have passed): every variant reads back, its nulls
    fail, the reader without the axis fails (twin), floor 1, floors 2+3 jointly; CHECK_SPAN.json, what the span
    spaces run with.
    """
    span = getattr(args, "span", False)
    measure = getattr(args, "measure", 3)
    variants = check_variants(span, measure)
    recs: dict[int, dict] = {}
    controls: dict[str, dict] = {}
    for path in args.files:
        for line in Path(path).read_text().splitlines():
            if not line.startswith("RESULT "):
                continue
            r = json.loads(line[7:])
            if r["kind"] == "variant":
                grid = tuple(r.get("fg", sx.F_GRID_TO_25_OCT))
                if r.get("mv", 3) != measure or grid != sx.f_grid(measure):
                    raise SystemExit(f"{path}: a part of measure {r.get('mv', 3)} on the F grid {grid}; this summary is of measure {measure}, grid {sx.f_grid(measure)}")
                if r.get("rd", "zl") != sx.reading_of(measure):
                    raise SystemExit(f"{path}: a part made against the manuscript read as {r.get('rd', 'zl')!r} (its plants' fit), measure {measure} reads {sx.reading_of(measure)!r}: run it again")
            if r["kind"] in ("garbled", "blind"):
                controls[r["kind"]] = r
            elif r["kind"] == "variant" and r["core"] == str(variants[r["j"]][1]):
                r["masks"] = unpack_masks(r["packed"], 1)[0] if r["packed"] else []
                recs[r["j"]] = r
    if measure == 4:
        check_summary_m4(variants, recs, controls)
        return
    kept2 = kept_conditions(measure=3 if span else 2)
    if span:
        print("CHECK of the span plants under measure 3 (the output from the unit entered, sieve_grammar Span): the readback by")
        print(f"  the reader with the language on the {len(span_plants())} span plants, {len(variants)} variants (check_variants(span=True)); the")
        print(f"  reader without the axis (twin_readback: the whole item on the spoke) must fail; the kept conditions of measure 3.")
        print(PREDICTION_SPAN)
    else:
        print("CHECK of the sieve pool under measure 3: the readback by the reader with the language (lmcer <= TAU, sieve_lmreader),")
        print(f"  the axes key (drawn, designed) and alphabet (fold, merge, drop) on the {len(plants())} plants; {len(variants)} variants (check_variants).")
    print(f"  readback: {SEEDS} seeds (3 keys each), pass when some key has lmcer <= {sx.TAU}; null: the same texts read with a wrong")
    print(f"  key (the letters dealt to the cells at random), {NULL_SEEDS} seeds, must fail; garbled and blind machines must fail;")
    print(f"  floors 2+3: the kept conditions of measure {3 if span else 2} ({', '.join(kept2)}) jointly in one text of a draw, against the")
    print("  variant's own text" + ("." if span else "; fold with the drawn key: the text of measure 2, draw 1 compared bit for bit with its check (--m2-parts)."))
    if not span:
        print(PREDICTION_M3)
    missing = [j for j in range(len(variants)) if j not in recs]
    if missing or len(controls) < 2:
        print(f"  INCOMPLETE: variants missing {missing}, controls {sorted(controls)}")
        return
    codes = recs[0]["codes"]
    drawn = [j for j in range(len(variants)) if recs[j]["draws"] > 1]
    kept = kept_m3(recs, drawn, kept2, codes)
    need = sum(1 << codes.index(c) for c in kept)

    def joint(r: dict, cs: int) -> float | None:
        per = CHECK_LANGUAGES * len(sx.f_grid(3))
        if not r["masks"]:
            return None
        nan = sum(1 << codes.index(c) for c in r["nan"])
        return statistics.fmean(any((m | nan) & cs == cs for m in r["masks"][d * per : (d + 1) * per]) for d in range(r["draws"]))

    print(f"\n  kept under measure 3: {', '.join(kept)}" + (f" (dropped from measure 2's: {', '.join(c for c in kept2 if c not in kept)})" if kept != kept2 else " (as measure 2)"))
    print("\n  PER VARIANT: floor 1; readback (lmcer median, amb2 median); null fails; floors 2+3 joint of the kept over its draws")
    rb_ok = null_ok = f1_ok = f23_ok = twin_ok = True
    for j, (i, core) in enumerate(variants):
        r = recs[j]
        rate = statistics.fmean(x[1] for x in r["rb"])
        null_fail = statistics.fmean(not x[1] for x in r["null"])
        twin_fail = statistics.fmean(not x[1] for x in r["twin"]) if span else None
        jt = joint(r, need)
        rb_ok &= rate >= KEEP
        null_ok &= null_fail >= KEEP
        twin_ok &= twin_fail is None or twin_fail >= KEEP
        f1_ok &= not r["f1"]
        f23_ok &= jt is None or jt >= KEEP
        tag = f"{core.alphabet}/{core.key}"
        print(f"   {j:3} plant {i:2} {tag:15} floor 1 {'pass' if not r['f1'] else 'FAIL ' + ','.join(r['f1'])}; readback {rate:4.0%} (lm {statistics.median(x[0] for x in r['rb']):.4f}, amb2 {statistics.median(x[3] for x in r['rb']):.3f});"
              f" null fails {null_fail:4.0%} (lm {statistics.median(x[0] for x in r['null']):.3f});" + (f" without the axis fails {twin_fail:4.0%} (lm {statistics.median(x[0] for x in r['twin']):.3f});" if span else "") + f" floors 2+3 {'-' if jt is None else f'{jt:.0%} of {r["draws"]}'}" + (f"  {core}" if span else ""))
    regress = None
    if args.m2_parts:
        m2 = {}
        for path in args.m2_parts.split(","):
            for line in Path(path).read_text().splitlines():
                if line.startswith("RESULT "):
                    x = json.loads(line[7:])
                    if x.get("kind") == "plant":
                        m2[x["i"]] = unpack_masks(x["packed"])[0] if "packed" in x else [int(h, 16) for h in x["masks"]]
        per = CHECK_LANGUAGES * len(sx.f_grid(3))
        same = [j for j, (i, core) in enumerate(variants) if (core.alphabet, core.key) == ("fold", "drawn") and i in m2 and recs[j]["masks"] == m2[i][:per]]
        base = [j for j, (i, core) in enumerate(variants) if (core.alphabet, core.key) == ("fold", "drawn") and recs[j]["masks"]]
        regress = len(same) == len(base) == len(plants())
        print(f"\n  REGRESS: fold with the drawn key, draw 1 ({per} texts) equal to the check of measure 2 in {len(same)} of {len(base)} plants ({len(m2)} plants in the parts of measure 2) -> {'SAME' if regress else 'DIFFERENT'}")
    print("\n  CONTROLS (must fail): " + "; ".join(f"{k} lmcer {v['lm']:.3f} amb2 {v['amb2']:.3f} -> {'FAILS, OK' if not v['passed'] else 'PASSES, CHECK BROKEN'}" for k, v in sorted(controls.items())))
    controls_ok = not any(v["passed"] for v in controls.values())
    passed = rb_ok and null_ok and f1_ok and f23_ok and controls_ok and twin_ok and regress is not False
    print(f"  CHECK {'PASSED' if passed else 'FAILED'} (readback >= {KEEP:.0%} every variant {rb_ok}, nulls fail {null_ok}, floor 1 {f1_ok}, floors 2+3 joint {f23_ok}, controls fail {controls_ok}, regress {regress}" + (f", without the axis fails {twin_ok})" if span else ")"))
    if span:
        sieve_data.put(CHECK_SPAN, {"measure": 3, "kept": kept, "passed": passed, "readback_ok": rb_ok, "nulls_fail": null_ok, "twin_fails": twin_ok, "floor1_ok": f1_ok, "floors23_ok": f23_ok, "controls_fail": controls_ok, "variants": len(variants)})
        return
    sieve_data.put("sieve_pool_check_m3", {"measure": 3, "kept": kept, "passed": passed, "readback_ok": rb_ok, "nulls_fail": null_ok, "floor1_ok": f1_ok, "floors23_ok": f23_ok, "controls_fail": controls_ok, "regress": regress, "variants": len(variants)})


def kept_m3(recs: dict[int, dict], drawn: list[int], kept2: list[str], codes: list[str]) -> list[str]:
    """
    As check_summary for measure 2, over the variants with draws: a kept condition of measure 2 stays when every
    variant passes it in >= KEEP of its draws, then while some variant's joint is under KEEP the condition whose
    removal raises the lowest joint most is dropped. Prints what it drops.
    """
    per = CHECK_LANGUAGES * len(sx.f_grid(3))

    def p_pass(j: int, cs: list[str]) -> float:
        r = recs[j]
        need = sum(1 << codes.index(c) for c in cs)
        nan = sum(1 << codes.index(c) for c in r["nan"])
        return statistics.fmean(any((m | nan) & need == need for m in r["masks"][d * per : (d + 1) * per]) for d in range(r["draws"]))

    keep = []
    for c in kept2:
        low = min(p_pass(j, [c]) for j in drawn)
        print(f"  {c:5} P(pass) min over {len(drawn)} variants {low:4.0%}  {'KEEP' if low >= KEEP else 'DROP'}")
        if low >= KEEP:
            keep.append(c)
    joint = [p_pass(j, keep) for j in drawn]
    while keep and min(joint) < KEEP:
        worst = max(keep, key=lambda c: (min(p_pass(j, [k for k in keep if k != c]) for j in drawn), statistics.fmean(p_pass(j, [k for k in keep if k != c]) for j in drawn)))
        keep.remove(worst)
        joint = [p_pass(j, keep) for j in drawn]
        print(f"  joint under {KEEP:.0%}: dropped {worst}; joint min now {min(joint):.0%}")
    return keep


def check_summary_m4(variants: list[tuple[int, sx.Core]], recs: dict[int, dict], controls: dict[str, dict]) -> None:
    """
    The check of measure 4 (26 Oct 2026): the variants of measure 3 whose plant is in the manuscript's shape
    (fit_plant), on the F grid of measure 4 without SKIP_CELLS, every variant with its draws (no regress: measure 2's
    check is of the old grid), the kept set chosen from every candidate (not narrowed from measure 2's). Writes
    sieve_pool_check_m4.json with "passed" false: the negative control (negative, negative-summary) decides it.
    """
    measure = 4
    print(f"CHECK of the sieve pool under measure 4: measure 3 on the F grid {sx.f_grid(measure)} without the cells {SKIP_CELLS[measure]},")
    print(f"  the manuscript's bands from the text read as {sx.reading_of(measure)!r}, the scribes of a core one per unit C, plants in the manuscript's")
    print(f"  shape (fit_plant: the plant's own text holds {', '.join(PLANT_SHAPE[measure])} in the manuscript's band; {FIT_TRIES} draws of language and F a unit C,")
    print(f"  own unit first). readback: {SEEDS} seeds (3 keys each), lmcer <= {sx.TAU}; null: a wrong key, {NULL_SEEDS} seeds, must fail; garbled and")
    print("  blind must fail; floors 2+3: the kept set chosen from every candidate over the variants' draws (own text +- tol).")
    print(PREDICTION_M4)
    left = [i for i in range(len(plants())) if fit_plant(i, measure) is None]
    print(f"\n  plants left out (no text of the manuscript's word length): {', '.join(map(str, left)) or 'none'}")
    for i, (core, scribe, name) in enumerate(plants()):
        fit = fit_plant(i, measure)
        if fit:
            print(f"   plant {i:2} hand {sx.HANDS[i % 3]}: unit {scribe.unit} -> {fit['unit']}, centre {fit['group']} F {fit['f']:.3f} after {fit['tries']} tries  ({name})")
    missing = [j for j in range(len(variants)) if j not in recs]
    if missing or len(controls) < 2:
        print(f"  INCOMPLETE: variants missing {missing}, controls {sorted(controls)}")
        return
    bits = recs[0]["codes"]
    codes = [c for c in bits if c in candidates()]
    grid = sx.f_grid(measure)
    per = CHECK_LANGUAGES * len(grid)
    # The summary holds SKIP_CELLS itself: a text of a cell left out never passes, whether the part wrote it or not.
    written = {j: [grid[k % len(grid)] in scan_fs(measure, plant_at(i, measure)[1]) for k in range(per)] for j, (i, _) in enumerate(variants)}

    def p_pass(j: int, cs: list[str]) -> float:
        r = recs[j]
        need = sum(1 << bits.index(c) for c in cs)
        nan = sum(1 << bits.index(c) for c in r["nan"])
        return statistics.fmean(any(w and (m | nan) & need == need for m, w in zip(r["masks"][d * per : (d + 1) * per], written[j])) for d in range(r["draws"]))

    js = list(range(len(variants)))
    keep = []
    for c in codes:
        rates = [p_pass(j, [c]) for j in js]
        low = min(rates)
        print(f"  {c:5} P(pass) min over {len(js)} variants {low:4.0%}  {'KEEP' if low >= KEEP else 'DROP'}" + ("" if low >= KEEP else "  (under: " + ", ".join(f"{j}/p{variants[j][0]} {rates[j]:.0%}" for j in js if rates[j] < KEEP)[:160] + ")"))
        if low >= KEEP:
            keep.append(c)
    joint = [p_pass(j, keep) for j in js]
    while keep and min(joint) < KEEP:
        worst = max(keep, key=lambda c: (min(p_pass(j, [k for k in keep if k != c]) for j in js), statistics.fmean(p_pass(j, [k for k in keep if k != c]) for j in js)))
        keep.remove(worst)
        joint = [p_pass(j, keep) for j in js]
        print(f"  joint under {KEEP:.0%}: dropped {worst}; joint min now {min(joint):.0%}")
    print(f"\n  kept under measure 4: {', '.join(keep)}")
    print("\n  PER VARIANT: floor 1; readback (lmcer median); null fails; floors 2+3 joint of the kept over its draws")
    rb_ok = null_ok = f1_ok = True
    for j, (i, core) in enumerate(variants):
        r = recs[j]
        rate = statistics.fmean(x[1] for x in r["rb"])
        null_fail = statistics.fmean(not x[1] for x in r["null"])
        rb_ok &= rate >= KEEP
        null_ok &= null_fail >= KEEP
        f1_ok &= not r["f1"]
        print(f"   {j:3} plant {i:2} {core.alphabet + '/' + core.key:15} floor 1 {'pass' if not r['f1'] else 'FAIL ' + ','.join(r['f1'])}; readback {rate:4.0%} (lm {statistics.median(x[0] for x in r['rb']):.4f});"
              f" null fails {null_fail:4.0%}; joint {joint[j]:4.0%} of {r['draws']}")
    print("\n  CONTROLS (must fail the readback): " + "; ".join(f"{k} lmcer {v['lm']:.3f} -> {'FAILS, OK' if not v['passed'] else 'PASSES, CHECK BROKEN'}" for k, v in sorted(controls.items())))
    controls_ok = not any(v["passed"] for v in controls.values())
    f23_ok = bool(keep) and min(joint) >= KEEP
    passed = rb_ok and null_ok and f1_ok and controls_ok and f23_ok
    print(f"  VARIANTS {'PASSED' if passed else 'FAILED'} (readback {rb_ok}, nulls fail {null_ok}, floor 1 {f1_ok}, floors 2+3 joint {f23_ok}, controls fail {controls_ok}); "
          "the check passes only with the negative control (negative-summary)")
    sieve_data.put(CHECK_FILES[measure], {"measure": measure, "f_grid": list(sx.f_grid(measure)), "skip": [list(x) for x in SKIP_CELLS[measure]], "reading": sx.reading_of(measure), "kept": keep,
                                          "variants_passed": passed, "negatives_passed": None, "passed": False, "readback_ok": rb_ok, "nulls_fail": null_ok, "floor1_ok": f1_ok,
                                          "floors23_ok": f23_ok, "controls_fail": controls_ok, "variants": len(variants), "left_out": left})


PREDICTION_M4 = """PREDICTION (written before the numbers of this run, 26 Oct 2026, after the ZL preview with M22 as a gate,
  sieve_pool_check_m4_zl_run.txt): readback and nulls as measure 3 (the readback writes no nulls, F does not enter
  it); floor 1 passes. Kept: most of the 15 of measure 3; the plants in the manuscript's shape with word nulls (plant
  1: the joint in 1 of 4 local draws) may push one or two conditions out (M27h, M27x, M21: they move with the key),
  the drop loop then brings the joint to >= 95 %."""


# The negative control (26 Oct 2026, blocker 4 of the review of 25 Oct): machines that plainly do not write the
# manuscript must fail the sieve, through the run's own code (floors23_m1 with the measure's scan_fs, bands, marks and
# scribes_for); the planted machine must pass it. Two frames: the manuscript's bands (what the pool cuts against) and
# a plant's own text standing in for the manuscript (as the check: own value +- tol).


class Substitution(sx.Device):
    """Every cell writes one fixed unit at every turn: a monoalphabetic cipher of the plain text into the wheel's units."""

    def compute(self, pos, turn, quarter=None):
        cell = next(i for i, ps in enumerate(self.cells) if pos in ps)
        pool = list(sx.unit_pool())
        random.Random(1).shuffle(pool)
        return (pool[cell % len(pool)],)


class Noise(sx.Device):
    """Every cell x turn writes a fixed random string of 1 to 3 of the wheel's units: a polyalphabetic table with no wheel."""

    def compute(self, pos, turn, quarter=None):
        cell = next(i for i, ps in enumerate(self.cells) if pos in ps)
        r = random.Random(cell * 1009 + turn * 7 + 3)
        pool = sx.unit_pool()
        return tuple(r.choice(pool) for _ in range(r.choice((1, 2, 2, 3))))


NEG_PROGRAM = sg.Program((1, "item"), (), (1, "spoke"))
NEGATIVE_MACHINES = ("garbled", "blind", "substitution", "noise")


def negative_machines() -> dict[str, tuple[sx.Device, sx.Core]]:
    """The negative machines (NEGATIVE_MACHINES) on ring 1 by item, 43 cells: a key of 19 letters stays injective."""
    kinds = {"garbled": (Garbled, "line", 1), "blind": (Blind, "none", 0), "substitution": (Substitution, "none", 0), "noise": (Noise, "line", 1)}
    out = {}
    for m in NEGATIVE_MACHINES:
        cls, driver, step = kinds[m]
        core = sx.Core(NEG_PROGRAM, driver, step, "one")
        out[m] = (cls(sg.wheel(), core.program), core)
    return out
NEG_SEED = 26_10_2026


def scan(device: sx.Device, core: sx.Core, kept: list[str], hand: str, seed: int, measure: int, band: dict | None = None, scribes: list[sx.Scribe] | None = None) -> dict:
    """
    Floors 2+3 of one hand as evaluate runs them (scribes_for of the seed, scan_fs and the bands of the measure, MARK_ONLY
    with the verdict over the rest), against `band` (None: the manuscript's). {"p": passed, "t": texts, "at", "s"}.
    """
    marks = mark_only(kept).get(hand, [])
    rng = random.Random(seed)
    texts = 0
    fails: set[str] | None = None
    for scribe in scribes or scribes_for(seed, SCRIBES_PER_CORE, measure):
        r = floors23_m1(device, core, scribe, hand, kept, rng, marks, scan_fs(measure, scribe), sx.bands(sx.band_readings(measure))[hand] if band is None else band)
        texts += r["texts"]
        v = r["cut"] if marks else r
        if v["passed"]:
            return {"p": True, "t": texts, "at": v["at"], "s": str(scribe)}
        fails = set(v["fails"]) if fails is None else fails & set(v["fails"])
    return {"p": False, "t": texts, "fails": sorted(fails or ())}


def plant_band(i: int, measure: int, codes: list[str]) -> dict:
    """Plant i's own text as the manuscript: the hull of its e e and e readings +- tol, as variant_masks (nan: no bound)."""
    tg = sg.load_targets()
    conditions, targets = tg["conditions"], tg["targets"]
    targets_e = sieve_data.load("sieve_targets")["variants"][st.BENCH_VARIANTS["plain"]]["targets"]
    centre = check_text(i, 0, 0, 0, measure=measure)
    centre_e = bench_centre(i, None, measure)
    return {c: (None, None) if centre[c] != centre[c] or centre_e[c] != centre_e[c] else hull(sg.band_around(centre, targets, conditions, c), sg.band_around(centre_e, targets_e, conditions, c)) for c in codes}


def shuffled_text(pages: list, rng: random.Random, how: str) -> list:
    """The manuscript's pages with the coarse symbols of every line shuffled and cut into words of the same lengths (units), or every word moved to a random place of the text (words)."""
    if how == "units":
        out = []
        for page in pages:
            new_page = []
            for line in page:
                symbols = [x for w in line for x in w]
                rng.shuffle(symbols)
                cut, k = [], 0
                for w in line:
                    cut.append(tuple(symbols[k : k + len(w)]))
                    k += len(w)
                new_page.append(cut)
            out.append(new_page)
        return out
    words = [w for page in pages for line in page for w in line]
    rng.shuffle(words)
    it = iter(words)
    return [[[next(it) for _ in line] for line in page] for page in pages]


def negative_units(measure: int) -> list[str]:
    """The units of work of the negative control: the manuscript's frame, then one per plant in the manuscript's shape."""
    return ["ms"] + [f"p{i}" for i in range(len(plants())) if fit_plant(i, measure) is not None]


def negative_part(args: argparse.Namespace) -> None:
    """
    The units a:b (--plants, of negative_units), one RESULT line each. "ms": every negative machine against the
    manuscript's band of hands 1-3 (the measure's reading, band_readings; the manuscript's own text and its shuffles
    are measured in negative-summary, which reads the corpus).
    "p<i>": plant i's own text as the manuscript (plant_band): the plant with its own scribe (must pass) and with the
    scribes of scribes_for (reported), every negative machine (must fail), every other plant's machine with plant i's
    scribe (the mechanism alone; reported).
    """
    measure = args.measure
    name, check = check_record(measure)
    kept = check["kept"]
    units = negative_units(measure)
    a, b = (int(x) for x in args.plants.split(":"))
    b = min(b, len(units))
    head = {"kind": "negative", "mv": measure, "fg": list(sx.f_grid(measure)), "rd": sx.reading_of(measure), "kept": kept, "skip": [list(x) for x in SKIP_CELLS.get(measure, ())]}
    progress = Progress(status_name(args), b - a, 0) if status_name(args) else None
    print(f"NEGATIVE PART measure {measure}, units {a}:{b} of {len(units)}; kept {', '.join(kept)}; cells left out {SKIP_CELLS.get(measure, ())}; F grid {sx.f_grid(measure)}", flush=True)
    devices = negative_machines()
    for u in units[a:b]:
        t0 = time.time()
        out = {**head, "unit": u}
        if u == "ms":
            out["machines"] = {m: {h: scan(dev, core, kept, h, NEG_SEED + 31 * k + j, measure) for j, h in enumerate(sx.HANDS)} for k, (m, (dev, core)) in enumerate(devices.items())}
        else:
            i = int(u[1:])
            core, scribe, _ = plant_at(i, measure)
            hand = sx.HANDS[i % 3]
            band = plant_band(i, measure, sorted(set(kept) | {"M1"}))
            device = device_of(core.program)
            seed = NEG_SEED + 1009 * i
            out["own"] = scan(device, core, kept, hand, seed, measure, band, [scribe])
            out["drawn"] = scan(device, core, kept, hand, seed + 1, measure, band)
            out["neg"] = {m: scan(dev, c, kept, hand, seed + 2 + k, measure, band) for k, (m, (dev, c)) in enumerate(devices.items())}
            cross = {}
            for j in (int(x[1:]) for x in units[1:]):
                if j != i:
                    other = plant_at(j, measure)[0]
                    cross[j] = scan(device_of(other.program), other, kept, hand, seed + 100 + j, measure, band, [scribe])["p"]
            out["cross"] = cross
        out["sec"] = round(time.time() - t0, 1)
        print("RESULT " + json.dumps(out, separators=(",", ":")), flush=True)
        if progress:
            progress.done += 1
            progress.put(f"negative {u}", force=progress.done == b - a)


def negative_summary(args: argparse.Namespace) -> None:
    """The verdict of the negative control; with the variants' verdict it decides the check's "passed"."""
    measure = args.measure
    name, check = check_record(measure)
    units = negative_units(measure)
    got: dict[str, dict] = {}
    for path in args.files:
        for line in Path(path).read_text().splitlines():
            if line.startswith("RESULT "):
                r = json.loads(line[7:])
                if r.get("kind") != "negative":
                    continue
                if r["mv"] != measure or tuple(r["fg"]) != sx.f_grid(measure) or r["kept"] != check["kept"] or tuple(tuple(x) for x in r["skip"]) != SKIP_CELLS.get(measure, ()) or r.get("rd", "zl") != sx.reading_of(measure):
                    raise SystemExit(f"{path}: a part of measure {r['mv']}, grid {r['fg']}, kept {r['kept']}, cells left out {r.get('skip')}, reading {r.get('rd', 'zl')}; {name}.json says measure {measure}, grid {sx.f_grid(measure)}, kept {check['kept']}")
                got[r["unit"]] = r
    print(f"NEGATIVE CONTROL of the sieve, measure {measure}: kept {', '.join(check['kept'])}; cells left out {SKIP_CELLS.get(measure, ())}; F grid {sx.f_grid(measure)};")
    print(f"  a machine passes a hand when ONE of its texts ({SCRIBES_PER_CORE} scribes, one per unit C x {len(sg.LANGUAGES)} languages x {len(sx.f_grid(measure))} F) holds every kept condition, as in the run; cells left out not written).")
    print(PREDICTION_NEG)
    missing = [u for u in units if u not in got]
    if missing:
        print(f"  INCOMPLETE: units missing {missing}")
        return
    ok = True
    ms = got["ms"]
    print("\n  MANUSCRIPT FRAME (the pool's bands, canon reading): machines that plainly do not write the manuscript must fail every hand")
    for m, hands in ms["machines"].items():
        passed = [h for h, v in hands.items() if v["p"]]
        ok &= not passed
        print(f"   {m:13} " + "; ".join(f"hand {h} {'PASSES at ' + v['at'] if v['p'] else 'fails'} ({v['t']} texts" + ("" if v['p'] else f", failing in every text: {', '.join(v['fails']) or '-'}") + ")" for h, v in hands.items()) + ("  -> NEGATIVE PASSES, CHECK BROKEN" if passed else ""))
    print(f"   texts (here, the manuscript read as {sx.reading_of(measure)!r} through the canon, the shape of the hand's even pages): its own must pass, shuffled must fail; conditions outside the band:")
    corpus.use_reading(sx.reading_of(measure))
    st._WORDS.clear()
    for h in sx.HANDS:
        pages = st.manuscript(metrics.STACKS["bucket"], h, False)[0::2]
        band = sx.bands(sx.band_readings(measure))[h]
        need = [c for c in check["kept"] if c not in mark_only(check["kept"]).get(h, [])]
        for how in ("own", "units", "words"):
            text = pages if how == "own" else shuffled_text(pages, random.Random(NEG_SEED + len(how)), how)
            values = st.measures(text, random.Random(NEG_SEED), set(need) | {"M1"})
            outside = sorted(c for c in need if not sg.inside(values[c], *band[c]))
            good = not outside if how == "own" else bool(outside)
            ok &= good
            print(f"     hand {h} {how:6} {'inside every band' if not outside else 'outside: ' + ', '.join(outside)}  {'OK' if good else 'CHECK BROKEN'}")
    print("\n  PLANT FRAME (the plant's own text as the manuscript): the plant passes, the negative machines fail; the other plants' machines with this plant's scribe")
    own_ok = drawn = cross_pass = cross_n = 0
    neg_pass = Counter()
    plants_n = 0
    for u in units[1:]:
        r = got[u]
        plants_n += 1
        own_ok += r["own"]["p"]
        drawn += r["drawn"]["p"]
        for m, v in r["neg"].items():
            neg_pass[m] += v["p"]
        cross_pass += sum(r["cross"].values())
        cross_n += len(r["cross"])
        crossed = [j for j, p in r["cross"].items() if p]
        print(f"   plant {u[1:]:>2}: own scribe {'passes' if r['own']['p'] else 'FAILS (' + ', '.join(r['own']['fails']) + ')'}; drawn scribes {'pass' if r['drawn']['p'] else 'fail'}; negatives passing: "
              + (", ".join(m for m, v in r["neg"].items() if v["p"]) or "none") + f"; other plants passing {len(crossed)} of {len(r['cross'])}" + (f" ({', '.join(map(str, crossed))})" if crossed else "") + f"  [{r['sec']} s]")
    ok &= own_ok == plants_n and not sum(neg_pass.values())
    print(f"\n   plants passing with their own scribe {own_ok} of {plants_n}; with the drawn scribes {drawn} of {plants_n}; negatives passing "
          + ", ".join(f"{m} {neg_pass[m]} of {plants_n}" for m in NEGATIVE_MACHINES) + f"; other plants' machines passing {cross_pass} of {cross_n} = {cross_pass / max(1, cross_n):.1%}")
    passed = ok and bool(check.get("variants_passed"))
    print(f"  NEGATIVE CONTROL {'PASSED' if ok else 'FAILED'}; variants {'passed' if check.get('variants_passed') else 'FAILED'} -> CHECK {'PASSED' if passed else 'FAILED'}")
    sieve_data.put(name, {**check, "negatives_passed": ok, "passed": passed, "negatives": {"plants": plants_n, "own_pass": own_ok, "drawn_pass": drawn, "negatives_pass": dict(neg_pass), "cross_pass": cross_pass, "cross": cross_n}})


PREDICTION_NEG = """PREDICTION (written before the numbers, 26 Oct 2026): manuscript frame: blind, garbled and noise fail every hand
  (one symbol, three symbols, random strings: the word entropy M27h, the hapax share M27x and the endings M21 are far
  off), the substitution fails too (a monoalphabetic cipher keeps the language's word structure: endings, entropy and
  repetition of a European language, not the manuscript's); the manuscript's own text is inside every band, both
  shuffles fail (units: endings M21 and the a-family places M7; words: the seam M1, M4, M13, M28). Plant frame: every
  plant passes with its own scribe; with the drawn scribes most pass (the q, marker and null settings move M1, M6 and
  M28 out of the plant's tight band for some); no negative passes; the other plants' machines with the plant's
  scribe pass for a minority (similar programs, ring 1 item with ring 1 item) -- if most pass, the kept set sees the
  scribe and not the mechanism."""


PREDICTION_SPAN = """PREDICTION (written before the numbers of this run, 24 Oct 2026): every span variant reads back by lmcer in >= 95 %
  of the seeds (locally 4 of 4 seeds each, lmcer 0.000 to 0.067: the output starts at the cell's own unit, so on the
  input ring the first (fw) or last (bw) unit of a piece names its cell); the nulls fail in every seed; the reader
  without the axis (the whole item) fails in every seed; garbled and blind fail; floor 1 passes; floors 2+3 of the
  kept conditions of measure 3 pass jointly >= 95 % (the plant's own text is the centre), perhaps one condition fewer
  for the plants whose pieces are a single unit (fw1: word length and the seam move with the plain text alone)."""


PREDICTION_M3 = """PREDICTION (written before the numbers of this run, 24 Oct 2026): every variant reads back by lmcer in >= 95 % of the
  seeds (the audit: 29 of 29 plants lmcer <= 0.017 under fold and the drawn key, the lossy ones too; merge and drop
  read amb2 0.000, so lmcer ~0); the designed key reads at least as well; the nulls fail in every seed (lmcer of a
  reader with a wrong key ~0.8 to 0.9, as the blind machine of the audit 0.932); garbled (audit 0.389) and blind fail;
  floors 2+3 of the new variants pass jointly as under measure 2 (sieve_alphabet: merge and drop 100 %; the designed
  key only changes which letter sits on which cell); fold with the drawn key is measure 2's text bit for bit."""


class Blind(sx.Device):
    """Every cell writes the piece o at every turn: the text carries the number of letters only."""

    def compute(self, pos, turn, quarter=None):
        return ("o",)


SKIP_PILOT = 240
NOISE_SEED = 7_777_777


def skip_pilot_pairs() -> list[tuple[int, sx.Core, sx.Core]]:
    """
    The first SKIP_PILOT cores of l2 (a uniform sample) and each with a periodic skip (driver/pN+-1|+-k: N 2..12,
    a shift distinct mod 17 for its step, kostra_p4c_skip_readback's schedule 'period'), drawn by the core's index.
    """
    space = Space("l2")
    out = []
    for position in range(SKIP_PILOT):
        index, core = space.core(position)
        rng = random.Random(SEED * 131 + index)
        n = rng.randint(2, 12)
        spec = rng.choice(sx.shifts_for(core.step))
        out.append((index, core, sx.replace(core, driver=f"{core.driver}/p{n}{spec}")))
    return out


def short(r: dict) -> list:
    hands = "".join(h for h in sx.HANDS if r["hands"][h]["p"]) if "hands" in r else None
    return [int(bool(r["f1"])), r.get("rb"), int(r.get("rbp", False)), hands]


def skip_pilot_part(args: argparse.Namespace) -> None:
    """
    Pairs a:b (--pairs) of skip_pilot_pairs, cut mode (floors 2+3 only for a core that reads back): the twin without
    the skip, the machine with it (same seed), the twin again with another seed (noise of the verdicts), and the
    machine's text read with the twin's turns (share of letters not read exactly). One compact RESULT line a pair.
    """
    kept = args.kept.split(",") if args.kept else kept_conditions()
    pairs = skip_pilot_pairs()
    a, b = (int(x) for x in args.pairs.split(":"))
    b = min(b, len(pairs))
    name = status_name(args)
    print(f"SKIP PILOT pairs {a}:{b} of {len(pairs)}; kept {','.join(kept)}", flush=True)
    progress = Progress(name, b - a, 0) if name else None
    for index, core, skip in pairs[a:b]:
        device = device_of(core.program)
        rec = {"i": index, "skip": skip.driver.split("/")[1], "blind": int(sx.rule_blind(device, core))}
        rec["t"] = short(evaluate(index, core, kept, readback="cut"))
        rec["k"] = short(evaluate(index, skip, kept, readback="cut"))
        rec["n"] = short(evaluate(index + NOISE_SEED, core, kept, readback="cut"))
        if not rec["t"][0]:
            rec["x"] = round(sx.judge_readback(device, skip, SEED * 1_000_003 + index, twin=core)["wrong"], 3)
        print("RESULT " + json.dumps(rec, separators=(",", ":")), flush=True)
        if progress:
            progress.done += 1
            progress.put("pairs")
    if progress:
        progress.put("done", force=True)


def skip_pilot_summary(args: argparse.Namespace) -> None:
    recs = {}
    for path in args.files:
        for line in Path(path).read_text().splitlines():
            if line.startswith("RESULT "):
                r = json.loads(line[7:])
                recs[r["i"]] = r
    pairs = {i: (core, skip) for i, core, skip in skip_pilot_pairs()}
    rows = [r for i, r in recs.items() if i in pairs]
    print("SKIP PILOT: does the sieve (readback, floors 2+3 per hand) tell a machine with a periodic skip (every N letters,")
    print("N 2..12, shift +-1 or +-k, phase per line) from its twin without it? Pairs of l2 (uniform sample), cut mode; noise =")
    print("the twin again with another seed (how often the verdicts differ by chance). Cross = the skip machine's text read")
    print(f"with the twin's turns (share of letters not read exactly; > {sx.TAU} = the reader without the skip fails).")
    print(f"  pairs {len(rows)} of {len(pairs)}" + ("" if len(rows) == len(pairs) else "  INCOMPLETE"))
    for label, sub in (("all", rows), ("turn-blind programs", [r for r in rows if r["blind"]]), ("programs that see the turn", [r for r in rows if not r["blind"]])):
        f1 = [r for r in sub if not r["t"][0]]
        if not f1:
            print(f"\n  {label}: no floor-1 survivors")
            continue
        rb_tk = statistics.fmean(r["t"][2] != r["k"][2] for r in f1)
        rb_tn = statistics.fmean(r["t"][2] != r["n"][2] for r in f1)
        rb_pass = [statistics.fmean(r[a][2] for r in f1) for a in "tkn"]
        both_k = [r for r in f1 if r["t"][3] is not None and r["k"][3] is not None]
        both_n = [r for r in f1 if r["t"][3] is not None and r["n"][3] is not None]
        h_tk = statistics.fmean(r["t"][3] != r["k"][3] for r in both_k) if both_k else float("nan")
        h_tn = statistics.fmean(r["t"][3] != r["n"][3] for r in both_n) if both_n else float("nan")
        surv = [sum(bool(r[a][3]) for r in f1) for a in "tkn"]
        cross = [r["x"] for r in f1 if "x" in r]
        cross_fail = statistics.fmean(x > sx.TAU for x in cross) if cross else float("nan")
        print(f"\n  {label}: {len(sub)} pairs, {len(f1)} pass floor 1 (the skip does not change floor 1)")
        print(f"    readback passes: twin {rb_pass[0]:.1%}, skip {rb_pass[1]:.1%}, twin other seed {rb_pass[2]:.1%}; verdict differs twin/skip {rb_tk:.1%}, twin/noise {rb_tn:.1%}")
        print(f"    floors 2+3 (pairs where both reached them): the set of surviving hands differs twin/skip {h_tk:.1%} of {len(both_k)}, twin/noise {h_tn:.1%} of {len(both_n)}; cores surviving some hand: twin {surv[0]}, skip {surv[1]}, noise {surv[2]}")
        print(f"    cross-read (skip text, twin's reader): fails {cross_fail:.1%} of {len(cross)}, wrong median {statistics.median(cross) if cross else float('nan'):.3f}")
    f1 = [r for r in rows if not r["t"][0]]
    if f1:
        rb_gap = statistics.fmean(r["t"][2] != r["k"][2] for r in f1) - statistics.fmean(r["t"][2] != r["n"][2] for r in f1)
        both = [r for r in f1 if r["t"][3] is not None and r["k"][3] is not None and r["n"][3] is not None]
        h_gap = (statistics.fmean(r["t"][3] != r["k"][3] for r in both) - statistics.fmean(r["t"][3] != r["n"][3] for r in both)) if both else 0.0
        sees = rb_gap > POWER or h_gap > POWER
        print(f"\n  VERDICT: twin/skip minus twin/noise: readback {rb_gap:+.1%}, floors 2+3 {h_gap:+.1%} (of {len(both)} pairs with all three); the sieve {'SEES' if sees else 'DOES NOT SEE'} the periodic skip (threshold {POWER:.0%})")


def check_jobs_m3(per: int, draws: int, span: bool = False, measure: int = 3) -> list[str]:
    n = len(check_variants(span, measure))
    return [f"sieve_pool.py check --measure {measure}{' --span' if span else ''} --draws {draws} --plants {a}:{min(n, a + per)}" for a in range(0, n, per)]


def check_jobs(per: int) -> list[str]:
    n = len(plants())
    return [f"sieve_pool.py check --plants {a}:{min(n, a + per)}" for a in range(0, n, per)]


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("what", choices=("check", "check-summary", "check-jobs", "jobs", "run", "summary", "skip-pilot", "skip-pilot-summary", "redo-jobs", "l2xd-jobs", "negative", "negative-summary", "negative-jobs"))
    p.add_argument("--plants", default="0:999")
    p.add_argument("--pairs", default="0:999")
    p.add_argument("--readback", default="mark", choices=READBACK_MODES, help="run, jobs: mark (floors 2+3 for every floor-1 survivor), cut (only cores that read back), complement (only cores that do not)")
    p.add_argument("--kept", default=None, help="run: comma-separated kept conditions instead of sieve_pool_check.json (a try on a machine without it)")
    p.add_argument("--space", default="l2", choices=tuple(SPACES))
    p.add_argument("--shard", type=int, default=0)
    p.add_argument("--shards", type=int, default=1)
    p.add_argument("--limit", type=int, default=0)
    p.add_argument("--cores-per-job", type=int, default=0)
    p.add_argument("--job", default=None)
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--l2x-shards", default=None, help="run --space l2xd: the l2x shards (of --shards) whose seeing cores to run")
    p.add_argument("--units", default=None, help="run --space l2xd: rule-blind class units p.a.lo.hi,...")
    p.add_argument("--alphabet", default="fold", choices=sg.ALPHABET_MODES, help="run --space l2xd, summary: the plain alphabet (sieve_grammar Alphabet), fitted to the input's cells")
    p.add_argument("--measure", type=int, default=sx.MEASURE, choices=sx.MEASURES, help="run, l2xd-jobs, summary, check, check-summary: the measurement (sieve_axes MEASURE); a job line without it is of measure 2")
    p.add_argument("--key", default="drawn", choices=sx.KEY_MODES, help="measure 3, run --space l2xd, l2xd-jobs, summary: the machine's key (sieve_axes.key_for)")
    p.add_argument("--plants-per-part", type=int, default=8, help="check-jobs --measure 3: variants a part")
    p.add_argument("--draws", type=int, default=DRAWS_M3, help="check --measure 3: draws of floors 2+3 a new variant (0: readback and nulls only)")
    p.add_argument("--m2-parts", default=None, help="check-summary --measure 3: comma-separated parts of the check of measure 2 (the regress of fold, drawn key)")
    p.add_argument("--lm-tau", type=float, default=None, help="summary, measure 3: re-judge the readback at lmcer <= this")
    p.add_argument("--span", action="store_true", help="check, check-summary, check-jobs --measure 3: the span plants (output from the unit entered)")
    p.add_argument("files", nargs="*")
    a = p.parse_args()
    if a.what == "check" and a.measure in sx.LM_MEASURES:
        check_part_m3(a)
    elif a.what == "check":
        check_part(a)
    elif a.what == "check-summary" and a.measure in sx.LM_MEASURES:
        check_summary_m3(a)
    elif a.what == "check-summary":
        check_summary(a)
    elif a.what == "check-jobs" and a.measure in sx.LM_MEASURES:
        for line in check_jobs_m3(a.plants_per_part, a.draws, a.span, a.measure):
            print(line)
    elif a.what == "negative":
        negative_part(a)
    elif a.what == "negative-summary":
        negative_summary(a)
    elif a.what == "negative-jobs":
        n = len(negative_units(a.measure))
        for k in range(0, n, a.plants_per_part):
            print(f"sieve_pool.py negative --measure {a.measure} --plants {k}:{min(n, k + a.plants_per_part)}")
    elif a.what == "check-jobs":
        for line in check_jobs(3):
            print(line)
    elif a.what == "jobs":
        space = Space(a.space)
        per = a.cores_per_job or max(1, int(1200 / CORE_SECONDS))
        for line in job_lines(a.space, math.ceil(space.size / per), a.readback):
            print(line)
    elif a.what == "run" and a.space in ("l2xd", *SPAN_SPACES):
        if bool(a.l2x_shards) == bool(a.units):
            raise SystemExit(f"run --space {a.space} takes --l2x-shards or --units")
        run_l2xd(a)
    elif a.what == "run":
        run(a)
    elif a.what == "l2xd-jobs":
        for line in l2xd_jobs(a.readback, a.files, a.alphabet, a.measure, a.key, a.space if a.space in SPAN_SPACES else "l2xd"):
            print(line)
    elif a.what == "skip-pilot":
        skip_pilot_part(a)
    elif a.what == "skip-pilot-summary":
        skip_pilot_summary(a)
    elif a.what == "redo-jobs":
        for line in redo_jobs(a.files[0]):
            print(line)
    else:
        summary(a)


if __name__ == "__main__":
    main()
