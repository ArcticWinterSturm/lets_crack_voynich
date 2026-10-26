"""
The sieve's hot loops in native code (native_sieve.c through ctypes), optional and bit for bit the Python ones:
sieve_axes.generate (the walk of a text with the scribe), sieve_axes.readback without a twin (the reader's walk
and Reader.ambiguous; measure 3 also the reader with the language, sieve_lmreader.lmcer_errors, sn_lmcer: the
trigram's logp table comes from Python, the C side only adds in Python's order), sieve_targets.burn, the steps M1, M2, M3a, M3y, M9e, M9a, M14 of sieve_targets.Lazy, and
M11, M27 on word ids. The random generator is CPython's own MT19937: the Python
random.Random's state goes in (getstate), the C side draws exactly what random.py would draw (getrandbits,
_randbelow, random, shuffle, choice, choices), the state comes back (setstate). So the texts, the measures and
every later draw of the scan are the same numbers with or without the native code (test_native_sieve.py).

Floating point: the C side does only IEEE + - * / built with -ffp-contract=off (no FMA on aarch64 either) and
log2 through the pointer of libm's log2, the function math.log2 calls; sums of floats stay in Python (sum() of
floats is compensated from Python 3.12 on, plain before). A self-test at load compares the native log2 with
math.log2.

The shared objects for x86_64 and aarch64 ride inside native_sieve_lib.py (base64, sha256; built by
build_native_sieve.py), so they deploy with the scripts, loaded through a memfd as lamac_native. Anything
wrong (VOYNICH_NATIVE=0, an unknown architecture, a hash that does not match, a stale build, ctypes or libm
failing) leaves LIB None and the Python code runs: the same result, slower. `BACKEND` says which.

Run from data/ (the identity check on this machine: native against Python on real cores, every text and every
record of floors 2+3 compared; in the pool by try on each architecture):
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/native_sieve.py selfcheck --cores 6
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/native_sieve.py selfcheck --cores 6 --space l2u   (and l2uo: the span spaces)
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/native_sieve.py selfcheck --cores 6 --measure 4   (its grid, cells left out and scribes; --kept before its check)
~/voynich_venv/bin/python3 ../scripts/lamac_api.py try --hosts rpi5-16-compute-1 --timeout 3600 ../scripts/native_sieve.py selfcheck --cores 6 --force
"""

from __future__ import annotations

import os
import sys
import math
import time
import base64
import ctypes
import random
import hashlib
import argparse
import platform
from array import array
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

ABI = 3
SOURCE = Path(__file__).resolve().with_name("native_sieve.c")
TURNS = 17
WORD_CAP = 16384
BASES = ("none", "page", "line", "word", "letter", "prevword", "indicator", "autokey", "prevfirst")
UNIT_KINDS = ("letter", "group", "syllable", "word")
NULL_KINDS = ("inside", "word", "seamword")
Q_MODES = ("none", "prefix_o_seam", "prefix_o_next", "y_to_qo")
MARKERS = ("none", "line_first", "word_first", "word_last")
TRIGGERS = ("char", "word", "line")

P = ctypes.c_void_p
I32 = ctypes.c_int32


class Rng(ctypes.Structure):
    _fields_ = [("mt", ctypes.c_uint32 * 624), ("index", I32)]  # noqa: RUF012


class Walk(ctypes.Structure):
    """The mirror of Walk in native_sieve.c, field for field."""

    _fields_ = [  # noqa: RUF012
        *((name, P) for name in (
            "cell_start", "cell_pos", "piece_at", "quarter_of", "det_write", "piece_off", "piece_len", "piece_units",
            "cell_place", "unit_place", "succ", "succ_len", "row_off", "row_len", "row_units", "sign_unit", "sign_place",
            "key_cell", "letter_cell", "word_off", "word_len", "chars", "syl_off", "syl_start", "syl_len",
            "src_off", "src_len", "src_units", "seam_off", "seam_first", "pool", "bench_of",
            "shape", "page_lines")),
        ("f", ctypes.c_double), ("errors", ctypes.c_double),
        *((name, I32) for name in (
            "n_cells", "n_lang_words", "n_src", "n_pool", "n_letters", "n_pages", "n_units",
            "any", "in_q", "graph_on", "trigger", "base", "step", "skip", "every", "shift",
            "unit_kind", "null_kind", "nullstate", "q_mode", "marker", "pseudo",
            "u_e", "u_o", "u_y", "u_q", "u_k", "u_t", "u_p", "u_f")),
        *((name, P) for name in ("tok_type", "type_off", "type_len", "type_syms", "hash")),
        *((name, I32) for name in ("cap_tokens", "cap_types", "cap_syms", "hcap", "n_tokens", "n_types", "n_type_syms", "error")),
        ("lost", ctypes.c_int64), ("done", ctypes.c_int64),
        ("rng", Rng),
    ]


class Read(ctypes.Structure):
    """The mirror of Read in native_sieve.c."""

    _fields_ = [  # noqa: RUF012
        *((name, P) for name in ("units", "word_off", "word_cut", "cut_cell", "cut_len", "cut_letter", "ctx_turn", "ctx_q")),
        *((name, I32) for name in ("cap_units", "cap_letters", "cap_words", "n_words", "n_units", "n_letters", "error")),
        ("amb", ctypes.c_int64), ("wrong", ctypes.c_int64),
        *((name, P) for name in ("book_n", "book_piece", "book_mask", "book_done")),
        ("line_end", P), ("cap_lines", I32), ("n_lines", I32),
    ]


class Lm(ctypes.Structure):
    """The mirror of Lm in native_sieve.c: the trigram of the reader with the language (sieve_lmreader)."""

    _fields_ = [("table", P), ("rank_of", P), ("flat", ctypes.c_double), ("v", I32), ("error", I32), ("errors", ctypes.c_int64)]  # noqa: RUF012


BOOK_CAP = 512
# The architectures whose build passed `selfcheck` on a machine of the pool; another one runs the Python code
# until it does (selfcheck --force loads it there for the check). aarch64 passed on rpi5-16-compute-1 on 24 Oct
# 2026 for ABI 1, 2 and 3 (ABI 3: selfcheck with measure 3 on rpi5-16-compute-1, and the readback and nulls of
# the 88 variants of the check of measure 3 the same as on x86_64).
VERIFIED = ("x86_64", "aarch64")


