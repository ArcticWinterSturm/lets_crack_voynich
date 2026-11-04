"""
The floor of wave 2 of the short programs over f58r (the e / i step by paragraph, short_programs_ei.py): what to look at,
as wave 1's floor (short_programs_floor.py, whose measure, order, candidates, null and filter hold here unchanged): the
~50 best programs by V with their code, the paragraphs' settings and states (as copied or varied), the assignment
sign -> letter and paragraph 1 in Latin beside the words of f58r in the wheel's alphabet, the words on q- under every
program read out, the programs the cheap stage dropped by family and reason (by name with --dropped-names).

Families  wave 1's family of the program without the step and the variation (`walk by letter · i+1`,
          `quarter · unit · opposite`): z of a program is over the programs of its own variation and kind.
Merged    the column counts the aliases of the program without the step (short_programs_w1.json) for i+1 / i-1 / e+1 /
          e-1, whose varied book is a function of the copy's; 1 for opposite (its aliases need not have one opposite).
Register  short_programs_ei.control_box(): a checkpoint of wave 1 (or of any other registration) is refused; the read-out
          is on the wave's context (short_programs_ei.context) and its value checked against the job's.
Control   practical.py --wave 2 (README data/results/2026-11-03_ei_wave2/); --gate says it passed.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_ei_floor.py 'checkpoints/short_programs_w2*.json' --dropped-names --gate --families > results/<date>_short_programs_w2/floor_w2_run.txt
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
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import straighten as sg
from bruteforcers.short_programs import tolerance as tl
from bruteforcers.short_programs import short_programs as lamac
from bruteforcers.short_programs import short_programs_ei as wave
from bruteforcers.short_programs import short_programs_floor as floor

OPPOSITE = "opposite"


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
    aliases = {p["name"]: p["aliases"] for p in lamac.wave_programs()}
    for row in table.rows:
        row.aliases = aliases_of(row.program, aliases)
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
    print_readings(shown, len(shown), args.tolerant)
    print(floor.verdict(table.rows, args.gate))


class Table(floor.Table):
    """Wave 1's table over the names of wave 2 (a program with its step) and their families."""

    def add(self, record: dict) -> None:
        program = ei.program_named(record["program"])
        if record.get("dropped"):
            self.dropped.setdefault((family_of(program), record["dropped"]), []).append(record["program"])
            return
        if record["gain_order"] is None or record["gain_words"] is None or record["gain_c_atoms"] is None:
            self.unread += 1
            return

        lift = np.array(record["text"]["A"], dtype=np.float32) - np.array(record["dealt"]["A"], dtype=np.float32)
        self.rows.append(
            floor.Row(
                record["program"],
                family_of(program),
                record["text"]["letters"],
                record["text"]["words_read"],
                record["gain_order"],
                record["gain_words"],
                record["gain_c_dealt"],
                record["gain_c_atoms"],
                record["text"]["V"],
                record["strict_settings"] > 0,
                record.get("strict_chosen", False),
                record["text"]["settings"],
                record["mapping"],
                lift,
            )
        )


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


def family_of(program: st.Program | ei.ParaProgram) -> str:
    if isinstance(program, ei.ParaProgram):
        return f"{floor.family_of(program.program)} · {program.variation}"
    return floor.family_of(program)


def aliases_of(name: str, aliases: dict[str, int]) -> int:
    program = ei.program_named(name)
    if not isinstance(program, ei.ParaProgram) or program.variation == OPPOSITE:
        return 1
    return aliases.get(program.program.name, 1)


def describe(program: st.Program | ei.ParaProgram) -> str:
    if isinstance(program, ei.ParaProgram):
        return f"{program.program.describe()}; by paragraph as copied or {program.variation}"
    return program.describe()


def print_readings(best: list[floor.Row], count: int, tolerant: bool = False) -> None:
    """
    The read-out on the wave's context under the job's substitution and settings, the path's value checked against the
    record. A setting of the varied half is the copy's setting with its paragraph written varied.
    """
    ctx = wave.context()
    latin = models.latin()
    shown = best[:count]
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
            print(f"  paragraph {p + 1}: {setting_of(ctx, program, book, t)}")
        print("  sign -> letter: " + " ".join(f"{ctx.wheel.row[k]}:{models.LATIN[x]}" for k, x in enumerate(mapping)))
        floor.print_paragraph(ctx.sections[0], got, mapping)
        print(f"  words on q-: {sc.qo_repeats(ctx.sections, got)}")
        if tolerant:
            stage = tl.second_stage(ctx.universe, book, ctx.page, mapping, r.settings, latin, ctx.ties, reader, got)
            tl.print_second(ctx.sections[0], stage, mapping, latin)
        progress.advance(1, r.program)
    progress.finish()


def setting_of(ctx: sc.Context, program: st.Program | ei.ParaProgram, book: np.ndarray, t: int) -> str:
    if t < 0:
        return "nothing read"
    if not isinstance(program, ei.ParaProgram):
        return f"setting {t}: {ctx.wheel.settings[t].describe()}"
    half = len(book) // 2
    state = "as copied" if t < half else program.variation
    return f"setting {t % half} {state}: {ctx.wheel.settings[t % half].describe()}"


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
