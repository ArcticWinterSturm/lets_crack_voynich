"""
VM2's gate: does the profile legacy (an old program as macros of the eight instructions, legacy.py) do exactly what
the first wheel machine (wheel_vm.c) does? Three floors (vm1_rozbor.md, "Jak ověřit, že stará hypotéza dá přes makra
stejné čtení"); the gate is 0 differences, and a difference is fixed in a macro, never in the reference.

Floor 1, tables   for every program and filling of its holes, the transducer of LETTER ((state, letter) -> view,
                  cell, next state) and of WORD ((state, last letter, word's length / last place / last class,
                  marker) -> next state) against the old interpreter's own (oracle_vm1.c: wheel_vm.c included
                  unchanged, compile_letter's and word_map's loops exported); for wave 1 also WORD0 (the column
                  events of every word). Same tables = the same reading under any scorer.
                  wave1: the 216 batches x 4 programs (sense, direction) x 17 starts of the alphabet; WORD0 of every
                  one of the 10368 machines on f66r's events. human: every combination of wheel_vm.HUMAN_AXES
                  with the letter unit (384912, the dead ones too; the unit changes the page's spans, never a
                  table: the verbose twin has the same tables) x 17 starts; 1|2|3|4 x D2 in D2_SAMPLE.
Floor 2, forward  Latin -> cipher on f66r: every wave 1 machine (the plant text's letters in the manuscript's
                  lengths and in plain words; verbose: a letter a word) and every live program of the bounded space
                  at a drawn setting (start, B per line, D2, markers), the units of every word and the letters it
                  took the same, or the same refusal (code, word, letter).
Floor 3, decode   the reading back: letters of every word and the state before and after it the same, the value of
                  every word's best end within 1e-9 (relative; the oracle's copy of vm_decode hands it out, the old
                  decode throws it away; every 25th program the copy is checked against wheel_vm's own decode);
                  on f66r every wave 1 machine and every live program at a drawn setting, and on the plants of
                  wheel_vm_known (its seed, three phases, the true program's space) at the drawn settings.
Prediction: 0 differences on every floor (written before the first full run, after one probe program agreed).

Run from data/ (the wheel_vm build must be current; gcc on the host builds the oracle), floor 1 in two parts:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/vm2/gate.py tables --part 0/2 --workers 12 > results/2026-11-01_vm2_gate/vm2_gate_tables_0_run.txt
"""

from __future__ import annotations

import sys
import time
import ctypes
import random
import argparse
import tempfile
import itertools
import subprocess
from pathlib import Path
from dataclasses import field
from functools import partial
from collections import Counter
from dataclasses import dataclass
from concurrent.futures import as_completed
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import wheel_vm as vm
from vm2 import asm
from vm2 import core
from box import report
from vm2 import legacy
from vm2 import macros
from box import control
from box.wheel import readback
from box.plaintext import latin17

HERE = Path(__file__).resolve().parent
ORACLE = HERE / "oracle_vm1.c"
D2_SAMPLE = (0, 5, 34, 67)
NPOS = 68
NC = 17
SEED = 1101
SHOW = 5
TOL = 1e-9
CHECK_EVERY = 25
FORCE_KEEP = -9999
OLD_MAXS = 1088

W: Worker | None = None


def main() -> None:
    args = parse_args()
    floors = ("tables", "forward", "decode") if args.floor == "all" else (args.floor,)
    print(__doc__.split("\n")[1])
    print(
        f"core build {core.native.variant()}; old interpreter {vm.lib().name}; workers {args.workers}; seed {SEED}",
        flush=True,
    )
    bad = 0
    with tempfile.TemporaryDirectory() as tmp:
        oracle = build_oracle(Path(tmp))
        with ProcessPoolExecutor(args.workers, initializer=start_worker, initargs=(str(oracle),)) as pool:
            for floor in floors:
                tasks = plan(floor, args)
                part, parts = (int(x) for x in args.part.split("/"))
                tally = run_floor(pool, floor, tasks[part::parts])
                if parts > 1:
                    print(
                        f"\npart {part} of {parts} (every {parts}-th task from the {part}-th, {len(tasks[part::parts])} of {len(tasks)})"
                    )
                print(tally.report(), flush=True)
                bad += tally.differences
    print(f"\ngate: {'PASSED, 0 differences' if not bad else f'FAILED, {bad} differences'}")
    if bad:
        raise ValueError(f"{bad} differences")


