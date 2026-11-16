"""
The door to vm2.c: the native library (box.native), the structures it reads, the transducer tables of a compiled
program under a filling of its holes, and the two runs over them: decode (backward, Viterbi) and forward (writing).
Plus exec_trace: one table entry run again with a record per instruction (the trace's slow loop).

The world (World) is what the core reads besides the program: the views (cells of the wheel and what they write and
read back), the units and their features. The lattice (Lattice) is what the scorer hands in: per word type its
spans as rows of W, the log weights, the bigram of the letters, the ways a word may end and the slip. The core knows
neither the alphabet nor Latin.
"""

from __future__ import annotations

import ctypes
import itertools
from pathlib import Path
from dataclasses import field
from dataclasses import dataclass

import numpy as np

from vm2 import asm
from box import native

ABI = 2
MAXLEN = 40
MAXNODE = 255
NIN = asm.NIN
SOURCE = Path(__file__).resolve().with_name("vm2.c")
EXPORTS = frozenset({"vm2_abi", "vm2_sizes", "vm2_table", "vm2_exec_trace", "vm2_decode", "vm2_forward", "vm2_segments"})
LIBRARY = native.Library(SOURCE, EXPORTS)
STEP = np.dtype([("cell", "<u4"), ("next", "<u2"), ("col", "<u2"), ("view", "u1"), ("flags", "u1"), ("pad", "<u2")])
MOVE = np.dtype([("next", "<i4"), ("put", "<i2", (asm.MAXPUT,)), ("nput", "u1"), ("pad", "u1")])
TRACE = np.dtype([("pc", "<i4"), ("op", "<i4"), ("reg", "<i4"), ("value", "<i4"), ("view", "<i4"), ("cell", "<i4")])
DEAD = 0xFFFF
ERRORS = {
    -1: "bad program",
    -2: "TAB index out of its table",
    -3: "a state register out of its range",
    -4: "READ count (letter: exactly one; other blocks: none)",
    -5: "PUT count",
    -6: "a letter the table cannot write",
    -7: "a word end WORD cannot write",
    -8: "an event block failed",
    -9: "a word longer than 40 units",
    -10: "output buffer full",
    -11: "READ rho out of the view",
    -12: "a choice out of range",
    -13: "a column of W over 65534 or a view over 255",
}

i32p = ctypes.POINTER(ctypes.c_int32)
i64p = ctypes.POINTER(ctypes.c_int64)
i16p = ctypes.POINTER(ctypes.c_int16)
u64p = ctypes.POINTER(ctypes.c_uint64)
u8p = ctypes.POINTER(ctypes.c_uint8)
f32p = ctypes.POINTER(ctypes.c_float)
f64p = ctypes.POINTER(ctypes.c_double)
vpp = ctypes.POINTER(ctypes.c_void_p)


class VmError(ValueError):
    pass


class Unwritable(VmError):
    """The program cannot write the plain text: a letter (-6) or a word end (-7); word, letter index or None."""

    def __init__(self, code: int, word: int, letter: int | None) -> None:
        self.code, self.word, self.letter = code, word, letter
        super().__init__(
            f"vm2_forward: {ERRORS.get(code, code)}: word {word}"
            + (f", plain letter {letter}" if letter is not None else "")
        )


class Prog(ctypes.Structure):
    _fields_ = [
        ("S", ctypes.c_int32),
        ("n_state", ctypes.c_int32),
        ("state_reg", i32p),
        ("state_size", i32p),
        ("n_holes", ctypes.c_int32),
        ("hole_reg", i32p),
        ("code", ctypes.c_void_p),
        ("block_off", i32p),
        ("block_nch", i32p),
        ("n_tabs", ctypes.c_int32),
        ("tab_off", i32p),
        ("tab_data", i32p),
    ]


class CWorld(ctypes.Structure):
    _fields_ = [
        ("n_views", ctypes.c_int32),
        ("view_kind", i32p),
        ("view_a", i32p),
        ("view_b", i32p),
        ("view_cell_off", i32p),
        ("cell_col", i32p),
        ("pick_core", i32p),
        ("pick_glyph", i32p),
        ("core_off", i32p),
        ("core_units", i32p),
        ("n_units", ctypes.c_int32),
        ("n_ufeat", ctypes.c_int32),
        ("unit_feat", i32p),
    ]


