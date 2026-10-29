"""
The wheel machine as a small bytecode run by a C interpreter (wheel_vm.c): the instruction set, the assembler, the
views of the wheel built from its angles, the page and the language as arrays, and the ctypes door.

What it is for (RemoteFox 26 Oct 2026: "in C, like a bytecode interpreter, we feed a program in, watch what comes
out, throw it away fast"): a program says how a scribe works the wheel f57v by hand, letter by letter, word by word
and line by line; the interpreter runs it forward (Latin -> cipher, for the sieve) and backward (the cipher read back
into the 17 classes of the row under a bigram of Latin, settings searched per page or per line, for floor 1;
the line search runs 16 settings at a time where the mass spreads over the rows).
geo_readback (wave 1) is one family of programs: build_wheel_vm.py check runs every one of its 10368 machines on
f66r through both and compares bit for bit.

State in three levels (Fable's model, model_stavu_tri_urovne 26 Oct, "Rozhrani"):
  PAGE   D1 D2 D3 (disc shifts, row positions 0-67), ORIGIN DIR (the alphabet on the row), RING (output ring),
         E I (e and i counts), KT
  LINE   B (beak for the line), D2L (second disc for the line), ORIGINL
  CURSOR P (the pointer: where the beak of the turning disc points on the row, 0-67), R (current output ring),
         G (node of the centre's graph), C (a counter)
Every register is fixed, searched (SRC_SEARCH: the setting vector the search runs over) or taken from the text
(SRC_PAGE_IN / SRC_LINE_IN: the column's sign under a rule, e and i counts of the page; the caller computes them).
Only the cursor moves inside a line; the reading back keeps it as the hidden state (P x R x G x C), everything else
is static for a line, and a program that moves a static register inside a line is refused (error -13).

Blocks: page (start of a page), line (start of a line), word0 (before every word), letter (every plain letter;
exactly one emit on every path), word (after every word). Instructions (text form, one per line):
  reset all|page|line|cursor     back to the drawn position (beaks on one ray, 308.55 deg, o = place 1); cursor:
                                 P = D1 + B, R = RING, G = C = 0
  set REG VALUE | set REG search K | set REG page K | set REG line K
  colkey                         wave 1's column events (geo_readback.Page.events: the sign sets or turns the beak)
  find                           the letter's place on the row (ORIGIN + ORIGINL + DIR x letter), the ray Q at its
                                 first position clockwise from the beak (or in the quarter the graph's node names);
                                 the glyph-operation table (op) acts here
  step K | step letter|run|length|cipherlast|cipherclass|wordlast
                                 P moves by K places (signed; the program's sense turns it for 1|2|34), by the
                                 letter's order, the running key (units of ring 1 at P), the cipher word's length,
                                 the row place of its last unit, one place when that unit is o l r k t, the place of
                                 the plain word's last letter
  align last                     turn the disc on until the beak stands on the last letter's place
  emit VIEW [+34] [glyph]        write the piece of VIEW the line cuts at Q (+34 = the other side, the counter-sign;
                                 glyph = with ring 4's glyph in front, wave 1's verbose); VIEW = R takes the
                                 current ring's view
  graph_step                     G = next[G]; the node's map sets R and / or the quarter `find` works in
  mark free|p3|c3 none|turn|back|ring [e]
                                 the count marker at the end of the word, a + c x i + n, or with `e` a run of c e
                                 (c = 1-3; RemoteFox: "the number of i ... how many steps the wheel turns, or which
                                 wheel you read from"): free = the scribe's choice, read from the text; p3 = 1 + P
                                 mod 3; c3 = 1 + C mod 3. Effect: turn P by c, back by c, or R = ring[c]. The reading
                                 back takes the count from the word's end (one kind of marker a program).
  inc                            C = C + 1 (mod its size)
Header lines: `unit letter|verbose`, `slip exact|wave1 [none|one|quarter|running|letter|word]`, `sense +1|-1`,
`dynamic R=n G=n C=n`, `ringview 0=VIEW 1=VIEW ...`, `graph next=a,b,c,d ring=r|-,... quarter=q|-,...`,
`op PLACE jmpq K|view VIEW|beak|shift K|graph` (RemoteFox: "some signs mean special operations ... like a jmp"),
`markring 1=r 2=r 3=r`, `markrun shared|whole` (the e marker: shared = the reading may split the final
run of e between the last piece and the marker, as wave 1's machines; whole = the marker is the whole final run).

Views (the geometry): `r{ring}.{piece}.{shape}[.d68][.bench][.turn]` = ring 1, 3 or 4; piece whole / before /
after / glyph; shape thread / ruler / beak (no line); d68 = the ray anywhere on the row (else within 17 places
clockwise of the beak, wave 1); bench = the piece written inside a bench (e + piece + e); turn = ring 1 turning with
the pointer's disc against the row (1|2|34: the scribe turns the row, rings 1, 3, 4 move alike, wave 2's T2; without
it ring 1 stands with the row, rho = 0). Built from box.sources.wheel through
geo_readback's WheelTable (its arcs, pieces and the angle formula of its lines): the cell (rotation rho of the
ring's disc, distance d) is the ray at row position rho + d, the angle on the ring rowmid[rho + d] - rowmid[rho] +
the beak; its pieces are those within TOL places plus the one the line cuts (geo_readback.Cells exactly).

Floor 1 (ReadBack): a program read back over its starts and B per line, programs ordered by the excess over the
same search on random words of the same lengths of the page (RemoteFox 26 Oct: the excess over the null, not the raw
score: a freer program scores more on any text; wheel_vm_known); the raw score beside.

Run from data/ (the parity check and the bench are build_wheel_vm.py and wheel_vm_bench.py).
"""

from __future__ import annotations

import os
import base64
import random
import ctypes
import hashlib
import platform
import time
import itertools
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box.report import legacy
from box.score import search_result
from box.wheel import readback

ABI = 4
BUCKETS = 1 << 20
KB = 16
NPOS = 68
NPLACE = 17
NC = 17
NSLOT = 4
HDR = 72
BLOCKLEN = 16
MAGIC = 0x564D3033
SOURCE = Path(__file__).resolve().with_name("wheel_vm.c")

BLOCKS = ("page", "line", "word0", "letter", "word")
OPS = ("end", "reset", "set", "colkey", "find", "step", "align", "emit", "graph_step", "mark", "inc")
RESETS = ("all", "page", "line", "cursor")
SOURCES = ("const", "search", "page", "line")
STEPS = ("const", "letter", "run", "length", "cipherlast", "cipherclass", "wordlast")
XOPS = ("none", "jmpq", "view", "beak", "shift", "graph")
DRIVERS = ("free", "p3", "c3")
EFFECTS = ("none", "turn", "back", "ring")
SLIPS = ("exact", "wave1")
W1STEPS = ("none", "one", "quarter", "running", "letter", "word")
REGS = ("D1", "D2", "D3", "ORIGIN", "DIR", "RING", "E", "I", "KT", "B", "D2L", "ORIGINL", "P", "R", "G", "C")
H = {"magic": 0, "unit": 1, "slip": 2, "w1step": 3, "sense": 4, "nR": 5, "nG": 6, "nC": 7, "hasmark": 8, "markkind": 9, "markrun": 10, "ringview": 12, "gnext": 16, "gring": 20, "gquart": 24, "opt": 28, "mring": 64}
A_FAMILY_N = {1: "ain", 2: "aiin", 3: "aiiin"}

i32p = ctypes.POINTER(ctypes.c_int32)
i64p = ctypes.POINTER(ctypes.c_int64)
u64p = ctypes.POINTER(ctypes.c_uint64)
f32p = ctypes.POINTER(ctypes.c_float)
f64p = ctypes.POINTER(ctypes.c_double)
u8p = ctypes.POINTER(ctypes.c_uint8)