def load(force: bool = False) -> tuple[ctypes.CDLL | None, str]:
    """The library for this machine and the backend line, or None and why the Python code runs."""
    if os.environ.get("VOYNICH_NATIVE", "1") == "0":
        return None, "python (VOYNICH_NATIVE=0)"
    try:
        import native_sieve_lib as built

        arch = {"arm64": "aarch64", "amd64": "x86_64"}.get(platform.machine().lower(), platform.machine().lower())
        if SOURCE.exists() and hashlib.sha256(SOURCE.read_bytes()).hexdigest() != built.SOURCE_SHA256:
            return None, "python (native_sieve.c changed since the build: run build_native_sieve.py)"
        entry = built.LIBRARIES.get(arch)
        if entry is None:
            return None, f"python (no native build for {arch})"
        if arch not in VERIFIED and not force:
            return None, f"python (the {arch} build is not verified yet: native_sieve.py selfcheck --force on such a machine)"
        blob = base64.b64decode(entry["data"])
        if hashlib.sha256(blob).hexdigest() != entry["sha256"]:
            return None, f"python (sha256 of the {arch} build does not match)"
        fd = os.memfd_create("native_sieve")
        os.write(fd, blob)
        lib = ctypes.CDLL(f"/proc/self/fd/{fd}")
        declare(lib)
        if lib.sn_abi() != ABI or lib.sn_walk_size() != ctypes.sizeof(Walk):
            return None, "python (native ABI does not match native_sieve.py)"
        libm = ctypes.CDLL("libm.so.6")
        lib.sn_set_log2(ctypes.cast(libm.log2, P).value)
        lib.sn_set_pow(ctypes.cast(libm.pow, P).value)
        rng = random.Random(5)
        for _ in range(2000):
            x = rng.randrange(1, 10**7) / rng.randrange(1, 10**7)
            if lib.sn_log2(x) != math.log2(x):
                return None, "python (libm log2 is not the log2 of math.log2)"
            y = (rng.random() - 0.5) * 10 ** rng.randrange(-8, 4)
            if lib.sn_square(y) != y**2 or lib.sn_square(x) != x**2:
                return None, "python (libm pow is not the pow of float ** 2)"
        return lib, f"native ({arch}, lib {entry['sha256'][:12]})"
    except Exception as e:  # noqa: BLE001  any failure of the optional backend means the Python code
        return None, f"python (native load failed: {type(e).__name__}: {e})"


def declare(lib: ctypes.CDLL) -> None:
    lib.sn_abi.restype = I32
    lib.sn_walk_size.restype = I32
    lib.sn_set_log2.restype = None
    lib.sn_set_log2.argtypes = [P]
    lib.sn_log2.restype = ctypes.c_double
    lib.sn_log2.argtypes = [ctypes.c_double]
    lib.sn_walk.restype = None
    lib.sn_walk.argtypes = [ctypes.POINTER(Walk)]
    lib.sn_readback.restype = None
    lib.sn_readback.argtypes = [ctypes.POINTER(Walk), ctypes.POINTER(Read)]
    lib.sn_lmcer.restype = None
    lib.sn_lmcer.argtypes = [ctypes.POINTER(Walk), ctypes.POINTER(Read), ctypes.POINTER(Lm)]
    lib.sn_burn.restype = None
    lib.sn_burn.argtypes = [ctypes.POINTER(Rng), P, I32]
    lib.sn_seam.restype = None
    lib.sn_seam.argtypes = [ctypes.POINTER(Rng), P, I32, P, P, I32, I32, P, P, P, P, P, P, P, P]
    lib.sn_gallows.restype = None
    lib.sn_gallows.argtypes = [ctypes.POINTER(Rng), P, I32, P, I32, I32, I32, P, P]
    lib.sn_text.restype = None
    lib.sn_text.argtypes = [ctypes.POINTER(Walk), P, P, I32, *[P] * 10]
    lib.sn_set_pow.restype = None
    lib.sn_set_pow.argtypes = [P]
    lib.sn_square.restype = ctypes.c_double
    lib.sn_square.argtypes = [ctypes.c_double]
    lib.sn_link.restype = I32
    lib.sn_link.argtypes = [ctypes.POINTER(Rng), P, I32, P, I32, I32, P, P, P, I32, P, P, P, I32, P, P, P, P, P]
    lib.sn_page_r2.restype = I32
    lib.sn_page_r2.argtypes = [ctypes.POINTER(Rng), P, P, I32, P, I32, I32, I32, P, P, P, I32, P]
    lib.sn_repeats.restype = None
    lib.sn_repeats.argtypes = [ctypes.POINTER(Rng), P, I32, I32, P, P]


LIB, BACKEND = load()
# Switch for the identity check: both paths in one process.
ACTIVE = LIB is not None


def active() -> bool:
    return ACTIVE


def buffer_of(code: str, ctype, values) -> ctypes.Array:
    a = array(code, values)
    if not a:
        a.append(0)
    return (ctype * len(a)).from_buffer(a)


def i32s(values) -> ctypes.Array:
    return buffer_of("i", I32, values)


def u8s(values) -> ctypes.Array:
    return buffer_of("B", ctypes.c_uint8, values)


RNG_BYTES = ctypes.sizeof(Rng)
assert RNG_BYTES == 625 * 4


def put_rng(state: tuple, r: Rng) -> None:
    """random.Random.getstate()[1] is the 624 words and the index: Rng's layout."""
    ctypes.memmove(ctypes.addressof(r), array("I", state[1]).tobytes(), RNG_BYTES)


def take_rng(rng: random.Random, state: tuple, r: Rng) -> None:
    internal = array("I")
    internal.frombytes(ctypes.string_at(ctypes.addressof(r), RNG_BYTES))
    rng.setstate((state[0], tuple(internal), state[2]))


# ------------------------------------------------------------------------------------------------ vocabulary

VOCAB: list[str] = []
VOCAB_ID: dict[str, int] = {}


def uid(unit: str) -> int:
    i = VOCAB_ID.get(unit)
    if i is None:
        i = VOCAB_ID[unit] = len(VOCAB)
        VOCAB.append(unit)
    return i


def uids(units) -> list[int]:
    return [uid(u) for u in units]


_UNIT_TABLES: dict = {}


