"""
The inverse sieve's core in native code (inverse_native.c through ctypes), optional: a machine reads the coarse text
back into cells (inverse_sieve.Reader.read_pass) and the link word -> next word of the reading
(inverse_sieve.link_excess). Python stays the oracle and the fallback: inverse_sieve.measure gives the same numbers
bit for bit on either path (the same order of every sum and comparison, the logarithms from the tables here).

Everything the C side knows comes from here as data: the text's symbols, the codebook of the machine at every
(turn, quarter), the places, the row signs, the automaton's graph, the prices of the cells.

The shared objects for aarch64 and x86_64 ride inside inverse_native_lib.py (base64, sha256; built by
build_inverse_native.py), so they deploy with the scripts. Loaded through a memfd; anything wrong (VOYNICH_NATIVE=0,
an unknown architecture, a hash that does not match, a stale build of the C source, ctypes failing) leaves LIB None
and BACKEND saying why, and inverse_sieve runs its Python loops with the same results.
"""

from __future__ import annotations

import os
import math
import base64
import ctypes
import hashlib
import platform
from pathlib import Path

import numpy as np

ABI = 1
STEPS = 17
SOURCE = Path(__file__).resolve().with_name("inverse_native.c")
BASES = ("none", "page", "line", "word", "letter", "prevword", "indicator", "autokey", "prevfirst")
MARKERS = ("none", "line_first", "word_first", "word_last")
TRIGGERS = ("char", "word", "line")
MASK64 = (1 << 64) - 1

i32p = ctypes.POINTER(ctypes.c_int32)
u64p = ctypes.POINTER(ctypes.c_uint64)
f64p = ctypes.POINTER(ctypes.c_double)


class Ctx(ctypes.Structure):
    """The mirror of Ctx in inverse_native.c, field for field."""

    _fields_ = [  # noqa: RUF012
        ("sym", i32p),
        ("word_start", i32p),
        ("line_start", i32p),
        ("page_start", i32p),
        ("book_start", i32p),
        ("e_off", i32p),
        ("e_len", i32p),
        ("e_sym", i32p),
        ("e_cell_off", i32p),
        ("e_cell_n", i32p),
        ("e_cell", i32p),
        ("e_first_place", i32p),
        ("e_last_place", i32p),
        ("sym_place", i32p),
        ("sym_row", i32p),
        ("row_off", i32p),
        ("row_sym", i32p),
        ("cell_place", i32p),
        ("succ", i32p),
        ("outdeg", i32p),
        ("logp", f64p),
        ("out_len", i32p),
        ("out_cell", i32p),
        ("tmp_len", i32p),
        ("tmp_cell", i32p),
        ("best_len", i32p),
        ("best_cell", i32p),
        ("skip", ctypes.c_double),
        ("n_sym", ctypes.c_int32),
        ("n_cells", ctypes.c_int32),
        ("n_words", ctypes.c_int32),
        ("n_lines", ctypes.c_int32),
        ("n_pages", ctypes.c_int32),
        ("quarters", ctypes.c_int32),
        ("base", ctypes.c_int32),
        ("step", ctypes.c_int32),
        ("skip_every", ctypes.c_int32),
        ("shift", ctypes.c_int32),
        ("has_graph", ctypes.c_int32),
        ("trigger", ctypes.c_int32),
        ("marker", ctypes.c_int32),
        ("pseudo", ctypes.c_int32),
        ("skipped", ctypes.c_int32),
        ("units", ctypes.c_int32),
        ("ambiguous", ctypes.c_int32),
        ("words", ctypes.c_int32),
        ("overflow", ctypes.c_int32),
    ]


def load() -> tuple[ctypes.CDLL | None, str]:
    """The library for this machine and the backend line, or None and why the Python loops run."""
    if os.environ.get("VOYNICH_NATIVE", "1") == "0":
        return None, "python (VOYNICH_NATIVE=0)"

    try:
        import inverse_native_lib as built

        arch = {"arm64": "aarch64", "amd64": "x86_64"}.get(platform.machine().lower(), platform.machine().lower())
        if SOURCE.exists() and hashlib.sha256(SOURCE.read_bytes()).hexdigest() != built.SOURCE_SHA256:
            return None, "python (inverse_native.c changed since the build: run build_inverse_native.py)"
        entry = built.LIBRARIES.get(arch)
        if entry is None:
            return None, f"python (no native build for {arch})"
        blob = base64.b64decode(entry["data"])
        if hashlib.sha256(blob).hexdigest() != entry["sha256"]:
            return None, f"python (sha256 of the {arch} build does not match)"
        fd = os.memfd_create("inverse_native")
        os.write(fd, blob)
        lib = ctypes.CDLL(f"/proc/self/fd/{fd}")
        declare(lib)
        if lib.in_abi() != ABI or lib.in_ctx_size() != ctypes.sizeof(Ctx):
            return None, "python (native ABI does not match inverse_native.py)"
        return lib, f"native ({arch}, lib {entry['sha256'][:12]})"
    except Exception as e:  # noqa: BLE001  any failure of the optional backend means the Python loops
        return None, f"python (native load failed: {type(e).__name__}: {e})"