class VmError(ValueError):
    pass


class Unwritable(VmError):
    """
    The program cannot write the plain text at these settings: a letter or a word end the reading back holds
    impossible (vm_forward -6 / -7). word: the cipher word; letter: the index of the plain letter (-6), else None.
    """

    def __init__(self, code: int, word: int, letter: int | None, plain: int | None) -> None:
        self.code, self.word, self.letter, self.plain = code, word, letter, plain
        what = f"plain letter {letter} (class {plain})" if letter is not None else "its marker"
        super().__init__(f"vm_forward: {code}: the program cannot write word {word}, {what}")


# ---- the program ----


def assemble(text: str, views: dict[str, int]) -> np.ndarray:
    """
    The text form of a program into its int32 image (header + five blocks of 16 instructions x 4).

    Raises:
        VmError: An unknown instruction, register, view or a block longer than 16.
    """
    image = np.zeros(HDR + len(BLOCKS) * BLOCKLEN * 4, dtype=np.int32)
    image[H["magic"]] = MAGIC
    image[H["sense"]] = 1
    image[H["slip"]] = SLIPS.index("exact")
    image[H["nR"]] = image[H["nG"]] = image[H["nC"]] = 1
    image[H["ringview"] : H["ringview"] + 4] = -1
    image[H["gnext"] : H["gnext"] + 4] = [1, 2, 3, 0]
    image[H["gring"] : H["gring"] + 4] = -1
    image[H["gquart"] : H["gquart"] + 4] = -1
    image[H["mring"] : H["mring"] + 4] = 0
    block = None
    filled = {b: 0 for b in BLOCKS}

    def view(name: str) -> int:
        if name not in views:
            raise VmError(f"unknown view {name!r} (known: {', '.join(sorted(views))})")
        return views[name]

    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line or line.startswith("program"):
            continue
        head, _, rest = line.partition(" ")
        if head.endswith(":") and head[:-1] in BLOCKS:
            block = head[:-1]
            if rest.strip():
                raise VmError(f"instructions go on their own lines: {raw!r}")
            continue
        args = rest.split()
        if head == "unit":
            image[H["unit"]] = ("letter", "verbose").index(args[0])
        elif head == "slip":
            image[H["slip"]] = SLIPS.index(args[0])
            image[H["w1step"]] = W1STEPS.index(args[1]) if len(args) > 1 else 0
        elif head == "sense":
            image[H["sense"]] = int(args[0])
        elif head == "dynamic":
            for a in args:
                k, v = a.split("=")
                image[H["n" + k]] = int(v)
        elif head == "ringview":
            for a in args:
                k, v = a.split("=")
                image[H["ringview"] + int(k)] = view(v)
        elif head == "graph":
            for a in args:
                k, v = a.split("=")
                values = [-1 if x == "-" else int(x) for x in v.split(",")]
                image[H[{"next": "gnext", "ring": "gring", "quarter": "gquart"}[k]] : H[{"next": "gnext", "ring": "gring", "quarter": "gquart"}[k]] + 4] = values
        elif head == "op":
            place, kind = int(args[0]), args[1]
            image[H["opt"] + 2 * place] = XOPS.index(kind)
            image[H["opt"] + 2 * place + 1] = view(args[2]) if kind == "view" else int(args[2]) if len(args) > 2 else 0
        elif head == "markrun":
            image[H["markrun"]] = ("shared", "whole").index(args[0])
        elif head == "markring":
            for a in args:
                k, v = a.split("=")
                image[H["mring"] + int(k)] = int(v)
        else:
            if block is None:
                raise VmError(f"instruction outside a block: {raw!r}")
            ins = instruction(head, args, view)
            if filled[block] >= BLOCKLEN:
                raise VmError(f"block {block} longer than {BLOCKLEN}")
            at = HDR + (BLOCKS.index(block) * BLOCKLEN + filled[block]) * 4
            image[at : at + 4] = ins
            filled[block] += 1
            if head == "mark":
                image[H["hasmark"]] = 1
                image[H["markkind"]] = int("e" in args[2:])
    return image


def instruction(head: str, args: list[str], view) -> list[int]:
    if head not in OPS:
        raise VmError(f"unknown instruction {head!r}")
    op = OPS.index(head)
    if head == "reset":
        return [op, RESETS.index(args[0]), 0, 0]
    if head == "set":
        reg = REGS.index(args[0])
        if len(args) == 2:
            return [op, reg, 0, int(args[1])]
        return [op, reg, SOURCES.index(args[1]), int(args[2])]
    if head == "step":
        if args[0] in STEPS:
            return [op, STEPS.index(args[0]), 0, 0]
        return [op, 0, int(args[0]), 0]
    if head == "find":
        return [op, int(bool(args) and args[0] == "ring4"), 0, 0]
    if head == "align":
        if args[0] != "last":
            raise VmError("align: only the last letter (RemoteFox: the one before it or earlier, no)")
        return [op, 0, 0, 0]
    if head == "emit":
        target = -1 if args[0] == "R" else view(args[0])
        return [op, target, 34 if "+34" in args else 0, int("glyph" in args)]
    if head == "mark":
        return [op, DRIVERS.index(args[0]), EFFECTS.index(args[1]), 0]
    return [op, 0, 0, 0]


def disassemble(image: np.ndarray, names: list[str]) -> str:
    """The image back into text (for the eyes and the tests' round trip)."""
    out = [f"unit {('letter', 'verbose')[image[H['unit']]]}", f"slip {SLIPS[image[H['slip']]]} {W1STEPS[image[H['w1step']]]}", f"sense {int(image[H['sense']]):+d}"]
    dyn = [f"{k}={int(image[H['n' + k]])}" for k in "RGC" if image[H["n" + k]] > 1]
    if dyn:
        out.append("dynamic " + " ".join(dyn))
    views = [int(v) for v in image[H["ringview"] : H["ringview"] + 4]]
    if any(v >= 0 for v in views):
        out.append("ringview " + " ".join(f"{k}={names[v]}" for k, v in enumerate(views) if v >= 0))
    graph = {key: [int(x) for x in image[H[field] : H[field] + 4]] for key, field in (("next", "gnext"), ("ring", "gring"), ("quarter", "gquart"))}
    if graph["next"] != [1, 2, 3, 0] or any(x >= 0 for x in graph["ring"] + graph["quarter"]):
        out.append("graph " + " ".join(f"{k}=" + ",".join("-" if x < 0 else str(x) for x in v) for k, v in graph.items()))
    rings = [int(x) for x in image[H["mring"] + 1 : H["mring"] + 4]]
    if image[H["markrun"]]:
        out.append("markrun whole")
    if any(rings):
        out.append("markring " + " ".join(f"{c}={r}" for c, r in enumerate(rings, 1)))
    for p in range(NPLACE):
        op, arg = int(image[H["opt"] + 2 * p]), int(image[H["opt"] + 2 * p + 1])
        if op:
            out.append(f"op {p} {XOPS[op]}" + (f" {names[arg]}" if XOPS[op] == "view" else f" {arg}"))
    for b, block in enumerate(BLOCKS):
        rows = []
        for i in range(BLOCKLEN):
            op, a, bb, c = (int(x) for x in image[HDR + (b * BLOCKLEN + i) * 4 : HDR + (b * BLOCKLEN + i) * 4 + 4])
            if op == 0:
                break
            name = OPS[op]
            if name == "reset":
                rows.append(f"reset {RESETS[a]}")
            elif name == "set":
                rows.append(f"set {REGS[a]} {c}" if bb == 0 else f"set {REGS[a]} {SOURCES[bb]} {c}")
            elif name == "step":
                rows.append(f"step {bb:+d}" if a == 0 else f"step {STEPS[a]}")
            elif name == "align":
                rows.append("align last")
            elif name == "find":
                rows.append("find ring4" if a else "find")
            elif name == "emit":
                rows.append("emit " + ("R" if a < 0 else names[a]) + (" +34" if bb else "") + (" glyph" if c else ""))
            elif name == "mark":
                rows.append(f"mark {DRIVERS[a]} {EFFECTS[bb]}" + (" e" if image[H["markkind"]] else ""))
            else:
                rows.append(name)
        if rows:
            out.append(f"{block}:")
            out += [f"  {r}" for r in rows]
    return "\n".join(out)


