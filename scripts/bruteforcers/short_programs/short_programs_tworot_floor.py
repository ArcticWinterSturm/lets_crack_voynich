"""
The floor of wave 4 of the short programs over f58r (two turned discs against a static ring 1, short_programs_tworot.py):
what to look at, as the floors of waves 1 to 3 (short_programs_floor.py: measure, order, candidates, null and filter
unchanged): the ~50 best programs by V, the paragraphs' settings as two turns, the assignment sign -> letter and paragraph
1 in Latin beside the words of f58r in the wheel's alphabet, the words on q- under every program read out, the programs
the cheap stage dropped by family and reason (by name with --dropped-names), with --families the best of every family.

Families  wave 1's family of the program, the kind of the job's family (two angles per paragraph, one angle of two turns
          added, a fixed cut, `any`, a turn driven by a visible or a hidden mark) and the space (1|2|34, 1|2|34q ...):
          `quarter · para 1|2|34q`, `quarter · unit · cut 12|3|4`. z of a program is over its own family (the null of
          the family, short_programs_floor.judge).
Settings  a paragraph's setting is a table of the merged book (two_turns.Distinct); the read-out names the first of its
          twins as two turns (two_turns.TwoTurns.describe; a driven turn: the held turn and the stepping beak).
Register  short_programs_tworot.control_box(): a checkpoint of another registration (waves 1 to 3) is refused; the
          read-out is on the wave's context and its value checked against the job's.
Control   tworot_practical.py (README data/results/2026-11-04_short_programs_tworot/); --gate says it passed.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_tworot_floor.py 'checkpoints/short_programs_w4rot*.json' --dropped-names --gate --families > results/<date>_short_programs_w4rot/floor_w4rot_run.txt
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
from bruteforcers.short_programs import two_turns as tt
from bruteforcers.short_programs import short_programs_floor as floor
from bruteforcers.short_programs import short_programs_tworot as wave

KINDS = {
    "para": "para",
    "sum": "one angle",
    "any": "para",
    "cut": "cut",
    "vis": "visible",
    "hid": "hidden",
}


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
    """Wave 1's table over the names of wave 4 and the families of its jobs."""

    def add_of(self, record: dict, kind: str | None) -> None:
        program = tt.program_named(record["program"])
        family = family_of(program, kind)
        if record.get("dropped"):
            self.dropped.setdefault((family, record["dropped"]), []).append(record["program"])
            return
        if record["gain_order"] is None or record["gain_words"] is None or record["gain_c_atoms"] is None:
            self.unread += 1
            return

        lift = np.array(record["text"]["A"], dtype=np.float32) - np.array(record["dealt"]["A"], dtype=np.float32)
        self.rows.append(
            floor.Row(
                record["program"],
                family,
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
        kind = record["family"].split(":")[0] if record.get("family") else None
        for got in record["records"]:
            table.add_of(got, kind)
    return table, names


def family_of(program: tt.TwoTurnProgram, kind: str | None) -> str:
    """
    wave 1's family, the job's kind and the space; without a job's family (a probe by --programs) a driven program is
    visible or hidden by its walk and the rest `two turns`.
    """
    if kind is None:
        label = "two turns" if program.drive is None else ("visible" if program.visible else "hidden")
    else:
        label = KINDS[kind]
    return f"{floor.family_of(program.program)} · {label} {program.layout}"


def describe(program: tt.TwoTurnProgram) -> str:
    turns = f"two turns {program.layout}"
    if program.drive is not None:
        mark = "a visible mark" if program.visible else "no visible mark"
        turns += f", the row-aimed beak a quarter on by {program.drive} ({mark})"
    return f"{program.program.describe()}; {turns}"


def print_readings(shown: list[floor.Row], tolerant: bool = False) -> None:
    """The read-out on the wave's context under the job's substitution and settings, the path's value checked."""
    programs = [tt.program_named(r.program) for r in shown]
    ctx = wave.context(layouts=tuple(dict.fromkeys(p.layout for p in programs)))
    latin = models.latin()
    progress = report.Progress(report.job_name(), total=len(shown), part="floor", unit="prog")
    for rank, (r, program) in enumerate(zip(shown, programs)):
        book = ctx.book(program)
        mapping = np.array(r.mapping)
        reader = ctx.reader(program)
        got = sg.read_under(ctx.universe, book, ctx.page, mapping, r.settings, latin, ctx.ties, reader)
        if abs(got.value - r.value) > floor.VALUE_TOLERANCE:
            raise ValueError(f"{r.program}: the value read here {got.value:.2f} is not the job's {r.value:.2f}")

        print(f"\n#{rank + 1} {r.program}: {describe(program)}")
        described = wave.positions_of(ctx, program, {"text": {"settings": got.settings}})
        print(f"  tables of the program: {described['distinct']}")
        for p, (t, text) in enumerate(zip(got.settings, described["described"])):
            print(f"  paragraph {p + 1}: {'nothing read' if t < 0 else f'setting {t}: {text}'}")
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