def run_floor(pool: ProcessPoolExecutor, floor: str, tasks: list[Task]) -> Tally:
    """One floor's tasks on the pool, in the order they finish; progress through box.report and a line to stderr."""
    started = time.time()
    total = Tally(floor)
    progress = report.Progress(report.job_name(), total=len(tasks), part=f"gate_{floor}", unit="task")
    pending = [pool.submit(run_task, task) for task in tasks]
    for k, done in enumerate(as_completed(pending)):
        total.merge(done.result())
        progress.advance(1, floor)
        if (k + 1) % max(1, len(tasks) // 20) == 0:
            print(
                f"  {floor}: {k + 1}/{len(tasks)} tasks, {time.time() - started:.0f} s, {total.differences} differences",
                file=sys.stderr,
                flush=True,
            )
    progress.finish()
    total.wall = time.time() - started
    return total


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("floor", choices=("all", "tables", "forward", "decode"))
    p.add_argument("--workers", type=int, default=12)
    p.add_argument("--only", choices=("wave1", "human", "plants"), default=None, help="one family of programs")
    p.add_argument("--limit", type=int, default=0, help="the first N programs of every family (0: all)")
    p.add_argument("--stride", type=int, default=1, help="every k-th program of the bounded space")
    p.add_argument(
        "--part", default="0/1", help="i/n: every n-th task from the i-th (a floor split into runs of its own)"
    )
    return p.parse_args()


def build_oracle(tmp: Path) -> Path:
    out = tmp / "oracle_vm1.so"
    subprocess.run(
        [
            "gcc",
            "-std=gnu11",
            "-O2",
            "-fPIC",
            "-shared",
            "-ffp-contract=off",
            "-fno-builtin",
            "-o",
            str(out),
            str(ORACLE),
        ],
        check=True,
    )
    return out


@dataclass
class Tally:
    floor: str
    programs: int = 0
    units: int = 0
    differences: int = 0
    kinds: Counter = field(default_factory=Counter)
    examples: list[str] = field(default_factory=list)
    refused: int = 0
    seconds: Counter = field(default_factory=Counter)
    words: int = 0
    wall: float = 0.0

    def diff(self, kind: str, what: str) -> None:
        self.differences += 1
        self.kinds[kind] += 1
        if len(self.examples) < SHOW:
            self.examples.append(f"{kind}: {what}")

    def merge(self, other: Tally) -> None:
        self.programs += other.programs
        self.units += other.units
        self.differences += other.differences
        self.kinds.update(other.kinds)
        self.refused += other.refused
        self.seconds.update(other.seconds)
        self.words += other.words
        for e in other.examples:
            if len(self.examples) < SHOW:
                self.examples.append(e)

    def report(self) -> str:
        unit = {"tables": "table entries", "forward": "words written", "decode": "words read back"}[self.floor]
        out = [
            f"\nfloor {self.floor}: {self.programs} programs, {self.units} {unit} compared, {self.differences} differences ({self.wall:.0f} s)"
        ]
        if self.refused:
            out.append(f"  refused by both (old error, VM2 compile error or Unwritable in both): {self.refused}")
        if self.kinds:
            out.append("  by kind: " + ", ".join(f"{k} {v}" for k, v in self.kinds.most_common()))
        out += [f"  {e}" for e in self.examples]
        if self.words and self.seconds:
            for side in ("old", "vm2"):
                if self.seconds[side]:
                    out.append(f"  {side}: {self.words / self.seconds[side]:.0f} words/s in the native call (one core)")
        return "\n".join(out)


@dataclass(frozen=True)
class Task:
    floor: str
    family: str
    unit: str
    piece: str
    shape: str
    items: tuple


def plan(floor: str, args: argparse.Namespace) -> list[Task]:
    tasks = []
    families = (args.only,) if args.only else ("wave1", "human", "plants")
    if "wave1" in families:
        for b, batch in enumerate(readback.BATCHES[: args.limit or None]):
            groups = sorted({(m.sense, m.direction) for m in readback.MEMBERS})
            tasks.append(
                Task(floor, "wave1", batch.unit, batch.piece, batch.shape, tuple((b, s, d) for s, d in groups))
            )
    if "human" in families:
        by_views: dict[tuple, list] = {}
        live_only = floor != "tables"
        for k, axes in enumerate(vm.human_space()):
            if k % args.stride:
                continue
            if live_only and vm.dead(axes):
                continue
            if floor == "tables" and axes["unit"] == "verbose":
                continue
            by_views.setdefault((axes["unit"], axes["piece"], axes["shape"]), []).append(k)
        for (unit, piece, shape), ks in by_views.items():
            ks = ks[: args.limit] if args.limit else ks
            size = 400 if floor == "tables" else 150
            for at in range(0, len(ks), size):
                tasks.append(Task(floor, "human", unit, piece, shape, tuple(ks[at : at + size])))
    if "plants" in families and floor == "decode":
        for phase in vm.PHASES:
            tasks.append(Task(floor, "plants", "letter", "", "", (phase,)))
    return tasks


class Worker:
    """One process: the world of wave 1, f66r, the old Machines and VM2 worlds per view set, the oracle."""

    def __init__(self, oracle: str, world: readback.World | None = None) -> None:
        self.world = world or readback.World.build()
        self.page = readback.Page.of_f66r()
        self.machines: dict[tuple, tuple[vm.Machine, core.World]] = {}
        self.human = list(vm.human_space())
        self.lib = ctypes.CDLL(oracle)
        ctx, keys, work = ctypes.POINTER(vm.Ctx), ctypes.POINTER(vm.Keys), ctypes.POINTER(vm.Work)
        i32p = vm.i32p
        self.lib.o_letter.restype = ctypes.c_int32
        self.lib.o_letter.argtypes = [ctx, i32p, keys, i32p, i32p, i32p, i32p, i32p]
        self.lib.o_word.restype = ctypes.c_int32
        self.lib.o_word.argtypes = [
            ctx,
            i32p,
            keys,
            i32p,
            i32p,
            ctypes.c_int32,
            ctypes.c_int32,
            ctypes.c_int32,
            ctypes.c_int32,
            ctypes.c_int32,
            ctypes.c_int32,
            i32p,
        ]
        self.lib.o_decode.restype = ctypes.c_int32
        self.lib.o_decode.argtypes = [ctx, i32p, keys, i32p, ctypes.c_int32, i32p, i32p, i32p, vm.f64p, work]

    def machine(
        self, page: readback.Page, unit: str, views: list[str], table: readback.WheelTable | None = None
    ) -> tuple[vm.Machine, core.World]:
        key = (id(page), unit, tuple(views), id(table))
        if key not in self.machines:
            m = vm.Machine(self.world, page, table or self.world.real, unit, views)
            self.machines[key] = (m, legacy.world_of(m))
        return self.machines[key]


def start_worker(oracle: str) -> None:
    global W
    W = Worker(oracle)


def run_task(task: Task) -> Tally:
    tally = Tally(task.floor)
    if task.family == "plants":
        plants(task, tally)
    elif task.floor == "tables":
        (tables_wave1 if task.family == "wave1" else tables_human)(task, tally)
    elif task.floor == "forward":
        (forward_wave1 if task.family == "wave1" else forward_human)(task, tally)
    else:
        (decode_wave1 if task.family == "wave1" else decode_human)(task, tally)
    return tally


# ---- floor 1: tables ----


def force_vector(origin: int | None) -> np.ndarray:
    force = np.full(12, FORCE_KEEP, dtype=np.int32)
    if origin is not None:
        force[3] = origin
    return force


def old_letter(
    m: vm.Machine, image: np.ndarray, keys: vm.KeyArrays, force: np.ndarray
) -> tuple[int, np.ndarray, np.ndarray, np.ndarray]:
    view, cell, nx = (np.zeros(OLD_MAXS * NC, dtype=np.int32) for _ in range(3))
    search = np.zeros(vm.NSLOT, dtype=np.int32)
    S = W.lib.o_letter(
        ctypes.byref(m.ctx),
        vm.ptr(image),
        ctypes.byref(keys.s),
        vm.ptr(search),
        vm.ptr(force),
        vm.ptr(view),
        vm.ptr(cell),
        vm.ptr(nx),
    )
    return S, view, cell, nx


def old_word(
    m: vm.Machine,
    image: np.ndarray,
    keys: vm.KeyArrays,
    force: np.ndarray,
    block: int,
    t: int,
    nw: int,
    cl: int,
    cc: int,
    mk: int,
) -> tuple[int, np.ndarray]:
    nxt = np.zeros(OLD_MAXS * NC, dtype=np.int32)
    search = np.zeros(vm.NSLOT, dtype=np.int32)
    S = W.lib.o_word(
        ctypes.byref(m.ctx),
        vm.ptr(image),
        ctypes.byref(keys.s),
        vm.ptr(search),
        vm.ptr(force),
        block,
        t,
        nw,
        cl,
        cc,
        mk,
        vm.ptr(nxt),
    )
    return S, nxt


def compare_letter(
    run: legacy.Run, keys: vm.KeyArrays, origin: int, force: np.ndarray, tally: Tally, label: str
) -> None:
    m = run.old
    S, view, cell, nx = old_letter(m, run.image, keys, force)
    if S < 0:
        tally.diff("old refuses, VM2 compiles", f"{label}: o_letter {S}")
        return
    holes = legacy.resolve_holes(
        run.image, run.compiled.holes, 1, keys.page_in, None, np.zeros(vm.NSLOT, dtype=np.int32)
    )[0]
    if "ORIGIN" in run.compiled.holes and int(holes[run.compiled.holes.index("ORIGIN")]) != origin:
        raise ValueError(f"{label}: ORIGIN hole {holes} is not the start {origin}")
    table = run.vm.tables[run.vm.table("letter", holes)]
    base = S * origin if "ORIGIN" in run.compiled.states else 0
    mine = table[base * NC : (base + S) * NC]
    n = S * NC
    dead = mine["next"] == core.DEAD
    nxt = np.where(dead, -1, mine["next"].astype(np.int64))
    if "ORIGIN" in run.compiled.states:
        moved = (~dead) & (nxt // S != origin)
        if moved.any():
            tally.diff("letter changes ORIGIN", f"{label}")
        nxt = np.where(dead, -1, nxt % S)
    old_dead = nx[:n] < 0
    differ = (old_dead != dead) | (~dead & ((nxt != nx[:n]) | (mine["view"] != view[:n]) | (mine["cell"] != cell[:n])))
    tally.units += n
    if differ.any():
        at = int(np.flatnonzero(differ)[0])
        tally.diff(
            "letter table",
            f"{label}: {int(differ.sum())} entries, first (s {at // NC}, l {at % NC}): old view {view[at]} cell {cell[at]} next {nx[at]}, vm2 view {mine['view'][at]} cell {mine['cell'][at]} next {nxt[at]}",
        )


def word_domain(image: np.ndarray) -> tuple[list[int], list[int], list[int], list[int]]:
    rows = legacy.blocks(image)["word"]
    steps = {vm.STEPS[a] for op, a, b, v in rows if vm.OPS[op] == "step"}
    marks = any(vm.OPS[op] == "mark" for op, *_ in rows)
    nws = list(range(vm.lib().vm_sizes(3) + 1)) if "length" in steps else [0]
    cls = list(range(NC)) if "cipherlast" in steps else [0]
    ccs = [0, 1] if "cipherclass" in steps else [0]
    mks = [0, 1, 2, 3] if marks else [0]
    return nws, cls, ccs, mks


def compare_word(run: legacy.Run, keys: vm.KeyArrays, origin: int, force: np.ndarray, tally: Tally, label: str) -> None:
    if run.compiled.empty("word"):
        return
    holes = legacy.resolve_holes(
        run.image, run.compiled.holes, 1, keys.page_in, None, np.zeros(vm.NSLOT, dtype=np.int32)
    )[0]
    markkind = legacy.header(run.image, "markkind")[0]
    mark_unit = run.old._mark_unit
    for nw, cl, cc, mk in itertools.product(*word_domain(run.image)):
        S, old = old_word(run.old, run.image, keys, force, 4, 0, nw, cl, cc, mk)
        if S < 0:
            tally.diff("old refuses, VM2 compiles", f"{label}: o_word {S}")
            return
        table = run.vm.tables[run.vm.table("word", holes, (nw, cl, cc))]
        nch = run.compiled.nch("word")
        expect = () if mk == 0 else ((int(mark_unit[0]),) * mk if markkind == 1 else (int(mark_unit[mk]),))
        base = S * origin if "ORIGIN" in run.compiled.states else 0
        mine = np.full(S * NC, -1, dtype=np.int64)
        entries = table.reshape(-1, nch)[base * NC : (base + S) * NC]
        for ch in range(nch - 1, -1, -1):
            e = entries[:, ch]
            ok = (e["next"] >= 0) & (e["nput"] == len(expect))
            for q, unit in enumerate(expect):
                ok &= e["put"][:, q] == unit
            mine = np.where(ok, e["next"], mine)
        if "ORIGIN" in run.compiled.states:
            mine = np.where(mine < 0, -1, mine % S)
        tally.units += S * NC
        differ = mine != old[: S * NC]
        if differ.any():
            at = int(np.flatnonzero(differ)[0])
            tally.diff(
                "word table",
                f"{label} nw {nw} cl {cl} cc {cc} mk {mk}: {int(differ.sum())} entries, first (s {at // NC}, l {at % NC}): old {old[at]}, vm2 {mine[at]}",
            )


def compare_word0(run: legacy.Run, keys: vm.KeyArrays, tally: Tally, label: str) -> None:
    if run.compiled.empty("word0"):
        return
    holes = legacy.resolve_holes(
        run.image, run.compiled.holes, 1, keys.page_in, None, np.zeros(vm.NSLOT, dtype=np.int32)
    )[0]
    seen = set()
    for t in range(len(keys.reset)):
        triple = (int(keys.reset[t]), int(keys.turn[t]), int(keys.origin[t]))
        if triple in seen:
            continue
        seen.add(triple)
        for origin in (0, 16):
            S, old = old_word(run.old, run.image, keys, force_vector(origin), 2, t, 0, 0, 0, 0)
            table = run.vm.tables[run.vm.table("word0", holes, triple)]
            mine = table[S * origin * NC : S * (origin + 1) * NC]["next"].astype(np.int64)
            tally.units += S * NC
            differ = mine != old[: S * NC]
            if differ.any():
                at = int(np.flatnonzero(differ)[0])
                tally.diff(
                    "word0 table",
                    f"{label} word {t} events {triple}: {int(differ.sum())} entries, first (s {at // NC}, l {at % NC}): old {old[at]}, vm2 {mine[at]}",
                )


def translated(m: vm.Machine, world: core.World, text: str, tally: Tally, label: str) -> legacy.Run | None:
    try:
        return legacy.Run(m, text, world)
    except (asm.AsmError, core.VmError) as e:
        tally.diff("VM2 refuses", f"{label}: {e}")
        return None


def tables_wave1(task: Task, tally: Tally) -> None:
    m, world = W.machine(W.page, task.unit, vm.wave1_views())
    for b, sense, direction in task.items:
        batch = readback.BATCHES[b]
        members = [x for x in readback.MEMBERS if (x.sense, x.direction) == (sense, direction)]
        text = vm.wave1_program(readback.Machine(batch, members[0]))
        label = f"wave1 {batch} sense {sense:+d} direction {direction:+d}"
        run = translated(m, world, text, tally, label)
        if run is None:
            continue
        tally.programs += len(members)
        keys = m.keys(W.page.events(W.world.real, members[0]))
        for origin in range(NC):
            compare_letter(run, keys, origin, force_vector(origin), tally, f"{label} origin {origin}")
            compare_word(run, keys, origin, force_vector(origin), tally, f"{label} origin {origin}")
        for member in members:
            compare_word0(run, m.keys(W.page.events(W.world.real, member)), tally, f"{label} {member}")


def tables_human(task: Task, tally: Tally) -> None:
    m, world = W.machine(W.page, task.unit, vm.human_views(task.piece, task.shape))
    for k in task.items:
        axes = W.human[k]
        label = f"human #{k} " + ",".join(str(v) for v in axes.values())
        text = vm.human_program(axes)
        image = m.assemble(text)
        try:
            run = legacy.Run(m, text, world)
        except (asm.AsmError, core.VmError) as e:
            S, *_ = old_letter(m, image, m.keys(page_in=[0, 0, 0, 0]), force_vector(None))
            if S < 0:
                tally.refused += 1
            else:
                tally.diff("VM2 refuses", f"{label}: {e}")
            continue
        tally.programs += 1
        d2s = D2_SAMPLE if axes["discs"] == "1|2|3|4" else (0,)
        for origin in range(NC):
            for d2 in d2s:
                keys = m.keys(page_in=[origin, d2, 0, 0])
                compare_letter(run, keys, origin, force_vector(None), tally, f"{label} origin {origin} D2 {d2}")
            compare_word(
                run, m.keys(page_in=[origin, 0, 0, 0]), origin, force_vector(None), tally, f"{label} origin {origin}"
            )


# ---- floor 2: forward ----


def same_forward(write_old, write_new, tally: Tally, label: str) -> None:
    try:
        old = write_old()
    except vm.Unwritable as e:
        old = ("unwritable", e.code, e.word, e.letter)
    try:
        new = write_new()
    except core.Unwritable as e:
        new = ("unwritable", e.code, e.word, e.letter)
    except core.VmError as e:
        tally.diff("vm2 forward error", f"{label}: {e}")
        return
    if isinstance(old, tuple) and old and old[0] == "unwritable":
        if old == new:
            tally.refused += 1
        else:
            tally.diff(
                "forward refusal",
                f"{label}: old {old}, vm2 {new if isinstance(new, tuple) and new[0] == 'unwritable' else 'writes'}",
            )
        return
    if isinstance(new, tuple) and new and new[0] == "unwritable":
        tally.diff("forward refusal", f"{label}: old writes, vm2 {new}")
        return
    old_words, old_taken = old
    new_words, new_taken = new
    tally.units += len(old_words)
    if old_words != new_words or old_taken != new_taken:
        at = next((k for k, (a, b) in enumerate(zip(old_words, new_words)) if a != b), None)
        tally.diff(
            "forward",
            f"{label}: word {at}: old {old_words[at] if at is not None else ''} vm2 {new_words[at] if at is not None else ''}; taken same {old_taken == new_taken}",
        )


def forward_wave1(task: Task, tally: Tally) -> None:
    m, world = W.machine(W.page, task.unit, vm.wave1_views())
    plain = list(W.world.lm.letters_of(latin17.PLANT_TEXT, 8 * W.page.size))
    lengths = [len(readback.Page.canonical(w)) for w in W.page.words]
    words = W.world.lm.words_of(latin17.PLANT_TEXT, 60)
    stream = [x for w in words for x in w]
    ends = list(itertools.accumulate(len(w) for w in words))
    for b, sense, direction in task.items:
        batch = readback.BATCHES[b]
        for member in (x for x in readback.MEMBERS if (x.sense, x.direction) == (sense, direction)):
            text = vm.wave1_program(readback.Machine(batch, member))
            label = f"wave1 {batch} {member}"
            run = translated(m, world, text, tally, label)
            if run is None:
                continue
            tally.programs += 1
            image = run.image
            keys = m.keys(W.page.events(W.world.real, member))
            if batch.unit == "letter":
                same_forward(
                    partial(m.forward, image, keys, plain, lengths=lengths),
                    partial(run.forward, keys, plain, lengths=lengths),
                    tally,
                    label + " lengths",
                )
                same_forward(
                    partial(m.forward, image, keys, stream, word_end=ends),
                    partial(run.forward, keys, stream, word_end=ends),
                    tally,
                    label + " words",
                )
            else:
                single = plain[: W.page.size]
                ends1 = list(range(1, W.page.size + 1))
                same_forward(
                    partial(m.forward, image, keys, single, word_end=ends1),
                    partial(run.forward, keys, single, word_end=ends1),
                    tally,
                    label + " verbose",
                )


def drawn(k: int, n_lines: int, n_words: int) -> tuple[list[int], np.ndarray, list[int]]:
    rng = random.Random(SEED * 1_000_003 + k)
    page_in = [rng.randrange(NC), rng.randrange(NPOS), 0, 0]
    setting = np.array([[rng.randrange(NPOS), 0, 0, 0] for _ in range(n_lines)], dtype=np.int32)
    marks = [rng.randrange(1, 4) for _ in range(n_words)]
    return page_in, setting, marks


def forward_human(task: Task, tally: Tally) -> None:
    m, world = W.machine(W.page, task.unit, vm.human_views(task.piece, task.shape))
    plain = list(W.world.lm.letters_of(latin17.PLANT_TEXT, 8 * W.page.size))
    lengths = [len(readback.Page.canonical(w)) for w in W.page.words]
    for k in task.items:
        axes = W.human[k]
        label = f"human #{k} " + ",".join(str(v) for v in axes.values())
        text = vm.human_program(axes)
        run = translated(m, world, text, tally, label)
        if run is None:
            continue
        tally.programs += 1
        page_in, setting, marks = drawn(k, len(W.page.lines), W.page.size)
        keys = m.keys(page_in=page_in)
        image = run.image
        same_forward(
            partial(m.forward, image, keys, plain, lengths=lengths, setting=setting, per_line=True, marks=marks),
            partial(run.forward, keys, plain, lengths=lengths, setting=setting, per_line=True, marks=marks),
            tally,
            label,
        )


# ---- floor 3: decode ----


def old_decode(
    m: vm.Machine, image: np.ndarray, keys: vm.KeyArrays, setting: np.ndarray, per_line: bool
) -> tuple[list, np.ndarray, np.ndarray, float]:
    n = m.page.size
    maxlen = vm.lib().vm_sizes(3)
    letters = np.zeros(n * maxlen, dtype=np.int32)
    count = np.zeros(n, dtype=np.int32)
    state = np.zeros(2 * n, dtype=np.int32)
    top = np.zeros(n, dtype=np.float64)
    setting = np.ascontiguousarray(setting, dtype=np.int32).reshape(-1)
    started = time.perf_counter()
    code = W.lib.o_decode(
        ctypes.byref(m.ctx),
        vm.ptr(image),
        ctypes.byref(keys.s),
        vm.ptr(setting),
        int(per_line),
        vm.ptr(letters),
        vm.ptr(count),
        vm.ptr(state),
        vm.ptr(top, vm.f64p),
        ctypes.byref(m.work.s),
    )
    seconds = time.perf_counter() - started
    if code:
        raise vm.VmError(f"o_decode: {code}")
    out = [
        None if count[t] < 0 else tuple(int(x) for x in letters[t * maxlen : t * maxlen + count[t]]) for t in range(n)
    ]
    return out, state.reshape(-1, 2), top, seconds


def same_decode(
    run: legacy.Run, keys: vm.KeyArrays, setting: np.ndarray, per_line: bool, tally: Tally, label: str, check: bool
) -> None:
    m = run.old
    try:
        old_l, old_s, old_top, old_sec = old_decode(m, run.image, keys, setting, per_line)
    except vm.VmError as e:
        tally.diff("old decode refuses", f"{label}: {e}")
        return
    if check:
        real_l, real_s = m.decode(run.image, keys, setting, per_line)
        if real_l != old_l or not (real_s == old_s).all():
            tally.diff("oracle copy differs from wheel_vm's decode", label)
    try:
        new_l, new_s, got = run.decode(keys, setting, per_line)
    except core.VmError as e:
        tally.diff("vm2 decode error", f"{label}: {e}")
        return
    tally.units += len(old_l)
    tally.words += len(old_l)
    tally.seconds["old"] += old_sec
    tally.seconds["vm2"] += got.seconds
    bad_l = [t for t, (a, b) in enumerate(zip(old_l, new_l)) if a != b]
    bad_s = np.flatnonzero((old_s != new_s).any(1)).tolist()
    scale = np.maximum(1.0, np.abs(old_top))
    finite = np.isfinite(old_top) | np.isfinite(got.top)
    bad_v = np.flatnonzero(finite & ~(np.abs(np.nan_to_num(old_top - got.top, nan=np.inf)) <= TOL * scale)).tolist()
    for kind, bad in (("decode letters", bad_l), ("decode states", bad_s), ("decode value", bad_v)):
        if bad:
            t = bad[0]
            tally.diff(
                kind,
                f"{label}: {len(bad)} words, first {t}: old {old_l[t]} {old_s[t].tolist()} {old_top[t]!r}, vm2 {new_l[t]} {new_s[t].tolist()} {got.top[t]!r}",
            )


def decode_wave1(task: Task, tally: Tally) -> None:
    m, world = W.machine(W.page, task.unit, vm.wave1_views())
    n = 0
    for b, sense, direction in task.items:
        batch = readback.BATCHES[b]
        for member in (x for x in readback.MEMBERS if (x.sense, x.direction) == (sense, direction)):
            text = vm.wave1_program(readback.Machine(batch, member))
            label = f"wave1 {batch} {member}"
            run = translated(m, world, text, tally, label)
            if run is None:
                continue
            tally.programs += 1
            keys = m.keys(W.page.events(W.world.real, member))
            same_decode(run, keys, np.zeros(vm.NSLOT, dtype=np.int32), False, tally, label, n % CHECK_EVERY == 0)
            n += 1


def decode_human(task: Task, tally: Tally) -> None:
    m, world = W.machine(W.page, task.unit, vm.human_views(task.piece, task.shape))
    for n, k in enumerate(task.items):
        axes = W.human[k]
        label = f"human #{k} " + ",".join(str(v) for v in axes.values())
        run = translated(m, world, vm.human_program(axes), tally, label)
        if run is None:
            continue
        tally.programs += 1
        page_in, setting, _ = drawn(k, len(W.page.lines), W.page.size)
        same_decode(run, m.keys(page_in=page_in), setting, True, tally, label, n % CHECK_EVERY == 0)


def plants(task: Task, tally: Tally) -> None:
    """wheel_vm_known's plants (its seed, its draws in its order) read back by the programs of the phase's space."""
    import wheel_vm_known as known

    known.WORLD = W.world
    run_box = control.Control("wheel_vm_known", known.RULE, known.measure, seed=known.SEED, script=known.__file__)
    spec = control.PlantSpec(phi=0.0, errors=readback.ERR, foreign=readback.FOREIGN)
    plain = known.known_plain()
    drawn_known = {
        phase: known.draw_known(phase, W.page, plain, spec, run_box.rng, n) for phase, n in known.PROGRAMS.items()
    }
    phase = task.items[0]
    k = drawn_known[phase]
    for kind in ("known", "random words"):
        page = k.texts[kind]
        for n, axes in enumerate(k.programs):
            m, world = W.machine(page, "letter", vm.human_views(axes["piece"], axes["shape"]))
            label = f"plant {phase} {kind} program {n} " + ",".join(str(v) for v in axes.values())
            run = translated(m, world, vm.human_program(axes), tally, label)
            if run is None:
                continue
            tally.programs += 1
            setting = k.setting.lines()
            same_decode(
                run, m.keys(page_in=[k.setting.origin, 0, 0, 0]), setting, True, tally, label, n % CHECK_EVERY == 0
            )


if __name__ == "__main__":
    try:
        main()
    except (ValueError, macros.Unsupported) as e:
        print(f"ERROR: {e}")
        sys.exit(1)
