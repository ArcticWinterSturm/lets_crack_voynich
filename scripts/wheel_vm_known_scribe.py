"""
Why does the true program of phase C in wheel_vm_known not read back? The same program, the same plain text and the
same drawn settings (wheel_vm_known's seed and draws), written by four scribes: (a) none, (b) 4 % local slips only,
(c) F 0.1 foreign units only, (d) both (wheel_vm_known's); and as the control of the hypothesis the same program
without its marker (count none) under (d).

Hypothesis (wheel_vm_known, 26 Oct): the marker `e turn` (mark free turn e) writes a run of c e at the end of a
word, the reading takes c from that run and turns the beak by c; box.control's scribe puts foreign units before
every unit, also inside the run (and a slip may hit it), so c read is not c written, the beak turns wrong and the
rest of the line is read in a wrong state (a slipped state, the kind the canon says a scribe would not leave).
Measure   per scribe and draw, at the drawn settings: letters back (geo_readback.letters_back) over all words, over
          the words of a line before its first word whose final run of e differs from the clean word's, and after
          it; the share of words whose run differs. The search (wheel_vm_known's: 17 starts x B 68 per line, raw
          score of the true program alone): start found, letters back at the found settings, raw score at the
          drawn settings minus at the found ones (bits; < 0: the score prefers wrong settings).
Draws     (a) one (no randomness), the others DRAWS scribe draws each.
Prediction written before the run (printed first): (a) and (b) read about as the clean writing (0.4), (c) and (d)
          fall; in (c), (d) the words after a changed run read near chance, those before it about as (a); the
          program without its marker reads under (d) about as (a); the start found right in (a), (b) and the
          twin, wrong in (c), (d).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/wheel_vm_known_scribe.py > wheel_vm_known_scribe_run.txt
"""

from __future__ import annotations

import sys
import random
import numpy as np
import wheel_vm as vm
import geo_readback as geo
import wheel_vm_known as known
from box import report
from box import control
from box import sources
from dataclasses import dataclass

PHASE = "C"
DRAWS = 3
SPECS = {
    "a no scribe": control.PlantSpec(phi=0.0, errors=0.0, foreign=0.0),
    "b slips 4 %": control.PlantSpec(phi=0.0, errors=geo.ERR, foreign=0.0),
    "c F 0.1": control.PlantSpec(phi=0.0, errors=0.0, foreign=geo.FOREIGN),
    "d both": control.PlantSpec(phi=0.0, errors=geo.ERR, foreign=geo.FOREIGN),
}
PREDICTION = """prediction (written before the run):
  (a) and (b) read about as the clean writing (~0.4 of the letters), (c) and (d) fall; in (c) and (d) the words
  after a changed run of e read near chance, those before it about as (a); without the marker the program reads
  under (d) about as (a); the start found right in (a), (b) and without the marker, wrong in (c) and (d)."""


def main() -> None:
    page = geo.Page.of_f66r()
    text = next(t for t in sources.corpora.texts("occitan") if t.name == known.TEXT)
    print(sources.banner(*page.provenance, text.source))
    print(PREDICTION, flush=True)

    known.WORLD = geo.World.build()
    world = known.WORLD
    plain = known.known_plain()
    rng = random.Random(known.SEED)
    sizes = dict(zip(vm.PHASES, known.PROGRAMS.values()))
    draws = {phase: known.draw_known(phase, page, plain, SPECS["d both"], rng, sizes[phase]) for phase in vm.PHASES}
    truth = draws[PHASE]
    twin = dict(truth.axes, count="none")
    if vm.dead(twin):
        raise ValueError(f"the program without its marker is dead: {vm.dead(twin)}")

    print(f"\nphase {PHASE} of wheel_vm_known (seed {known.SEED}): " + ", ".join(f"{k} {v}" for k, v in truth.axes.items()))
    print(f"  drawn start {truth.setting.origin}, B per line {' '.join(map(str, truth.setting.beaks))}")
    cases = [(name, truth.axes, spec, 1 if name.startswith("a") else DRAWS) for name, spec in SPECS.items()]
    cases.append(("d both, no marker", twin, SPECS["d both"], DRAWS))
    progress = report.Progress(report.job_name(), total=sum(n for *_, n in cases), part="scribe", unit="draw")
    rows = []
    for k, (name, axes, spec, n) in enumerate(cases):
        clean, taken = known.encrypt(world, page, axes, truth.setting, plain, None, SPECS["a no scribe"], random.Random(0))
        for d in range(n):
            written, _ = known.encrypt(world, page, axes, truth.setting, plain, world.book, spec, random.Random(known.SEED + 100 * k + d))
            rows.append(read_case(name, d, axes, page, written, clean, taken, truth.setting))
            progress.advance(1, name)
    progress.finish()
    print(table(rows))