# ---- views: the geometry ----


@dataclass(frozen=True)
class ViewSpec:
    ring: int
    piece: str
    shape: str
    wide: bool = False
    bench: bool = False
    own: bool = False
    turn: bool = False

    @property
    def name(self) -> str:
        return f"r{self.ring}.{self.piece}.{self.shape}" + (".d68" if self.wide else "") + (".bench" if self.bench else "") + (".s2" if self.own else "") + (".turn" if self.turn else "")

    @classmethod
    def parse(cls, name: str) -> ViewSpec:
        parts = name.split(".")
        spec = cls(int(parts[0][1:]), parts[1], parts[2], "d68" in parts[3:], "bench" in parts[3:], "s2" in parts[3:], "turn" in parts[3:])
        if spec.turn and spec.ring != 1:
            raise VmError(f"{name}: only ring 1 has a turning variant (rings 3 and 4 turn with the pointer anyway)")
        return spec

    @property
    def ndelta(self) -> int:
        return NPOS if self.wide or self.own or self.ring == 1 else NPLACE

    @property
    def disc(self) -> int:
        """
        0: the pointer's disc (rings 3, 4 with the beak; ring 1 turning, 1|2|34); 1: a disc of its own turned by D2 +
        D2L (ring 3 in 1|2|3|4); 3: fixed with the row (ring 1 standing: 12|34, 1|2|3|4 turning ring 4).
        """
        if self.own:
            return 1
        return 3 if self.ring == 1 and not self.turn else 0


class View:
    """
    One view: for every cell (rho, d) the set of cores near the line (a column of W) and the core it cuts (forward).
    Rings 3 and 4 turn with the beak, ring 1 stands with the row (12|34) or, `.turn`, turns with them (1|2|34, wave 2's
    T2: the angle on ring 1 is the row's angle minus the turn that brings ring 4's beak onto the pointer). Same
    formulas as geo_readback.WheelTable for the standing ring, as geo_readback2.Wheel for the turning one.
    """

    def __init__(self, spec: ViewSpec, table: readback.WheelTable, tol: float) -> None:
        self.spec = spec
        sigma = np.arange(NPOS)[:, None]
        delta = np.arange(spec.ndelta)[None, :]
        place = (sigma + delta) % NPOS
        if spec.ring == 1 and not spec.turn:
            ref = table.rowmid[0]
            ray = (table.rowmid[place] - table.rowmid[sigma] + ref) % 360
        else:
            ray = (table.rowmid[place] - table.rowmid[sigma] + table.beak4) % 360
        if spec.shape == "thread":
            lines = [ray]
        elif spec.shape == "ruler":
            lines = [ray, (ray + 180) % 360]
        elif spec.turn:
            lines = [(table.beak4 + 0 * place) % 360.0]  # wave 2 T2: ring 4's beak turns with ring 1, it meets ring 1 at one angle
        else:
            lines = [(table.beak1 - (table.rowmid[place] - table.beak4) + 0 * sigma) % 360]
        items = table.rings[spec.ring]
        pieces = table.pieces(spec.piece) if spec.ring == 3 else readback.PieceTable.of(items, spec.piece)
        tolerance = tol * readback.CLICK
        ncell = NPOS * spec.ndelta
        found: list[set] = [set() for _ in range(ncell)]
        glyph_at: list[list] = [[] for _ in lines]
        for k, psi in enumerate(lines):
            near = (((psi[..., None] - pieces.lo + tolerance) % 360) < ((pieces.hi - pieces.lo) % 360 + 2 * tolerance)).reshape(ncell, -1)
            for cell, angle in enumerate(psi.reshape(-1)):
                glyph = table.ring4_glyph(float(angle))
                glyph_at[k].append(glyph)
                for entry in {*np.nonzero(near[cell])[0].tolist(), pieces.pick_index(float(angle))}:
                    for reading in pieces.readings[entry]:
                        found[cell].add(self.dress(reading))
                        if glyph:
                            found[cell].add(self.dress((glyph, *reading)))
        first = lines[0].reshape(-1)
        self.pick = [self.dress(pieces.pick(float(a))) for a in first]
        self.pick_glyph = glyph_at[0]
        self.cores = sorted(set().union(*found))
        sets: dict[frozenset, int] = {}
        self.cell_col = np.array([sets.setdefault(frozenset(c), len(sets)) for c in found], dtype=np.int32)
        position = {core: k for k, core in enumerate(self.cores)}
        self.coresets = [sorted(position[c] for c in s) for s in sets]
        self.longest = readback.FOREIGN_SPAN * max(len(c) for c in self.cores) + 2

    def dress(self, core: tuple) -> tuple:
        return ("e", *core, "e") if self.spec.bench else tuple(core)

    def weights(self, rows: list[tuple[tuple, ...]], ratio, q_anchor: bool = False) -> np.ndarray:
        """
        W[row, column]: the best P(span | a core of the column) / P(span | book units) over the row's readings,
        float32. q_anchor: a span with q only from a core with q (q is never a foreign unit: only qokar has it).
        """
        by_last: dict[str, list[int]] = {}
        for k, core in enumerate(self.cores):
            by_last.setdefault(core[-1], []).append(k)
        width = max(len(s) for s in self.coresets)
        index = np.full((len(self.coresets), width), len(self.cores))
        for col, members in enumerate(self.coresets):
            index[col, : len(members)] = members
        out = np.zeros((len(rows), len(self.coresets)), dtype=np.float32)
        values = np.zeros(len(self.cores) + 1)
        for r, readings in enumerate(rows):
            best = None
            for span in readings:
                values[:] = 0.0
                anchored = q_anchor and "q" in span
                for k in by_last.get(span[-1], ()):
                    if anchored and "q" not in self.cores[k]:
                        continue
                    if len(self.cores[k]) <= len(span) <= readback.FOREIGN_SPAN * len(self.cores[k]) + 2:
                        values[k] = ratio(span, self.cores[k])
                row = values[index].max(1).astype(np.float32)
                best = row if best is None else np.maximum(best, row)
            out[r] = best
        return out


# ---- the native library ----


class Ctx(ctypes.Structure):
    _fields_ = [  # noqa: RUF012
        ("unigram", f32p), ("bigram", f32p), ("powers", f32p), ("slip_share", f32p), ("slip_k", i32p),
        ("log_unigram", f64p), ("log_bigram", f64p), ("err", ctypes.c_float), ("log2_err", ctypes.c_double), ("n_slip", ctypes.c_int32),
        ("n_words", ctypes.c_int32), ("n_lines", ctypes.c_int32), ("n_types", ctypes.c_int32), ("n_rows", ctypes.c_int32),
        ("word_type", i32p), ("line_start", i32p), ("type_len", i32p), ("type_feat", i32p),
        ("span_off", i32p), ("span_a", i32p), ("span_b", i32p), ("span_row", i32p), ("row_views", u64p),
        ("n_views", ctypes.c_int32), ("view_ndelta", i32p), ("view_disc", i32p), ("view_ncols", i32p), ("view_cell_off", i32p),
        ("cell_col", i32p), ("pick_core", i32p), ("pick_glyph", i32p), ("view_w_off", i64p), ("W", f32p), ("logW", f32p),
        ("core_off", i32p), ("core_units", i32p),
        ("running", i32p), ("unit_place", i32p), ("unit_class", i32p), ("mark_unit", i32p), ("find4", i32p), ("nz_off", i32p), ("nz_col", i32p),
    ]


