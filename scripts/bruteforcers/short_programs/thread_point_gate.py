"""
The gate of the thread's point (RemoteFox 7 Nov 2026 through Fable: the point of the thread inside a sign of the row is
no imprecision, it carries text; "jo, má se rozšířit VM"): fingerprints of everything the point touches, so that the
point held on the middle can be compared with the code before the point bit for bit.

What is fingerprinted
  short programs  every code book (steps.Composer.codebook) of every program of steps.programs() under each aim
                  (middle: up to MAX_STEPS steps, the other aims up to 2), the books of the fixed cuts (inputs q1 and any,
                  up to 2 steps), the span books (q1..q4, up to 2 steps, every span), and the universe of pieces
                  they leave behind (the ids are the order the pieces were met in)
  layer 1         box.wheel.geometry_vm.build_tables("12|34"): every array and the meta
  views           vm2.views.geometry_world over those tables with every family of views off and on
  Program 0       the compiled code and tables of vm2.program0 under a set of switches

--points middle builds the wheel with the point as a choice of one point, the middle (steps.Wheel(points=...)), and
the tables with one row point, the middle (build_tables(row_points=(0.5,))); without it the defaults, so the same
script runs on the code before the point.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/thread_point_gate.py [--points middle] > results/2026-11-07_thread_point/gate_<name>.json
  ... thread_point_gate.py --compare results/2026-11-07_thread_point/gate_before.json results/2026-11-07_thread_point/gate_after.json
"""

from __future__ import annotations

import sys
import json
import hashlib
import argparse
from pathlib import Path

import numpy as np

from vm2 import views
from vm2 import program0 as p0
from box.wheel import geometry_vm
from bruteforcers.short_programs import steps as st

OTHER_AIM_STEPS = 2
CUT_STEPS = 2
SPAN_STEPS = 2
CUT_INPUTS = ("q1", "any")
SPAN_INPUTS = ("q1", "q2", "q3", "q4")
VIEW_SWITCHES = (
    {},
    {"neighbours": True},
    {"bench": "any"},
    {"bench": "gallows"},
    {"shift": True},
    {"twins": True},
    {"neighbours": True, "bench": "any", "shift": True, "twins": True},
)
PROGRAM0_OPTIONS = (
    p0.Options(),
    p0.Options(gap="next"),
    p0.Options(gap="bench+next"),
    p0.Options(gap="shift"),
    p0.Options(ops=True),
    p0.Options(hit=True),
    p0.Options(errors=True),
    p0.Options(piece="choose"),
    p0.Options(gap="bench+next", ops=True, hit=True, errors=True, piece="choose"),
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.strip().split("\n")[0])
    parser.add_argument("--points", choices=("middle",), default=None)
    parser.add_argument("--compare", nargs=2, metavar=("BEFORE", "AFTER"))
    args = parser.parse_args()
    if args.compare:
        sys.exit(compare(*args.compare))

    out = {"points": args.points}
    out |= short_programs(args.points)
    out |= layer_one(args.points)
    print(json.dumps(out, indent=1))


def compare(before: str, after: str) -> int:
    a = json.loads(Path(before).read_text())
    b = json.loads(Path(after).read_text())
    keys = sorted((set(a) | set(b)) - {"points"})
    differ = [k for k in keys if a.get(k) != b.get(k)]
    for key in keys:
        print(f"{'DIFFERS' if key in differ else 'same   '} {key}")
    print(f"{len(keys) - len(differ)} of {len(keys)} fingerprints the same")
    return 1 if differ else 0


def short_programs(points: str | None) -> dict:
    out = {}
    for aim in st.AIMS:
        wheel = make_wheel(aim, points)
        composer = st.Composer(wheel)
        max_steps = st.MAX_STEPS if aim == "middle" else OTHER_AIM_STEPS
        books = Digest()
        for program in st.programs(max_steps=max_steps):
            books.add(program.name, composer.codebook(program))
        out[f"codebooks.{aim}"] = books.value()
        if aim != "middle":
            continue

        cuts = Digest()
        for program in st.programs(max_steps=CUT_STEPS, outputs=st.FIXED_CUTS):
            if program.input in CUT_INPUTS:
                cuts.add(program.name, composer.codebook(program))
        out["cut_books.middle"] = cuts.value()
        spans = Digest()
        for program in st.programs(max_steps=SPAN_STEPS, outputs=st.SPANS):
            if program.input in SPAN_INPUTS:
                spans.add(program.name, composer.span_book(program))
        out["span_books.middle"] = spans.value()
        out["universe.middle"] = digest_json(list(wheel.universe))
    return out


def make_wheel(aim: str, points: str | None) -> st.Wheel:
    """The wheel of an aim; with points only for the aims that are no point themselves (middle, nearest)."""
    if points is None or aim in ("start", "end"):
        wheel = st.Wheel(aim=aim, fixed_cuts=True)
    else:
        wheel = st.Wheel(aim=aim, fixed_cuts=True, points=(points,))
    wheel.add_spans()
    return wheel


def layer_one(points: str | None) -> dict:
    if points is None:
        tables = geometry_vm.build_tables("12|34")
    else:
        tables = geometry_vm.build_tables(
            "12|34", row_points=(geometry_vm.DEFAULT_POINT,)
        )
    out = {
        "tables.12|34": digest_arrays(tables.arrays) + ":" + digest_json(tables.meta)
    }
    for switches in VIEW_SWITCHES:
        world, tabs = views.geometry_world(tables, **switches)
        name = "+".join(f"{k}={v}" for k, v in switches.items()) or "plain"
        out[f"world.{name}"] = digest_world(world) + ":" + digest_arrays(tabs)
    for options in PROGRAM0_OPTIONS:
        world, tabs = views.geometry_world(tables, **options.worldly())
        compiled = p0.asm.compile_program(p0.program(world, tabs, options, tables))
        arrays = {
            f: getattr(compiled, f)
            for f in (
                "code",
                "block_off",
                "block_nch",
                "state_reg",
                "state_size",
                "hole_reg",
                "tab_off",
                "tab_data",
            )
        }
        out[f"program0.{json.dumps(options.describe(), sort_keys=True)}"] = (
            digest_arrays(arrays) + ":" + digest_json(compiled.holes + compiled.states)
        )
    return out


class Digest:
    """A running sha256 over (name, book) pairs in order, and how many."""

    def __init__(self) -> None:
        self.sha = hashlib.sha256()
        self.count = 0

    def add(self, name: str, book: np.ndarray) -> None:
        self.sha.update(name.encode() + b"\0" + st.fingerprint(book).encode())
        self.count += 1

    def value(self) -> str:
        return f"{self.count}:{self.sha.hexdigest()}"


def digest_arrays(arrays: dict) -> str:
    sha = hashlib.sha256()
    for name in sorted(arrays):
        value = np.ascontiguousarray(arrays[name])
        sha.update(
            name.encode()
            + str(value.dtype).encode()
            + str(value.shape).encode()
            + value.tobytes()
        )
    return sha.hexdigest()


def digest_json(value) -> str:
    return hashlib.sha256(
        json.dumps(value, sort_keys=True, default=str).encode()
    ).hexdigest()


def digest_world(world) -> str:
    arrays = {f: getattr(world, f) for f in world.__dataclass_fields__}
    arrays = {k: v for k, v in arrays.items() if isinstance(v, np.ndarray)}
    return (
        digest_arrays(arrays) + digest_json([list(world.names), list(world.units)])[:16]
    )


if __name__ == "__main__":
    main()