def unit_tables() -> dict:
    """
    Per vocabulary size: the bench symbol of every unit (sieve_targets.BENCH_LETTERS), -1 if none; whether a
    symbol is a gallows (sieve_targets.GALLOWS_SYMBOLS) or of the a family (canon_alphabet.A_FAMILY).
    """
    import sieve_targets as st

    n = len(VOCAB)
    if _UNIT_TABLES.get("n") != n:
        bench = {u: uid(b) for u, b in st.BENCH_LETTERS.items()}
        uid("l")
        n = len(VOCAB)
        _UNIT_TABLES.clear()
        _UNIT_TABLES.update(n=n, bench_of=i32s(bench.get(VOCAB[i], -1) for i in range(n)),
                            gallows=u8s(VOCAB[i] in st.GALLOWS_SYMBOLS for i in range(n)),
                            afam=u8s(bool(st.canon.A_FAMILY.fullmatch(VOCAB[i])) for i in range(n)))
    return _UNIT_TABLES


_SOURCES: dict = {}


def sources() -> dict:
    """The wheel's items and the seam's first symbols (sieve_axes.neutral_source, seam_firsts) as id arrays."""
    import sieve_axes as sx

    of = _SOURCES.get("of")
    if of is None or of[0] is not sx.neutral_source() or of[1] is not sx.seam_firsts():
        import sieve_targets as st

        _SOURCES.clear()
        _SEAM_INDEX.clear()
        src = sx.neutral_source()
        off, lens, units = [], [], []
        for w in src:
            off.append(len(units))
            lens.append(len(w))
            units.extend(uids(w))
        firsts = sx.seam_firsts()
        by_sym = {uid(last): uids(symbols) for last, symbols in firsts.items()}
        for b in st.BENCH_LETTERS.values():
            uid(b)
        pool = uids(sx.unit_pool())
        _SOURCES.update(of=(src, firsts), src_off=i32s(off), src_len=i32s(lens), src_units=i32s(units), n_src=len(src), by_sym=by_sym,
                        pool=i32s(pool), n_pool=len(pool))
    return _SOURCES


_SEAM_INDEX: dict = {}


def seam_index() -> tuple:
    """seam_off over the whole vocabulary (it grows), seam_first."""
    n = len(VOCAB)
    if _SEAM_INDEX.get("n") != n:
        by_sym = sources()["by_sym"]
        off, words = [0], []
        for s in range(n):
            words.extend(by_sym.get(s, ()))
            off.append(len(words))
        _SEAM_INDEX.clear()
        _SEAM_INDEX.update(n=n, off=i32s(off), words=i32s(words))
    return _SEAM_INDEX["off"], _SEAM_INDEX["words"]


_GROUPS: dict = {}


def group_tables(group: str, alphabet: str = "fold") -> dict:
    """The language's words (in the alphabet) as char ids, their syllables, the key's letters in key_of's order."""
    import sieve_grammar as sg

    words = sg.alphabet_words(group, alphabet)
    key = group if alphabet == "fold" else (group, alphabet)
    if key not in _GROUPS or _GROUPS[key]["words"] is not words:
        from collections import Counter

        letters = [c for c, _ in Counter("".join(words[:20000])).most_common()]
        char_id: dict[str, int] = {c: i for i, c in enumerate(letters)}
        off, lens, chars, syl_off, syl_start, syl_len = [], [], [], [], [], []
        for w in words:
            off.append(len(chars))
            lens.append(len(w))
            chars.extend(char_id.setdefault(c, len(char_id)) for c in w)
            syl_off.append(len(syl_start))
            for m in sg.SYLLABLE.finditer(w):
                syl_start.append(m.start())
                syl_len.append(m.end() - m.start())
        syl_off.append(len(syl_start))
        _GROUPS[key] = {"words": words, "letters": letters, "char_id": char_id, "n": len(words), "word_off": i32s(off), "word_len": i32s(lens), "chars": i32s(chars),
                          "syl_off": i32s(syl_off), "syl_start": i32s(syl_start), "syl_len": i32s(syl_len)}
    return _GROUPS[key]


def machine_tables(device, core) -> dict:
    """What the walk needs of the device and the core, cached on the device by the core's cell rule and automaton."""
    import sieve_axes as sx
    import sieve_grammar as sg

    cache = device.__dict__.setdefault("_native", {})
    automaton = core.graph != "none"
    out_q = automaton and core.control in ("output", "both")
    in_q = automaton and core.control in ("input", "both")
    key = (core.cell, core.graph, core.control)
    if key in cache:
        return cache[key]
    positions = [p for ps in device.cells for p in ps]
    pos_id = {p: i for i, p in enumerate(positions)}
    pieces: dict[tuple, int] = {}
    piece_off, piece_len, piece_units = [], [], []

    def piece_id(piece) -> int:
        if not piece:
            return -1
        if piece not in pieces:
            pieces[piece] = len(pieces)
            piece_off.append(len(piece_units))
            piece_len.append(len(piece))
            piece_units.extend(uids(piece))
        return pieces[piece]

    cell_start = [0]
    for ps in device.cells:
        cell_start.append(cell_start[-1] + len(ps))
    piece_at = [piece_id(device.piece(p, t, q if out_q else None)) for p in positions for t in range(TURNS) for q in range(4)]
    quarter_of = [device.quarter_of(p, t) for p in positions for t in range(TURNS)]
    det = [piece_id(device.write(c, t, q, core, None)) for c in range(len(device.cells)) for t in range(TURNS) for q in range(4)] if core.cell != "any" else []
    graph = sx.GRAPHS[core.graph]
    succ, succ_len = [], []
    for q in range(4):
        nxt = graph[q] if graph is not None else (0,)
        succ.extend([*nxt, *[0] * (4 - len(nxt))])
        succ_len.append(len(nxt))
    row_off, row_len, row_units = [], [], []
    for place in range(TURNS):
        units = sx.row_sign(place)
        row_off.append(len(row_units))
        row_len.append(len(units))
        row_units.extend(uids(units))
    out = {
        "cell_start": i32s(cell_start), "cell_pos": i32s(pos_id[p] for ps in device.cells for p in ps), "piece_at": i32s(piece_at),
        "quarter_of": i32s(quarter_of), "det_write": i32s(det), "piece_off": i32s(piece_off), "piece_len": i32s(piece_len),
        "piece_units": i32s(piece_units), "cell_place": i32s(device.cell_place), "succ": i32s(succ), "succ_len": i32s(succ_len),
        "row_off": i32s(row_off), "row_len": i32s(row_len), "row_units": i32s(row_units),
        "sign_unit": i32s(uids(sg.ROW_SIGNS)), "sign_place": i32s(sg.row_place(s) for s in sg.ROW_SIGNS),
        "places": dict(device.places), "n_cells": len(device.cells), "any": core.cell == "any", "in_q": in_q, "graph_on": automaton,
        "max_cell": max(len(ps) for ps in device.cells),
    }
    if len(cache) > 32:
        cache.clear()
    cache[key] = out
    return out


