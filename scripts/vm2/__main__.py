"""
VM2 from the command line (README.md beside this file).

  build                         compile vm2.c for every variant into vm2_lib.py (box.native)
  show (--human K | --wave1 K | --file P)
                                the program in VM2's text form and the size of its tables
  decode (--human K | --wave1 K) [--origin O] [--seed N] [--trace FILE] [--no-ops]
                                f66r read back by the program (profile legacy); words/s of the native call
  forward (--human K | --wave1 K) [--origin O] [--seed N] [--trace FILE] [--no-ops]
                                the plant text (box.plaintext.latin17.PLANT_TEXT) written in f66r's word lengths
  program0 [--pages f66r,f58r] [--sections SPEC] [--view V] [--origin O] [--side S] [--rotation T]
           [--gap fail|next|bench+next|shift ...] [--ops] [--hit] [--errors] [--piece hole|choose] [--cost]
           [--first-sign] [--search] [--trace FILE] [--no-ops]
                                Program 0 (layers 3 and 4) on his reading: every section's best path and sum, the
                                null of the same code on the words shuffled inside every section, the reading
  outer --file P --holes NAME=value,... [--pages f66r] [--lines f66r.54,...] [--layout 12|34] [--sections SPEC] [--no-restart]
                                a program of steps without a letter (vm2.outer, the outer layer): which words it
                                writes from which pieces at which places of the wheel, and where it breaks

--human K is the K-th combination of wheel_vm.HUMAN_AXES (wheel_vm.human_space order), --wave1 K the K-th machine of
geo_readback's wave 1 (readback.MACHINES). The trace is JSONL, one step a line (trace.py).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 decode --human 1234 --trace vm2_trace.jsonl
                PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 program0 --pages f66r,f58r --trace program0.jsonl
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
    if args.command == "program0":
        from vm2 import run0

        run0.main(args)
        return
    if args.command == "outer":
        from vm2 import outer

        outer.main(args)
        return
    if args.command == "show" and args.file:
        from vm2 import asm

        program = asm.parse(Path(args.file).read_text())
        compiled = asm.compile_program(program, budget=args.budget or asm.DEFAULT_STATE_BUDGET)
        print(program.text())
        print(compiled.describe())
        return
    run_legacy(args)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("build", "show", "decode", "forward", "program0", "outer"))
    which = p.add_mutually_exclusive_group()
    which.add_argument("--human", type=int, help="the K-th combination of the bounded space")
    which.add_argument("--wave1", type=int, help="the K-th machine of wave 1")
    which.add_argument("--file", help="show, outer: a program in VM2's text form")
    p.add_argument("--origin", type=int, default=None, help="start of the alphabet (default: drawn; program0: 0)")
    p.add_argument("--seed", type=int, default=1101, help="draws the start, B per line, D2 and the markers")
    p.add_argument("--trace", help="write the trace (JSONL) here")
    p.add_argument("--no-ops", action="store_true", help="trace without the instruction lines")
    p.add_argument("--budget", type=int, default=None, help="state budget (default: asm.DEFAULT_STATE_BUDGET)")
    zero = p.add_argument_group("program0 (layers 3 and 4)")
    zero.add_argument("--pages", default="f66r,f58r", help="pages in his reading (box.sources), comma-separated")
    zero.add_argument("--sections", default=None, help="sections: paragraph, line, page, page=place+place (default paragraph,f66r=line)")
    zero.add_argument("--view", default="r3.whole", help="the output view (ring and piece, layer 1)")
    zero.add_argument("--side", type=int, default=0, help="0 the thread, 1 across the centre (the ruler)")
    zero.add_argument("--rotation", type=int, default=0, help="an index of layer 1's rotations, 0 = as drawn")
    zero.add_argument("--gap", default="fail", help="fail, or a chain of next / bench / shift joined by +")
    zero.add_argument("--ops", action="store_true", help="the row signs v 169v 170 171 172 as operations (his variants)")
    zero.add_argument("--hit", action="store_true", help="a beak under the line: what stands outward of it")
    zero.add_argument("--errors", action="store_true", help="the scribe's errors: CHOOSE (pointer slip) and one letter off")
    zero.add_argument("--piece", default="hole", choices=("hole", "choose"), help="the piece a hole, or the scribe's choice")
    zero.add_argument("--bench-signs", default="any", choices=("any", "gallows"), help="what a bench may hold")
    zero.add_argument("--cost", action="store_true", help="the human cost as a weight (cut dear, sign cheap)")
    zero.add_argument("--first-sign", action="store_true", help="every section's first sign aims the beak (the rotation)")
    zero.add_argument("--search", action="store_true", help="the start of the alphabet x output view x side at the rotation, by the sum, against the null")
    steps = p.add_argument_group("outer (steps without a letter)")
    steps.add_argument("--holes", default=None, help="the program's holes, NAME=value,...; a value is a number or the name of a view")
    steps.add_argument("--lines", default=None, help="only these lines (loci, comma-separated); default every line of the pages")
    steps.add_argument("--layout", default="12|34", help="the discs (box.wheel.disc.LAYOUTS)")
    steps.add_argument("--no-restart", action="store_true", help="stop a section at the first word the program does not write, instead of starting again behind it")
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
