"""
The profile "legacy": the first wheel machine (wheel_vm.c, wheel_vm.py) on VM2. An old program (its int32 image)
becomes a VM2 program of macros (macros.py); its world, page and scorer are the old Machine's own arrays, so the
reading is the old one: one reading of every word (Page.canonical), the first reading of every piece of the wheel
(the old views), the marker ways of the old reading back. This is what the gate compares (gate.py).

What moves where:
  static registers   D1 D2 D3 ORIGIN DIR RING B D2L ORIGINL become holes; their values per line are what the old
                     PAGE and LINE blocks set (resolve_holes), so those blocks keep only what moves the cursor
  cursor             P (68) is state; R, G, C are state where the program makes them dynamic, else constants (R is
                     the hole RING, G and C are 0); ORIGIN is state when WORD0 sets it (wave 1's colkey)
  slip               `slip exact` stays exact; `slip wave1` becomes a SLIP block (the move of the old decode)
"""

from __future__ import annotations

import hashlib

import numpy as np

import wheel_vm as vm
from vm2 import asm
from vm2 import core
from vm2 import macros

OLD_OPS = vm.OPS
OLD_REGS = vm.REGS
STATIC = OLD_REGS[:12]
CURSOR = ("P", "R", "G", "C")
HOLES = {"D1": 68, "D2": 68, "D3": 68, "ORIGIN": 17, "DIR": 2, "RING": 4, "B": 68, "D2L": 68, "ORIGINL": 17}
DEAD_STATIC = ("E", "I", "KT")
STEPS = vm.STEPS
SRC = vm.SOURCES
FEAT = 16
PROFILE = (
    "legacy",
    hashlib.sha256(
        b"wheel_vm 1: Page.canonical (one reading a word), the first reading of a piece, the old views"
    ).hexdigest(),
)


def header(image: np.ndarray, name: str, width: int = 1) -> list[int]:
    at = vm.H[name]
    return [int(x) for x in image[at : at + width]]


def blocks(image: np.ndarray) -> dict[str, list[tuple[int, int, int, int]]]:
    out = {}
    for b, name in enumerate(vm.BLOCKS):
        rows = []
        for i in range(vm.BLOCKLEN):
            at = vm.HDR + (b * vm.BLOCKLEN + i) * 4
            op, a, bb, v = (int(x) for x in image[at : at + 4])
            if op == 0:
                break
            rows.append((op, a, bb, v))
        out[name] = rows
    return out


def translate(image: np.ndarray, machine: vm.Machine, name: str = "legacy") -> tuple[asm.Program, macros.Legacy]:
    """
    An old program (wheel_vm.assemble's image, on this Machine's views) as a VM2 program.

    Raises:
        macros.Unsupported: An old construct the translation does not carry (it says which).
    """
    nR, nG, nC = (max(1, header(image, k)[0]) for k in ("nR", "nG", "nC"))
    old = blocks(image)
    colkey = any(op == OLD_OPS.index("colkey") for rows in old.values() for op, *_ in rows)
    if colkey and any(
        op == OLD_OPS.index("colkey") for op, *_ in old["page"] + old["line"] + old["letter"] + old["word"]
    ):
        raise macros.Unsupported("colkey outside word0")
    opt = header(image, "opt", 2 * macros.NPLACE)
    x = macros.Legacy(
        sense=header(image, "sense")[0],
        nR=nR,
        nG=nG,
        nC=nC,
        opkind=opt[0::2],
        oparg=opt[1::2],
        view_disc=[int(d) for d in machine._view_disc],
        ringview=header(image, "ringview", 4),
        gring=header(image, "gring", 4),
        markkind=header(image, "markkind")[0],
    )
    if nR == 1:
        x.alias["R"] = "RING"
    if nG == 1:
        x.alias["G"] = "ZERO"
    if nC == 1:
        x.alias["C"] = "ZERO"
    p = asm.Program(name=name, profile=PROFILE)
    p.reg("P", "state", macros.NPOS)
    for reg, size in (("R", nR), ("G", nG), ("C", nC)):
        if size > 1:
            p.reg(reg, "state", size)
    if colkey:
        p.reg("ORIGIN", "state", macros.NPLACE)
    for hole, size in HOLES.items():
        if not (hole == "ORIGIN" and colkey):
            p.reg(hole, "hole", size)
    for inp, slot in (
        ("len", 1),
        ("clast", 2),
        ("cclass", 3),
        ("ev_reset", 1),
        ("ev_turn", 2),
        ("ev_origin", 3),
        ("k", 1),
    ):
        p.input(inp, slot)
    p.table("FIND4", machine._find4)
    p.table("RUNNING", machine._running)
    p.table("VIEWDISC", machine._view_disc)
    p.table("MARKUNIT", machine._mark_unit)
    p.table("RINGVIEW", x.ringview)
    p.table("QUART", header(image, "gquart", 4))
    p.table("GNEXT", header(image, "gnext", 4))
    p.table("GRING", x.gring)
    p.table("OPKIND", x.opkind)
    p.table("OPARG", x.oparg)
    p.table("MARKRING", header(image, "mring", 4))
    p["letter"].mov(p["letter"].aux("OVR"), -1)
    for block, rows in old.items():
        static_done = False
        for op, a, b, v in rows:
            kind = OLD_OPS[op]
            if block in ("page", "line") and is_static(kind, a, b):
                if static_done:
                    raise macros.Unsupported(f"{block}: a static register set after the cursor moved")
                continue
            static_done = True
            body(p[block], x, block, kind, a, b, v, image)
    slip, w1 = header(image, "slip")[0], header(image, "w1step")[0]
    if vm.SLIPS[slip] == "wave1":
        p.slip = "block"
        macros.slip_wave1(p["slip"], x, vm.W1STEPS[w1], header(image, "unit")[0] == 1)
    return p, x