_SHAPES: dict = {}


def shape_tables(hand: str, pages: int | None = None) -> tuple:
    """
    The shape of the hand (its first `pages` pages), cached by the shape object sieve_axes.shape returns (a test
    may put another one there): (pages of line lengths, line lengths, lines a page, words).
    """
    import sieve_axes as sx

    whole = sx.shape(hand)
    got = _SHAPES.get((hand, pages))
    if got is None or got[4] is not whole:
        shape = whole if pages is None else whole[:pages]
        lines = [n for page in shape for n in page]
        got = _SHAPES[hand, pages] = (shape, i32s(lines), i32s(len(page) for page in shape), sum(lines), whole)
    return got


_BUFFERS: dict = {}


def buffers(tokens: int, syms: int = 0) -> dict:
    """The walk's output arrays for `tokens` words; the symbols of the distinct words at least `syms` (64 a word by default)."""
    syms = max(tokens * 64, syms)
    b = _BUFFERS.get("b")
    if b is None or b["tokens"] < tokens or b["cap_syms"] < syms:
        hcap = 1
        while hcap < 2 * tokens:
            hcap *= 2
        b = {"tokens": tokens, "tok_type": (I32 * tokens)(), "type_off": (I32 * tokens)(), "type_len": (I32 * tokens)(),
             "type_syms": (I32 * syms)(), "hash": (I32 * hcap)(), "hcap": hcap, "cap_syms": syms}
        _BUFFERS["b"] = b
    return b


def wire_buffers(w: "Walk", b: dict, tokens: int) -> None:
    for name in ("tok_type", "type_off", "type_len", "type_syms", "hash"):
        setattr(w, name, ctypes.addressof(b[name]))
    w.cap_tokens, w.cap_types, w.cap_syms, w.hcap = tokens, tokens, b["cap_syms"], b["hcap"]


def prepare(device, core, scribe, group: str, f: float, errors: float, rng: random.Random, shape: tuple) -> tuple | None:
    """
    The Walk of sieve_axes.walk for this text, with key_of already drawn from rng here in Python (its first draws);
    (walk, the arrays it points into, the unit tables), or None when the core cannot run natively.
    """
    import sieve_axes as sx
    import sieve_grammar as sg

    m = machine_tables(device, core)
    if m["max_cell"] > 64:
        return None
    alphabet = sg.alphabet_name(core.alphabet, m["n_cells"])
    g = group_tables(group, alphabet)
    src = sources()
    if core.key == "drawn":
        cells = list(range(m["n_cells"]))
        rng.shuffle(cells)
        key = {c: cells[i] if i < len(cells) else rng.choice(cells) for i, c in enumerate(g["letters"])}
    else:
        key = sx.key_for(device, core, group, rng, alphabet)
    pages_shape, lines, page_lines, tokens, _ = shape
    base, kind, every, spec = sx.driver_parts(core.driver)
    for u in ("e", "o", "y", "q", "k", "t", "p", "f", *m["places"]):
        uid(u)
    ut = unit_tables()
    seam_off, seam_word = seam_index()
    unit_place = [-1] * len(VOCAB)
    for u, place in m["places"].items():
        unit_place[VOCAB_ID[u]] = place
    if ut["n"] != len(VOCAB):
        raise RuntimeError("native_sieve: the vocabulary grew while the tables were built")
    key_cell = [-1] * len(g["char_id"])
    for c, cell in key.items():
        key_cell[g["char_id"][c]] = cell
    b = buffers(tokens)
    keep = {"key_cell": i32s(key_cell), "letter_cell": i32s(key[c] for c in key), "unit_place": i32s(unit_place)}
    w = Walk()
    for name in ("cell_start", "cell_pos", "piece_at", "quarter_of", "det_write", "piece_off", "piece_len", "piece_units", "cell_place",
                 "succ", "succ_len", "row_off", "row_len", "row_units", "sign_unit", "sign_place"):
        setattr(w, name, ctypes.addressof(m[name]))
    for name in ("word_off", "word_len", "chars", "syl_off", "syl_start", "syl_len"):
        setattr(w, name, ctypes.addressof(g[name]))
    for name in ("src_off", "src_len", "src_units", "pool"):
        setattr(w, name, ctypes.addressof(src[name]))
    for name, a in keep.items():
        setattr(w, name, ctypes.addressof(a))
    w.seam_off, w.seam_first, w.bench_of = ctypes.addressof(seam_off), ctypes.addressof(seam_word), ctypes.addressof(ut["bench_of"])
    w.shape, w.page_lines = ctypes.addressof(lines), ctypes.addressof(page_lines)
    w.f, w.errors = f, errors
    w.n_cells, w.n_lang_words, w.n_src, w.n_pool, w.n_letters, w.n_pages, w.n_units = m["n_cells"], g["n"], src["n_src"], src["n_pool"], len(key), len(pages_shape), len(VOCAB)
    w.any, w.in_q, w.graph_on, w.trigger = m["any"], m["in_q"], m["graph_on"], TRIGGERS.index(core.trigger)
    w.base, w.step, w.skip, w.every = BASES.index(base), core.step, ("", "w", "p").index(kind), every or 1
    w.shift = sx.shift_of(spec, core.step) if kind else 0
    w.unit_kind, w.null_kind, w.nullstate = UNIT_KINDS.index(scribe.unit), NULL_KINDS.index(scribe.null), ("update", "skip").index(scribe.nullstate)
    w.q_mode, w.marker, w.pseudo = Q_MODES.index(scribe.q), MARKERS.index(scribe.marker), scribe.marker_mode == "pseudorandom"
    w.u_e, w.u_o, w.u_y, w.u_q, w.u_k, w.u_t, w.u_p, w.u_f = (VOCAB_ID[u] for u in ("e", "o", "y", "q", "k", "t", "p", "f"))
    wire_buffers(w, b, tokens)
    return w, (m, g, src, keep, b, seam_off, seam_word, lines, page_lines), ut