class Keys(ctypes.Structure):
    _fields_ = [("ev_reset", i32p), ("ev_turn", i32p), ("ev_origin", i32p), ("page_in", i32p), ("line_in", i32p)]  # noqa: RUF012


class Work(ctypes.Structure):
    _fields_ = [  # noqa: RUF012
        ("alpha", f32p), ("layers", f32p), ("before", f32p), ("tmp", f32p), ("slip", f32p), ("x1", f32p), ("x2", f32p), ("mass", f32p),
        ("vw", i32p), ("col", i32p), ("nx", i32p), ("wmap", i32p), ("wkey", i32p), ("wmap0", i32p),
        ("dl", f64p), ("dbest", f64p), ("dtmp", f64p), ("dgain", f64p), ("dalt", f64p), ("dtrail", i32p), ("dcame", i32p), ("dfrom1", i32p), ("dfrom2", i32p),
        ("act", u8p), ("dirty", ctypes.c_long), ("bk_off", i32p), ("bk_at", i32p), ("bk_view", i32p), ("bk_cap", ctypes.c_long),
        ("kalpha", f32p), ("klayers", f32p), ("kbefore", f32p), ("ktmp", f32p), ("kslip", f32p), ("kx1", f32p), ("kx2", f32p), ("kmass", f32p),
        ("kact", u8p), ("kS", ctypes.c_int32),
    ]


def variant() -> str:
    """The build this machine runs: aarch64, x86_64_fma (FMA in the CPU flags) or x86_64 (fused multiply-add in software)."""
    arch = {"arm64": "aarch64", "amd64": "x86_64"}.get(platform.machine().lower(), platform.machine().lower())
    if arch != "x86_64":
        return arch
    try:
        flags = next(line for line in Path("/proc/cpuinfo").read_text().splitlines() if line.startswith("flags"))
    except (OSError, StopIteration):
        return arch
    return "x86_64_fma" if " fma " in flags + " " else arch


def load(name: str | None = None) -> ctypes.CDLL:
    """
    The shared object for this machine (or the variant `name`) from wheel_vm_lib.py (built by build_wheel_vm.py),
    through a memfd.

    Raises:
        VmError: No build, a stale build of wheel_vm.c, a hash that does not match, or a different ABI.
    """
    import wheel_vm_lib as built

    if SOURCE.exists() and hashlib.sha256(SOURCE.read_bytes()).hexdigest() != built.SOURCE_SHA256:
        raise VmError("wheel_vm.c changed since the build: run build_wheel_vm.py build")
    name = name or variant()
    entry = built.LIBRARIES.get(name)
    if entry is None:
        raise VmError(f"no build for {name}")
    blob = base64.b64decode(entry["data"])
    if hashlib.sha256(blob).hexdigest() != entry["sha256"]:
        raise VmError(f"sha256 of the {name} build does not match")
    fd = os.memfd_create("wheel_vm")
    os.write(fd, blob)
    lib = ctypes.CDLL(f"/proc/self/fd/{fd}")
    lib.vm_abi.restype = ctypes.c_int32
    lib.vm_sizes.restype = ctypes.c_int32
    lib.vm_sizes.argtypes = [ctypes.c_int32]
    if lib.vm_abi() != ABI or lib.vm_sizes(0) != ctypes.sizeof(Ctx) or lib.vm_sizes(1) != ctypes.sizeof(Keys) or lib.vm_sizes(2) != ctypes.sizeof(Work):
        raise VmError("native ABI does not match wheel_vm.py")
    ctx, keys, work = ctypes.POINTER(Ctx), ctypes.POINTER(Keys), ctypes.POINTER(Work)
    lib.vm_score.restype = ctypes.c_int32
    lib.vm_score.argtypes = [ctx, i32p, keys, i32p, ctypes.c_int32, ctypes.c_int32, f64p, f64p, u8p, work]
    lib.vm_decode.restype = ctypes.c_int32
    lib.vm_decode.argtypes = [ctx, i32p, keys, i32p, ctypes.c_int32, i32p, i32p, i32p, work]
    lib.vm_forward.restype = ctypes.c_int32
    lib.vm_forward.argtypes = [ctx, i32p, keys, i32p, i32p, ctypes.c_int32, i32p, i32p, ctypes.c_int32, i32p, ctypes.c_int32, i32p, ctypes.c_int32, i32p, ctypes.c_int32, i32p, i32p]
    lib.name = name
    return lib


_LIB: ctypes.CDLL | None = None


def lib() -> ctypes.CDLL:
    global _LIB
    if _LIB is None:
        _LIB = load()
    return _LIB


def ptr(a: np.ndarray | None, kind=i32p):
    return None if a is None else a.ctypes.data_as(kind)


# ---- the machine's world as arrays ----