def declare(lib: ctypes.CDLL) -> None:
    ctx = ctypes.POINTER(Ctx)
    lib.in_abi.restype = ctypes.c_int32
    lib.in_ctx_size.restype = ctypes.c_int32
    lib.in_read.restype = None
    lib.in_read.argtypes = [ctx]
    lib.in_tokens.restype = ctypes.c_int32
    lib.in_tokens.argtypes = [ctx, ctypes.c_int32, i32p, i32p, u64p, u64p]
    lib.in_link.restype = ctypes.c_double
    lib.in_link.argtypes = [i32p, i32p, ctypes.c_int32, ctypes.c_int32] + [ctypes.c_uint64] * 4 + [i32p, u64p, u64p, u64p, f64p, f64p, f64p]


LIB, BACKEND = load()

_XLOG: list[float] = [0.0]
_LOG2: list[float] = [0.0]


def xlog_table(n: int) -> list[float]:
    """x log2 x for x = 0 .. n (math.log2: the one source of logarithms for both paths)."""
    while len(_XLOG) <= n:
        x = len(_XLOG)
        _XLOG.append(x * math.log2(x))
    return _XLOG


def log2_table(n: int) -> list[float]:
    while len(_LOG2) <= n:
        _LOG2.append(math.log2(len(_LOG2)))
    return _LOG2


def seed_words(seed: int) -> list[int]:
    """The four words of xoshiro256** from one seed by splitmix64."""
    out = []
    x = seed & MASK64
    for _ in range(4):
        x = (x + 0x9E3779B97F4A7C15) & MASK64
        z = x
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
        out.append(z ^ (z >> 31))
    return out


def ptr(a: np.ndarray, kind=i32p):
    return a.ctypes.data_as(kind)


class TextArrays:
    """The text as arrays: symbol ids (vocabulary of the text), word, line and page starts."""

    def __init__(self, pages) -> None:
        self.vocab: dict[str, int] = {}
        sym, word_start, line_start, page_start = [], [0], [0], [0]
        for page in pages:
            for line in page:
                for w in line:
                    sym.extend(self.vocab.setdefault(x, len(self.vocab)) for x in w)
                    word_start.append(len(sym))
                line_start.append(len(word_start) - 1)
            page_start.append(len(line_start) - 1)
        self.sym = np.array(sym or [0], dtype=np.int32)
        self.word_start = np.array(word_start, dtype=np.int32)
        self.line_start = np.array(line_start, dtype=np.int32)
        self.page_start = np.array(page_start, dtype=np.int32)
        self.n_units = len(sym)
        self.n_words = len(word_start) - 1