def generate(device, core, scribe, group: str, f: float, rng: random.Random, hand: str, errors: float) -> tuple[list, float] | None:
    """
    sieve_axes.generate natively; None when this core cannot run natively (then the caller walks in Python, the
    same text). key_of runs in Python on rng, the rest of the walk in C on rng's state.
    """
    import sieve_grammar as sg

    shape = shape_tables(hand)
    prepared = prepare(device, core, scribe, group, f, errors, rng, shape)
    if prepared is None:
        return None
    w, refs, ut = prepared
    pages_shape, b = shape[0], refs[4]
    state = rng.getstate()
    put_rng(state, w.rng)
    LIB.sn_walk(ctypes.byref(w))
    while w.error == 3:
        # The distinct words outgrew the symbol buffer (long words: inside nulls at a high F, 25 Oct 2026). The walk
        # starts from scratch on every call, so the same state redone with a larger buffer gives the same text.
        b = buffers(w.cap_tokens, 4 * b["cap_syms"])
        wire_buffers(w, b, w.cap_tokens)
        put_rng(state, w.rng)
        LIB.sn_walk(ctypes.byref(w))
    if w.error:
        raise RuntimeError(f"native_sieve walk: error {w.error} for {core} / {scribe}")
    take_rng(rng, state, w.rng)
    syms = b["type_syms"][: w.n_type_syms]
    offs, lens = b["type_off"][: w.n_types], b["type_len"][: w.n_types]
    vocab = VOCAB
    types = [tuple([vocab[s] for s in syms[o : o + n]]) for o, n in zip(offs, lens)]
    toks = b["tok_type"][: w.n_tokens]
    per_word = {k: (I32 * max(1, w.n_tokens))() for k in ("first", "last", "second", "flags", "e")}
    per_type = [(I32 * max(1, w.n_types))() for _ in range(5)]
    LIB.sn_text(ctypes.byref(w), ctypes.addressof(ut["gallows"]), ctypes.addressof(ut["afam"]), VOCAB_ID["l"],
                *(ctypes.addressof(per_word[k]) for k in ("first", "last", "second", "flags", "e")), *(ctypes.addressof(a) for a in per_type))
    pages, at = Pages(), 0
    for page in pages_shape:
        out = []
        for n in page:
            out.append([types[t] for t in toks[at : at + n]])
            at += n
        pages.append(out)
    pages.native = (types, toks, per_word)
    if sg.STEPS != TURNS:
        raise ValueError("native_sieve assumes 17 turns")
    return pages, (w.lost / w.done if w.done else 0.0)


_READ: dict = {}


def read_buffers(words: int, lines: int) -> tuple[Read, list]:
    got = _READ.get((words, lines))
    if got is None:
        letters, units = words * 64, words * 256
        keep = [(I32 * units)(), (I32 * (words + 1))(), (I32 * (words + 1))(), *((I32 * letters)() for _ in range(5)),
                (I32 * (TURNS * 4))(), (I32 * (TURNS * 4 * BOOK_CAP))(), (ctypes.c_uint64 * (TURNS * 4 * BOOK_CAP))(), (I32 * (TURNS * 4))(), (I32 * max(1, lines))()]
        r = Read()
        for name, a in zip(("units", "word_off", "word_cut", "cut_cell", "cut_len", "cut_letter", "ctx_turn", "ctx_q", "book_n", "book_piece", "book_mask", "book_done", "line_end"), keep):
            setattr(r, name, ctypes.addressof(a))
        r.cap_units, r.cap_letters, r.cap_words, r.cap_lines = units, letters, words, max(1, lines)
        got = _READ[words, lines] = (r, keep)
    return got


_LM: dict = {}


def lm_tables(group: str, alphabet: str, char_id: dict[str, int]) -> tuple[Lm, list]:
    """The trigram of the language for sn_lmcer: its logp table by rank and the walk's char ids mapped to ranks."""
    import sieve_lmreader as lmr

    lm = lmr.trigram(group, alphabet)
    key = (group, alphabet, len(char_id))
    got = _LM.get(key)
    if got is None or got[2] is not lm:
        rank = {c: i for i, c in enumerate(lm.letters)}
        rank_of = [-1] * max(64, len(char_id))
        for c, i in char_id.items():
            rank_of[i] = rank.get(c, -1)
        keep = [buffer_of("d", ctypes.c_double, lm.table()), i32s(rank_of)]
        L = Lm()
        L.table, L.rank_of = ctypes.addressof(keep[0]), ctypes.addressof(keep[1])
        L.flat, L.v = -math.log(lm.v), lm.v
        got = _LM[key] = (L, keep, lm)
    return got[0], got[1]


def readback(device, core, group: str, seed: int, pages: int, measure: int = 2) -> dict | None:
    """sieve_axes.readback without a twin natively; None: let Python do it (the same numbers)."""
    import sieve_axes as sx

    rng = random.Random(seed)
    shape = shape_tables("2", pages)
    prepared = prepare(device, core, sx.Scribe(), group, 0.0, 0.0, rng, shape)
    if prepared is None or prepared[1][0]["n_cells"] > 64:
        return None
    w, refs, _ = prepared
    r, _ = read_buffers(shape[3], len(shape[1]))
    put_rng(rng.getstate(), w.rng)
    LIB.sn_readback(ctypes.byref(w), ctypes.byref(r))
    if w.error or r.error:
        return None
    letters = r.n_letters
    out = {"amb2": r.amb / max(1, letters), "wrong": r.wrong / max(1, letters), "lost": w.lost / w.done if w.done else 0.0, "letters": letters}
    if measure == 3:
        L, _ = lm_tables(group, sx.sg.alphabet_name(core.alphabet, refs[0]["n_cells"]), refs[1]["char_id"])
        LIB.sn_lmcer(ctypes.byref(w), ctypes.byref(r), ctypes.byref(L))
        if L.error or r.error:
            return None
        out["lmcer"] = L.errors / max(1, letters)
    return out


# ------------------------------------------------------------------------------------------------ measures


def burn(rng: random.Random, lengths) -> None:
    lengths = list(lengths)
    if not lengths:
        return
    state = rng.getstate()
    r = Rng()
    put_rng(state, r)
    held = i32s(lengths)
    LIB.sn_burn(ctypes.byref(r), ctypes.addressof(held), len(lengths))
    take_rng(rng, state, r)