class CLattice(ctypes.Structure):
    _fields_ = [
        ("nl", ctypes.c_int32),
        ("log_start", f64p),
        ("log_bigram", f64p),
        ("slip_cost", ctypes.c_double),
        ("n_words", ctypes.c_int32),
        ("word_type", i32p),
        ("type_len", i32p),
        ("span_off", i32p),
        ("span_a", i32p),
        ("span_b", i32p),
        ("span_row", i32p),
        ("row_views", u64p),
        ("view_ncols", i32p),
        ("view_w_off", i64p),
        ("logW", f32p),
        ("slip_k", i32p),
        ("way_off", i32p),
        ("way_end", i32p),
        ("way_ntail", i32p),
        ("way_tail", i16p),
    ]


class CPlan(ctypes.Structure):
    _fields_ = [
        ("table", vpp),
        ("table_nch", i32p),
        ("seg_start", u8p),
        ("ev_off", i32p),
        ("ev_table", i32p),
        ("letter", i32p),
        ("word_off", i32p),
        ("word_table", i32p),
        ("slip", i32p),
        ("has_put", ctypes.c_int32),
        ("views", ctypes.c_uint64),
    ]


class CDWork(ctypes.Structure):
    _fields_ = [
        ("score", f64p),
        ("best", f64p),
        ("tmp", f64p),
        ("gain", f64p),
        ("alt", f64p),
        ("trail", i32p),
        ("came", i32p),
        ("from1", i32p),
        ("from2", i32p),
        ("src", i32p),
        ("srcch", i32p),
        ("alive", u8p),
    ]


class CGWork(ctypes.Structure):
    _fields_ = [
        ("score", f64p),
        ("best", f64p),
        ("tmp", f64p),
        ("gain", f64p),
        ("alt", f64p),
        ("slipd", f64p),
        ("wdist", f64p),
        ("pbig", f64p),
        ("wmax", f64p),
        ("trail", i32p),
        ("orig", i32p),
        ("came", i32p),
        ("src", i32p),
        ("srcch", i32p),
        ("frm", i32p),
        ("cur", i32p),
        ("spare", i32p),
        ("sfrom", i32p),
        ("wfrom", i32p),
        ("wway", i32p),
        ("pred", i32p),
        ("how", ctypes.POINTER(ctypes.c_int8)),
        ("chosen", i32p),
        ("alive", u8p),
        ("trails", i32p),
        ("bests", f64p),
        ("tops", f64p),
        ("wfroms", i32p),
        ("wways", i32p),
    ]


class CForward(ctypes.Structure):
    _fields_ = [
        ("nl", ctypes.c_int32),
        ("plain", i32p),
        ("n_plain", ctypes.c_int32),
        ("word_end", i32p),
        ("lengths", i32p),
        ("n_words", ctypes.c_int32),
        ("seg_start", u8p),
        ("line_start", u8p),
        ("holes", i32p),
        ("w0_inputs", i32p),
        ("letter_choice", i32p),
        ("word_choice", i32p),
        ("table", vpp),
        ("table_nch", i32p),
        ("letter", i32p),
    ]


_LIB: ctypes.CDLL | None = None


