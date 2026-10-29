"""
How fast the wheel machine's interpreter (wheel_vm) runs RemoteFox's bounded space, and what the sieve and floor 1
cost in core-hours.

Question  how many programs a second one x86 core writes (step a: Latin -> cipher, 10 000 letters, for the sieve)
          and reads back (step b: cipher -> classes, the line's setting B searched over the 68 beak positions, the
          alphabet's start given), on f66r and on the longest page of hand 2; how many programs the bounded space
          has per phase (A: one setting a line, no step; B: + turning along the ring by one place or a quarter, per
          letter or per word; C: + aligning the beak with the last letter); what the sieve and floor 1 cost.
Measure   the wall time of the vm_forward / vm_score call alone (Machine.last_native), median over a random sample
          of the live programs of every phase (two pieces x shapes: after / thread and whole / ruler), per program
          and per word x setting.
Space     wheel_vm.HUMAN_AXES (RemoteFox's bounds, 26 Oct, and Fable's table, section 8 of the design): every
          combination, minus the dead ones (wheel_vm.dead); a machine = a program x one of 17 starts of the
          alphabet (ORIGIN, a page register); 1|2|3|4 also searches D2 (68) on the page.
Cost      sieve = machines x the time to write 10 000 letters; floor 1 = the survivors (Fable's 0.3 to 1 % of the
          sieve, not measured) x the search of B (68 a line) on one long page; floor 2 = the best 1 000 over the
          whole hand (46 pages, 10 711 words) with 3 families x 20 nulls; the full search without the sieve beside.
Not here  the sieve's conditions, plants and nulls (the controller's next step); nothing is read for a verdict.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/wheel_vm_bench.py > wheel_vm_bench_run.txt
"""

from __future__ import annotations

import sys
import random
import argparse
import platform
from collections import Counter

import numpy as np

import wheel_vm as vm
from box.plaintext import latin17
from box.wheel import readback
from box import report
from box import sources

SAMPLE = 16
COMBOS = (("after", "thread"), ("whole", "ruler"))
LETTERS = 10_000
SETTINGS_B = 68
ORIGINS = 17
D2 = 68
SIEVE_PASS = (0.003, 0.01)
FLOOR2_TOP = 1000
FLOOR2_NULLS = 60
HAND2_WORDS = 10_711
SEED = 2610


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--sample", type=int, default=SAMPLE, help="programs a phase and page")
    args = p.parse_args()
    f66r = readback.Page.of_f66r()
    hand2_name, hand2 = longest_page("2")
    print(sources.banner(*f66r.provenance))
    world = readback.World.build()
    print(f"interpreter build {vm.lib().name} on {platform.machine()}, one core; pages: f66r {f66r.size} words in {len(f66r.lines)} lines (his reading), {hand2_name} {hand2.size} words in {len(hand2.lines)} lines (hand 2, the longest)")
    print(space_report())

    rng = random.Random(SEED)
    live = [a for a in vm.human_space() if not vm.dead(a) and (a["piece"], a["shape"]) in COMBOS]
    by_phase = {phase: [a for a in live if vm.phase_of(a["step"]) == phase] for phase in vm.PHASES}
    samples = {phase: rng.sample(programs, min(args.sample, len(programs))) for phase, programs in by_phase.items()}
    pages = {"f66r": f66r, hand2_name: hand2}
    progress = report.Progress(report.job_name(), total=len(pages) * sum(len(s) for s in samples.values()), part="bench", unit="prog")
    plain, ends = latin(world)
    rows = []
    for page_name, page in pages.items():
        machines = {(u, piece, shape): vm.Machine(world, page, world.real, u, vm.human_views(piece, shape)) for u in ("letter", "verbose") for piece, shape in COMBOS}
        for phase, sample in samples.items():
            for a in sample:
                m = machines[(a["unit"], a["piece"], a["shape"])]
                program = m.assemble(vm.human_program(a))
                keys = m.keys(page_in=[rng.randrange(ORIGINS), rng.randrange(D2), 0, 0])
                settings = np.array([[b, 0, 0, 0] for b in range(SETTINGS_B)], dtype=np.int32)
                m.score(program, keys, settings, mode=2)
                read = m.last_native
                if a["unit"] == "letter":
                    m.forward(program, keys, plain, word_end=ends, marks=[1 + k % 3 for k in range(len(ends))])
                else:
                    m.forward(program, keys, plain, word_end=list(range(1, len(plain) + 1)), marks=[1 + k % 3 for k in range(len(plain))])
                write = m.last_native
                rows.append({"page": page_name, "phase": phase, "read": read, "per": read / (SETTINGS_B * page.size) * 1e6, "write": write, "states": states(a), "unit": a["unit"]})
                progress.advance(1, f"{page_name} phase {phase}")
    progress.finish()
    print(speed_report(rows, pages))
    print(cost_report(rows, pages))


def longest_page(hand: str) -> tuple[str, readback.Page]:
    """The longest page of a hand in his reading where there is one, as a geo_readback.Page (no column of signs)."""
    best = max(sources.pages(hands=hand), key=lambda p: len(p.words()))
    lines = [[frozenset(word.readings()) for word in line] for line in best.lines() if line]
    return best.name, readback.Page(lines, list(range(len(lines))), ["o"] * len(lines), [[k] for k in range(len(lines))])


