"""
The trace: one JSON object a line, one step of the machine a line (README.md, "Trace"). The fast runs (core.decode,
core.forward) hand out the path (per letter its state before and after, its span, its cell); the trace runs every
step of it again through the interpreter's slow twin (vm2_exec_trace: the same loop, a record per instruction) and
joins what a person needs to draw it: section, line, word, piece, letter, view, cell (rotation, distance), angle,
the piece written, the row place, the cost, the registers before and after.

Kinds of lines:
  {"step": "letter", ...}   one plain letter: what the wheel gave for it
  {"step": "op", ...}       one instruction of the block that ran for it (pc, text, register written, value)
  {"step": "word", ...}     the end of a word (backward: its best end, the way it ended; forward: the WORD block)
  {"step": "event", ...}    forward: a PAGE, SEGMENT, LINE or WORD0 block before the word
"""

from __future__ import annotations

import json
from typing import IO
from collections.abc import Callable
from collections.abc import Iterator

import numpy as np

from vm2 import asm
from vm2 import core

INPUT_NAMES = {"word0": ("ev_reset", "ev_turn", "ev_origin"), "word": ("len", "clast", "cclass"), "slip": ("k",)}


class Names:
    """Instruction texts per block and pc, register names, letters, views and cells in words people read."""

    def __init__(self, m: core.Machine, letters: str) -> None:
        c = m.compiled
        self.m = m
        self.letters = letters
        self.code = {b: [i.text() for i in c.program.blocks[b].code if i.op != "LABEL"] + ["END"] for b in asm.BLOCKS}
        self.regs: dict[int, str] = {}
        for name, k in c.index.items():
            self.regs.setdefault(k, name)

    def reg(self, block: str, k: int) -> str | None:
        if k < 0:
            return None
        slot = k - len(asm.FIXED)
        if 1 <= slot < asm.NIN and block in INPUT_NAMES and slot - 1 < len(INPUT_NAMES[block]):
            return INPUT_NAMES[block][slot - 1]
        return self.regs.get(k, f"r{k}")

    def letter(self, l: int) -> str:
        return self.letters[l] if 0 <= l < len(self.letters) else str(l)

    def state(self, s: int) -> dict[str, int] | None:
        return None if s < 0 else self.m.compiled.decode_state(int(s))

    def cell(self, view: int, cell: int) -> dict:
        w = self.m.world
        off = int(w.view_cell_off[view]) + cell
        out = {"view": w.names[view], "cell": int(cell)}
        if int(w.view_kind[view]) == 0:
            out["rho"], out["d"] = divmod(int(cell), int(w.view_a[view]))
        else:
            out["rho"], out["q"] = divmod(int(cell), int(w.view_b[view]))
        if w.cell_angle is not None:
            out["angle"] = round(float(w.cell_angle[off]), 3)
        out["written"] = " ".join(w.piece(int(w.pick_core[off])))
        return out

    def ops(self, block: str, records: np.ndarray, where: dict) -> Iterator[dict]:
        for r in records:
            reg = self.reg(block, int(r["reg"]))
            line = {"step": "op", **where, "block": block, "pc": int(r["pc"]), "op": self.code[block][int(r["pc"])]}
            if reg is not None:
                line["reg"] = reg
            line["value"] = int(r["value"])
            yield line


def place_of(records: np.ndarray, names: Names) -> int | None:
    """The row place the letter went to: the last value written to `pl` (the legacy macros' name), if any."""
    pl = names.m.compiled.index.get("pl")
    found = [int(r["value"]) for r in records if int(r["reg"]) == pl]
    return found[-1] if found else None