class Pages(list):
    """The pages of a native text; .native = (word types, the type of every word in order)."""

    native: tuple


class Text:
    """
    The arrays of a text (Lazy's pages and lines) the native measures read, built once per Lazy: from the walk for
    a native text, else typed here (the same arrays).
    """

    def __init__(self, pages, lines) -> None:
        import sieve_targets as st

        off = [0]
        for line in lines:
            off.append(off[-1] + len(line))
        self.n_lines, self.n_pages = len(lines), len(pages)
        self.line_off = i32s(off)
        self.line_page = i32s(p for p, page in enumerate(pages) for _ in page)
        native = getattr(pages, "native", None)
        if native is not None and sum(len(line) for line in lines) == len(native[1]):
            self.types, self.toks, arrays = native
            self.first, self.last, self.second, self.flags, self.e = (arrays[k] for k in ("first", "last", "second", "flags", "e"))
        else:
            ids: dict = {}
            self.toks = [ids.setdefault(w, len(ids)) for line in lines for w in line]
            types = self.types = list(ids)
            gal, afam = st.GALLOWS_SYMBOLS, st.canon.A_FAMILY
            first = [uid(w[0]) for w in types]
            last = [uid(w[-1]) for w in types]
            second = [uid(w[1]) if len(w) > 1 else -1 for w in types]
            flags = [any(x in gal for x in w) | (w[-1] == "l") << 1 | (w[-1] == "y") << 2 | any(afam.fullmatch(x) for x in w) << 3 for w in types]
            e = [sum(x == "e" for x in w) for w in types]
            self.first = i32s([first[t] for t in self.toks])
            self.last = i32s([last[t] for t in self.toks])
            self.second = i32s([second[t] for t in self.toks])
            self.flags = i32s([flags[t] for t in self.toks])
            self.e = i32s([e[t] for t in self.toks])
        self.n = len(self.toks)
        self.ids = i32s(self.toks)
        self.lines = lines
        self.idx = (I32 * max(1, self.n))()


def text_of(lazy) -> Text:
    t = lazy.__dict__.get("_native")
    if t is None:
        t = lazy._native = Text(lazy.pages, lazy.lines)
    return t


def seam(t: Text, right: str, rng: random.Random, deals: int) -> float:
    """sieve_targets.seam_above_null with left = the last symbol, right = the first or the second symbol."""
    import statistics

    n_sym = len(VOCAB)
    cells = n_sym * n_sym
    counts, order = (ctypes.c_int64 * cells)(), (I32 * cells)()
    lt, rt = (ctypes.c_int64 * n_sym)(), (ctypes.c_int64 * n_sym)()
    terms = (ctypes.c_double * (cells * (deals + 1)))()
    terms_n, pairs_n = (I32 * (deals + 1))(), (ctypes.c_int64 * (deals + 1))()
    state = rng.getstate()
    r = Rng()
    put_rng(state, r)
    LIB.sn_seam(ctypes.byref(r), ctypes.addressof(t.line_off), t.n_lines, ctypes.addressof(t.last), ctypes.addressof(t.first if right == "first" else t.second),
                n_sym, deals, ctypes.addressof(t.idx), ctypes.addressof(counts), ctypes.addressof(order), ctypes.addressof(lt), ctypes.addressof(rt),
                ctypes.addressof(terms), ctypes.addressof(terms_n), ctypes.addressof(pairs_n))
    take_rng(rng, state, r)
    mi = [sum(terms[d * cells : d * cells + terms_n[d]]) if pairs_n[d] else 0.0 for d in range(deals + 1)]
    return mi[0] - statistics.fmean(mi[1:])


def gallows_after(t: Text, last: str, rng: random.Random, deals: int) -> float:
    """sieve_targets.gallows_after with before = the last symbol is `last` (l or y)."""
    import statistics

    out = (ctypes.c_int64 * (2 * (deals + 1)))()
    state = rng.getstate()
    r = Rng()
    put_rng(state, r)
    LIB.sn_gallows(ctypes.byref(r), ctypes.addressof(t.line_off), t.n_lines, ctypes.addressof(t.flags), 2 if last == "l" else 4, 1,
                   deals, ctypes.addressof(t.idx), ctypes.addressof(out))
    take_rng(rng, state, r)
    shares = [out[2 * d] / out[2 * d + 1] if out[2 * d + 1] else float("nan") for d in range(deals + 1)]
    null = statistics.fmean(shares[1:])
    return shares[0] / null if null else float("nan")


def repeats(t: Text, rng: random.Random, deals: int) -> tuple[float, float]:
    """sieve_targets.repeats."""
    out = (ctypes.c_int64 * 4)()
    work = (I32 * max(1, t.n))()
    state = rng.getstate()
    r = Rng()
    put_rng(state, r)
    LIB.sn_repeats(ctypes.byref(r), ctypes.addressof(t.ids), t.n, deals, ctypes.addressof(work), ctypes.addressof(out))
    take_rng(rng, state, r)
    xx, aba, nx, na = out
    return xx / (nx / deals) if nx else float("nan"), aba / (na / deals) if na else float("nan")


def page_r2(t: Text, afam: bool, rng: random.Random, deals: int) -> float | None:
    """sieve_targets.page_r2 with the value e per word (M9e) or a-family word (M9a); None: let Python do it."""
    import statistics

    n, n_pages = t.n_lines, t.n_pages
    vals = (ctypes.c_double * max(1, n))()
    total = (ctypes.c_double * max(1, n * (deals + 1)))()
    between = (ctypes.c_double * max(1, n_pages * (deals + 1)))()
    groups = I32()
    state = rng.getstate()
    r = Rng()
    put_rng(state, r)
    value, shift, mask = (t.flags, 3, 1) if afam else (t.e, 0, -1)
    if LIB.sn_page_r2(ctypes.byref(r), ctypes.addressof(t.line_off), ctypes.addressof(t.line_page), n, ctypes.addressof(value), shift, mask, deals,
                      ctypes.addressof(vals), ctypes.addressof(total), ctypes.addressof(between), n_pages, ctypes.byref(groups)):
        return None
    take_rng(rng, state, r)
    g = groups.value
    r2 = []
    for d in range(deals + 1):
        tot = sum(total[d * n : (d + 1) * n])
        r2.append(sum(between[d * n_pages : d * n_pages + g]) / tot if tot else 0.0)
    return r2[0] - statistics.fmean(r2[1:])


