"""
The space of the blind reading: every program VM2 runs today, each under every paragraph setting.

Families (README.md, "Prostor"):
  human     RemoteFox's bounded space (wheel_vm.HUMAN_AXES, the K-th combination of wheel_vm.human_space(), as `python
            -m vm2 --human K`), its live combinations (wheel_vm.dead); 61 812 programs.
  wave1     geo_readback's wave 1 (readback.BATCHES x discs x direction, 864 programs): on f58r there is no column of
            signs, so the members that differ only in how the column sets the key (setting, rule, lone o) are one
            program, and the key is the paragraph's setting instead (ORIGIN from the page, B per paragraph).
  program0  Program 0 of the VM2 brief (scripts/vm2/examples/program0.vm2) on layer 1's world (vm2.views): output
            view (rings 1, 3, 4 x whole / before / after, separate or joined run) x side (thread / across) x layout
            (12|34, 1|2|34) x direction of the alphabet.
A setting holds for the whole paragraph (RemoteFox 1 Nov: "změna klíče po odstavcích"): human and wave1 = the start
of the alphabet on the row (ORIGIN, 17) x the beak (B, 68) [x the second disc D2, 68, for 1|2|3|4]; program0 =
ORIGIN x the rotation (an index of the output ring's table of layer 1, 0 = as drawn: the zero cut).
Variants of a program: `reset` (the cursor goes back to the paragraph's B at every line, as on f66r; every line is a
section, so the same decodes give the paragraph's score and the line-by-line one, B per line) and `flow` (the cursor
runs on over the lines of the paragraph; only for programs whose cursor moves).

Cost for a human (RemoteFox: "nebude to úplně crazy kombinace. Musíme brát v úvahu, že to používali lidi",
remotefox/remotefox_analyza_obalka.md l. 59; "řez je drahý, znak levný"): one point for every choice beyond the
plainest, a cut of the piece, a disc beyond two, a step of the pointer, a marker, a turn of the quarter, the graph,
the counter-sign, place 16 as an operation, the verbose unit (the agent's, not his). The waves go cheapest first.
"""

from __future__ import annotations

import functools
import itertools
from pathlib import Path
from dataclasses import dataclass

import wheel_vm as vm
from box.wheel import readback

FAMILIES = ("human", "wave1", "program0")
NPOS = 68
NPLACE = 17
PROGRAM0 = Path(__file__).resolve().parents[2] / "vm2" / "examples" / "program0.vm2"
P0_LAYOUTS = ("12|34", "1|2|34")
P0_RINGS = (1, 3, 4)
P0_PIECES = ("whole", "before", "after")
P0_RUNS = ("", ".joined")
P0_SIDES = (0, 1)
P0_DIRECTIONS = (1, -1)
P0_ROTATIONS = {
    ("12|34", 1): 1,
    ("12|34", 3): 896,
    ("12|34", 4): 896,
    ("1|2|34", 1): 445,
    ("1|2|34", 3): 497,
    ("1|2|34", 4): 497,
}


@dataclass(frozen=True)
class Program:
    """One program of the space: family, its index there, what it is in words, its cost for a human, settings."""

    family: str
    index: int
    label: str
    cost: int
    views_key: tuple
    settings: int
    moves: bool
    axes: tuple = ()

    @property
    def name(self) -> str:
        return f"{self.family}:{self.index}"


def programs(family: str) -> list[Program]:
    return {"human": human_programs, "wave1": wave1_programs, "program0": program0_programs}[family]()


@functools.cache
def human_programs() -> list[Program]:
    out = []
    for k, axes in enumerate(vm.human_space()):
        if vm.dead(axes) is not None:
            continue
        nd2 = NPOS if axes["discs"] == "1|2|3|4" else 1
        moves = (
            axes["step"] != "none"
            or axes["count"] in ("i turn", "i ring", "e turn")
            or axes["quarters"] != "none"
            or axes["output"] == "graph"
        )
        label = ", ".join(f"{name} {value}" for name, value in axes.items())
        views_key = (axes["unit"], axes["piece"], axes["shape"])
        out.append(
            Program("human", k, label, human_cost(axes), views_key, NPLACE * NPOS * nd2, moves, tuple(axes.values()))
        )
    return out


def human_axes(program: Program) -> dict:
    return dict(zip(vm.HUMAN_AXES, program.axes))


def human_cost(a: dict) -> int:
    return (
        {"12|34": 0, "1|2|34": 1, "1|2|3|4": 2}[a["discs"]]
        + (a["quarters"] != "none")
        + (a["counter"] != "same")
        + (a["output"] == "graph")
        + (a["piece"] != "whole")
        + (a["shape"] == "beak")
        + (a["step"] != "none")
        + (a["place16"] != "copy")
        + (a["count"] != "none")
        + (a["unit"] != "letter")
    )