def lib() -> ctypes.CDLL:
    """
    The core for this machine.

    Raises:
        VmError: The ABI or a structure size of the build does not match this module.
    """
    global _LIB
    if _LIB is not None:
        return _LIB
    so = native.load(LIBRARY)
    so.vm2_abi.restype = ctypes.c_int32
    so.vm2_sizes.restype = ctypes.c_int32
    so.vm2_sizes.argtypes = [ctypes.c_int32]
    sizes = [Prog, CWorld, CLattice, CPlan, CDWork, CForward]
    if so.vm2_abi() != ABI or any(so.vm2_sizes(k) != ctypes.sizeof(s) for k, s in enumerate(sizes)):
        raise VmError("vm2: the native ABI does not match core.py")
    if (so.vm2_sizes(6), so.vm2_sizes(7), so.vm2_sizes(8), so.vm2_sizes(9), so.vm2_sizes(12), so.vm2_sizes(13)) != (
        STEP.itemsize,
        MOVE.itemsize,
        TRACE.itemsize,
        MAXLEN,
        ctypes.sizeof(CGWork),
        MAXNODE,
    ):
        raise VmError("vm2: table entry sizes do not match core.py")
    so.vm2_table.restype = ctypes.c_int32
    so.vm2_table.argtypes = [
        ctypes.POINTER(Prog),
        ctypes.POINTER(CWorld),
        ctypes.c_int32,
        i32p,
        i32p,
        ctypes.c_int32,
        ctypes.c_void_p,
    ]
    so.vm2_exec_trace.restype = ctypes.c_int32
    so.vm2_exec_trace.argtypes = [
        ctypes.POINTER(Prog),
        ctypes.POINTER(CWorld),
        ctypes.c_int32,
        i32p,
        i32p,
        ctypes.c_int32,
        ctypes.c_int32,
        ctypes.c_int32,
        ctypes.c_void_p,
        ctypes.c_int32,
        i32p,
        i32p,
    ]
    so.vm2_decode.restype = ctypes.c_int32
    so.vm2_decode.argtypes = [
        ctypes.POINTER(Prog),
        ctypes.POINTER(CLattice),
        ctypes.POINTER(CPlan),
        ctypes.POINTER(CDWork),
        i32p,
        i32p,
        i32p,
        f64p,
        i32p,
        i32p,
        f64p,
    ]
    so.vm2_forward.restype = ctypes.c_int32
    so.vm2_forward.argtypes = [
        ctypes.POINTER(Prog),
        ctypes.POINTER(CWorld),
        ctypes.POINTER(CForward),
        i32p,
        ctypes.c_int32,
        i32p,
        i32p,
        i32p,
        i32p,
    ]
    so.vm2_segments.restype = ctypes.c_int32
    so.vm2_segments.argtypes = [
        ctypes.POINTER(Prog),
        ctypes.POINTER(CLattice),
        ctypes.POINTER(CPlan),
        ctypes.POINTER(CGWork),
        ctypes.c_int32,
        i32p,
        i32p,
        i32p,
        f64p,
        i32p,
        i32p,
        f64p,
        f64p,
    ]
    _LIB = so
    return so


def ptr(a: np.ndarray | None, kind=i32p):
    return None if a is None else a.ctypes.data_as(kind)


def i32(x) -> np.ndarray:
    return np.ascontiguousarray(x, dtype=np.int32)


def prog_struct(c: asm.Compiled) -> Prog:
    return Prog(
        c.S,
        len(c.states),
        ptr(c.state_reg),
        ptr(c.state_size),
        len(c.holes),
        ptr(c.hole_reg),
        c.code.ctypes.data_as(ctypes.c_void_p),
        ptr(c.block_off),
        ptr(c.block_nch),
        len(c.tab_off) - 1,
        ptr(c.tab_off),
        ptr(c.tab_data),
    )


@dataclass
class World:
    """
    The views and units the core reads. Per view: kind (0 around the row, 1 a grid), a and b (kind 0: cells per
    rotation and the row's period; kind 1: rotations x targets), and per cell its column of W, the piece written and
    the glyph of ring 4 in front. names / units / cell_angle (the line's angle on its ring, per cell) are for people
    (the trace), the core does not read them.
    """

    names: list[str]
    view_kind: np.ndarray
    view_a: np.ndarray
    view_b: np.ndarray
    view_cell_off: np.ndarray
    cell_col: np.ndarray
    pick_core: np.ndarray
    pick_glyph: np.ndarray
    core_off: np.ndarray
    core_units: np.ndarray
    units: list[str]
    unit_feat: np.ndarray
    cell_angle: np.ndarray | None = None
    c: CWorld = field(init=False)

    def __post_init__(self) -> None:
        for name in (
            "view_kind",
            "view_a",
            "view_b",
            "view_cell_off",
            "cell_col",
            "pick_core",
            "pick_glyph",
            "core_off",
            "core_units",
        ):
            setattr(self, name, i32(getattr(self, name)))
        self.unit_feat = i32(self.unit_feat.reshape(-1, max(1, len(self.units))))
        self.c = CWorld(
            len(self.names),
            ptr(self.view_kind),
            ptr(self.view_a),
            ptr(self.view_b),
            ptr(self.view_cell_off),
            ptr(self.cell_col),
            ptr(self.pick_core),
            ptr(self.pick_glyph),
            ptr(self.core_off),
            ptr(self.core_units),
            len(self.units),
            len(self.unit_feat),
            ptr(self.unit_feat),
        )

    def ids(self) -> dict[str, int]:
        return {name: k for k, name in enumerate(self.names)}

    def piece(self, core: int) -> tuple[str, ...]:
        return tuple(self.units[u] for u in self.core_units[self.core_off[core] : self.core_off[core + 1]])


