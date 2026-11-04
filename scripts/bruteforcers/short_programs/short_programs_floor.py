"""
The floor of the short programs over f58r: what to look at (RemoteFox 2 Nov 2026: "ať víme jestli se na to dívat
podrobněji"): the ~50 best programs with their code, the assignment sign -> letter and paragraph 1 in Latin beside the
words of f58r in the wheel's alphabet.

Question  as short_programs.py: is there a program whose reading of f58r has a gain the same pieces out of order have not?
Measure   gain_order and gain_words (scoring.py), each with its z over the family (median / MAD over the family's programs;
          families: the input, one quarter, any or the walk's family (para, walk by letter / word / line, driven ...),
          and the fixed cut of the output, `quarter · unit`). Beside them the gains per letter over both nulls and, as a
          reference, the language in the 17 classes (A: text minus the pieces out of order, z per language over the
          family, the largest z). The programs the cheap stage dropped are counted by family and reason (by name with
          --dropped-names); the words on q- are printed under every program read out (scoring.qo_repeats).
Order     by V, the bits of the page's best path (practical.py: what puts a planted text on the screen; gain_order did not),
          `any` in its own table because its gains are inflated, gain_order and gain_words beside it. --top programs are shown;
          how many are needed: README, "Praktický test".
Candidate gain_order > 0, gain_words > 0, a gain per letter over the pieces and the atoms, at least MIN_LETTERS letters read,
          z >= HOLDS_Z on both gains. A z without a gain over the null is no candidate however far it stands out of a dull
          family; a gain over the pieces alone is the inner order of the manuscript's words (scoring.py). A program that
          wrote each word by itself, with nothing running across words, has no gain_words and is no candidate here: read
          the table by gain_order for that.
Null      scoring.py. Control: gate.py (the floor prints no verdict on a gate it was not told passed: --gate). The gate
          found its program under a favourable draw only: under random settings the straightener returns 0.19 to 0.34 of
          the letters, and input `any` had no gain at all on its own plant (-30 bits, 0.15 letters). So "nothing" here is
          weak, never no, and the family `any` gives no candidate: it is printed, it decides nothing.
Filter    every number is printed for the wave's rule of the gap (`letter`, the agent's extension) and for his strict
          rule (`setting`: pokud je pod tím mezera, můžeme to celé zahodit): `strict` = the program has a strict setting,
          `chosen` = the settings its best reading took are strict.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_floor.py 'checkpoints/short_programs_w1*.json' --dropped-names > results/<date>_short_programs_wave1/floor_run.txt
"""

from __future__ import annotations

import sys
import glob
import json
import argparse
from pathlib import Path
from dataclasses import field
from dataclasses import dataclass

import numpy as np

from box import report
from box import sources
from box.battery import models
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import straighten as sg
from bruteforcers.short_programs import tolerance as tl
from bruteforcers.short_programs import short_programs as lamac

HOLDS_Z = 3.0
MIN_LETTERS = 200
MIN_FAMILY = 5
MAD = 1.4826
WORDS_A_ROW = 10
VALUE_TOLERANCE = 0.05


@dataclass
class Row:
    """What the floor keeps of a program's record."""

    program: str
    family: str
    letters: int
    words_read: float
    gain_order: float
    gain_words: float
    gain_c_dealt: float
    gain_c_atoms: float
    value: float
    strict: bool
    chosen: bool
    settings: list[int]
    mapping: list[int]
    language: np.ndarray
    z: float = float("nan")
    z_words: float = float("nan")
    best_language: int = -1
    language_z: float = float("nan")
    candidate: bool = False
    aliases: int = 1