def decode_records(
    m: core.Machine,
    text: core.Text,
    got: core.Decoded,
    letters: str,
    word_units: Callable[[int], tuple[str, ...]] | None = None,
    ops: bool = True,
    span_units: Callable[[int, int, int, int, int], tuple[str, ...]] | None = None,
    word_text: Callable[[int], str] | None = None,
) -> Iterator[dict]:
    """
    The best path of a decode (core.decode, or core.sections in mode best), step by step. word_units(t): the units
    of word t, a span [a, b) is units[a:b]; span_units(t, a, b, view, column): the units a span of a graph lattice
    stands for (lattices.Built.span_letters); word_text(t): the word as written, on its word line.
    """
    names = Names(m, letters)
    segment = np.cumsum(text.seg_start) - 1
    for t, read in enumerate(got.letters):
        holes = text.holes[text.line_of_word[t]]
        where = {"segment": int(segment[t]), "line": int(text.line_of_word[t]), "word": t}
        units = word_units(t) if word_units else None
        before = got.states[t][0]
        if read is not None:
            value = None
            for k, (s0, s1, a, b, ch) in enumerate(got.path[t]):
                nxt, records, info = m.exec_trace("letter", holes, None, s0, read[k], ch)
                cost = got.value[t][k] - value if value is not None else None
                value = got.value[t][k]
                line = {"step": "letter", **where, "piece": k, "letter": names.letter(read[k]), "span": [a, b]}
                if units is not None:
                    line["units"] = " ".join(units[a:b])
                if span_units is not None and info[0] >= 0:
                    col = int(m.world.cell_col[int(m.world.view_cell_off[info[0]]) + info[1]])
                    line["units"] = " ".join(span_units(t, a, b, info[0], col))
                line |= names.cell(info[0], info[1])
                line |= {
                    "place": place_of(records, names),
                    "choice": ch,
                    "value": round(value, 6),
                    "cost": None if cost is None else round(cost, 6),
                    "state_before": names.state(s0),
                    "state_after": names.state(s1),
                }
                if nxt != s1:
                    line["mismatch"] = f"the slow loop went to {nxt}"
                yield line
                if ops:
                    yield from names.ops("letter", records, where | {"piece": k})
        line = {
            "step": "word",
            **where,
            "read": None if read is None else "".join(names.letter(x) for x in read),
            "way": int(got.way[t]),
            "value": round(float(got.top[t]), 6),
            "state_before": names.state(before),
            "state_after": names.state(got.states[t][1]),
        }
        if word_text is not None:
            line["written"] = word_text(t)
        if got.section_value is not None:
            line["section_value"] = round(float(got.section_value[t]), 6)
        yield line


def forward_records(
    m: core.Machine, text: core.Text, plain: list[int], written: core.Written, letters: str, ops: bool = True
) -> Iterator[dict]:
    """A forward run, step by step: the events before every word, every letter, the word's end."""
    names = Names(m, letters)
    c = m.compiled
    segment = np.cumsum(text.seg_start) - 1
    line_start = text.line_start
    at = base = 0
    for t, units in enumerate(written.words):
        holes = text.holes[text.line_of_word[t]]
        where = {"segment": int(segment[t]), "line": int(text.line_of_word[t]), "word": t}
        s = int(written.wstate[t][0])
        events = []
        if text.seg_start[t]:
            s = 0
            events += ["page"] if t == 0 else []
            events += ["segment"]
        events += ["line"] if line_start[t] else []
        events += ["word0"]
        for block in events:
            if c.empty(block):
                continue
            inputs = text.w0_inputs[t] if block == "word0" and text.w0_inputs is not None else None
            nxt, records, _ = m.exec_trace(block, holes, inputs, s, 0, 0)
            yield {
                "step": "event",
                **where,
                "block": block,
                "state_before": names.state(s),
                "state_after": names.state(nxt),
            }
            if ops:
                yield from names.ops(block, records, where)
            s = nxt
        for k in range(written.taken[t]):
            s0, s1, view, cell, lo, hi = (int(x) for x in written.lpath[at])
            nxt, records, _ = m.exec_trace("letter", holes, None, s0, plain[at], 0)
            line = {"step": "letter", **where, "piece": k, "letter": names.letter(plain[at])} | names.cell(view, cell)
            line |= {
                "units": " ".join(m.world.units[u] for u in units[lo - base : hi - base]),
                "place": place_of(records, names),
                "state_before": names.state(s0),
                "state_after": names.state(s1),
            }
            yield line
            if ops:
                yield from names.ops("letter", records, where | {"piece": k})
            at += 1
        yield {
            "step": "word",
            **where,
            "written": " ".join(m.world.units[u] for u in units),
            "taken": written.taken[t],
            "state_before": names.state(int(written.wstate[t][2])),
            "state_after": names.state(int(written.wstate[t][3])),
        }
        base += len(units)


def header(m: core.Machine, what: str, extra: dict | None = None) -> dict:
    """
    The first line: the run, the program, its alphabet profile (name, sha) and the size of its tables; extra: what
    else the run says of itself (the switches of layer 4, the sections, the holes).
    """
    c = m.compiled
    name, sha = c.program.profile
    out = {
        "step": "run",
        "run": what,
        "program": c.program.name,
        "profile": {"name": name, "sha": sha},
        "states": c.states,
        "sizes": c.sizes(),
        "views": m.world.names,
    }
    return out | {k: v for k, v in (extra or {}).items() if k not in out}


def write(records: Iterator[dict], out: IO) -> int:
    n = 0
    for r in records:
        out.write(json.dumps(r, ensure_ascii=False) + "\n")
        n += 1
    return n