def clumping(toks: list[int]) -> float:
    """sieve_targets.clumping on word ids (the first occurrence orders them as the words)."""
    import statistics
    from collections import Counter

    import sieve_targets as st

    top = [w for w, _ in Counter(toks).most_common(st.TOP_WORDS)]
    starts = range(0, len(toks) - st.BLOCK + 1, st.BLOCK)
    if len(starts) < 5:
        return float("nan")
    blocks = [Counter(toks[i : i + st.BLOCK]) for i in starts]
    ratios = []
    for w in top:
        counts = [b[w] for b in blocks]
        mean = statistics.fmean(counts)
        if mean > 0:
            ratios.append(statistics.pvariance(counts) / mean)
    return statistics.fmean(ratios)


_LINK_STATE: dict = {}


def inner_link(t: Text, draws: int, seed: int) -> float:
    """word_link.word_link(lines, ("inner",), draws, seed)["inner"].excess: the inner parts of neighbouring words."""
    import word_link as wl

    inner: dict = {}
    of_type = [inner.setdefault(w[1:-1] if len(w) > 2 else (), len(inner)) for w in t.types]
    segments = [line for line in t.lines if line]
    off = [0]
    for line in segments:
        off.append(off[-1] + len(line))
    if off[-1] != t.n:
        raise RuntimeError("native_sieve: a line of the text has a None word")
    tok = i32s([of_type[x] for x in t.toks])
    n_sym, n, cap = len(inner), max(1, t.n), max(1, t.n)
    hcap = 1
    while hcap < 2 * cap:
        hcap *= 2
    perm, pool, hsh = (I32 * n)(), (I32 * n)(), (I32 * hcap)()
    pa, pb, pc = (I32 * cap)(), (I32 * cap)(), (ctypes.c_int64 * cap)()
    lt, rt = (ctypes.c_int64 * max(1, n_sym))(), (ctypes.c_int64 * max(1, n_sym))()
    terms = (ctypes.c_double * (cap * (draws + 1)))()
    terms_n, pairs_n = (I32 * (draws + 1))(), (ctypes.c_int64 * (draws + 1))()
    if seed not in _LINK_STATE:
        _LINK_STATE[seed] = random.Random(seed).getstate()
    r = Rng()
    put_rng(_LINK_STATE[seed], r)
    seg_off = i32s(off)
    if LIB.sn_link(ctypes.byref(r), ctypes.addressof(seg_off), len(segments), ctypes.addressof(tok), n_sym, draws, ctypes.addressof(perm), ctypes.addressof(pool),
                   ctypes.addressof(hsh), hcap, ctypes.addressof(pa), ctypes.addressof(pb), ctypes.addressof(pc), cap, ctypes.addressof(lt), ctypes.addressof(rt),
                   ctypes.addressof(terms), ctypes.addressof(terms_n), ctypes.addressof(pairs_n)):
        raise RuntimeError("native_sieve: sn_link refused its input")
    mi = [sum(terms[d * cap : d * cap + terms_n[d]]) if pairs_n[d] else math.nan for d in range(draws + 1)]
    return wl.Link(mi[0], *wl.mean_and_sd(mi[1:]), pairs_n[0]).excess


def lazy_free(lazy, group: tuple[str, ...]) -> bool:
    """
    A free group of sieve_targets.Lazy (M11, M27h/x/t, M28 alone) on word ids: True when done, False for the
    Python code.
    """
    from collections import Counter

    import sieve_targets as st

    if not ACTIVE or group[0] not in ("M11", "M27h", "M28") or not any(c in lazy.only for c in group):
        return False
    if group[0] == "M28" and [c for c in group if c in lazy.only] != ["M28"]:
        return False
    t = text_of(lazy)
    if group[0] == "M28":
        lazy.values["M28"] = inner_link(t, st.WORD_LINK_DRAWS, st.WORD_LINK_SEED)
    elif group[0] == "M11":
        lazy.values["M11"] = clumping(t.toks)
    else:
        counts = Counter(t.toks)
        lazy.values["M27h"] = st.entropy(counts)
        lazy.values["M27x"] = sum(1 for c in counts.values() if c == 1) / len(counts)
        lazy.values["M27t"] = sum(c for _, c in counts.most_common(10)) / len(t.toks)
    return True


def lazy_step(lazy, step: str, rng: random.Random) -> bool:
    """One step of sieve_targets.Lazy.measure natively: True when done (values set), False for the Python code."""
    import sieve_targets as st

    if not ACTIVE or step not in ("M1", "M2", "M3a", "M3y", "M9e", "M9a", "M14"):
        return False
    t = text_of(lazy)
    out = lazy.values
    if step == "M1":
        out["M1"] = seam(t, "first", rng, st.DEALS)
    elif step == "M2":
        m1 = out["M1"]
        out["M2"] = seam(t, "second", rng, st.DEALS) / m1 if m1 > 0.005 else float("nan")
    elif step == "M3a":
        out["M3a"] = gallows_after(t, "l", rng, st.DEALS)
    elif step == "M3y":
        out["M3y"] = gallows_after(t, "y", rng, st.DEALS)
    elif step in ("M9e", "M9a"):
        value = page_r2(t, step == "M9a", rng, st.PAGE_DEALS)
        if value is None:
            return False
        out[step] = value
    else:
        out["M14"], out["M14b"] = repeats(t, rng, st.DEALS)
    return True


# ------------------------------------------------------------------------------------------------ selfcheck


def same(a, b) -> bool:
    """Equal, with nan equal to nan (the measures give nan for an empty statistic)."""
    if isinstance(a, float) and isinstance(b, float):
        return a == b or (a != a and b != b)
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    return a == b


