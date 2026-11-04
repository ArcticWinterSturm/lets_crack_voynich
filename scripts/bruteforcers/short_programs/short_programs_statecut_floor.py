"""
The floor of wave 3 of the short programs over f58r (the cuts driven by a state, short_programs_statecut.py): what to look
at, as wave 1's floor (short_programs_floor.py, whose measure, order, candidates, null and filter hold here unchanged): the
~50 best programs by V, the assignment sign -> letter and paragraph 1 in Latin beside the words of f58r in the wheel's
alphabet, per word its pieces with the cut each came by (A / B), the words on q-, the dropped programs by family and reason,
with --families the best program of every family read out.

Families  the kind and the pair of rules (`first · before > sign`, `turns · after / wprev2`): z of a program is over its
          own family. The families with `sign` compose nearly any word sign by sign (state_cuts.py): read them apart.
Register  short_programs_statecut.control_box(): a checkpoint of any other registration is refused; the read-out is on the
          wave's context (state_cuts.context) and its value checked against the job's.
Control   statecut_practical.py practical (README data/results/2026-11-04_short_programs_statecuts/); --gate says it passed.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_statecut_floor.py 'checkpoints/short_programs_w3cut*.json' --dropped-names --families > results/<date>_short_programs_w3cut/floor_run.txt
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
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import straighten as sg
from bruteforcers.short_programs import tolerance as tl
from bruteforcers.short_programs import state_cuts as sx
from bruteforcers.short_programs import short_programs_floor as floor
from bruteforcers.short_programs import short_programs_statecut as wave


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
    floor.print_families(table.rows, names)
    best = sorted(table.rows, key=lambda r: -r.value)[: args.top]
    floor.print_table(best, names)
    print("\nwithout sign, by V:")
    floor.print_table(sorted((r for r in table.rows if " sign" not in r.family), key=lambda r: -r.value)[: args.top_words], names)
    print("\nby the old order, gain_order:")
    floor.print_table(sorted(table.rows, key=lambda r: -np.nan_to_num(r.z, nan=-np.inf))[: args.top_words], names)
    across = sorted(table.rows, key=lambda r: -np.nan_to_num(r.z_words, nan=-np.inf))[: args.top_words]
    print("\nby gain_words:")
    floor.print_table(across, names)
    best += [r for r in across if r not in best]
    shown = floor.to_read(best, table.rows, args.read, args.families)
    print_readings(shown, args.tolerant)
    print(floor.verdict(table.rows, args.gate))


class Table(floor.Table):
    """Wave 1's table over the names of wave 3 and their families."""

    def add(self, record: dict) -> None:
        program = sx.program_named(record["program"])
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


def family_of(program: sx.StateCutProgram) -> str:
    joint = ">" if program.kind == "first" else "/"
    return f"{program.kind} · {program.a} {joint} {program.b}"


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


def print_readings(shown: list[floor.Row], tolerant: bool = False) -> None:
    """The read-out on the wave's context under the job's substitution and settings, the value checked against the record."""
    ctx = sx.context()
    latin = models.latin()
    progress = report.Progress(report.job_name(), total=len(shown), part="floor", unit="prog")
    for rank, r in enumerate(shown):
        program = sx.program_named(r.program)
        book = ctx.book(program)
        mapping = np.array(r.mapping)
        reader = ctx.reader(program)
        got = sg.read_under(ctx.universe, book, ctx.page, mapping, r.settings, latin, ctx.ties, reader)
        if abs(got.value - r.value) > floor.VALUE_TOLERANCE:
            raise ValueError(f"{r.program}: the value read here {got.value:.2f} is not the job's {r.value:.2f}")
        print(f"\n#{rank + 1} {r.program} ({r.family}): {program.describe()}")
        for p, t in enumerate(got.settings):
            print(f"  paragraph {p + 1}: setting {t}: {ctx.wheel.settings[t].describe() if t >= 0 else 'nothing read'}")
        print("  sign -> letter: " + " ".join(f"{ctx.wheel.row[k]}:{models.LATIN[x]}" for k, x in enumerate(mapping)))
        floor.print_paragraph(ctx.sections[0], got, mapping)
        print(f"  cut per piece (A / B), paragraph 1: {cut_marks(got)}")
        print(f"  words on q-: {sc.qo_repeats(ctx.sections, got)}")
        if tolerant:
            stage = tl.second_stage(ctx.universe, book, ctx.page, mapping, r.settings, latin, ctx.ties, reader, got)
            tl.print_second(ctx.sections[0], stage, mapping, latin)
        progress.advance(1, r.program)
    progress.finish()


def cut_marks(got: rd.Read, words: int = floor.WORDS_A_ROW * 2) -> str:
    """Per word of paragraph 1 the cut each piece came by (the phase of the reading: A or B)."""
    out = []
    for turns in (got.turns[0] or [])[:words]:
        out.append("-" if turns is None else "".join("AB"[now] for now, _ in turns))
    return " ".join(out)


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