@functools.cache
def wave1_programs() -> list[Program]:
    out = []
    for b, batch in enumerate(readback.BATCHES):
        for d, (discs, direction) in enumerate(itertools.product(readback.DISCS, readback.DIRECTIONS)):
            cost = (
                (discs != "12|34")
                + (batch.piece not in ("whole",))
                + (batch.shape == "beak")
                + (batch.step != "none")
                + (batch.unit != "letter")
            )
            label = f"{batch.unit} {batch.shape} {batch.piece} step {batch.step} | {discs} {'cw' if direction == 1 else 'ccw'}"
            out.append(
                Program(
                    "wave1",
                    4 * b + d,
                    label,
                    cost,
                    (batch.unit, batch.piece, batch.shape, "wave1"),
                    NPLACE * NPOS,
                    batch.step != "none",
                )
            )
    return out


def wave1_text(index: int) -> str:
    """Wave 1's machine without the column of signs: ORIGIN from the page, B per paragraph, the cursor reset per line."""
    batch = readback.BATCHES[index // 4]
    discs, direction = list(itertools.product(readback.DISCS, readback.DIRECTIONS))[index % 4]
    sense = readback.DISCS[discs]
    view = vm.ViewSpec(3, batch.piece, batch.shape).name
    w1 = {"none": "none", "one": "one", "quarter": "quarter", "running": "running", "letter": "letter"}.get(
        batch.step, "word"
    )
    letter_step = {"one": "step 1", "quarter": "step 17", "running": "step run", "letter": "step letter"}.get(
        batch.step
    )
    word_step = {
        "length": "step length",
        "wordlast": "step wordlast",
        "cipherlast": "step cipherlast",
        "cipherclass": "step cipherclass",
    }.get(batch.step)
    lines = [
        f"unit {batch.unit}",
        f"slip wave1 {w1}",
        f"sense {sense:+d}",
        "page:",
        f"  set DIR {direction}",
        "  set ORIGIN page 0",
        "line:",
        "  set B search 0",
        "  reset cursor",
        "letter:",
        "  find",
        f"  emit {view}" + (" glyph" if batch.unit == "verbose" else ""),
    ]
    if letter_step:
        lines.append(f"  {letter_step}")
    if word_step:
        lines += ["word:", f"  {word_step}"]
    return "\n".join(lines) + "\n"


@functools.cache
def program0_programs() -> list[Program]:
    out = []
    for k, (layout, ring, piece, run, side, direction) in enumerate(program0_axes()):
        cost = (layout != "12|34") + (piece != "whole") + bool(run) + side + (direction != 1)
        label = f"program0 {layout} r{ring}.{piece}{run} {'thread' if side == 0 else 'across'} {'cw' if direction == 1 else 'ccw'}"
        out.append(
            Program("program0", k, label, cost, ("program0", layout), NPLACE * P0_ROTATIONS[(layout, ring)], True)
        )
    return out


def program0_axes() -> list[tuple]:
    return list(itertools.product(P0_LAYOUTS, P0_RINGS, P0_PIECES, P0_RUNS, P0_SIDES, P0_DIRECTIONS))


def program0_text(index: int, n_views: int) -> str:
    """Program 0 as the brief's example, the output view a hole of all the world's views, the alphabet's direction."""
    direction = program0_axes()[index][5]
    text = PROGRAM0.read_text()
    text = text.replace("reg V hole 9 ", f"reg V hole {n_views} ")
    text = text.replace("  ADD pl, ORIGIN, letter, #1, 17", f"  ADD pl, ORIGIN, letter, #{direction}, 17")
    if f"reg V hole {n_views} " not in text or f"#{direction}, 17" not in text:
        raise ValueError(f"{PROGRAM0.name} changed: the driver's edits do not apply")
    return text


def flow_text(text: str) -> str:
    """The same program with its LINE block moved into PAGE: the cursor is set once a paragraph and runs on."""
    head, _, rest = text.partition("page:\n")
    page, _, rest = rest.partition("line:\n")
    line, _, rest = rest.partition("letter:\n")
    if not line:
        raise ValueError("no line block to move")
    return head + "page:\n" + page + line + "letter:\n" + rest


def ordered(family: str) -> list[Program]:
    """The family's programs cheapest for a human first, then by index."""
    return sorted(programs(family), key=lambda p: (p.cost, p.index))