class Machine:
    """One compiled program on one world: its tables under fillings of the holes (cached by key), the runs."""

    def __init__(self, compiled: asm.Compiled, world: World) -> None:
        self.compiled = compiled
        self.world = world
        self.prog = prog_struct(compiled)
        self.cache: dict[tuple, int] = {}
        self.tables: list[np.ndarray] = []
        self.nch: list[int] = []

    def table(self, block: str, holes, inputs=None) -> int:
        """The id of the block's table under these holes and inputs (IN1..IN7), built once."""
        c = self.compiled
        inputs = tuple(int(x) for x in inputs) if inputs is not None else ()
        key = (block, c.key(block, holes), inputs)
        if key in self.cache:
            return self.cache[key]
        n = c.S * c.nl * c.nch(block)
        out = np.zeros(n, dtype=STEP if block == "letter" else MOVE)
        full = np.zeros(NIN - 1, dtype=np.int32)
        full[: len(inputs)] = inputs
        code = lib().vm2_table(
            ctypes.byref(self.prog),
            ctypes.byref(self.world.c),
            asm.BLOCKS.index(block),
            ptr(i32(holes) if len(holes) else i32([0])),
            ptr(full),
            c.nl,
            out.ctypes.data_as(ctypes.c_void_p),
        )
        if code:
            raise VmError(f"vm2_table {block}: {ERRORS.get(code, code)}")
        self.cache[key] = len(self.tables)
        self.tables.append(out)
        self.nch.append(c.nch(block))
        return self.cache[key]

    def pointers(self):
        arr = (ctypes.c_void_p * len(self.tables))(*[t.ctypes.data for t in self.tables])
        return arr, i32(self.nch)

    def exec_trace(
        self, block: str, holes, inputs, s: int, letter: int, choice: int, cap: int = 512
    ) -> tuple[int, np.ndarray, list[int]]:
        """One entry run again with a record per instruction: (next state or < 0, records, [view, cell, flags, nput, put...])."""
        full = np.zeros(NIN - 1, dtype=np.int32)
        if inputs is not None:
            full[: len(inputs)] = inputs
        rec = np.zeros(cap, dtype=TRACE)
        n = np.zeros(1, dtype=np.int32)
        got = np.zeros(4 + asm.MAXPUT, dtype=np.int32)
        h = i32(holes) if len(holes) else i32([0])
        nxt = lib().vm2_exec_trace(
            ctypes.byref(self.prog),
            ctypes.byref(self.world.c),
            asm.BLOCKS.index(block),
            ptr(h),
            ptr(full),
            s,
            letter,
            choice,
            rec.ctypes.data_as(ctypes.c_void_p),
            cap,
            ptr(n),
            ptr(got),
        )
        return int(nxt), rec[: min(int(n[0]), cap)], got.tolist()