class Machine:
    """
    One page (geo_readback.Page), one wheel (geo_readback.WheelTable), one unit (letter / verbose), the views named,
    the language (geo_readback.LatinModel): every table the C side reads, kept alive here, and the calls.
    q_anchor (RemoteFox, P-C: every q is copied from qokar): a word with q is read only where a line crosses qokar
    and writes a piece with q that fits the word (its spans with q from cores with q, no slip); the other states
    of the word are cut (a line with no such state scores -inf). Off by default (wave 1's numbers).
    """

    def __init__(self, world: readback.World, page: readback.Page, table: readback.WheelTable, unit: str, views: list[str], tol: float = search_result.TOL, reader: readback.Reader | None = None, q_anchor: bool = False) -> None:
        self.world, self.page, self.table, self.unit, self.tol = world, page, table, unit, tol
        self.q_anchor = q_anchor
        self.reader = reader or readback.Reader(world, tol, legacy.Progress(None, 0))
        if len(views) > 64:
            raise VmError(f"{len(views)} views: at most 64 (a row's views are one 64-bit mask)")
        self.specs = [ViewSpec.parse(v) for v in views]
        self.names = [s.name for s in self.specs]
        self.ids = {name: k for k, name in enumerate(self.names)}
        self.views = [View(s, table, tol) for s in self.specs]
        self._language()
        self._page()
        self._views()
        self._wheel()
        self.ctx = Ctx(**{name: self._field(name) for name, _ in Ctx._fields_})
        self.work = shared_work()

    def _field(self, name):
        value = getattr(self, "_" + name)
        if isinstance(value, np.ndarray):
            kind = {np.int32: i32p, np.int64: i64p, np.uint64: u64p, np.float32: f32p, np.float64: f64p}[value.dtype.type]
            return ptr(value, kind)
        return value

    def _language(self) -> None:
        lm = self.world.lm
        lengths = ((1, 1.0),) if self.unit == "verbose" else lm.slip_lengths
        self._unigram = np.ascontiguousarray(lm.p_unigram, dtype=np.float32)
        self._bigram = np.ascontiguousarray(lm.p_bigram, dtype=np.float32)
        self._powers = np.ascontiguousarray(np.array([lm.power(k) for k, _ in lengths], dtype=np.float32))
        self._slip_share = np.array([share for _, share in lengths], dtype=np.float32)
        self._slip_k = np.array([k for k, _ in lengths], dtype=np.int32)
        self._log_unigram = np.ascontiguousarray(lm.unigram, dtype=np.float64)
        self._log_bigram = np.ascontiguousarray(lm.bigram, dtype=np.float64)
        self._err = float(np.float32(readback.ERR))
        self._log2_err = float(np.log2(readback.ERR))
        self._n_slip = len(lengths)

    def unit_id(self, unit: str) -> int:
        if unit not in self.vocab:
            self.vocab[unit] = len(self.vocab)
            self.units.append(unit)
        return self.vocab[unit]

    def _page(self) -> None:
        page = self.page
        self.vocab: dict[str, int] = {}
        self.units: list[str] = []
        types = page.types
        canon = [readback.Page.canonical(r) for r in types]
        longest = max(v.longest for v in self.views)
        rows: dict[tuple, int] = {}
        span_a, span_b, span_row, span_off = [], [], [], [0]
        feats = []
        for readings, units in zip(types, canon):
            n = len(units)
            if self.unit == "verbose":
                key = ("v", readings)
                rows.setdefault(key, len(rows))
                span_a.append(0)
                span_b.append(n)
                span_row.append(rows[key])
            else:
                for a in range(n):
                    for b in range(a + 1, min(n, a + longest) + 1):
                        key = ("l", units[a:b])
                        rows.setdefault(key, len(rows))
                        span_a.append(a)
                        span_b.append(b)
                        span_row.append(rows[key])
            span_off.append(len(span_a))
            feats.append(self.features(units))
            for u in units:
                self.unit_id(u)
        self.rows = list(rows)
        self._n_words, self._n_lines, self._n_types, self._n_rows = page.size, len(page.lines), len(types), len(rows)
        self._word_type = np.array(page.type_of, dtype=np.int32)
        self._line_start = np.array([*page.line_start, page.size], dtype=np.int32)
        self._type_len = np.array([len(u) for u in canon], dtype=np.int32)
        self._type_feat = np.array(feats, dtype=np.int32).reshape(-1)
        self._span_off = np.array(span_off, dtype=np.int32)
        self._span_a = np.array(span_a, dtype=np.int32)
        self._span_b = np.array(span_b, dtype=np.int32)
        self._span_row = np.array(span_row, dtype=np.int32)

    def features(self, units: tuple[str, ...]) -> list[int]:
        """
        len, cipherlast, cipherclass, i-count of a final a+i+n, the same three without the last unit, letters lost to
        a slip, trailing e (up to 3), cipherlast and cipherclass without the last 1, 2, 3 units, 1 where the word must
        be read without a slip (q anchor), else 0.
        """
        def last(us):
            return (self.table.place_of(us[-1]) or 0, int(us[-1] in readback.STEP_CLASS)) if us else (0, 0)

        icount = next((c for c, u in A_FAMILY_N.items() if units and units[-1] == u), 0)
        lost = 1 if self.unit == "verbose" else max(1, round(len(units) * (1 - readback.FOREIGN)))
        trail = 0
        while trail < 3 and trail < len(units) and units[-1 - trail] == "e":
            trail += 1
        cut = [x for c in (1, 2, 3) for x in last(units[:-c])]
        return [len(units), *last(units), icount, len(units) - 1, *last(units[:-1]), lost, trail, *cut, int(self.q_anchor and "q" in units)]

    def _views(self) -> None:
        ratio = self.reader.span_ratio
        spans = [list(key[1]) if key[0] == "v" else [key[1]] for key in self.rows]
        cores: dict[tuple, int] = {}
        offs, cols, picks, glyphs, w_off, Ws = [0], [], [], [], [0], []
        row_views = np.zeros(len(self.rows), dtype=np.uint64)
        for v, view in enumerate(self.views):
            W = view.weights(spans, ratio, self.q_anchor) if spans else np.zeros((0, len(view.coresets)), dtype=np.float32)
            row_views |= (W.max(1) > 0).astype(np.uint64) << np.uint64(v) if len(W) else 0
            Ws.append(W.reshape(-1))
            w_off.append(w_off[-1] + W.size)
            cols.append(view.cell_col)
            picks.append(np.array([cores.setdefault(c, len(cores)) for c in view.pick], dtype=np.int32))
            glyphs.append(np.array([self.unit_id(g) if g else -1 for g in view.pick_glyph], dtype=np.int32))
            offs.append(offs[-1] + len(view.cell_col))
        self.cores = list(cores)
        self._row_views = row_views
        self._n_views = len(self.views)
        self._view_ndelta = np.array([v.spec.ndelta for v in self.views], dtype=np.int32)
        self._view_disc = np.array([v.spec.disc for v in self.views], dtype=np.int32)
        self._view_ncols = np.array([len(v.coresets) for v in self.views], dtype=np.int32)
        self._view_cell_off = np.array(offs, dtype=np.int32)
        self._cell_col = np.concatenate(cols).astype(np.int32)
        self._pick_core = np.concatenate(picks).astype(np.int32)
        self._pick_glyph = np.concatenate(glyphs).astype(np.int32)
        self._view_w_off = np.array(w_off[:-1], dtype=np.int64)
        self._W = np.concatenate(Ws).astype(np.float32) if Ws else np.zeros(1, dtype=np.float32)
        nz_off, nz_col = [], []
        for v, view in enumerate(self.views):
            W = Ws[v].reshape(len(self.rows), len(view.coresets))
            rows, cols = np.nonzero(W)
            counts = np.bincount(rows, minlength=len(self.rows))
            nz_off.append(len(nz_col) + np.concatenate([[0], np.cumsum(counts)]))
            nz_col += cols.tolist()
        self._nz_off = np.concatenate(nz_off).astype(np.int32) if nz_off else np.zeros(1, dtype=np.int32)
        self._nz_col = np.array(nz_col or [0], dtype=np.int32)
        with np.errstate(divide="ignore"):
            self._logW = np.log2(self._W)
        core_units, core_off = [], [0]
        for core in self.cores:
            core_units += [self.unit_id(u) for u in core]
            core_off.append(len(core_units))
        self._core_off = np.array(core_off, dtype=np.int32)
        self._core_units = np.array(core_units or [0], dtype=np.int32)

    def _wheel(self) -> None:
        self._running = np.array(self.table.running, dtype=np.int32)
        marks = [self.unit_id(A_FAMILY_N[c]) if c else self.unit_id("e") for c in range(4)]
        self._mark_unit = np.array(marks, dtype=np.int32)
        self._unit_place = np.array([p if (p := self.table.place_of(u)) is not None else -1 for u in self.units], dtype=np.int32)
        self._unit_class = np.array([int(u in readback.STEP_CLASS) for u in self.units], dtype=np.int32)
        self._find4 = find4_table(self.table)

    def keys(self, events: tuple[np.ndarray, np.ndarray, np.ndarray] | None = None, page_in=None, line_in=None) -> KeyArrays:
        return KeyArrays(events, page_in, line_in, self.page.size, len(self.page.lines))

    def assemble(self, text: str) -> np.ndarray:
        return assemble(text, self.ids)

    def score(self, program: np.ndarray, keys: KeyArrays, settings: np.ndarray | None = None, mode: int = 0) -> tuple:
        """mode 0: (scale per word, explained per word); 1: log2 score per setting; 2: per line x setting."""
        settings = np.zeros((1, NSLOT), dtype=np.int32) if settings is None else np.ascontiguousarray(settings, dtype=np.int32).reshape(-1, NSLOT)
        n = len(settings)
        out = np.zeros(n if mode < 2 else n * len(self.page.lines))
        scale = np.zeros(self.page.size)
        explained = np.zeros(self.page.size, dtype=np.uint8)
        started = time.perf_counter()
        code = lib().vm_score(ctypes.byref(self.ctx), ptr(program), ctypes.byref(keys.s), ptr(settings), n, mode, ptr(out, f64p), ptr(scale, f64p), ptr(explained, u8p), ctypes.byref(self.work.s))
        self.last_native = time.perf_counter() - started
        if code:
            raise VmError(f"vm_score: {code}")
        if mode == 0:
            return scale, explained.astype(bool)
        return out if mode == 1 else out.reshape(len(self.page.lines), n)

    def decode(self, program: np.ndarray, keys: KeyArrays, setting: np.ndarray | None = None, per_line: bool = False) -> tuple[list, np.ndarray]:
        """
        The best path: per word its letters (None = a slip) and the state before and after it. setting: one vector
        for the page, or with per_line one per line (n_lines x NSLOT) for LINE's search registers.
        """
        maxlen = lib().vm_sizes(3)
        setting = np.zeros(NSLOT * max(1, len(self.page.lines)), dtype=np.int32) if setting is None else np.ascontiguousarray(setting, dtype=np.int32).reshape(-1)
        letters = np.zeros(self.page.size * maxlen, dtype=np.int32)
        count = np.zeros(self.page.size, dtype=np.int32)
        state = np.zeros(2 * self.page.size, dtype=np.int32)
        code = lib().vm_decode(ctypes.byref(self.ctx), ptr(program), ctypes.byref(keys.s), ptr(setting), int(per_line), ptr(letters), ptr(count), ptr(state), ctypes.byref(self.work.s))
        if code:
            raise VmError(f"vm_decode: {code}")
        out = [None if count[t] < 0 else tuple(int(x) for x in letters[t * maxlen : t * maxlen + count[t]]) for t in range(self.page.size)]
        return out, state.reshape(-1, 2)

    @staticmethod
    def registers(program: np.ndarray, state: int) -> dict[str, int] | None:
        """A hidden state of the reading back as its cursor registers (P, and R, G, C where the program moves them)."""
        if state < 0:
            return None
        out = {"P": state % NPOS}
        state //= NPOS
        for name in "RGC":
            size = max(1, int(program[H["n" + name]]))
            if size > 1:
                out[name] = state % size
            state //= size
        return out

    def forward(self, program: np.ndarray, keys: KeyArrays, plain: list[int], lengths: list[int] | None = None, word_end: list[int] | None = None, setting=None, per_line=False, marks=None) -> tuple[list[tuple[str, ...]], list[int]]:
        """Latin -> cipher words (and the letters every word took)."""
        n_words = len(lengths) if lengths is not None else len(word_end)
        plain_a = np.array(plain or [0], dtype=np.int32)
        cap = 64 * max(1, len(plain))
        out = np.zeros(cap, dtype=np.int32)
        ends = np.zeros(n_words, dtype=np.int32)
        taken = np.zeros(n_words, dtype=np.int32)
        setting = np.zeros(NSLOT * max(1, len(self.page.lines)), dtype=np.int32) if setting is None else np.ascontiguousarray(setting, dtype=np.int32).reshape(-1)
        line_w = np.array(self.page.line_start, dtype=np.int32)
        started = time.perf_counter()
        code = lib().vm_forward(ctypes.byref(self.ctx), ptr(program), ctypes.byref(keys.s), ptr(setting), ptr(plain_a), len(plain), ptr(np.array(word_end, dtype=np.int32)) if word_end is not None else None,
                                ptr(np.array(lengths, dtype=np.int32)) if lengths is not None else None, n_words, ptr(line_w), len(line_w), ptr(np.array(marks, dtype=np.int32)) if marks is not None else None,
                                int(per_line), ptr(out), cap, ptr(ends), ptr(taken))
        self.last_native = time.perf_counter() - started
        if code in (-6, -7):
            word = int(np.flatnonzero(taken < 0)[0])
            letter = int(ends[word]) if code == -6 else None
            raise Unwritable(code, word, letter, plain[letter] if letter is not None else None)
        if code < 0:
            raise VmError(f"vm_forward: {code}")
        words, at = [], 0
        for end in ends:
            words.append(tuple(self.units[u] for u in out[at:end]))
            at = int(end)
        return words, [int(x) for x in taken]