def is_static(kind: str, a: int, b: int) -> bool:
    if kind == "set":
        return OLD_REGS[a] in STATIC
    return kind == "reset" and vm.RESETS[a] in ("page", "line")


def body(blk: asm.Block, x: macros.Legacy, block: str, kind: str, a: int, b: int, v: int, image: np.ndarray) -> None:
    if kind == "reset":
        level = vm.RESETS[a]
        if level == "all" and block == "page":
            macros.reset_cursor(blk, x)
            return
        if level != "cursor":
            raise macros.Unsupported(f"reset {level} in {block}")
        macros.reset_cursor(blk, x)
    elif kind == "set":
        reg = OLD_REGS[a]
        if reg in STATIC:
            raise macros.Unsupported(f"set {reg} in {block}: a static register changes inside a line (old error -13)")
        if SRC[b] != "const":
            raise macros.Unsupported(f"set {reg} {SRC[b]}: a cursor register from a setting")
        blk.mov(x.w(reg), v)
    elif kind == "colkey":
        macros.colkey(blk, x)
    elif kind == "find":
        if block != "letter":
            raise macros.Unsupported(f"find in {block}")
        macros.find(blk, x, bool(a))
    elif kind == "step":
        if a == 0:
            macros.step(blk, x, "const", b, block)
        else:
            macros.step(blk, x, STEPS[a], 0, block)
    elif kind == "align":
        macros.align(blk, x)
    elif kind == "emit":
        if block != "letter":
            raise macros.Unsupported(f"emit in {block}")
        macros.emit(blk, x, a, b == 34, bool(v))
    elif kind == "graph_step":
        macros.graph_step(blk, x)
    elif kind == "mark":
        if block != "word":
            raise macros.Unsupported(f"mark in {block}")
        macros.mark(blk, x, vm.DRIVERS[a], vm.EFFECTS[b])
    elif kind == "inc":
        macros.inc(blk, x)
    else:
        raise macros.Unsupported(f"{kind} in {block}")


