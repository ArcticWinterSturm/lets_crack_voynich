"""
The annealing of the wheel breakers in native code (lamac_native.c through ctypes), optional: the same moves,
prices and acceptance as lamac_kolo.WheelJob.anneal_wheel (fixed step, no line-step search, no frequency price) and
lamac.Job.anneal with one state, with an own random generator (xoshiro256**), so a chain differs from the Python
one but is the same search. Python stays the oracle: the scorer is tested against lamac.Scorer, the caller
recomputes the final key in Python and fails loud when the numbers part.

Everything the C side knows comes from here as data: the alphabet, the trigram table over it, the symbols of the
key, the output symbol of every position at every turn (or none: an output that writes nothing). A reading of the
glyphs or of the wheel changes these tables, not the C code.

The shared objects for aarch64 and x86_64 ride inside lamac_native_lib.py (base64, sha256; built by
build_native.py), so they deploy with the scripts. Loaded through a memfd; anything wrong (VOYNICH_NATIVE=0, an
unknown architecture, a hash that does not match, a stale build of the C source, ctypes failing) leaves BACKEND
at "python ..." and the breakers run their Python loops. `announce()` prints which one runs, once per process.

Run from scripts/ (the cross-architecture check of build_native.py, stdlib only):
python lamac_native.py replay case.json
"""

from __future__ import annotations

import os
import sys
import json
import base64
import ctypes
import hashlib
import platform
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

TURNS = 17
MAXLEN = 3
ABI = 1
SOURCE = Path(__file__).resolve().with_name("lamac_native.c")
VOID = None

c_int32_p = ctypes.POINTER(ctypes.c_int32)
c_int8_p = ctypes.POINTER(ctypes.c_int8)
c_double_p = ctypes.POINTER(ctypes.c_double)


def main() -> None:
    if len(sys.argv) != 3 or sys.argv[1] != "replay":
        raise ValueError("usage: lamac_native.py replay case.json")
    print(json.dumps(replay(json.loads(Path(sys.argv[2]).read_text()))))


def replay(case: dict) -> dict:
    """
    A case written by build_native.py: the scorer's totals after a sequence of key and turn changes (to compare with
    the Python oracle recorded in the case), and the state after a native annealing (to compare across machines).
    """
    if LIB is None:
        raise ValueError(BACKEND)

    annealer = Annealer(case["spec"])
    totals = [annealer.full_bits()]
    for op in case["ops"]:
        if op[0] == "key":
            totals.append(annealer.try_key(dict(op[1]), op[2]))
        else:
            totals.append(annealer.try_turn(op[1], op[2], op[3]))
        totals.append(annealer.total_bits)
    chain = Annealer(case["spec"])
    for m in range(0, case["moves"], case["chunk"]):
        chain.run(m, min(case["moves"], m + case["chunk"]), case["moves"])
    return {"backend": BACKEND, "totals": totals, "chain": {"total_bits": chain.total_bits, "best_bits": chain.best_bits, "key": chain.key(), "turns": chain.turns(), "best": chain.best(), "rng": chain.rng_state()}}


class Ctx(ctypes.Structure):
    """The mirror of Ctx in lamac_native.c, field for field."""

    _fields_ = [  # noqa: RUF012
        ("drop_cost", ctypes.c_double),
        ("cell_unit", ctypes.c_double),
        ("swap_share", ctypes.c_double),
        ("total_bits", ctypes.c_double),
        ("best_bits", ctypes.c_double),
        ("out_sym", c_int32_p),
        ("state_start", c_int32_p),
        ("state_pos", c_int32_p),
        ("page_start", c_int32_p),
        ("page_state", c_int32_p),
        ("page_turn", c_int32_p),
        ("big", ctypes.POINTER(ctypes.c_uint8)),
        ("logp", c_double_p),
        ("letter_cum", c_double_p),
        ("turns", c_int32_p),
        ("cur_sym", c_int32_p),
        ("key_len", c_int8_p),
        ("key_ch", c_int8_p),
        ("occ", c_int32_p),
        ("stamp", ctypes.POINTER(ctypes.c_uint32)),
        ("buf_pos", c_int32_p),
        ("buf_sym", c_int32_p),
        ("buf_list", c_int32_p),
        ("best_len", c_int8_p),
        ("best_ch", c_int8_p),
        ("best_turns", c_int32_p),
        ("rng", ctypes.c_uint64 * 4),
        ("n", ctypes.c_int32),
        ("n_states", ctypes.c_int32),
        ("n_symbols", ctypes.c_int32),
        ("n_letters", ctypes.c_int32),
        ("n_prop_letters", ctypes.c_int32),
        ("n_pages", ctypes.c_int32),
        ("cap", ctypes.c_int32),
        ("best_on_accept", ctypes.c_int32),
        ("has_best", ctypes.c_int32),
        ("stamp_gen", ctypes.c_uint32),
    ]