@dataclass
class Lattice:
    """
    The scorer's side of the reading back: per word its type; per type its units' length, its spans [a, b) each with
    a row of W, the ways it may end (way 0: every unit a letter; way k: the letters end at way_end and WORD must put
    the units after them), the hidden letters of a slip; per view the log2 weights W [row, column]; the letters'
    start and bigram (log2), the slip's cost.
    """

    log_start: np.ndarray
    log_bigram: np.ndarray
    slip_cost: float
    word_type: np.ndarray
    type_len: np.ndarray
    span_off: np.ndarray
    span_a: np.ndarray
    span_b: np.ndarray
    span_row: np.ndarray
    row_views: np.ndarray
    view_ncols: np.ndarray
    view_w_off: np.ndarray
    logW: np.ndarray
    slip_k: np.ndarray
    way_off: np.ndarray
    way_end: np.ndarray
    way_ntail: np.ndarray
    way_tail: np.ndarray
    way_inputs: list[list[tuple[int, ...]]]
    c: CLattice = field(init=False)

    def __post_init__(self) -> None:
        for name in (
            "word_type",
            "type_len",
            "span_off",
            "span_a",
            "span_b",
            "span_row",
            "view_ncols",
            "slip_k",
            "way_off",
            "way_end",
            "way_ntail",
        ):
            setattr(self, name, i32(getattr(self, name)))
        self.log_start = np.ascontiguousarray(self.log_start, dtype=np.float64)
        self.log_bigram = np.ascontiguousarray(self.log_bigram, dtype=np.float64)
        self.row_views = np.ascontiguousarray(self.row_views, dtype=np.uint64)
        self.view_w_off = np.ascontiguousarray(self.view_w_off, dtype=np.int64)
        self.logW = np.ascontiguousarray(self.logW, dtype=np.float32)
        self.way_tail = np.ascontiguousarray(self.way_tail, dtype=np.int16).reshape(-1)
        self.c = CLattice(
            len(self.log_start),
            ptr(self.log_start, f64p),
            ptr(self.log_bigram, f64p),
            float(self.slip_cost),
            len(self.word_type),
            ptr(self.word_type),
            ptr(self.type_len),
            ptr(self.span_off),
            ptr(self.span_a),
            ptr(self.span_b),
            ptr(self.span_row),
            ptr(self.row_views, u64p),
            ptr(self.view_ncols),
            ptr(self.view_w_off, i64p),
            ptr(self.logW, f32p),
            ptr(self.slip_k),
            ptr(self.way_off),
            ptr(self.way_end),
            ptr(self.way_ntail),
            ptr(self.way_tail, i16p),
        )


@dataclass
class Text:
    """
    The words of a run: per word its line and whether a section starts there (the state goes back to 0); the holes
    per line (n_lines x holes, in the program's order); WORD0's inputs per word (the word's events), or None.
    """

    line_of_word: np.ndarray
    seg_start: np.ndarray
    holes: np.ndarray
    w0_inputs: np.ndarray | None = None

    @property
    def line_start(self) -> np.ndarray:
        lw = self.line_of_word
        return np.concatenate([[True], lw[1:] != lw[:-1]])


@dataclass
class Decoded:
    """Per word: letters (None: a slip), state at its start and after WORD, best value at its end, the way it ended; per letter its path."""

    letters: list[tuple[int, ...] | None]
    states: np.ndarray
    top: np.ndarray
    way: np.ndarray
    path: list[list[tuple[int, int, int, int, int]]]
    value: list[list[float]]
    seconds: float = 0.0
    section_value: np.ndarray | None = None