def resolve_holes(
    image: np.ndarray, holes: list[str], n_lines: int, page_in=None, line_in=None, search=None, per_line: bool = False
) -> np.ndarray:
    """
    The holes per line (n_lines x holes): the static registers as the old PAGE block sets them (once) and the old
    LINE block (every line, on top of the line before), with the old search semantics: `search` one vector for the
    page and every line, or with per_line one per line for LINE (and none for PAGE, whose `search` reads 0).

    Raises:
        macros.Unsupported: `set X line K` in the page block.
    """
    page_in = np.zeros(vm.NSLOT, dtype=np.int64) if page_in is None else np.asarray(page_in).reshape(-1)
    line_in = (
        np.zeros(vm.NSLOT * max(1, n_lines), dtype=np.int64) if line_in is None else np.asarray(line_in).reshape(-1)
    )
    search = None if search is None else np.asarray(search).reshape(-1)
    regs = {r: 0 for r in STATIC}
    regs["DIR"] = 1
    old = blocks(image)

    def run(rows, line: int | None, vec) -> None:
        for op, a, b, v in rows:
            kind = OLD_OPS[op]
            if kind == "reset" and vm.RESETS[a] in ("all", "page"):
                for r in STATIC[:9]:
                    regs[r] = 0
                regs["DIR"] = 1
            if kind == "reset" and vm.RESETS[a] in ("all", "line"):
                for r in ("B", "D2L", "ORIGINL"):
                    regs[r] = 0
            if kind == "set" and OLD_REGS[a] in STATIC:
                src = SRC[b]
                if src == "const":
                    value = v
                elif src == "search":
                    value = int(vec[v]) if vec is not None else 0
                elif src == "page":
                    value = int(page_in[v])
                elif line is None:
                    raise macros.Unsupported("set X line K in the page block")
                else:
                    value = int(line_in[line * vm.NSLOT + v])
                regs[OLD_REGS[a]] = value

    run(old["page"], None, None if per_line else search)
    out = np.zeros((max(1, n_lines), len(holes)), dtype=np.int32)
    for ln in range(max(1, n_lines)):
        vec = (search[ln * vm.NSLOT : (ln + 1) * vm.NSLOT] if per_line else search) if search is not None else None
        run(old["line"], ln, vec)
        out[ln] = [regs[h] for h in holes]
    return out


def world_of(machine: vm.Machine) -> core.World:
    """The old Machine's views and units as VM2's world (views around the row, 68 positions)."""
    place = np.where(machine._unit_place >= 0, machine._unit_place, 0)
    return core.World(
        names=list(machine.names),
        view_kind=np.zeros(len(machine.names)),
        view_a=machine._view_ndelta,
        view_b=np.full(len(machine.names), macros.NPOS),
        view_cell_off=machine._view_cell_off,
        cell_col=machine._cell_col,
        pick_core=machine._pick_core,
        pick_glyph=machine._pick_glyph,
        core_off=machine._core_off,
        core_units=machine._core_units,
        units=list(machine.units),
        unit_feat=np.stack([place, machine._unit_class]),
        cell_angle=cell_angles(machine),
    )


def cell_angles(machine: vm.Machine) -> np.ndarray:
    """Per cell of every view the angle of the line that writes it, on its ring as drawn (wheel_vm.View's first line)."""
    table = machine.table
    out = []
    for spec in machine.specs:
        sigma = np.arange(macros.NPOS)[:, None]
        place = (sigma + np.arange(spec.ndelta)[None, :]) % macros.NPOS
        ref = table.rowmid[0] if spec.ring == 1 and not spec.turn else table.beak4
        ray = (table.rowmid[place] - table.rowmid[sigma] + ref) % 360
        if spec.shape == "beak":
            ray = (
                np.full(ray.shape, table.beak4)
                if spec.turn
                else (table.beak1 - (table.rowmid[place] - table.beak4) + 0 * sigma) % 360
            )
        out.append(np.asarray(ray, dtype=np.float64).reshape(-1))
    return np.concatenate(out)


def lattice_of(machine: vm.Machine, image: np.ndarray) -> core.Lattice:
    """
    The old reading back's scorer as VM2's lattice: the page's spans and W, the bigram, the slip (ERR; the hidden
    letters `lost`, none for a word with q under the q anchor) and the old marker ways of the program's marker
    (wheel_vm.c marker_ways): a + c x i + n takes the last unit, the e marker 1..3 trailing e (markrun whole: the
    whole final run).
    """
    feats = machine._type_feat.reshape(-1, FEAT)
    hasmark = header(image, "hasmark")[0]
    markkind = header(image, "markkind")[0]
    markrun = header(image, "markrun")[0]
    e_unit = int(machine._mark_unit[0])
    way_off, way_end, way_ntail, way_tail, way_inputs = [0], [], [], [], []
    for ty, ft in enumerate(feats):
        n = int(machine._type_len[ty])
        ways = [(n, (), (int(ft[0]), int(ft[1]), int(ft[2])))]
        if hasmark and markkind == 0:
            if ft[3] > 0 and n >= 2:
                ways.append((n - 1, (int(machine._mark_unit[ft[3]]),), (int(ft[4]), int(ft[5]), int(ft[6]))))
        elif hasmark:
            first = min(int(ft[8]), 3) if markrun and ft[8] > 1 else 1
            for c in range(first, min(int(ft[8]), 3) + 1):
                if n - c >= 1:
                    ways.append((n - c, (e_unit,) * c, (n - c, int(ft[9 + 2 * (c - 1)]), int(ft[10 + 2 * (c - 1)]))))
        for end, tail, inputs in ways:
            way_end.append(end)
            way_ntail.append(len(tail))
            way_tail.append(list(tail) + [0] * (asm.MAXPUT - len(tail)))
            way_inputs.append(inputs)
        way_off.append(len(way_end))
    per_type = [way_inputs[way_off[t] : way_off[t + 1]] for t in range(len(feats))]
    slip_k = np.where(feats[:, 15] > 0, 0, feats[:, 7])
    return core.Lattice(
        log_start=machine._log_unigram,
        log_bigram=machine._log_bigram.reshape(-1),
        slip_cost=machine._log2_err,
        word_type=machine._word_type,
        type_len=machine._type_len,
        span_off=machine._span_off,
        span_a=machine._span_a,
        span_b=machine._span_b,
        span_row=machine._span_row,
        row_views=machine._row_views,
        view_ncols=machine._view_ncols,
        view_w_off=machine._view_w_off,
        logW=machine._logW,
        slip_k=slip_k,
        way_off=way_off,
        way_end=way_end,
        way_ntail=way_ntail,
        way_tail=np.array(way_tail or [[0] * asm.MAXPUT], dtype=np.int16),
        way_inputs=per_type,
    )