def latin(world: readback.World) -> tuple[list[int], list[int]]:
    """LETTERS letters of held-out Latin and the ends of its words."""
    words = world.lm.words_of(latin17.PLANT_TEXT, LETTERS)
    plain, ends = [], []
    for w in words:
        plain += list(w)
        ends.append(len(plain))
        if len(plain) >= LETTERS:
            break
    return plain, ends


def states(a: dict) -> int:
    """The hidden states of the reading back: 68 beak positions x the ring register x the graph's node."""
    n = 68
    if a["output"] == "graph" or a["count"] == "i ring":
        n *= 3
    if a["output"] == "graph" or a["quarters"] != "none":
        n *= 4
    return n


def space_report() -> str:
    total, live, why, phases = 0, 0, Counter(), Counter()
    own = Counter()
    for a in vm.human_space():
        total += 1
        reason = vm.dead(a)
        if reason:
            why[reason] += 1
            continue
        live += 1
        phases[vm.phase_of(a["step"])] += 1
        own[vm.phase_of(a["step"])] += a["discs"] == "1|2|3|4"
    out = ["", "RemoteFox's bounded space (wheel_vm.HUMAN_AXES): " + " x ".join(f"{k} {len(v)}" for k, v in vm.HUMAN_AXES.items()) + f" = {total:,} combinations"]
    out += [f"  dead: {n:,}  {reason}" for reason, n in why.most_common()]
    out.append(f"  live programs: {live:,} (phase A {phases['A']:,}, B {phases['B']:,}, C {phases['C']:,}); machines = programs x {ORIGINS} starts of the alphabet = {live * ORIGINS:,}")
    out.append(f"  of them 1|2|3|4 (ring 3 on its own disc, D2 searched on the page too): A {own['A']:,}, B {own['B']:,}, C {own['C']:,}")
    return "\n".join(out)


def speed_report(rows: list[dict], pages: dict) -> str:
    out = ["", f"speed, one x86 core, median over {len(rows) // (len(pages) * 3)} programs a phase and page (min .. max):"]
    for page_name, page in pages.items():
        for phase in vm.PHASES:
            sel = [r for r in rows if r["page"] == page_name and r["phase"] == phase]
            per = [r["per"] for r in sel]
            read = [r["read"] for r in sel]
            write = [r["write"] for r in sel]
            out.append(f"  {page_name:6s} phase {phase}: read back {np.median(per):5.1f} us a word x setting ({min(per):.1f} .. {max(per):.1f}); "
                       f"{1 / np.median(read):6.2f} programs/s with B searched per line (68 settings), {1 / np.median(read) * SETTINGS_B:7.0f} program x settings/s; "
                       f"write {LETTERS} letters: {np.median(write) * 1e3:5.1f} ms ({1 / np.median(write):5.0f} programs/s)")
    big = [r for r in rows if r["states"] > 68]
    if big:
        out.append(f"  with a ring or graph register ({len(big)} programs, 204 to 816 states): read back {np.median([r['per'] for r in big]):.1f} us a word x setting against {np.median([r['per'] for r in rows if r['states'] == 68]):.1f} with 68 states")
    return "\n".join(out)


def cost_report(rows: list[dict], pages: dict) -> str:
    live = Counter()
    own = Counter()
    for a in vm.human_space():
        if not vm.dead(a):
            live[vm.phase_of(a["step"])] += 1
            own[vm.phase_of(a["step"])] += a["discs"] == "1|2|3|4"
    out = ["", "cost in core-hours (x86, one core = one job; the pool's aarch64 cores slower, not measured here):"]
    long_page = max(pages, key=lambda k: pages[k].size)
    total = {"sieve": 0.0, "f1lo": 0.0, "f1hi": 0.0, "f2": 0.0, "full": 0.0}
    for phase in vm.PHASES:
        sel = [r for r in rows if r["phase"] == phase]
        write = float(np.median([r["write"] for r in sel]))
        on_long = [r for r in sel if r["page"] == long_page]
        read = float(np.median([r["read"] for r in on_long]))
        per = float(np.median([r["per"] for r in sel]))
        machines = (live[phase] - own[phase]) * ORIGINS + own[phase] * ORIGINS * D2
        sieve = machines * write / 3600
        lo, hi = (machines * share * read / 3600 for share in SIEVE_PASS)
        floor2 = FLOOR2_TOP * (1 + FLOOR2_NULLS) * HAND2_WORDS * SETTINGS_B * per * 1e-6 / 3600
        full = machines * read / 3600
        total["sieve"] += sieve
        total["f1lo"] += lo
        total["f1hi"] += hi
        total["f2"] += floor2
        total["full"] += full
        out.append(f"  phase {phase}: {live[phase]:,} programs, {machines:,} machines (x 17 starts; 1|2|3|4 x 68 D2 too); sieve {sieve:,.1f}; "
                   f"floor 1 on {long_page} ({pages[long_page].size} words, B x 68 a line) {lo:,.1f} to {hi:,.1f} for 0.3 to 1 % through the sieve; "
                   f"floor 2 (top {FLOOR2_TOP}, hand 2 {HAND2_WORDS:,} words, 1 + {FLOOR2_NULLS} nulls) {floor2:,.0f}; without the sieve, every machine on floor 1: {full:,.0f}")
    out.append(f"  all phases: sieve {total['sieve']:,.1f}, floor 1 {total['f1lo']:,.1f} to {total['f1hi']:,.1f}, floor 2 {total['f2']:,.0f} per phase summed; every machine on floor 1 without a sieve {total['full']:,.0f}")
    return "\n".join(out)


if __name__ == "__main__":
    try:
        main()
    except vm.VmError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