def plan_of(m: Machine, lattice: Lattice, text: Text) -> tuple[CPlan, list]:
    """The plan of a run over the text: per word its event, letter, WORD and slip tables (built once), the views alive."""
    c = m.compiled
    n_words = len(lattice.word_type)
    ev_off, ev_table, letter, word_off, word_table, slip = [0], [], [], [], [], []
    line_start = text.line_start
    for t in range(n_words):
        holes = text.holes[text.line_of_word[t]]
        if text.seg_start[t] and t == 0 and not c.empty("page"):
            ev_table.append(m.table("page", holes))
        if text.seg_start[t] and not c.empty("segment"):
            ev_table.append(m.table("segment", holes))
        if line_start[t] and not c.empty("line"):
            ev_table.append(m.table("line", holes))
        if not c.empty("word0"):
            ev_table.append(m.table("word0", holes, None if text.w0_inputs is None else text.w0_inputs[t]))
        ev_off.append(len(ev_table))
        letter.append(m.table("letter", holes))
        ty = int(lattice.word_type[t])
        word_off.append(len(word_table))
        for inputs in lattice.way_inputs[ty]:
            word_table.append(-1 if c.empty("word") else m.table("word", holes, inputs))
        k = int(lattice.slip_k[ty])
        if k <= 0:
            slip.append(-2)
        elif c.program.slip == "block":
            slip.append(m.table("slip", holes, (k,)))
        else:
            slip.append(-1)
    views = 0
    for t in set(letter):
        alive = m.tables[t][m.tables[t]["next"] != DEAD]
        for v in np.unique(alive["view"]).tolist():
            views |= 1 << v
    tables, nch = m.pointers()
    keep = [i32(x) for x in (ev_off, ev_table or [0], letter, word_off + [len(word_table)], word_table or [0], slip)]
    seg = np.ascontiguousarray(text.seg_start, dtype=np.uint8)
    plan = CPlan(ctypes.cast(tables, vpp), ptr(nch), ptr(seg, u8p), *(ptr(a) for a in keep), int(c.puts), views)
    return plan, [keep, seg, tables, nch]


def decode(m: Machine, lattice: Lattice, text: Text) -> Decoded:
    """
    The best path (Viterbi) of the program over the text under its holes.

    Raises:
        VmError: An error of the program or a word over 40 units.
    """
    import time

    c = m.compiled
    n_words = len(lattice.word_type)
    plan, keep = plan_of(m, lattice, text)
    S, nl = c.S, c.nl
    SZ = S * nl
    maxn = int(lattice.type_len.max()) if len(lattice.type_len) else 1
    if maxn > MAXLEN:
        raise VmError(f"a word of {maxn} units, at most {MAXLEN}")
    f = lambda n: np.zeros(n, dtype=np.float64)
    g = lambda n: np.zeros(n, dtype=np.int32)
    work = {
        "score": f(SZ),
        "best": f((maxn + 1) * SZ),
        "tmp": f(SZ),
        "gain": f(SZ),
        "alt": f(SZ),
        "trail": g((maxn + 1) * SZ * 4),
        "came": g(SZ),
        "from1": g(SZ),
        "from2": g(SZ),
        "src": g(SZ),
        "srcch": g(SZ),
        "alive": np.zeros(S, dtype=np.uint8),
    }
    kinds = dict(CDWork._fields_)
    cw = CDWork(**{k: ptr(v, kinds[k]) for k, v in work.items()})
    letters = g(n_words * MAXLEN)
    count = g(n_words)
    state = g(2 * n_words)
    top = f(n_words)
    way = g(n_words)
    path = g(n_words * MAXLEN * 5)
    value = f(n_words * MAXLEN)
    started = time.perf_counter()
    code = lib().vm2_decode(
        ctypes.byref(m.prog),
        ctypes.byref(lattice.c),
        ctypes.byref(plan),
        ctypes.byref(cw),
        ptr(letters),
        ptr(count),
        ptr(state),
        ptr(top, f64p),
        ptr(way),
        ptr(path),
        ptr(value, f64p),
    )
    seconds = time.perf_counter() - started
    if code:
        raise VmError(f"vm2_decode: {ERRORS.get(code, code)}")
    out, paths, values = [], [], []
    for t in range(n_words):
        k = int(count[t])
        out.append(None if k < 0 else tuple(int(x) for x in letters[t * MAXLEN : t * MAXLEN + k]))
        rows = path[t * MAXLEN * 5 : (t * MAXLEN + max(k, 0)) * 5].reshape(-1, 5)
        paths.append([tuple(int(x) for x in r) for r in rows])
        values.append([float(x) for x in value[t * MAXLEN : t * MAXLEN + max(k, 0)]])
    return Decoded(out, state.reshape(-1, 2), top, way, paths, values, seconds)


MODES = ("best", "sum")
KEEP_BYTES = 64 << 20


