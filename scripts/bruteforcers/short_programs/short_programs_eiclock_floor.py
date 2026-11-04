"""
The floor of wave 3 of the short programs over f58r (the e / i step by a clock, short_programs_eiclock.py): what to look
at, as the floors of waves 1 and 2 (short_programs_floor.py, short_programs_ei_floor.py: measure, order, candidates, null
and filter unchanged): the ~50 best programs by V, the paragraphs' settings, the assignment sign -> letter and paragraph 1
in Latin beside the words of f58r in the wheel's alphabet, the words on q- under every program read out, the programs the
cheap stage dropped by family and reason (by name with --dropped-names), with --families the best of every family.

Families  wave 1's family of the program without the step, the variation and the clock with its period
          (`quarter · i+1@word2`, `walk by letter · opposite@quarter`): z of a program is over its own family.
Merged    1 per program: the aliases of a program without the step need not keep one clock's book.
Register  short_programs_eiclock.control_box(): a checkpoint of another registration (waves 1 and 2) is refused; the
          read-out is on the wave's context and its value checked against the job's.
Control   ei_clock_practical.py (README data/results/2026-11-04_short_programs_eiclocks/); --gate says it passed.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_eiclock_floor.py 'checkpoints/short_programs_w3ei*.json' --dropped-names --gate --families > results/<date>_short_programs_w3ei/floor_w3ei_run.txt
"""

from __future__ import annotations

import sys
import glob
import json
from pathlib import Path

import numpy as np

from box import report
from box import sources
from box.battery import models
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import ei_step as ei
from bruteforcers.short_programs import ei_clocks as space
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import straighten as sg
from bruteforcers.short_programs import tolerance as tl
from bruteforcers.short_programs import short_programs_ei as wave2
from bruteforcers.short_programs import short_programs_floor as floor
from bruteforcers.short_programs import short_programs_ei_floor as floor2
from bruteforcers.short_programs import short_programs_eiclock as wave


def main() -> None:
    args = floor.parse_args()
    box = wave.control_box()
    print(box.header(sources.banner(sources.page(rd.PAGE))), flush=True)
    table, names = read_checkpoints(args.checkpoints, box.sha)
    dropped = sum(len(v) for v in table.dropped.values())
    print(
        f"programs: {len(table.rows)} straightened, {table.unread} read under {sc.MIN_LETTERS_READ} letters, "
        f"{dropped} dropped by the cheap stage",
        flush=True,
    )
    floor.print_dropped(table.dropped, args.dropped_names)
    if not table.rows:
        print("verdict: undecided (no checkpoints of this registration)")
        return

    floor.judge(table.rows)
    for row in table.rows:
        row.aliases = 1
    floor.print_families(table.rows, names)
    best = sorted(table.rows, key=lambda r: -r.value)[: args.top]
    floor.print_table(best, names)
    print("\nby the old order, gain_order:")
    floor.print_table(sorted(table.rows, key=lambda r: -np.nan_to_num(r.z, nan=-np.inf))[: args.top_words], names)
    across = sorted(table.rows, key=lambda r: -np.nan_to_num(r.z_words, nan=-np.inf))[: args.top_words]
    print("\nby gain_words:")
    floor.print_table(across, names)
    best += [r for r in across if r not in best]
    shown = floor.to_read(best, table.rows, args.read, args.families)
    print_readings(shown, args.tolerant)
    print(floor.verdict(table.rows, args.gate))


class Table(floor2.Table):
    """Wave 2's table over the names of wave 3 and their families."""

    def add(self, record: dict) -> None:
        program = ei.program_named(record["program"])
        if record.get("dropped"):
            self.dropped.setdefault((family_of(program), record["dropped"]), []).append(record["program"])
            return
        floor2.Table.add(self, record)
        if self.rows and self.rows[-1].program == record["program"]:
            self.rows[-1].family = family_of(program)


def read_checkpoints(patterns: list[str], registration: str) -> tuple[Table, list[str]]:
    """The checkpoints one at a time, nothing kept of them but the rows; another registration is refused."""
    table = Table()
    names: list[str] = []
    for f in sorted({f for pattern in patterns for f in glob.glob(pattern)}):
        record = json.loads(Path(f).read_text())
        if record.get("registration") != registration:
            raise ValueError(f"{f}: registration {str(record.get('registration'))[:12]}, not {registration[:12]}")
        if record.get("text") != "manuscript":
            continue
        names = record["languages"]
        for got in record["records"]:
            table.add(got)
    return table, names


def family_of(program: st.Program | ei.ClockProgram) -> str:
    if isinstance(program, ei.ClockProgram):
        clock = space.family_of_program(program).clock_tag
        return f"{floor.family_of(program.program)} · {program.variation}@{clock}"
    return floor.family_of(program)


def describe(program: ei.ClockProgram) -> str:
    step = program.step
    states = " ".join("varied" if x else "as copied" for x in step.pattern)
    per = {"letter": "letter of the word", "word": "word", "line": "line", "quarter": "quarter 1 to 4"}[step.clock]
    return f"{program.program.describe()}; {step.variation} by the {per}: {states}"


def print_readings(shown: list[floor.Row], tolerant: bool = False) -> None:
    """The read-out on the wave's context under the job's substitution and settings, the path's value checked."""
    ctx = wave2.context()
    latin = models.latin()
    progress = report.Progress(report.job_name(), total=len(shown), part="floor", unit="prog")
    for rank, r in enumerate(shown):
        program = ei.program_named(r.program)
        book = ctx.book(program)
        mapping = np.array(r.mapping)
        reader = ctx.reader(program)
        got = sg.read_under(ctx.universe, book, ctx.page, mapping, r.settings, latin, ctx.ties, reader)
        if abs(got.value - r.value) > floor.VALUE_TOLERANCE:
            raise ValueError(f"{r.program}: the value read here {got.value:.2f} is not the job's {r.value:.2f}")

        print(f"\n#{rank + 1} {r.program}: {describe(program)}")
        for p, t in enumerate(got.settings):
            text = "nothing read" if t < 0 else f"setting {t}: {ctx.wheel.settings[t].describe()}"
            print(f"  paragraph {p + 1}: {text}")
        print("  sign -> letter: " + " ".join(f"{ctx.wheel.row[k]}:{models.LATIN[x]}" for k, x in enumerate(mapping)))
        floor.print_paragraph(ctx.sections[0], got, mapping)
        print(f"  words on q-: {sc.qo_repeats(ctx.sections, got)}")
        if tolerant:
            stage = tl.second_stage(ctx.universe, book, ctx.page, mapping, r.settings, latin, ctx.ties, reader, got)
            tl.print_second(ctx.sections[0], stage, mapping, latin)
        progress.advance(1, r.program)
    progress.finish()


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