class NativeReader:
    """An inverse_sieve.Reader's tables for the C side over one text; read() returns a NativeReading."""

    def __init__(self, reader, text) -> None:
        if getattr(text, "_arrays", None) is None:
            text._arrays = TextArrays(text.pages)
        t = text._arrays
        self.t = t
        vocab = t.vocab
        n_sym = len(vocab)
        q = reader.book.quarters
        starts = [0]
        e_off, e_len, e_sym, e_cell_off, e_cell_n, e_cell, e_fp, e_lp = [], [], [], [], [], [], [], []
        places = reader.device.places
        for ctx in range(STEPS * q):
            book = reader.book.books[ctx]
            for s in vocab:
                for piece, cells, fu, lu in book.get(s, ()):
                    if any(x not in vocab for x in piece):
                        continue
                    e_off.append(len(e_sym))
                    e_len.append(len(piece))
                    e_sym.extend(vocab[x] for x in piece)
                    e_cell_off.append(len(e_cell))
                    e_cell_n.append(len(cells))
                    e_cell.extend(cells)
                    e_fp.append(places.get(fu, -1))
                    e_lp.append(places.get(lu, -1))
                starts.append(len(e_off))
        arr = lambda xs: np.array(xs or [0], dtype=np.int32)  # noqa: E731
        self.keep = {
            "book_start": arr(starts), "e_off": arr(e_off), "e_len": arr(e_len), "e_sym": arr(e_sym),
            "e_cell_off": arr(e_cell_off), "e_cell_n": arr(e_cell_n), "e_cell": arr(e_cell),
            "e_first_place": arr(e_fp), "e_last_place": arr(e_lp),
        }
        self.keep["sym_place"] = arr([places.get(s, -1) for s in vocab])
        self.keep["sym_row"] = arr([reader.row_place.get(s, -1) for s in vocab])
        row_off, row_sym = [0], []
        for sign in reader.row:
            row_sym.extend(vocab.get(x, -2) for x in sign)
            row_off.append(len(row_sym))
        self.keep["row_off"] = arr(row_off)
        self.keep["row_sym"] = arr(row_sym)
        self.keep["cell_place"] = arr(list(reader.device.cell_place))
        graph = reader.graph or {i: (i,) for i in range(4)}
        self.keep["succ"] = arr([graph[a][b] if b < len(graph[a]) else 0 for a in range(4) for b in range(4)])
        self.keep["outdeg"] = arr([len(graph[a]) for a in range(4)])
        for name in ("out_len", "tmp_len", "best_len"):
            self.keep[name] = np.zeros(max(1, t.n_words), dtype=np.int32)
        for name in ("out_cell", "tmp_cell", "best_cell"):
            self.keep[name] = np.zeros(max(1, t.n_units), dtype=np.int32)
        c = Ctx()
        c.sym, c.word_start, c.line_start, c.page_start = ptr(t.sym), ptr(t.word_start), ptr(t.line_start), ptr(t.page_start)
        for name, a in self.keep.items():
            setattr(c, name, ptr(a))
        c.skip = reader_skip()
        c.n_sym, c.n_cells, c.n_words = n_sym, reader.book.cells, t.n_words
        c.n_lines, c.n_pages, c.quarters = len(t.line_start) - 1, len(t.page_start) - 1, q
        c.base, c.step = BASES.index(reader.base), reader.core.step
        c.skip_every = reader.every if reader.skip_kind == "w" else 0
        c.shift = reader.shift
        c.has_graph = int(reader.graph is not None)
        c.trigger = TRIGGERS.index(reader.core.trigger)
        c.marker, c.pseudo = MARKERS.index(reader.marker), int(reader.pseudo)
        if reader.skip_kind not in ("", "w"):
            raise ValueError(f"native reader: skip kind {reader.skip_kind!r} not built")
        self.ctx = c
        self.n_cells = reader.book.cells

    def read(self, logp: list[float]) -> NativeReading:
        lp = np.array(logp, dtype=np.float64)
        self.ctx.logp = ptr(lp, f64p)
        LIB.in_read(ctypes.byref(self.ctx))
        if self.ctx.overflow:
            raise ValueError("native reader: a word longer than MAXW units or more than MAXST states at a position (inverse_native.c)")
        return NativeReading(self, lp)


class NativeReading:
    def __init__(self, nr: NativeReader, logp: np.ndarray) -> None:
        self.nr = nr
        self.logp = logp
        c = nr.ctx
        self.coverage = 1 - c.skipped / max(1, c.units)
        self.ambiguity = c.ambiguous / max(1, c.words)
        self.out_len = nr.keep["out_len"].copy()
        self.out_cell = nr.keep["out_cell"].copy()

    def cells_counts(self) -> list[int]:
        ws = self.nr.t.word_start
        cells = [int(self.out_cell[ws[w] + j]) for w in range(self.nr.t.n_words) for j in range(self.out_len[w])]
        return np.bincount(np.array(cells, dtype=np.int64), minlength=self.nr.n_cells).tolist() if cells else [0] * self.nr.n_cells

    def link(self, variant: int, draws: int, seed: int) -> float | None:
        nr, t = self.nr, self.nr.t
        c = nr.ctx
        nr.keep["out_len"][:] = self.out_len
        nr.keep["out_cell"][:] = self.out_cell
        n = max(1, t.n_words)
        tok = np.zeros(n, dtype=np.int32)
        seg = np.zeros(n + 1, dtype=np.int32)
        keys = np.zeros(n, dtype=np.uint64)
        srt = np.zeros(n, dtype=np.uint64)
        n_seg = LIB.in_tokens(ctypes.byref(c), variant, ptr(tok), ptr(seg), ptr(keys, u64p), ptr(srt, u64p))
        perm = np.zeros(n, dtype=np.int32)
        pairs, left, right = (np.zeros(n, dtype=np.uint64) for _ in range(3))
        xlog = np.array(xlog_table(n), dtype=np.float64)
        log2n = np.array(log2_table(n), dtype=np.float64)
        observed = ctypes.c_double()
        s = seed_words(seed)
        x = LIB.in_link(ptr(tok), ptr(seg), n_seg, draws, *s, ptr(perm), ptr(pairs, u64p), ptr(left, u64p), ptr(right, u64p), ptr(xlog, f64p), ptr(log2n, f64p), ctypes.byref(observed))
        return None if x < -1e299 else x


def reader_skip() -> float:
    import inverse_sieve

    return inverse_sieve.SKIP