def sections(m: Machine, lattice: Lattice, text: Text, mode: str = "best") -> Decoded:
    """
    Layer 3: every section of the text (Text.seg_start: a page, a paragraph, a line or a list of places) read as
    one path over its words, the state carried across word boundaries. mode "best": the best path (Viterbi) over the
    whole section, per word its letters (None: a slip, or the section has no path: way -2), states, the best path's
    value at its end (log2, cumulative), per letter the path; section_value = the best path's value. mode "sum": the
    sum over every path (forward algorithm, log2): top = the sum up to every word's end, section_value = the
    section's sum (letters empty). The best path keeps every word's trail of a section when the longest section's
    trails fit in KEEP_BYTES (one pass), else reads every section twice (the second pass backtracks).

    Raises:
        VmError: An error of the program, a word over 255 nodes or 40 letters, an unknown mode.
    """
    import time

    if mode not in MODES:
        raise VmError(f"mode {mode!r}: one of {MODES}")

    c = m.compiled
    n_words = len(lattice.word_type)
    plan, keep = plan_of(m, lattice, text)
    S, nl = c.S, c.nl
    SZ = S * nl
    maxn = int(lattice.type_len.max()) if len(lattice.type_len) else 1
    if maxn > MAXNODE:
        raise VmError(f"a word of {maxn} nodes, at most {MAXNODE}")
    starts = np.flatnonzero(np.asarray(text.seg_start[:n_words], dtype=bool)).tolist()
    bounds = sorted(set([0] + starts + [n_words]))
    longest = max(b - a for a, b in itertools.pairwise(bounds)) if n_words else 1
    f = lambda n: np.zeros(n, dtype=np.float64)
    g = lambda n: np.zeros(n, dtype=np.int32)
    best = mode == "best"
    work = {
        "score": f(SZ),
        "best": f((maxn + 1) * SZ),
        "tmp": f(SZ),
        "gain": f(SZ),
        "alt": f(SZ),
        "slipd": f(SZ),
        "wdist": f(SZ),
        "pbig": f(nl * nl),
        "wmax": f(int(lattice.span_row.max()) + 1 if len(lattice.span_row) else 1),
        "trail": g((maxn + 1) * SZ * 4 if best else 1),
        "orig": g((maxn + 1) * SZ if best else 1),
        **{k: g(SZ) for k in ("came", "src", "srcch", "frm", "cur", "spare", "sfrom", "wfrom", "wway")},
        "pred": g(longest * SZ if best else 1),
        "how": np.zeros(longest * SZ if best else 1, dtype=np.int8),
        "chosen": g(longest),
        "alive": np.zeros(S, dtype=np.uint8),
    }
    kept = best and longest * ((maxn + 1) * SZ * 24 + SZ * 16) <= KEEP_BYTES
    if kept:
        work |= {
            "trails": g(longest * (maxn + 1) * SZ * 4),
            "bests": f(longest * (maxn + 1) * SZ),
            "tops": f(longest * SZ),
            "wfroms": g(longest * SZ),
            "wways": g(longest * SZ),
        }
    kinds = dict(CGWork._fields_)
    cw = CGWork(**{k: ptr(work.get(k), kinds[k]) for k in kinds})
    letters = g(n_words * MAXLEN)
    count = g(n_words)
    state = g(2 * n_words)
    top = f(n_words)
    way = g(n_words)
    path = g(n_words * MAXLEN * 5)
    value = f(n_words * MAXLEN)
    section = f(n_words)
    started = time.perf_counter()
    code = lib().vm2_segments(
        ctypes.byref(m.prog),
        ctypes.byref(lattice.c),
        ctypes.byref(plan),
        ctypes.byref(cw),
        MODES.index(mode),
        ptr(letters),
        ptr(count),
        ptr(state),
        ptr(top, f64p),
        ptr(way),
        ptr(path),
        ptr(value, f64p),
        ptr(section, f64p),
    )
    seconds = time.perf_counter() - started
    if code:
        raise VmError(f"vm2_segments: {ERRORS.get(code, code)}")
    if not best:
        return Decoded([None] * n_words, np.full((n_words, 2), -1), top, np.zeros(n_words, dtype=np.int32), [[]] * n_words, [[]] * n_words, seconds, section)
    out, paths, values = [], [], []
    for t in range(n_words):
        k = int(count[t])
        out.append(None if k < 0 else tuple(int(x) for x in letters[t * MAXLEN : t * MAXLEN + k]))
        rows = path[t * MAXLEN * 5 : (t * MAXLEN + max(k, 0)) * 5].reshape(-1, 5)
        paths.append([tuple(int(x) for x in r) for r in rows])
        values.append([float(x) for x in value[t * MAXLEN : t * MAXLEN + max(k, 0)]])
    return Decoded(out, state.reshape(-1, 2), top, way, paths, values, seconds, section)