class Run:
    """One old program on one old Machine through VM2: compiled, its tables cached; decode and forward as the old calls."""

    def __init__(
        self, machine: vm.Machine, text: str, world: core.World | None = None, budget: int = asm.DEFAULT_STATE_BUDGET
    ) -> None:
        self.old = machine
        self.image = machine.assemble(text)
        self.program, self.ctx = translate(self.image, machine)
        self.compiled = asm.compile_program(self.program, budget=budget)
        self.world = world or world_of(machine)
        self.vm = core.Machine(self.compiled, self.world)
        self.old_states = macros.NPOS * self.ctx.nR * self.ctx.nG * self.ctx.nC
        self._lattice: core.Lattice | None = None

    @property
    def lattice(self) -> core.Lattice:
        if self._lattice is None:
            self._lattice = lattice_of(self.old, self.image)
        return self._lattice

    def text(self, keys: vm.KeyArrays, setting=None, per_line: bool = False) -> core.Text:
        page = self.old.page
        n_lines = len(page.lines)
        holes = resolve_holes(self.image, self.compiled.holes, n_lines, keys.page_in, keys.line_in, setting, per_line)
        line_of_word = np.repeat(np.arange(n_lines), [len(line) for line in page.lines])
        seg = np.zeros(page.size, dtype=bool)
        seg[0] = True
        w0 = None
        if "ORIGIN" in self.compiled.states:
            if keys.reset is None:
                raise macros.Unsupported("colkey without the page's events")
            w0 = np.stack([keys.reset, keys.turn, keys.origin], axis=1).astype(np.int32)
        return core.Text(line_of_word, seg, holes, w0)

    def old_state(self, s: int) -> int:
        return -1 if s < 0 else s % self.old_states

    def decode(self, keys: vm.KeyArrays, setting=None, per_line: bool = False) -> tuple[list, np.ndarray, core.Decoded]:
        """Per word its letters (None: a slip) and the states before and after it in the old packing, as Machine.decode."""
        got = core.decode(self.vm, self.lattice, self.text(keys, setting, per_line))
        states = np.vectorize(self.old_state)(got.states) if got.states.size else got.states
        return got.letters, states, got

    def forward(
        self,
        keys: vm.KeyArrays,
        plain: list[int],
        lengths=None,
        word_end=None,
        setting=None,
        per_line: bool = False,
        marks=None,
    ) -> tuple[list[tuple[str, ...]], list[int]]:
        """Latin -> cipher words as unit names (and the letters every word took), as Machine.forward."""
        n_words = len(lengths) if lengths is not None else len(word_end)
        text = self.text(keys, setting, per_line)
        if n_words > len(text.seg_start):
            raise ValueError(f"{n_words} words on a page of {len(text.seg_start)}")
        choice = None
        if marks is not None and self.compiled.nch("word") > 1:
            choice = [m - 1 for m in marks]
        got = core.forward(self.vm, text, plain, lengths=lengths, word_end=word_end, word_choice=choice)
        return [tuple(self.world.units[u] for u in w) for w in got.words], got.taken