def selfcheck(args: argparse.Namespace) -> None:
    """
    Native against Python on this machine: for real cores (sieve_pool l2x, every cell rule, automaton and driver
    family; --space l2u / l2uo: the output from the unit entered), texts of several scribes, languages and F
    compared word for word with the rng state after them, the measures of Lazy in the scan order with the rng after
    each, and the record of floors 2+3 of one hand.
    """
    import sieve_pool as sp
    import sieve_axes as sx
    import sieve_targets as st

    # Run as a script this is __main__; the sieve uses the module native_sieve, whose switch is the one to flip.
    module = sys.modules["native_sieve"]
    if args.force and module.LIB is None:
        module.LIB, module.BACKEND = module.load(force=True)
        module.ACTIVE = module.LIB is not None

    print(f"backend: {module.BACKEND}; python {platform.python_version()}, {platform.machine()}", flush=True)
    if module.LIB is None:
        raise SystemExit("no native library here: nothing to compare")
    space = sp.Space(args.space)
    pick = random.Random(args.seed)
    measure = args.measure
    grid = sx.f_grid(measure)
    kept = sp.kept_conditions(measure=measure) if args.kept is None else args.kept.split(",")
    want = set(kept) | {"M1"}
    texts = records = readbacks3 = 0
    t_py = t_nat = t_py3 = t_nat3 = 0.0
    stem = Path(sys.argv[0]).stem
    progress = sp.Progress(stem, args.cores, 0) if stem.startswith("try_") else None
    for c in range(args.cores):
        index = pick.randrange(space.size)
        core = space.core_at(index)
        device = sp.device_of(core.program)
        for s in range(args.scribes):
            scribe = sx.SCRIBES[pick.randrange(len(sx.SCRIBES))]
            group = sx.sg.LANGUAGES[pick.randrange(len(sx.sg.LANGUAGES))]
            f = grid[pick.randrange(len(grid))]
            hand = sx.HANDS[pick.randrange(3)]
            seed = pick.randrange(2**31)
            got = {}
            for mode in (False, True):
                module.ACTIVE = mode
                r = random.Random(seed)
                t0 = time.perf_counter()
                pages, lost = sx.generate(device, core, scribe, group, f, r, hand)
                if hasattr(pages, "native") != mode:
                    raise SystemExit("the switch did not reach the sieve: both runs would be the same code")
                lazy = st.Lazy(pages, r, want)
                vals = {}
                for code in sp.FLOORS23_ORDER[hand]:
                    if code in want:
                        vals[code] = lazy.value(code)
                vals["M1"] = lazy.value("M1")
                lazy.finish()
                dt = time.perf_counter() - t0
                if mode:
                    t_nat += dt
                else:
                    t_py += dt
                got[mode] = (pages, lost, vals, r.getstate())
            texts += 1
            if not same(got[False][:3], got[True][:3]) or got[False][3] != got[True][3]:
                raise SystemExit(f"DIFFER: core {index} {core} / {scribe} / {group} F {f} hand {hand} seed {seed}")
        rb = {}
        for mode in (False, True):
            module.ACTIVE = mode
            rb[mode] = sx.judge_readback(device, core, index)
        if not same(rb[False], rb[True]):
            raise SystemExit(f"DIFFER readback: core {index} {core}: {rb[False]} vs {rb[True]}")
        for variant in measure3_variants(core, len(device.cells)):
            got3 = {}
            for mode in (False, True):
                module.ACTIVE = mode
                r = random.Random(index)
                t0 = time.perf_counter()
                text = sx.generate(device, variant, sx.SCRIBES[index % len(sx.SCRIBES)], sx.sg.LANGUAGES[index % 9], grid[index % len(grid)], r, sx.HANDS[index % 3])
                rb3 = sx.judge_readback(device, variant, index, measure=3)
                dt = time.perf_counter() - t0
                if mode:
                    t_nat3 += dt
                else:
                    t_py3 += dt
                got3[mode] = (text, r.getstate(), rb3)
            readbacks3 += 1
            if not same(got3[False][0], got3[True][0]) or got3[False][1] != got3[True][1] or not same(got3[False][2], got3[True][2]):
                raise SystemExit(f"DIFFER measure 3: core {index} {variant}: {got3[False][2]} vs {got3[True][2]}")
        hand = sx.HANDS[c % 3]
        scribe = sp.scribes_for(index, measure=measure)[0]
        recs = {}
        for mode in (False, True):
            module.ACTIVE = mode
            recs[mode] = sp.floors23_m1(device, core, scribe, hand, kept, random.Random(f"{index}/{hand}/{scribe}"), (), sp.scan_fs(measure, scribe))
        records += 1
        if not same(recs[False], recs[True]):
            raise SystemExit(f"DIFFER floors 2+3: core {index} {core} / {scribe} hand {hand}: {recs[False]} vs {recs[True]}")
        print(f"core {c + 1}/{args.cores} {core}: {args.scribes} texts, the readback and floors 2+3 of hand {hand} ({recs[True]['texts']} texts) the same", flush=True)
        if progress:
            progress.done += 1
            progress.put("selfcheck cores", force=c + 1 == args.cores)
    module.ACTIVE = module.LIB is not None
    print(f"selfcheck passed: {texts} texts with their measures and rng, {records} readbacks and records of floors 2+3, bit for bit; "
          f"a text with every measure (the scan stops at the first failing one) {t_py / texts:.3f} s python, {t_nat / texts:.3f} s native; "
          f"measure 3: {readbacks3} texts and readbacks by lmcer (key drawn / designed, alphabet fold / merge) the same, a text and a judgement of 3 keys {t_py3 / max(1, readbacks3):.3f} s python, {t_nat3 / max(1, readbacks3):.3f} s native")


def measure3_variants(core, cells: int) -> list:
    """The core under the axes of measure 3 its input takes: fold drawn and designed, or merge drawn and designed."""
    import dataclasses
    import sieve_grammar as sg

    if cells >= sg.FOLD_LETTERS:
        return [core, dataclasses.replace(core, key="designed")]
    return [core, dataclasses.replace(core, alphabet="merge"), dataclasses.replace(core, alphabet="merge", key="designed")]


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)
    c = sub.add_parser("selfcheck")
    c.add_argument("--cores", type=int, default=6)
    c.add_argument("--scribes", type=int, default=4)
    c.add_argument("--seed", type=int, default=24)
    c.add_argument("--space", default="l2x", help="the sieve_pool space whose cores to compare (l2x; l2u, l2uo: the span spaces)")
    c.add_argument("--force", action="store_true", help="load a build of an architecture not in VERIFIED (to verify it)")
    c.add_argument("--measure", type=int, default=2, help="the measure whose F grid, cells left out, scribes and kept set to compare (sieve_axes.MEASURES)")
    c.add_argument("--kept", default=None, help="comma-separated kept conditions instead of the measure's check file (before its check has passed)")
    args = p.parse_args()
    selfcheck(args)


if __name__ == "__main__":
    main()