def find4_table(table: readback.WheelTable) -> np.ndarray:
    """
    For every row place: where ring 4 carries the same glyph, the first copy clockwise from the beak of ring 4, as
    row positions from the beak (the ray at P + j when the beak points at P); -1 where ring 4 has no such glyph.
    """
    out = np.full(NPLACE, -1, dtype=np.int32)
    for place in range(NPLACE):
        key = table.rowkey[place]
        copies = sorted((item for item in table.rings[4] if item.key == key), key=lambda item: (item.middle - table.beak4) % 360)
        if copies:
            target = (table.rowmid[0] + (copies[0].middle - table.beak4)) % 360
            out[place] = int(np.argmin(readback.circular(table.rowmid - target)))
    return out



class KeyArrays:
    def __init__(self, events, page_in, line_in, n_words: int, n_lines: int) -> None:
        if events is not None:
            reset, turn, origin = events
            self.reset = np.ascontiguousarray(reset, dtype=np.int32)
            self.turn = np.ascontiguousarray(turn, dtype=np.int32)
            self.origin = np.ascontiguousarray(origin, dtype=np.int32)
        else:
            self.reset = self.turn = self.origin = None
        self.page_in = np.zeros(NSLOT, dtype=np.int32) if page_in is None else np.ascontiguousarray(page_in, dtype=np.int32)
        self.line_in = np.zeros(NSLOT * max(1, n_lines), dtype=np.int32) if line_in is None else np.ascontiguousarray(line_in, dtype=np.int32).reshape(-1)
        self.s = Keys(ptr(self.reset), ptr(self.turn), ptr(self.origin), ptr(self.page_in), ptr(self.line_in))


_WORK: WorkBuffers | None = None


def shared_work() -> WorkBuffers:
    global _WORK
    if _WORK is None:
        _WORK = WorkBuffers()
    return _WORK


class WorkBuffers:
    """The C side's scratch for the largest state space (MAXS states x 17 classes), allocated once."""

    def __init__(self) -> None:
        maxlen, maxs, cache = lib().vm_sizes(3), lib().vm_sizes(4), lib().vm_sizes(5)
        sz = maxs * NC
        f = lambda n: np.zeros(n, dtype=np.float32)  # noqa: E731
        i = lambda n: np.zeros(n, dtype=np.int32)  # noqa: E731
        d = lambda n: np.zeros(n, dtype=np.float64)  # noqa: E731
        self.arrays = {
            "alpha": f(sz), "layers": f((maxlen + 1) * sz), "before": f(sz), "tmp": f(sz), "slip": f(sz), "x1": f(sz), "x2": f(sz), "mass": f(sz),
            "vw": i(sz), "col": i(sz), "nx": i(sz), "wmap": i((cache + 1) * sz), "wkey": i(5 * (cache + 1)), "wmap0": i(sz),
            "dl": d(sz), "dbest": d((maxlen + 1) * sz), "dtmp": d(sz), "dgain": d(sz), "dalt": d(sz), "dtrail": i((maxlen + 1) * sz * 3), "dcame": i(sz), "dfrom1": i(sz), "dfrom2": i(sz),
            "act": np.zeros((maxlen + 8) * maxs, dtype=np.uint8),
            "bk_off": i(BUCKETS), "bk_at": i(sz), "bk_view": i(64),
            "kalpha": f(sz * KB), "klayers": f((maxlen + 1) * sz * KB), "kbefore": f(sz * KB), "ktmp": f(sz * KB), "kslip": f(sz * KB),
            "kx1": f(sz * KB), "kx2": f(sz * KB), "kmass": f(sz * KB), "kact": np.zeros((maxlen + 8) * maxs, dtype=np.uint8),
        }
        kinds = dict(Work._fields_)
        self.s = Work(**{name: ptr(a, kinds[name]) for name, a in self.arrays.items()}, dirty=sz, bk_cap=BUCKETS, kS=0)


# ---- wave 1 as programs ----

def wave1_views() -> list[str]:
    return [ViewSpec(3, piece, shape).name for shape in readback.SHAPES for piece in readback.PIECES]