def read_case(name: str, draw: int, axes: dict, page: geo.Page, written: list, clean: list, taken: list, setting: known.Setting) -> Case:
    """One written text read back at the drawn settings and searched over its starts and B per line."""
    world = known.WORLD
    cipher = page.with_lines(geo.laid_out(written, page))
    shelf = known.MachineShelf(world, world.real)
    machine = shelf.machine(cipher, axes)
    program = machine.assemble(vm.human_program(axes))
    tables = [known.line_table(machine, program, origin) for origin in range(known.ORIGINS)]
    found = max(range(known.ORIGINS), key=lambda o: tables[o].max(1).sum())
    at_drawn = float(sum(tables[setting.origin][n, b] for n, b in enumerate(setting.beaks)))
    read = shelf.read(cipher, axes, setting.origin, setting.beaks)
    read_found = shelf.read(cipher, axes, found, tables[found].argmax(1))
    changed = [final_e_run(w) != final_e_run(c) for w, c in zip(written, clean)]
    before, after = split_at_first_change(page, changed)
    return Case(
        name,
        draw,
        geo.letters_back(read, taken),
        letters_back_of(read, taken, before),
        letters_back_of(read, taken, after),
        sum(changed) / len(changed),
        found,
        found == setting.origin,
        geo.letters_back(read_found, taken),
        at_drawn - float(tables[found].max(1).sum()),
    )


def final_e_run(word: tuple[str, ...]) -> int:
    n = 0
    while n < len(word) and word[-1 - n] == "e":
        n += 1
    return n


def split_at_first_change(page: geo.Page, changed: list[bool]) -> tuple[list[int], list[int]]:
    """The words of every line before its first changed word, and those after it (the changed word in neither)."""
    before, after, at = [], [], 0
    for line in page.lines:
        words = list(range(at, at + len(line)))
        at += len(line)
        first = next((t for t in words if changed[t]), None)
        before += [t for t in words if first is None or t < first]
        after += [t for t in words if first is not None and t > first]
    return before, after


def letters_back_of(read: list, taken: list, words: list[int]) -> float:
    if not words:
        return float("nan")
    return geo.letters_back([read[t] for t in words], [taken[t] for t in words])


def table(rows: list[Case]) -> str:
    head = f"\n{'scribe':20}{'draw':>5}{'back':>8}{'before':>8}{'after':>8}{'runs changed':>14}{'start found':>13}{'back found':>12}{'drawn - found':>15}"
    out = [head, "  back = letters back at the drawn settings (before / after the first changed run of e in its line); found = the search's start and its reading; drawn - found = raw score, bits"]
    for r in rows:
        out.append(f"{r.name:20}{r.draw:>5}{r.back:>8.3f}{r.before:>8.3f}{r.after:>8.3f}{r.changed:>14.3f}{r.start:>13}{r.back_found:>12.3f}{r.margin:>15.1f}")
    out.append("")
    for name in dict.fromkeys(r.name for r in rows):
        sel = [r for r in rows if r.name == name]
        out.append(f"{name:20} mean of {len(sel)}: back {np.mean([r.back for r in sel]):.3f} (before {np.nanmean([r.before for r in sel]):.3f}, after {np.nanmean([r.after for r in sel]):.3f}), runs changed {np.mean([r.changed for r in sel]):.3f}, start found {sum(r.start_right for r in sel)} of {len(sel)}, back found {np.mean([r.back_found for r in sel]):.3f}")
    return "\n".join(out)


@dataclass(frozen=True)
class Case:
    name: str
    draw: int
    back: float
    before: float
    after: float
    changed: float
    start: int
    start_right: bool
    back_found: float
    margin: float


if __name__ == "__main__":
    try:
        main()
    except (ValueError, vm.VmError) as e:
        print(f"ERROR: {e}")
        sys.exit(1)