def load() -> tuple[ctypes.CDLL | None, str]:
    """The library for this machine and the backend line, or None and why the Python loops run."""
    if os.environ.get("VOYNICH_NATIVE", "1") == "0":
        return None, "python (VOYNICH_NATIVE=0)"

    try:
        import lamac_native_lib as built

        arch = {"arm64": "aarch64", "amd64": "x86_64"}.get(platform.machine().lower(), platform.machine().lower())
        if SOURCE.exists() and hashlib.sha256(SOURCE.read_bytes()).hexdigest() != built.SOURCE_SHA256:
            return None, "python (lamac_native.c changed since the build: run build_native.py)"
        entry = built.LIBRARIES.get(arch)
        if entry is None:
            return None, f"python (no native build for {arch})"
        blob = base64.b64decode(entry["data"])
        if hashlib.sha256(blob).hexdigest() != entry["sha256"]:
            return None, f"python (sha256 of the {arch} build does not match)"
        fd = os.memfd_create("lamac_native")
        os.write(fd, blob)
        lib = ctypes.CDLL(f"/proc/self/fd/{fd}")
        declare(lib)
        if lib.ns_abi() != ABI or lib.ns_ctx_size() != ctypes.sizeof(Ctx):
            return None, "python (native ABI does not match lamac_native.py)"
        return lib, f"native ({arch}, lib {entry['sha256'][:12]})"
    except Exception as e:  # noqa: BLE001  any failure of the optional backend means the Python loops
        return None, f"python (native load failed: {type(e).__name__}: {e})"


def declare(lib: ctypes.CDLL) -> None:
    ctx = ctypes.POINTER(Ctx)
    lib.ns_abi.restype = ctypes.c_int32
    lib.ns_ctx_size.restype = ctypes.c_int32
    lib.ns_full_bits.restype = ctypes.c_double
    lib.ns_full_bits.argtypes = [ctx]
    lib.ns_init.restype = None
    lib.ns_init.argtypes = [ctx]
    lib.ns_try_key.restype = ctypes.c_double
    lib.ns_try_key.argtypes = [ctx, ctypes.c_int32, c_int32_p, c_int32_p, c_int8_p, ctypes.c_int32]
    lib.ns_try_turn.restype = ctypes.c_double
    lib.ns_try_turn.argtypes = [ctx, ctypes.c_int32, ctypes.c_int32, ctypes.c_int32, c_int32_p]
    lib.ns_anneal.restype = None
    lib.ns_anneal.argtypes = [ctx, ctypes.c_int64, ctypes.c_int64, ctypes.c_int64, c_int32_p]


LIB, BACKEND = load()
_announced = False
_logp_tables: dict = {}


def announce() -> None:
    """One line in the run output naming the backend, the first time an annealing asks."""
    global _announced
    if not _announced:
        print(f"   anneal backend: {BACKEND}", flush=True)
        _announced = True


def wheel_spec(sc, device, classes: dict[int, int], turns: list[int], key: dict, step: int, pages: list[list[int]] | None, line_turn, cap: int, big: set, seeds: list[int]) -> dict | None:
    """
    The tables of WheelJob.anneal_wheel over a WheelScorer `sc`; None (the reason printed) when the device writes
    more than one symbol for a sign, or a symbol outside the key. `line_turn(offset, k)` gives the page tables.
    """
    symbols = sorted(key)
    sym_id = {z: i for i, z in enumerate(symbols)}
    void = len(symbols)
    out_sym = []
    for i in range(sc.n):
        q = classes.get(sc.states[i], 0)
        for t in range(TURNS):
            out, _ = device.map(sc.signs[i], q, t, sc.k[i], step)
            if not out:
                out_sym.append(void)
                continue
            if len(out) != 1 or out[0] not in sym_id:
                print(f"   anneal backend: python for this phase (the device writes {out!r}, not one key symbol)", flush=True)
                return None
            out_sym.append(sym_id[out[0]])
    page_turn = [line_turn(offset, k) for group in pages or [] for k in range(len(group)) for offset in range(TURNS)]
    return scorer_spec(sc, symbols, out_sym, turns, key, big, pages, page_turn, cap, 1 / 3, False, seeds)