def wave1_program(machine: readback.Machine) -> str:
    """One machine of geo_readback (wave 1) in the text form."""
    b, m = machine.batch, machine.member
    view = ViewSpec(3, b.piece, b.shape).name
    w1 = {"none": "none", "one": "one", "quarter": "quarter", "running": "running", "letter": "letter"}.get(b.step, "word")
    letter_step = {"one": "step 1", "quarter": "step 17", "running": "step run", "letter": "step letter"}.get(b.step)
    word_step = {"length": "step length", "wordlast": "step wordlast", "cipherlast": "step cipherlast", "cipherclass": "step cipherclass"}.get(b.step)
    lines = [
        f"program wave1 {machine.describe()}",
        f"unit {b.unit}",
        f"slip wave1 {w1}",
        f"sense {m.sense:+d}",
        "page:",
        f"  set DIR {m.direction}",
        "word0:",
        "  colkey",
        "letter:",
        "  find",
        f"  emit {view}" + (" glyph" if b.unit == "verbose" else ""),
    ]
    if letter_step:
        lines.append(f"  {letter_step}")
    if word_step:
        lines += ["word:", f"  {word_step}"]
    return "\n".join(lines) + "\n"


class Reader:
    """geo_readback.Reader's run_batch through the interpreter: same arguments, same numbers."""

    def __init__(self, world: readback.World, tol: float = search_result.TOL) -> None:
        self.world = world
        self.tol = tol
        self.reader = readback.Reader(world, tol, legacy.Progress(None, 0))
        self.machines: dict[tuple, Machine] = {}

    def machine(self, page: readback.Page, table: readback.WheelTable, unit: str) -> Machine:
        key = (id(page), table.name, unit)
        if key not in self.machines:
            self.machines[key] = Machine(self.world, page, table, unit, wave1_views(), self.tol, self.reader)
        return self.machines[key]

    def run_batch(self, page: readback.Page, table: readback.WheelTable, batch: readback.Batch) -> tuple[np.ndarray, np.ndarray]:
        """The 48 machines of a batch: log2 likelihood ratio and the words explained (geo_readback.Reader.run_batch)."""
        vm = self.machine(page, table, batch.unit)
        totals = np.zeros(len(readback.MEMBERS))
        explained = np.zeros((len(readback.MEMBERS), page.size), dtype=bool)
        for k, member in enumerate(readback.MEMBERS):
            program = vm.assemble(wave1_program(readback.Machine(batch, member)))
            scale, expl = vm.score(program, vm.keys(page.events(table, member)))
            total = np.float64(0.0)
            for x in np.log2(scale):
                total += x
            totals[k] = total
            explained[k] = expl
        return totals, explained

    def decode(self, page: readback.Page, table: readback.WheelTable, machine: readback.Machine) -> list:
        """geo_readback.decode: per word its letters (verbose: one letter), None for a slip."""
        vm = self.machine(page, table, machine.batch.unit)
        program = vm.assemble(wave1_program(machine))
        read, _ = vm.decode(program, vm.keys(page.events(table, machine.member)))
        return [r if r is None else (r[0] if machine.batch.unit == "verbose" else r) for r in read]

    def forward(self, page: readback.Page, table: readback.WheelTable, machine: readback.Machine, plain: list[tuple[int, ...]], lengths: list[int] | None = None) -> list[tuple[str, ...]]:
        """geo_readback.forward without the scribe: the words the machine writes."""
        vm = self.machine(page, table, machine.batch.unit)
        program = vm.assemble(wave1_program(machine))
        keys = vm.keys(page.events(table, machine.member))
        stream = [letter for word in plain for letter in word]
        if lengths is not None:
            words, _ = vm.forward(program, keys, stream, lengths=lengths)
        else:
            ends = list(itertools.accumulate(len(w) for w in plain))
            words, _ = vm.forward(program, keys, stream, word_end=ends)
        return words


# ---- RemoteFox's bounded space ----

HUMAN_AXES = {
    "discs": ("12|34", "1|2|34", "1|2|3|4"),
    "input": ("row", "ring4"),
    "quarters": ("none", "per letter"),
    "direction": (1, -1),
    "counter": ("same", "opposite", "glyph"),
    "output": ("ring3", "ring1", "graph"),
    "piece": ("whole", "before", "after"),
    "shape": ("thread", "ruler", "beak"),
    "step": ("none", "+1 letter", "-1 letter", "+17 letter", "-17 letter", "+1 word", "-1 word", "+17 word", "-17 word", "align letter", "align word"),
    "place16": ("copy", "bench", "beak"),
    "count": ("none", "i state", "i turn", "i ring", "e state", "e turn"),
    "unit": ("letter", "verbose"),
}
PHASES = {"A": ("none",), "B": ("+1 letter", "-1 letter", "+17 letter", "-17 letter", "+1 word", "-1 word", "+17 word", "-17 word"), "C": ("align letter", "align word")}
GRAPH_HANDS = "1,3,3,2"  # RemoteFox's reading of the hands, 12 Oct: 1 -> 2 (and 4), 2 -> 4, 3 -> 4, 4 -> 3; the first edge taken


def phase_of(step: str) -> str:
    return next(phase for phase, steps in PHASES.items() if step in steps)


def dead(a: dict) -> str | None:
    """Why a combination of the axes cannot be a machine (None: it can)."""
    if a["input"] == "ring4":
        return "find on ring 4: ring 4 has no counter-sign for row places 9 and 16 (no ring has all 17), the letter there cannot be written (RemoteFox 26 Oct: the family is out)"
    if a["quarters"] != "none" and a["output"] == "graph":
        return "one graph register: quarters per letter and the ring by the graph do not go together"
    if a["discs"] == "1|2|3|4" and a["output"] == "ring1":
        return "ring 1 output: 1|2|3|4 reads as 12|34 (ring 1 stands, ring 3's own disc unused)"
    if a["unit"] == "verbose" and a["step"].endswith("word"):
        return "verbose: a word is one letter, a step per word is the step per letter"
    if not writes_q(a):
        return "never writes q: no line of the program crosses qokar's q on ring 1 (RemoteFox, P-C: every q of the book is copied from qokar)"
    return None


_Q_CELLS: dict[tuple, np.ndarray] = {}


def q_cells(piece: str, shape: str, turn: bool) -> np.ndarray:
    """Ring 1's cells (rho x d, 68 x 68) whose written piece (the line's cut, as vm_forward writes) holds q; real wheel."""
    key = (piece, shape, turn)
    if key not in _Q_CELLS:
        view = View(ViewSpec(1, piece, shape, turn=turn), readback.WheelTable.real(), search_result.TOL)
        _Q_CELLS[key] = np.array(["q" in c for c in view.pick]).reshape(NPOS, NPOS)
    return _Q_CELLS[key]


def writes_q(a: dict) -> bool:
    """
    Can the program of `a` write a piece with q at all, under any start, B and letter? Only ring 1 has q (qokar), so
    ring 1 must be an output (output ring1, or `i ring` with marker 1) and some cell its find and emit reach must cut
    q (wheel_vm.c: Q = P + (place - P) mod 17, or 17 x quarter + place under quarters per letter; place 16 (index 15)
    under `beak` Q = P, under `bench` written from ring 3; +34 the counter; rho = P when ring 1 turns, else 0).
    """
    if a["output"] != "ring1" and a["count"] != "i ring":
        return False
    turn = a["discs"] == "1|2|34"
    cells = q_cells(a["piece"], a["shape"], turn)
    shift = 34 if a["counter"] == "opposite" else 0
    for p in range(NPOS):
        rho = p if turn else 0
        targets = range(NPOS) if a["quarters"] == "per letter" else (p + (place - p) % NPLACE for place in range(NPLACE))
        for q in targets:
            if q % NPLACE == 15:
                if a["place16"] == "bench":
                    continue
                if a["place16"] == "beak":
                    q = p
            if cells[rho, (q + shift - rho) % NPOS]:
                return True
    return False