@dataclass
class Table:
    """
    The rows of the programs that read enough to be straightened, the count of those that did not, and the programs the
    cheap stage dropped, by family and reason.
    """

    rows: list[Row] = field(default_factory=list)
    unread: int = 0
    dropped: dict[tuple[str, str], list[str]] = field(default_factory=dict)

    def add(self, record: dict) -> None:
        program = lamac.program_named(record["program"])
        if record.get("dropped"):
            self.dropped.setdefault((family_of(program), record["dropped"]), []).append(record["program"])
            return
        if record["gain_order"] is None or record["gain_words"] is None or record["gain_c_atoms"] is None:
            self.unread += 1
            return
        lift = np.array(record["text"]["A"], dtype=np.float32) - np.array(record["dealt"]["A"], dtype=np.float32)
        self.rows.append(
            Row(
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


def family_of(program: st.Program) -> str:
    """The input (quarter, any, or the walk's family: para, walk by letter, driven ...), and the fixed cut if any."""
    if program.walk is not None:
        family = program.walk.family
    else:
        family = "any" if program.choices > 1 else "quarter"
    return f"{family} · {program.output}" if program.output in st.FIXED_CUTS else family


def is_any(row: Row) -> bool:
    return row.family.split(" · ")[0] == "any"


def main() -> None:
    args = parse_args()
    box = lamac.control_box()
    print(box.header(sources.banner(sources.page(rd.PAGE))), flush=True)
    table, names = read_checkpoints(args.checkpoints, box.sha)
    dropped = sum(len(v) for v in table.dropped.values())
    print(
        f"programs: {len(table.rows)} straightened, {table.unread} read under {sc.MIN_LETTERS_READ} letters, "
        f"{dropped} dropped by the cheap stage",
        flush=True,
    )
    print_dropped(table.dropped, args.dropped_names)
    if not table.rows:
        print("verdict: undecided (no checkpoints of this registration)")
        return
    judge(table.rows)
    aliases = {p["name"]: p["aliases"] for p in lamac.wave_programs()}
    for row in table.rows:
        row.aliases = aliases.get(row.program, 1)
    print_families(table.rows, names)
    best = sorted((r for r in table.rows if not is_any(r)), key=lambda r: -r.value)[: args.top]
    print_table(best, names)
    print("\nby the old order, gain_order:")
    print_table(sorted(table.rows, key=lambda r: -np.nan_to_num(r.z, nan=-np.inf))[: args.top_words], names)
    print("\ninput any, its own table, inflated numbers (no candidates):")
    print_table(sorted((r for r in table.rows if is_any(r)), key=lambda r: -r.value)[: args.top_words], names)
    across = sorted(table.rows, key=lambda r: -np.nan_to_num(r.z_words, nan=-np.inf))[: args.top_words]
    print("\nby gain_words:")
    print_table(across, names)
    best += [r for r in across if r not in best]
    shown = to_read(best, table.rows, args.read, args.families)
    print_readings(shown, len(shown), args.tolerant)
    print(verdict(table.rows, args.gate))


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("checkpoints", nargs="+")
    p.add_argument("--top", type=int, default=50)
    p.add_argument("--top-words", type=int, default=10)
    p.add_argument("--read", type=int, default=60, help="of the top, how many read out on paragraph 1")
    p.add_argument("--gate", action="store_true", help="the gate passed for this registration (gate.py)")
    p.add_argument(
        "--dropped-names", action="store_true", help="every program the cheap stage dropped by name, not only the counts"
    )
    p.add_argument(
        "--families", action="store_true", help="also read out the best program by V of every family after the top"
    )
    p.add_argument(
        "--tolerant",
        action="store_true",
        help="under every read-out also the second stage: the same key and settings with the scribe's slips (tolerance.py)",
    )
    return p.parse_args()


def to_read(best: list[Row], rows: list[Row], count: int, families: bool) -> list[Row]:
    """
    The first `count` of the top, then every candidate not among them, then (families) the best by V of every family
    not among them, any's included.
    """
    shown = best[:count]
    shown += [r for r in rows if r.candidate and r not in shown]
    if families:
        for family in sorted({r.family for r in rows}):
            top = max((r for r in rows if r.family == family), key=lambda r: r.value)
            if top not in shown:
                shown.append(top)
    return shown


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


def judge(rows: list[Row]) -> None:
    """z of gain_order and of the language over the family, the best language, the candidates (module)."""
    for family in sorted({r.family for r in rows}):
        members = [r for r in rows if r.family == family]
        gains = np.array([r.gain_order for r in members], dtype=float)
        lifts = np.stack([r.language for r in members]).astype(float)
        z = band_z(gains) if len(members) >= MIN_FAMILY else np.full(len(members), np.nan)
        z_words = (
            band_z(np.array([r.gain_words for r in members], dtype=float))
            if len(members) >= MIN_FAMILY
            else np.full(len(members), np.nan)
        )
        language_z = (
            np.apply_along_axis(band_z, 0, lifts) if len(members) >= MIN_FAMILY else np.full(lifts.shape, np.nan)
        )
        for k, r in enumerate(members):
            r.z = float(z[k])
            r.z_words = float(z_words[k])
            scores = language_z[k]
            r.best_language = int(np.nanargmax(scores)) if np.isfinite(scores).any() else -1
            r.language_z = float(scores[r.best_language]) if r.best_language >= 0 else float("nan")
            r.candidate = is_candidate(r)


def band_z(values: np.ndarray) -> np.ndarray:
    median = np.median(values)
    spread = MAD * np.median(np.abs(values - median))
    return (values - median) / spread if spread > 0 else np.full(len(values), np.nan)


def is_candidate(r: Row) -> bool:
    return bool(
        not is_any(r)
        and r.z >= HOLDS_Z
        and r.z_words >= HOLDS_Z
        and r.gain_order > 0
        and r.gain_words > 0
        and r.gain_c_dealt > 0
        and r.gain_c_atoms > 0
        and r.letters >= MIN_LETTERS
    )


def print_dropped(dropped: dict[tuple[str, str], list[str]], by_name: bool) -> None:
    """The programs the cheap stage stopped (scoring.why_dropped): nobody leaves without a record."""
    if not dropped:
        return
    print("\ndropped by the cheap stage (family | reason | programs):")
    for (family, reason), programs in sorted(dropped.items()):
        print(f"  {family:32s} | {reason:16s} | {len(programs)}")
    if by_name:
        for (family, reason), programs in sorted(dropped.items()):
            print(f"\n  {family}, {reason}: " + " ".join(sorted(programs)))


def print_families(rows: list[Row], names: list[str]) -> None:
    for family in sorted({r.family for r in rows}):
        members = [r for r in rows if r.family == family]
        gains = np.array([r.gain_order for r in members])
        top = max(members, key=lambda r: r.value)
        print(
            f"\nfamily {family}: {len(members)} programs; gain_order median {np.median(gains):+.1f}, MAD {MAD * np.median(np.abs(gains - np.median(gains))):.1f}, max {gains.max():+.1f}; "
            f"candidates {sum(r.candidate for r in members)} (strict rule: {sum(r.candidate and r.strict for r in members)}, strict settings chosen: {sum(r.candidate and r.chosen for r in members)}); "
            f"best by V {top.program} ({top.value:.1f})"
        )


def print_table(best: list[Row], names: list[str]) -> None:
    print(
        f"\n{'rank':>4s} {'program':34s} {'z':>6s} {'gain V':>8s} {'z words':>7s} {'gain w':>8s} {'gC dealt':>8s} {'gC atoms':>8s} {'letters':>7s} {'read':>5s} {'strict':>6s} {'chosen':>6s} {'merged':>6s} language z  cand"
    )
    for k, r in enumerate(best):
        name = names[r.best_language] if r.best_language >= 0 else "-"
        print(
            f"{k + 1:4d} {r.program:34s} {r.z:6.2f} {r.gain_order:8.1f} {r.z_words:7.2f} {r.gain_words:8.1f} {r.gain_c_dealt:8.3f} {r.gain_c_atoms:8.3f} {r.letters:7d} {r.words_read:5.2f} {str(r.strict):>6s} {str(r.chosen):>6s} {r.aliases:6d} {name} {r.language_z:.2f} {'YES' if r.candidate else ''}"
        )


def print_readings(best: list[Row], count: int, tolerant: bool = False) -> None:
    """
    The read-out: the same reading the job found, under its substitution and the settings it chose, the path's value
    checked against the record. A program with a fixed cut is read on the wheel with the cuts' tables, as its job did
    (short_programs.has_fixed_cuts). tolerant: the second stage under it (tolerance.py).
    """
    sections = rd.manuscript_sections()
    worlds: dict[bool, tuple] = {}
    latin = models.latin()
    progress = report.Progress(report.job_name(), total=count, part="floor", unit="prog")
    for rank, r in enumerate(best[:count]):
        program = lamac.program_named(r.program)
        fixed_cuts = lamac.has_fixed_cuts([program])
        if fixed_cuts not in worlds:
            wheel = st.Wheel(fixed_cuts=fixed_cuts)
            universe = rd.Universe.of(wheel)
            page = rd.page_of(universe, sections, lines=rd.manuscript_lines())
            worlds[fixed_cuts] = (wheel, st.Composer(wheel), universe, page)
        wheel, composer, universe, page = worlds[fixed_cuts]
        book = composer.codebook(program)
        mapping = np.array(r.mapping)
        reader = rd.reader_of(program)
        got = sg.read_under(universe, book, page, mapping, r.settings, latin, "language", reader)
        if abs(got.value - r.value) > VALUE_TOLERANCE:
            raise ValueError(f"{r.program}: the value read here {got.value:.2f} is not the job's {r.value:.2f}")
        print(f"\n#{rank + 1} {r.program}: {program.describe()}")
        for p, t in enumerate(got.settings):
            print(f"  paragraph {p + 1}: setting {t}: {wheel.settings[t].describe() if t >= 0 else 'nothing read'}")
        print("  sign -> letter: " + " ".join(f"{wheel.row[k]}:{models.LATIN[x]}" for k, x in enumerate(mapping)))
        print_paragraph(sections[0], got, mapping)
        print(f"  words on q-: {sc.qo_repeats(sections, got)}")
        if tolerant:
            stage = tl.second_stage(universe, book, page, mapping, r.settings, latin, "language", reader, got)
            tl.print_second(sections[0], stage, mapping, latin)
        progress.advance(1, r.program)
    progress.finish()


def print_paragraph(section: list, got: rd.Read, mapping: np.ndarray) -> None:
    """Paragraph 1: per word its Latin over the word in the wheel's alphabet (pieces split by `.`; `-` a word not read)."""
    latin_row, wheel_row = [], []
    for chains, places, pieces in zip(section, got.reading.sections[0], got.pieces[0]):
        if places is None:
            wheel_row.append(wheel_word(chains))
            latin_row.append("-")
            continue
        wheel_row.append(".".join("".join(piece) for piece in pieces))
        latin_row.append("".join(models.LATIN[mapping[x]] for x in places))
    for at in range(0, len(wheel_row), WORDS_A_ROW):
        wide = [max(len(a), len(b)) for a, b in zip(latin_row[at : at + WORDS_A_ROW], wheel_row[at : at + WORDS_A_ROW])]
        print("    " + " ".join(x.ljust(n) for x, n in zip(latin_row[at : at + WORDS_A_ROW], wide)))
        print("    " + " ".join(x.ljust(n) for x, n in zip(wheel_row[at : at + WORDS_A_ROW], wide)))


def wheel_word(chains: list) -> str:
    """A word nothing read: its first reading in the wheel's units."""
    return "".join(letter for unit in chains[0] for letter in unit[0][0])


def verdict(rows: list[Row], gate: bool) -> str:
    candidates = [r for r in rows if r.candidate]
    if not gate:
        return "verdict: control failed or not told (--gate): the numbers above say nothing yet"
    if not candidates:
        return f"verdict: weak (no program of these {len(rows)} has z >= {HOLDS_Z} with a gain over both nulls; the gate has power only on a favourable draw and none on input any, so this is no no)"
    names = ", ".join(r.program for r in candidates[:5])
    return f"verdict: undecided ({len(candidates)} candidates, first {names}: a candidate must read a second page before it holds)"


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