def single_spec(sc, key: dict, big: set, cap: int, seeds: list[int]) -> dict:
    """The tables of Job.anneal with one state over a lamac.Scorer `sc`: the key is over the input signs."""
    symbols = sorted(key)
    sym_id = {z: i for i, z in enumerate(symbols)}
    out_sym = [sym_id[x] for x in sc.signs for _ in range(TURNS)]
    return scorer_spec(sc, symbols, out_sym, [0], key, big, None, [], cap, 0.4, True, seeds)


def scorer_spec(sc, symbols: list[str], out_sym: list[int], turns: list[int], key: dict, big: set, pages: list[list[int]] | None, page_turn: list[int], cap: int, swap_share: float, best_on_accept: bool, seeds: list[int]) -> dict:
    letters = list(sc.letters)
    extra = sorted({c for v in key.values() for c in v} - set(letters))
    alphabet = letters + extra
    cum, total = [], 0.0
    for w in sc.weights:
        total += w
        cum.append(total)
    return {
        "n": sc.n, "states": list(sc.states) if len(turns) > 1 else [0] * sc.n, "turns": list(turns), "symbols": symbols, "out_sym": out_sym,
        "letters": alphabet, "n_prop_letters": len(letters), "letter_cum": cum, "logp": logp_table(sc, tuple(alphabet)),
        "key": {z: key[z] for z in symbols}, "big": [1 if z in big else 0 for z in symbols], "pages": pages, "page_turn": page_turn,
        "drop_cost": sc.drop_cost, "cell_unit": sc.cell_unit, "cap": cap, "swap_share": swap_share, "best_on_accept": best_on_accept, "seeds": seeds,
    }


def logp_table(sc, letters: tuple[str, ...]) -> list[float]:
    """
    -log2 p(c | a b) for every pair of letters or none before and every letter, from the scorer's language;
    built once per language and alphabet (the brute force builds a scorer per program).
    """
    memo = (sc.lang, letters)
    table = _logp_tables.get(memo)
    if table is None:
        ctx = [*letters, None]
        table = [sc.logp(a, b, c) for a in ctx for b in ctx for c in letters]
        _logp_tables[memo] = table
    return table