def human_space(phase: str | None = None):
    """Every combination of HUMAN_AXES (of one phase), as dicts; dead ones included (dead() says why)."""
    names = list(HUMAN_AXES)
    for values in itertools.product(*HUMAN_AXES.values()):
        axes = dict(zip(names, values))
        if phase is None or phase_of(axes["step"]) == phase:
            yield axes


def human_views(piece: str, shape: str) -> list[str]:
    return [f"r3.{piece}.{shape}.d68", f"r1.{piece}.{shape}", f"r4.{piece}.{shape}.d68", f"r3.{piece}.{shape}.d68.s2", f"r3.{piece}.{shape}.d68.bench", f"r1.{piece}.{shape}.turn"]


def human_program(a: dict) -> str:
    """
    The program of one combination. Registers: ORIGIN (and D2 for 1|2|3|4) from the page's inputs (the caller runs
    the page under each), B searched per line (search slot 0); the cursor starts at B every line.
    """
    piece, shape = a["piece"], a["shape"]
    own = a["discs"] == "1|2|3|4"
    r3 = f"r3.{piece}.{shape}.d68" + (".s2" if own else "")
    views = {"ring3": r3, "ring1": f"r1.{piece}.{shape}" + (".turn" if a["discs"] == "1|2|34" else "")}
    head = [f"unit {a['unit']}", "slip exact", f"sense {-1 if a['discs'] == '1|2|34' else 1:+d}"]
    dynamic = []
    letter = ["  find ring4" if a["input"] == "ring4" else "  find"]
    word: list[str] = []
    graph_letter = a["quarters"] == "per letter"
    if graph_letter:
        dynamic.append("G=4")
        head.append("graph next=1,2,3,0 quarter=0,1,2,3")
    if a["output"] == "graph" or a["count"] == "i ring":
        dynamic.append("R=3")
        head.append(f"ringview 0={views['ring1']} 1={r3} 2=r4.{piece}.{shape}.d68")
    if a["output"] == "graph":
        dynamic.append("G=4")
        head.append(f"graph next={GRAPH_HANDS} ring=0,1,2,1")
    if a["count"] == "i ring":
        head.append("markring 1=0 2=1 3=2")
    if dynamic:
        head.append("dynamic " + " ".join(sorted(set(dynamic))))
    if a["place16"] == "bench":
        head.append(f"op 15 view {r3.replace('.s2', '')}.bench" if not own else f"op 15 view r3.{piece}.{shape}.d68.bench")
    elif a["place16"] == "beak":
        head.append("op 15 beak")
    target = "R" if a["output"] == "graph" or a["count"] == "i ring" else views[a["output"]]
    emit = f"  emit {target}" + (" +34" if a["counter"] == "opposite" else "") + (" glyph" if a["counter"] == "glyph" else "")
    letter.append(emit)
    step = a["step"]
    if step != "none":
        kind, when = step.split()
        line = "  align last" if kind == "align" else f"  step {kind}"
        (letter if when == "letter" else word).append(line)
    if graph_letter:
        letter.append("  graph_step")
    marks = {"i state": "mark p3 none", "i turn": "mark free turn", "i ring": "mark free ring", "e state": "mark p3 none e", "e turn": "mark free turn e"}
    if a["count"] in marks:
        word.append("  " + marks[a["count"]])
    if a["output"] == "graph":
        word.append("  graph_step")
    page = ["page:", f"  set DIR {a['direction']}", "  set ORIGIN page 0"] + (["  set D2 page 1"] if own else [])
    line = ["line:", "  set B search 0", "  reset cursor"]
    if a["output"] == "graph" or a["count"] == "i ring":
        line.append("  set R 1" if a["output"] != "ring1" else "  set R 0")
    return "\n".join(head + page + line + ["letter:"] + letter + (["word:"] + word if word else [])) + "\n"


# ---- floor 1: the reading back, programs ordered by the excess ----

STARTS = tuple((origin, 0, 0, 0) for origin in range(NPLACE))
LINE_SETTINGS = np.array([[b, 0, 0, 0] for b in range(NPOS)], dtype=np.int32)
NULL_SEED = 2610


def random_words(words: list[tuple[str, ...]], rng: random.Random) -> list[tuple[str, ...]]:
    """Random words of the same lengths: every unit of the words dealt to another place among them."""
    units = [u for w in words for u in w]
    rng.shuffle(units)
    out, at = [], 0
    for w in words:
        out.append(tuple(units[at : at + len(w)]))
        at += len(w)
    return out


def random_words_page(page: readback.Page, seed: int = NULL_SEED) -> readback.Page:
    """
    The page's random words on its lines, from every word's first canonical reading (what the letter unit reads; a
    verbose machine reads every reading of the page and only the canonical one of the null, which favours the page).
    """
    words = [readback.Page.canonical(w) for w in page.words]
    return page.with_lines(readback.laid_out(random_words(words, random.Random(seed)), page))


@dataclass(frozen=True)
class Ranked:
    """A program on floor 1: excess = raw - null (bits), the start and the B per line of its best raw reading."""

    excess: float
    raw: float
    null: float
    start: tuple[int, ...]
    beaks: tuple[int, ...]


class ReadBack:
    """
    Floor 1 for one page and one set of views: a program read back under every start (page inputs: ORIGIN; for
    1|2|3|4 pass ORIGIN x D2) with B searched per line, the raw score = max over starts of the sum over lines of the
    max over B (vm_score mode 2); the same search on random_words_page(page) is the null; programs go by the excess.
    The null doubles the reading back of a program (a second page of the same size) and builds one more Machine:
    on f66r, 5 programs a phase, one x86 core, x 2.03 / 2.07 / 2.13 (A / B / C: 2.1 -> 4.3, 11.3 -> 23.4,
    14.0 -> 29.9 s a program), + 2.2 s once for the null's Machine.
    """

    def __init__(self, world: readback.World, page: readback.Page, table: readback.WheelTable, unit: str, views: list[str], starts=STARTS, seed: int = NULL_SEED, tol: float = search_result.TOL, q_anchor: bool = False) -> None:
        self.text = Machine(world, page, table, unit, views, tol, q_anchor=q_anchor)
        self.null = Machine(world, random_words_page(page, seed), table, unit, views, tol, self.text.reader, q_anchor=q_anchor)
        self.starts = [list(s) for s in starts]

    def rank(self, program: str) -> Ranked:
        raw, start, beaks = self.best(self.text, program)
        null, _, _ = self.best(self.null, program)
        return Ranked(raw - null, raw, null, start, beaks)

    def raw(self, program: str) -> Ranked:
        """The page alone (no null): what the reading back gave before the excess, for the comparison."""
        raw, start, beaks = self.best(self.text, program)
        return Ranked(float("nan"), raw, float("nan"), start, beaks)

    def best(self, machine: Machine, program: str) -> tuple[float, tuple[int, ...], tuple[int, ...]]:
        image = machine.assemble(program)
        found = None
        for start in self.starts:
            lines = machine.score(image, machine.keys(page_in=start), LINE_SETTINGS, mode=2)
            total = float(lines.max(1).sum())
            if found is None or total > found[0]:
                found = (total, tuple(start), tuple(int(b) for b in lines.argmax(1)))
        return found


def by_excess(ranked: list[Ranked]) -> list[int]:
    """The default order of programs on floor 1: indices of `ranked` from the highest excess down."""
    return sorted(range(len(ranked)), key=lambda k: ranked[k].excess, reverse=True)

