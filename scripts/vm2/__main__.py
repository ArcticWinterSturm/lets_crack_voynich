"""
VM2 from the command line (README.md beside this file).

  build                         compile vm2.c for every variant into vm2_lib.py (box.native)
  show (--human K | --wave1 K | --file P)
                                the program in VM2's text form and the size of its tables
  decode (--human K | --wave1 K) [--origin O] [--seed N] [--trace FILE] [--no-ops]
                                f66r read back by the program (profile legacy); words/s of the native call
  forward (--human K | --wave1 K) [--origin O] [--seed N] [--trace FILE] [--no-ops]
                                the plant text (box.plaintext.latin17.PLANT_TEXT) written in f66r's word lengths

--human K is the K-th combination of wheel_vm.HUMAN_AXES (wheel_vm.human_space order), --wave1 K the K-th machine of
geo_readback's wave 1 (readback.MACHINES). The trace is JSONL, one step a line (trace.py).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 decode --human 1234 --trace vm2_trace.jsonl
"""

from __future__ import annotations

import sys
import random
import argparse
import itertools
from pathlib import Path

import numpy as np


def main() -> None:
    args = parse_args()
    if args.command == "build":
        from box import native
        from vm2 import core

        for name, sha in native.build(core.LIBRARY).items():
            print(f"{name}: sha256 {sha[:12]}")
        return
    if args.command == "show" and args.file:
        from vm2 import asm

        program = asm.parse(Path(args.file).read_text())
        compiled = asm.compile_program(program, budget=args.budget)
        print(program.text())
        print(compiled.describe())
        return
    run_legacy(args)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("build", "show", "decode", "forward"))
    which = p.add_mutually_exclusive_group()
    which.add_argument("--human", type=int, help="the K-th combination of the bounded space")
    which.add_argument("--wave1", type=int, help="the K-th machine of wave 1")
    which.add_argument("--file", help="show: a program in VM2's text form")
    p.add_argument("--origin", type=int, default=None, help="start of the alphabet (default: drawn)")
    p.add_argument("--seed", type=int, default=1101, help="draws the start, B per line, D2 and the markers")
    p.add_argument("--trace", help="write the trace (JSONL) here")
    p.add_argument("--no-ops", action="store_true", help="trace without the instruction lines")
    p.add_argument("--budget", type=int, default=None, help="state budget (default: asm.DEFAULT_STATE_BUDGET)")
    return p.parse_args()


def run_legacy(args: argparse.Namespace) -> None:
    import wheel_vm as vm
    from box.wheel import readback
    from box.plaintext import latin17
    from vm2 import asm
    from vm2 import core
    from vm2 import trace
    from vm2 import legacy

    if args.human is None and args.wave1 is None:
        raise ValueError("--human K or --wave1 K")

    world = readback.World.build()
    page = readback.Page.of_f66r()
    rng = random.Random(args.seed)
    if args.wave1 is not None:
        machine = readback.MACHINES[args.wave1]
        text = vm.wave1_program(machine)
        old = vm.Machine(world, page, world.real, machine.batch.unit, vm.wave1_views())
        keys = old.keys(page.events(world.real, machine.member))
        setting, per_line, marks = np.zeros(vm.NSLOT, dtype=np.int32), False, None
        label = f"wave1 #{args.wave1} {machine.describe()}"
    else:
        axes = list(vm.human_space())[args.human]
        text = vm.human_program(axes)
        old = vm.Machine(world, page, world.real, axes["unit"], vm.human_views(axes["piece"], axes["shape"]))
        origin = args.origin if args.origin is not None else rng.randrange(vm.NPLACE)
        keys = old.keys(page_in=[origin, rng.randrange(vm.NPOS), 0, 0])
        setting = np.array([[rng.randrange(vm.NPOS), 0, 0, 0] for _ in page.lines], dtype=np.int32)
        per_line = True
        marks = [rng.randrange(1, 4) for _ in page.words]
        label = f"human #{args.human} " + ", ".join(f"{k} {v}" for k, v in axes.items()) + f"; start {origin}"
    run = legacy.Run(old, text, budget=args.budget or asm.DEFAULT_STATE_BUDGET)
    print(label)
    print(run.compiled.describe())
    if args.command == "show":
        print(run.program.text())
        return

    vtext = run.text(keys, setting, per_line)
    letters = latin17.LETTERS17
    if args.command == "decode":
        read, _, got = run.decode(keys, setting, per_line)
        print(
            f"f66r: {page.size} words read back in {got.seconds * 1000:.1f} ms of the native call ({page.size / got.seconds:.0f} words/s, one core)"
        )
        at = 0
        for n, line in enumerate(page.lines):
            words = read[at : at + len(line)]
            print(f"  {n + 1:2d} " + " ".join("~" if w is None else "".join(letters[x] for x in w) for w in words))
            at += len(line)
        if args.trace:
            units = lambda t: readback.Page.canonical(page.types[page.type_of[t]])
            with open(args.trace, "w") as out:
                n = trace.write(
                    itertools.chain(
                        [trace.header(run.vm, "decode " + label)],
                        trace.decode_records(run.vm, vtext, got, letters, units, ops=not args.no_ops),
                    ),
                    out,
                )
            print(f"trace: {n} lines in {args.trace}")
        return

    plain = list(world.lm.letters_of(latin17.PLANT_TEXT, 8 * page.size))
    lengths = [len(readback.Page.canonical(w)) for w in page.words]
    choice = [m - 1 for m in marks] if marks is not None and run.compiled.nch("word") > 1 else None
    written = core.forward(run.vm, vtext, plain, lengths=lengths, word_choice=choice)
    print(f"f66r's shape: {len(written.words)} words written in {written.seconds * 1000:.2f} ms of the native call")
    at = 0
    for n, line in enumerate(page.lines):
        words = written.words[at : at + len(line)]
        print(f"  {n + 1:2d} " + " ".join("".join(run.world.units[u] for u in w) for w in words))
        at += len(line)
    if args.trace:
        with open(args.trace, "w") as out:
            n = trace.write(
                itertools.chain(
                    [trace.header(run.vm, "forward " + label)],
                    trace.forward_records(run.vm, vtext, plain, written, letters, ops=not args.no_ops),
                ),
                out,
            )
        print(f"trace: {n} lines in {args.trace}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