@dataclass
class Written:
    """The units of every word, the letters it took; per word its states, per plain letter its step."""

    words: list[tuple[int, ...]]
    taken: list[int]
    wstate: np.ndarray
    lpath: np.ndarray
    seconds: float = 0.0


def forward(
    m: Machine, text: Text, plain: list[int], lengths=None, word_end=None, word_choice=None, letter_choice=None
) -> Written:
    """
    The plain letters written by the program through its letter tables (word ends: plain word ends, or the
    manuscript's lengths in units).

    Raises:
        Unwritable: A letter or a word end the program cannot write.
        VmError: Another error of the program.
    """
    import time

    c = m.compiled
    n_words = len(lengths) if lengths is not None else len(word_end)
    lines = [int(x) for x in text.line_of_word[:n_words]]
    table_of_line = {line: m.table("letter", text.holes[line]) for line in dict.fromkeys(lines)}
    letter = i32([table_of_line[line] for line in lines])
    tables, nch = m.pointers()
    holes = (
        i32(np.array([text.holes[text.line_of_word[t]] for t in range(n_words)]).reshape(n_words, -1))
        if len(c.holes)
        else i32(np.zeros(n_words))
    )
    plain_a = i32(plain or [0])
    seg = np.ascontiguousarray(text.seg_start[:n_words], dtype=np.uint8)
    line = np.ascontiguousarray(text.line_start[:n_words], dtype=np.uint8)
    w0 = None
    if text.w0_inputs is not None:
        w0 = np.zeros((n_words, NIN - 1), dtype=np.int32)
        given = np.asarray(text.w0_inputs)[:n_words]
        w0[:, : given.shape[1]] = given
    keep = {
        "word_end": None if word_end is None else i32(word_end),
        "lengths": None if lengths is None else i32(lengths),
        "letter_choice": None if letter_choice is None else i32(letter_choice),
        "word_choice": None if word_choice is None else i32(word_choice),
    }
    fw = CForward(
        c.nl,
        ptr(plain_a),
        len(plain),
        ptr(keep["word_end"]),
        ptr(keep["lengths"]),
        n_words,
        ptr(seg, u8p),
        ptr(line, u8p),
        ptr(holes),
        ptr(w0),
        ptr(keep["letter_choice"]),
        ptr(keep["word_choice"]),
        ctypes.cast(tables, vpp),
        ptr(nch),
        ptr(letter),
    )
    cap = 64 * max(1, len(plain)) + 8 * n_words
    out = np.zeros(cap, dtype=np.int32)
    ends = np.zeros(n_words, dtype=np.int32)
    taken = np.zeros(n_words, dtype=np.int32)
    wstate = np.zeros(4 * n_words, dtype=np.int32)
    lpath = np.zeros(6 * max(1, len(plain)), dtype=np.int32)
    started = time.perf_counter()
    code = lib().vm2_forward(
        ctypes.byref(m.prog),
        ctypes.byref(m.world.c),
        ctypes.byref(fw),
        ptr(out),
        cap,
        ptr(ends),
        ptr(taken),
        ptr(wstate),
        ptr(lpath),
    )
    seconds = time.perf_counter() - started
    if code in (-6, -7):
        word = int(np.flatnonzero(taken < 0)[0])
        raise Unwritable(code, word, int(ends[word]) if code == -6 else None)
    if code < 0:
        raise VmError(f"vm2_forward: {ERRORS.get(code, code)}")
    words, at = [], 0
    for end in ends:
        words.append(tuple(int(u) for u in out[at:end]))
        at = int(end)
    return Written(words, [int(x) for x in taken], wstate.reshape(-1, 4), lpath.reshape(-1, 6), seconds)