class Annealer:
    """The C context with every buffer it points into; the state reads back as Python keys and turns."""

    def __init__(self, spec: dict):
        self.symbols = spec["symbols"]
        self.letters = spec["letters"]
        self.letter_id = {c: i for i, c in enumerate(self.letters)}
        self.n = n = spec["n"]
        n_states, s_count = len(spec["turns"]), len(self.symbols)
        by_state: list[list[int]] = [[] for _ in range(n_states)]
        for i, s in enumerate(spec["states"]):
            by_state[s].append(i)
        state_start = [0]
        for group in by_state:
            state_start.append(state_start[-1] + len(group))
        pages = spec["pages"] or []
        page_start = [0]
        for group in pages:
            page_start.append(page_start[-1] + len(group))

        self.keep = {
            "out_sym": ints(spec["out_sym"]),
            "state_start": ints(state_start),
            "state_pos": ints([i for group in by_state for i in group]),
            "page_start": ints(page_start),
            "page_state": ints([s for group in pages for s in group]),
            "page_turn": ints(spec["page_turn"]),
            "big": (ctypes.c_uint8 * s_count)(*spec["big"]),
            "logp": (ctypes.c_double * len(spec["logp"]))(*spec["logp"]),
            "letter_cum": (ctypes.c_double * len(spec["letter_cum"]))(*spec["letter_cum"]),
            "turns": ints(spec["turns"]),
            "cur_sym": (ctypes.c_int32 * n)(),
            "key_len": (ctypes.c_int8 * (s_count + 1))(),
            "key_ch": (ctypes.c_int8 * ((s_count + 1) * MAXLEN))(),
            "occ": (ctypes.c_int32 * (s_count + 1))(),
            "stamp": (ctypes.c_uint32 * (n * MAXLEN))(),
            "buf_pos": (ctypes.c_int32 * n)(),
            "buf_sym": (ctypes.c_int32 * n)(),
            "buf_list": (ctypes.c_int32 * s_count)(),
            "best_len": (ctypes.c_int8 * s_count)(),
            "best_ch": (ctypes.c_int8 * (s_count * MAXLEN))(),
            "best_turns": (ctypes.c_int32 * n_states)(),
        }
        self.cand = (ctypes.c_int32 * n)()
        fields = dict(Ctx._fields_)
        self.ctx = Ctx()
        for name, buf in self.keep.items():
            setattr(self.ctx, name, ctypes.cast(buf, fields[name]))
        self.ctx.drop_cost = spec["drop_cost"]
        self.ctx.cell_unit = spec["cell_unit"]
        self.ctx.swap_share = spec["swap_share"]
        self.ctx.n, self.ctx.n_states, self.ctx.n_symbols = n, n_states, s_count
        self.ctx.n_letters, self.ctx.n_prop_letters = len(self.letters), spec["n_prop_letters"]
        self.ctx.n_pages = len(pages)
        self.ctx.cap = spec["cap"]
        self.ctx.best_on_accept = int(spec["best_on_accept"])
        self.ctx.rng[:] = spec["seeds"]
        self.write_key(spec["key"], self.keep["key_len"], self.keep["key_ch"])
        LIB.ns_init(ctypes.byref(self.ctx))

    def set_best(self, best_bits: float, turns: list[int], key: dict) -> None:
        """A best found before (a resumed chain)."""
        self.ctx.best_bits = best_bits
        self.ctx.has_best = 1
        for s, t in enumerate(turns):
            self.keep["best_turns"][s] = t
        self.write_key(key, self.keep["best_len"], self.keep["best_ch"])

    def run(self, m_from: int, m_to: int, moves: int) -> None:
        LIB.ns_anneal(ctypes.byref(self.ctx), m_from, m_to, moves, self.cand)

    @property
    def total_bits(self) -> float:
        return self.ctx.total_bits

    @property
    def cur(self) -> float:
        return self.ctx.total_bits / self.n

    @property
    def best_bits(self) -> float:
        return self.ctx.best_bits if self.ctx.has_best else float("inf")

    def key(self) -> dict:
        return self.read_key(self.keep["key_len"], self.keep["key_ch"])

    def turns(self) -> list[int]:
        return list(self.keep["turns"])

    def best(self) -> tuple[list[int], dict] | None:
        if not self.ctx.has_best:
            return None
        return list(self.keep["best_turns"]), self.read_key(self.keep["best_len"], self.keep["best_ch"])

    def rng_state(self) -> list[int]:
        return list(self.ctx.rng)

    def set_rng(self, state: list[int]) -> None:
        self.ctx.rng[:] = state

    def write_key(self, key: dict, lens: ctypes.Array, chs: ctypes.Array) -> None:
        for z, string in enumerate(self.symbols):
            v = key[string]
            lens[z] = len(v)
            for k, c in enumerate(v):
                chs[MAXLEN * z + k] = self.letter_id[c]

    def read_key(self, lens: ctypes.Array, chs: ctypes.Array) -> dict:
        return {string: "".join(self.letters[chs[MAXLEN * z + k]] for k in range(lens[z])) for z, string in enumerate(self.symbols)}

    def full_bits(self) -> float:
        return LIB.ns_full_bits(ctypes.byref(self.ctx))

    def try_key(self, changes: dict, accept: bool) -> float:
        """The total after the key entries in `changes` (one or two) take their strings; kept when `accept`."""
        items = list(changes.items())
        syms = ints([self.symbols.index(z) for z, _ in items])
        lens = ints([len(v) for _, v in items])
        chs = (ctypes.c_int8 * (MAXLEN * len(items)))()
        for q, (_, v) in enumerate(items):
            for k, c in enumerate(v):
                chs[MAXLEN * q + k] = self.letter_id[c]
        return LIB.ns_try_key(ctypes.byref(self.ctx), len(items), syms, lens, chs, int(accept))

    def try_turn(self, state: int, turn: int, accept: bool) -> float:
        return LIB.ns_try_turn(ctypes.byref(self.ctx), state, turn, int(accept), self.cand)


def ints(values: list[int]) -> ctypes.Array:
    return (ctypes.c_int32 * max(1, len(values)))(*values)


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(e, file=sys.stderr)
        sys.exit(1)
