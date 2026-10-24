"""
Is the readback cut of the sieve (sieve_axes.judge_readback, measure 2) a property of the machines or of the way
the measure is built? (RemoteFox, 24 Oct 2026: "je řez síta čtení zpět oprávněný, nebo plyne z toho, jak jsme si
stroj namodelovali?") The readback cuts ~97 % of the floor-1 survivors of l2xd2 cut.

Question  where does the ambiguity amb2 come from, letter by letter, on real cut cores; and does a reader who also
          knows the language (as the owner of the book did) read the cut cores back?
Decompose at the true cut of every letter, the candidates (cell, end) that survive the look ahead (exactly
          sieve_axes.Reader.ambiguous) fall in one class: clear (one candidate, one letter); key (one cell, one
          end, but the key put several letters of the text on that cell); seg (one cell, several ends: the letter
          is known, only where its piece ends is not); cell (several cells: pieces of different cells look alike
          within the look ahead). amb2 counts key + seg + cell.
Measures  amb2       sieve_axes as it is (L = 2 units at the true cut, letters per cell counted).
          amb2let    the same survivors, ambiguous only when they hold more than one LETTER (seg is not).
          wordamb    whole word: every cut of the cipher word into codebook pieces (contexts as amb2: the true
                     context of the n-th piece, generous as amb2); the share of letters in words whose cuts give
                     more than one letter string.
          lmcer      a reader with the language: per line, a beam (BEAM) over the letter strings of every word's
                     cuts, scored by a letter trigram of the text's language (trained on the language's words,
                     the letters run on without spaces, as the plain stream does); the share of letters of the
                     best reading that differ from the plain text (edit distance per word / letters). A reader who
                     knows the key, the setting and Latin, reading a text where a piece may mean two letters.
Key       drawn as the sieve (sieve_grammar.key_of: letters on cells at random), or --designed: a key the designer could
          pick on an input with at least as many cells as letters (designed_key: drop the cell with the most shared
          pieces over every turn x quarter until 19 are left, the frequent letters on the cleanest cells). The sieve
          says "some key must read back" but tries 3 drawn keys.
Pass      amb2 / amb2let / wordamb / lmcer <= TAU (0.10), as judge_readback: some of KEYS keys (a language each).
Control   the plants of sieve_pool.plants() must pass the new measure (all 29, the lossy ones are printed), the
          garbled machine of sieve_pool (every cell a fixed random string over o, l, d) and a blind machine
          (every cell writes the same piece at every turn) must fail.
Sample    cut cores of l2xd2 cut (data/checkpoints, read only): those that passed floor 1 and failed the readback,
          a reservoir of PER_INPUT per input of the grammar.
Folds     as sieve_axes: plain text FOLD (19 letters), the wheel's pieces in canonical units (bench e e).

What RemoteFox said vs what the agent added: RemoteFox said the book must decode reliably with the wheel (22 Oct)
and the readback is on letters, as a reader with the key reads (24 Oct). The agent (22 Oct, sieve_readback.py)
chose L = 2, TAU = 0.10, the measure at the true cut, the codebook of cell any = every item of the cell; the
agent of 24 Oct counted two letters on one cell as ambiguous without the language. Here (the agent of 24 Oct
evening): the trigram reader, BEAM, the edit distance per word, the greedy designed key.

Run from data/:
VOYNICH_NATIVE=0 PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_readback_audit.py sample > sieve_readback_audit_sample_run.txt
VOYNICH_NATIVE=0 PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_readback_audit.py examples > sieve_readback_audit_examples_run.txt
VOYNICH_NATIVE=0 PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_readback_audit.py control --seeds 3 > sieve_readback_audit_control_run.txt
VOYNICH_NATIVE=0 PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_readback_audit.py control --designed --seeds 2 --plants 0,1,2,3,6,10,12,16,17,18,19,20,21,23,24,25,26,27,28 > sieve_readback_audit_control_designed_run.txt
VOYNICH_NATIVE=0 PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_readback_audit.py measure --part 0:12 > sieve_readback_audit_measure_run.txt
VOYNICH_NATIVE=0 PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_readback_audit.py measure --part 0:12 --designed > sieve_readback_audit_measure_designed_run.txt
"""

from __future__ import annotations

import sys
import json
import math
import time
import random
import argparse
import statistics
from pathlib import Path
from collections import Counter, defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sieve_grammar as sg  # noqa: E402
import sieve_axes as sx  # noqa: E402
import sieve_pool as sp  # noqa: E402

PER_INPUT = 40
SAMPLE = Path("sieve_readback_audit_sample.json")  # written by `sample`, read by measure / examples
BEAM = 12
MAX_STRINGS = 400
TAU = sx.TAU
THRESHOLDS = (0.05, 0.10, 0.20)
MEASURES = ("amb2", "amb2let", "wordamb", "lmcer")


def sample(_: argparse.Namespace) -> None:
    rng = random.Random(1)
    counts: dict[str, Counter] = defaultdict(Counter)
    picked: dict[str, list] = defaultdict(list)
    files = sorted(Path("checkpoints").glob("sieve_pool_l2xd2_cut_*.json"))
    for path in files:
        state = json.loads(path.read_text())
        for rec in state["records"]:
            for x in sp.expand(rec):
                if "core" not in x or x.get("f1"):
                    continue
                vin = x["core"].split()[0]
                k = counts[vin]
                k["floor-1 survivors"] += 1
                if x.get("rbp"):
                    k["read back"] += 1
                    continue
                k["cut"] += 1
                item = [x["core"], x["rb"], x.get("si", x["i"])]
                if len(picked[vin]) < PER_INPUT:
                    picked[vin].append(item)
                else:
                    j = rng.randrange(k["cut"])
                    if j < PER_INPUT:
                        picked[vin][j] = item
    print(f"SAMPLE of l2xd2 cut: {len(files)} checkpoints; floor-1 survivors and readback per input; a reservoir of {PER_INPUT} cut cores per input")
    for vin in sorted(counts):
        k = counts[vin]
        amb = sorted(x[1] for x in picked[vin])
        print(f"  {vin:8} survivors {k['floor-1 survivors']:7}  read back {k['read back']:6} ({k['read back'] / k['floor-1 survivors']:.1%})  cut {k['cut']:7}  amb2 of the sample: median {statistics.median(amb):.3f}, min {amb[0]:.3f}")
    SAMPLE.write_text(json.dumps(picked))
    print(f"  written {SAMPLE}")


def conflicts(device: sx.Device, core: sx.Core) -> list[list[int]]:
    """For every pair of cells, the contexts (turn x quarter) where their codebook entries share a piece."""
    n = len(device.cells)
    out = [[0] * n for _ in range(n)]
    quarters = range(4) if core.graph != "none" else (0,)
    for t in range(sg.STEPS):
        for q in quarters:
            by_piece: dict[tuple, list[int]] = defaultdict(list)
            for c in range(n):
                for piece in device.options(c, t, q, core):
                    by_piece[tuple(piece)].append(c)
            for cs in by_piece.values():
                for a in cs:
                    for b in cs:
                        if a != b:
                            out[a][b] += 1
    return out


def designed_key(device: sx.Device, core: sx.Core, group: str, alphabet: str) -> dict[str, int] | None:
    """
    A key the designer could pick: drop the cell with the most conflicts with the cells left until as many cells as
    letters are left; the most frequent letters on the cells with the fewest conflicts. None when the input has
    fewer cells than letters (nothing to pick: the alphabet axis is that case).
    """
    counts = Counter("".join(sg.alphabet_words(group, alphabet)[:20000]))
    letters = [c for c, _ in counts.most_common()]
    n = len(device.cells)
    if n < len(letters):
        return None
    conf = conflicts(device, core)
    left = set(range(n))

    def load(c: int) -> int:
        return sum(conf[c][d] for d in left if d != c)

    while len(left) > len(letters):
        left.remove(max(sorted(left), key=load))
    order = sorted(left, key=lambda c: (load(c), c))
    return {ch: order[i] for i, ch in enumerate(letters)}


def text_of(device: sx.Device, core: sx.Core, group: str, seed: int, pages: int = sx.READ_PAGES, key: dict[str, int] | None = None):
    """The reader's text exactly as sieve_axes.readback (with key: that key instead of the drawn one): lines of Written words; the Reader; letters per cell."""
    rng = random.Random(seed)
    lines: list[list[sx.Written]] = [[]]
    drawn = sg.key_of
    if key is not None:
        sg.key_of = lambda *a, **k: dict(key)
    try:
        for kind, value in sx.walk(device, core, sx.Scribe(), group, rng, sx.shape("2")[:pages], 0.0, 0.0, clean=True):
            if kind == "word":
                lines[-1].append(value)
            elif kind == "line":
                lines.append([])
    finally:
        sg.key_of = drawn
    lines = [x for x in lines if x]
    on_cell: dict[int, set[str]] = {}
    for line in lines:
        for w in line:
            for (c, _), ch in zip(w.cut, w.chars):
                on_cell.setdefault(c, set()).add(ch)
    reader = sx.Reader(device, core, set(on_cell), {c: len(chs) for c, chs in on_cell.items()})
    return lines, reader, {c: sorted(chs) for c, chs in on_cell.items()}


def survivors(reader: sx.Reader, w: sx.Written) -> list[set[tuple[int, int]]]:
    """For every letter of the word at its true cut: the candidates (cell, end) surviving the look ahead (Reader.ambiguous, unabridged)."""
    u, n_units = w.units, len(w.units)
    memo: dict = {}

    def ctx(n: int):
        return w.ctx[min(n, len(w.ctx) - 1)]

    def ok(i: int, n: int, target: int) -> bool:
        if i >= target:
            return True
        key = (i, n, target)
        if key not in memo:
            found = False
            for p, _ in reader.book(ctx(n)).get(u[i], ()):
                e = i + len(p)
                if e > target:
                    if target < n_units and p[: target - i] == u[i:target]:
                        found = True
                        break
                    continue
                if p == u[i:e] and ok(e, n + 1, target):
                    found = True
                    break
            memo[key] = found
        return memo[key]

    out = []
    i = 0
    for n, (cell, length) in enumerate(w.cut):
        alive = set()
        for p, cells in reader.book(ctx(n)).get(u[i], ()):
            e = i + len(p)
            if e <= n_units and p == u[i:e] and ok(e, n + 1, min(n_units, e + sx.LOOK)):
                for c in cells:
                    alive.add((c, e))
        out.append(alive)
        i += length
    return out


def classify(alive: set[tuple[int, int]], on_cell: dict[int, list[str]]) -> str:
    cells = {c for c, _ in alive}
    if len(cells) > 1:
        return "cell"
    if len({e for _, e in alive}) > 1:
        return "seg"
    if len(on_cell[next(iter(cells))]) > 1:
        return "key"
    return "clear"


def letters_of(alive: set[tuple[int, int]], on_cell: dict[int, list[str]]) -> set[str]:
    return {ch for c, _ in alive for ch in on_cell[c]}


def cuts(reader: sx.Reader, w: sx.Written) -> list[tuple[int, ...]] | None:
    """Every cut of the whole word into codebook pieces as cell strings (the n-th piece in the n-th true context); None past MAX_STRINGS."""
    u, n_units = w.units, len(w.units)
    memo: dict[tuple[int, int], list[tuple[int, ...]] | None] = {}

    def rec(i: int, n: int):
        if i == n_units:
            return [()]
        if (i, n) in memo:
            return memo[i, n]
        out: list[tuple[int, ...]] = []
        for p, cells in reader.book(w.ctx[min(n, len(w.ctx) - 1)]).get(u[i], ()):
            e = i + len(p)
            if e <= n_units and p == u[i:e]:
                rest = rec(e, n + 1)
                if rest is None:
                    memo[i, n] = None
                    return None
                for c in cells:
                    out.extend((c,) + r for r in rest)
                if len(out) > MAX_STRINGS:
                    memo[i, n] = None
                    return None
        memo[i, n] = out
        return out

    return rec(0, 0)


def strings_of(cell_cuts: list[tuple[int, ...]], on_cell: dict[int, list[str]]) -> list[str] | None:
    out: set[str] = set()
    for cut in cell_cuts:
        partial = [""]
        for c in cut:
            partial = [s + ch for s in partial for ch in on_cell[c]]
            if len(partial) > MAX_STRINGS:
                return None
        out.update(partial)
        if len(out) > MAX_STRINGS:
            return None
    return sorted(out)


class Trigram:
    """Letter trigram of a language's running letters (words joined without spaces), add-one smoothing."""

    def __init__(self, group: str, alphabet: str) -> None:
        stream = "".join(sg.alphabet_words(group, alphabet))
        self.letters = sorted(set(stream))
        v = len(self.letters)
        self.tri: Counter = Counter(stream[i : i + 3] for i in range(len(stream) - 2))
        self.bi: Counter = Counter(stream[i : i + 2] for i in range(len(stream) - 1))
        self.v = v
        self.cache: dict[tuple[str, str], float] = {}

    def logp(self, history: str, ch: str) -> float:
        h = history[-2:]
        key = (h, ch)
        if key not in self.cache:
            if len(h) < 2:
                self.cache[key] = -math.log(self.v)
            else:
                self.cache[key] = math.log((self.tri[h + ch] + 1) / (self.bi[h] + self.v))
        return self.cache[key]


_TRIGRAMS: dict[tuple[str, str], Trigram] = {}


def trigram(group: str, alphabet: str) -> Trigram:
    if (group, alphabet) not in _TRIGRAMS:
        _TRIGRAMS[group, alphabet] = Trigram(group, alphabet)
    return _TRIGRAMS[group, alphabet]


def edit_distance(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def measure_text(lines, reader: sx.Reader, on_cell: dict[int, list[str]], lm: Trigram) -> dict:
    letters = 0
    classes: Counter = Counter()
    amb2let = wordamb = errors = 0
    for line in lines:
        beam: list[tuple[float, str, list[str]]] = [(0.0, "", [])]
        for w in line:
            alive = survivors(reader, w)
            for a in alive:
                cls = classify(a, on_cell)
                classes[cls] += 1
                amb2let += len(letters_of(a, on_cell)) > 1
            n = len(w.cut)
            letters += n
            truth = "".join(w.chars)
            cell_cuts = cuts(reader, w)
            strings = strings_of(cell_cuts, on_cell) if cell_cuts is not None else None
            if strings is None:
                strings = [""]
            elif truth not in strings:
                raise AssertionError(f"the true reading {truth!r} is not among the cuts of {w.units}")
            if len(strings) != 1:
                wordamb += n
            nxt = []
            for score, hist, read in beam:
                for s in strings:
                    sc = score
                    h = hist
                    for ch in s:
                        sc += lm.logp(h, ch)
                        h = (h + ch)[-2:]
                    nxt.append((sc, h, read + [s]))
            nxt.sort(key=lambda x: -x[0])
            beam = nxt[:BEAM]
        best = beam[0][2]
        for w, s in zip(line, best):
            errors += edit_distance(s, "".join(w.chars))
    amb2 = classes["key"] + classes["seg"] + classes["cell"]
    d = max(1, letters)
    return {"amb2": amb2 / d, "amb2let": amb2let / d, "wordamb": wordamb / d, "lmcer": errors / d, "key": classes["key"] / d, "seg": classes["seg"] / d, "cell": classes["cell"] / d, "letters": letters}


def judge(device: sx.Device, core: sx.Core, seed: int, keys: int = sx.KEYS, pages: int = sx.READ_PAGES, designed: bool = False) -> dict:
    """
    As sieve_axes.judge_readback (same groups and seeds): every measure on each key; best per measure. designed: the
    key of every language is designed_key (None when the input has fewer cells than letters: then the drawn key).
    """
    rng = random.Random(seed)
    per_key = []
    alphabet = sg.alphabet_name(core.alphabet, len(device.cells))
    for group in rng.sample(sg.LANGUAGES, keys):
        s = rng.randrange(2**31)
        key = designed_key(device, core, group, alphabet) if designed else None
        lines, reader, on_cell = text_of(device, core, group, s, pages, key)
        per_key.append({"group": group, **measure_text(lines, reader, on_cell, trigram(group, alphabet))})
    best = {m: min(r[m] for r in per_key) for m in MEASURES}
    at_amb2 = min(per_key, key=lambda r: r["amb2"])
    return {**best, "key": at_amb2["key"], "seg": at_amb2["seg"], "cell": at_amb2["cell"], "keys": per_key}


def fmt(r: dict) -> str:
    return "  ".join(f"{m} {r[m]:.3f}" for m in MEASURES) + f"  | amb2 = key {r['key']:.3f} + seg {r['seg']:.3f} + cell {r['cell']:.3f}"


def control(args: argparse.Namespace) -> None:
    pages = args.pages
    print(f"CONTROL: the plants of sieve_pool.plants() must pass lmcer <= {TAU} (some of {sx.KEYS} keys), the garbled and the blind machine must fail; {args.seeds} seeds, {pages} pages of hand 2; key {'designed' if args.designed else 'drawn'}")
    print("PREDICTION (written before the numbers): the readable plants pass every measure; the lossy plants (4 5 7 8 9 11 13 14 15)")
    print("  fail amb2 but pass amb2let? no: their ambiguity is key collisions (two letters on a cell), so amb2let fails too;")
    print("  lmcer passes them only where the shared letters are rare (u/v-like); garbled and blind fail lmcer at > 0.5.")
    for i, (core, _, name) in enumerate(sp.plants()):
        if args.plants and i not in args.plants:
            continue
        device = sp.device_of(core.program)
        rows = [judge(device, core, 1000 + s, pages=pages, designed=args.designed) for s in range(args.seeds)]
        passed = {m: sum(r[m] <= TAU for r in rows) for m in MEASURES}
        med = {m: statistics.median(r[m] for r in rows) for m in MEASURES}
        lossy = " LOSSY" if i in sp.LOSSY_PLANTS else ""
        print(f"  plant {i:2}{lossy}: " + "  ".join(f"{m} {passed[m]}/{args.seeds} (med {med[m]:.3f})" for m in MEASURES) + f"   {name}", flush=True)
    gcore = sx.Core(sg.Program((2, "sign"), (), (2, "spoke")), "line", 1, "one")
    g = judge(sp.Garbled(sg.wheel(), gcore.program), gcore, 1, pages=pages)
    print(f"  garbled: {fmt(g)}  -> {'FAILS, OK' if g['lmcer'] > TAU else 'PASSES: control broken'}")
    b = judge(Blind(sg.wheel(), gcore.program), gcore, 1, pages=pages)
    print(f"  blind:   {fmt(b)}  -> {'FAILS, OK' if b['lmcer'] > TAU else 'PASSES: control broken'}")


class Blind(sx.Device):
    """Every cell writes the piece o at every turn: the text carries the number of letters only."""

    def compute(self, pos, turn, quarter=None):
        return ("o",)


def measure(args: argparse.Namespace) -> None:
    picked = json.loads(SAMPLE.read_text())
    vins = sorted(picked)
    a, b = (int(x) for x in args.part.split(":"))
    print(f"MEASURE on the sample of cut cores ({SAMPLE}), inputs {vins[a:b]}, up to {args.per} cores an input, {args.pages} pages; pass = some key <= threshold; key {'designed (designed_key)' if args.designed else 'drawn as the sieve'}")
    print("PREDICTION (written before the numbers): amb2 recomputed here = the record's rb (same code, same seeds) to 3 decimals;")
    print("  most of the cut is 'cell' (pieces of different cells alike), so amb2let rescues little; lmcer rescues the cores")
    print("  with mild ambiguity (amb2 0.1 to 0.3) and few of ring 1 unit, where one item stands for 3 to 5 cells.")
    total: Counter = Counter()
    for vin in vins[a:b]:
        rows = []
        mismatch = 0
        t0 = time.time()
        for core_text, rb, index in picked[vin][: args.per]:  # index: the seed index of evaluate (si of a class, else i)
            core = sx.parse_core(core_text)
            seed = sp.SEED * 1_000_003 + index
            r = judge(sp.device_of(core.program), core, seed, pages=args.pages, designed=args.designed)
            if args.pages == sx.READ_PAGES and not args.designed and abs(r["amb2"] - rb) > 0.0015:
                mismatch += 1
            rows.append(r)
        n = len(rows)
        line = f"  {vin:8} {n:3} cores ({time.time() - t0:.0f} s): amb2 = key {statistics.fmean(r['key'] for r in rows):.3f} + seg {statistics.fmean(r['seg'] for r in rows):.3f} + cell {statistics.fmean(r['cell'] for r in rows):.3f} (means)"
        print(line + (f"; amb2 differs from the record in {mismatch}" if args.pages == sx.READ_PAGES and not args.designed else ""))
        for m in MEASURES:
            vals = sorted(r[m] for r in rows)
            passes = [sum(v <= t for v in vals) for t in THRESHOLDS]
            total[m, "n"] += n
            for t, p in zip(THRESHOLDS, passes):
                total[m, t] += p
            print(f"    {m:8} median {statistics.median(vals):.3f}  pass " + "  ".join(f"<= {t}: {p}/{n}" for t, p in zip(THRESHOLDS, passes)), flush=True)
    print("  ALL inputs of this part:")
    for m in MEASURES:
        n = total[m, "n"]
        print(f"    {m:8} pass " + "  ".join(f"<= {t}: {total[m, t]}/{n} ({total[m, t] / max(1, n):.1%})" for t in THRESHOLDS))


def show_core(core_text: str, index: int, group_n: int = 0, words: int = 6) -> None:
    core = sx.parse_core(core_text)
    device = sp.device_of(core.program)
    w = sg.wheel()
    seed = sp.SEED * 1_000_003 + index
    rng = random.Random(seed)
    groups = rng.sample(sg.LANGUAGES, sx.KEYS)
    seeds = [rng.randrange(2**31) for _ in groups]
    group, s = groups[group_n], seeds[group_n]
    lines, reader, on_cell = text_of(device, core, group, s)
    lm = trigram(group, sg.alphabet_name(core.alphabet, len(device.cells)))
    r = measure_text(lines, reader, on_cell, lm)
    ring, grain = core.program.vin
    print(f"\n=== {core_text}   (record index {index}; key {group_n + 1} of {sx.KEYS}: {group})")
    print(f"  {fmt(r)}")
    print(f"  cells of the input in{ring}{grain}: {len(device.cells)}; the key (letter -> cell = the sign the scribe looks up, and its items on ring {ring}):")
    by_cell: dict[int, list[str]] = on_cell
    for c in sorted(by_cell, key=lambda c: -len(by_cell[c])):
        items = [w.rings[p[0]][p[1]][0] for p in device.cells[c]]
        sign = cell_sign(device, c)
        print(f"    {'/'.join(by_cell[c]):5} -> cell {sign!r:10} items {' '.join(items)}")
    ctx = lines[0][0].ctx[0]
    book = reader.book(ctx)
    shared = [(p, cs) for lst in book.values() for p, cs in lst if len(cs) > 1]
    total = sum(len(lst) for lst in book.values())
    print(f"  codebook at (turn {ctx[0]}, quarter {ctx[1]}): {total} distinct pieces, {len(shared)} written by more than one cell; examples:")
    for p, cs in sorted(shared, key=lambda x: -len(x[1]))[:6]:
        print(f"    piece {' '.join(p):22} <- cells " + ", ".join(f"{cell_sign(device, c)!r}={'/'.join(on_cell[c])}" for c in sorted(cs)))
    print("  the first words of line 1, letter by letter at the true cut (piece -> surviving candidates at L = 2):")
    for wd in lines[0][:words]:
        alive = survivors(reader, wd)
        i = 0
        parts = []
        for (cell, length), ch, a in zip(wd.cut, wd.chars, alive):
            piece = " ".join(wd.units[i : i + length])
            cands = sorted({("/".join(on_cell[c]), e - i) for c, e in a})
            parts.append(f"{ch}:[{piece}] {classify(a, on_cell)} {cands}")
            i += length
        cell_cuts = cuts(reader, wd)
        strings = strings_of(cell_cuts, on_cell) if cell_cuts is not None else None
        n_str = len(strings) if strings is not None else f">{MAX_STRINGS}"
        print(f"    word {' '.join(wd.units):30} plain {''.join(wd.chars):4} readings of the whole word {n_str}: " + "; ".join(parts))


def cell_sign(device: sx.Device, c: int) -> str:
    """The sign (text, unit) a cell stands for: the common unit of its items, or the item."""
    w = device.wheel
    items = [sg.units_of(w.rings[p[0]][p[1]][0]) for p in device.cells[c]]
    if device.program.vin[1] != "unit":
        return " ".join(items[0])
    common = set(items[0]).intersection(*items[1:])
    return " ".join(sorted(common)) if len(common) == 1 else "|".join(sorted(common))


def examples(args: argparse.Namespace) -> None:
    picked = json.loads(SAMPLE.read_text())
    print("EXAMPLES: what the readback does on cut cores of l2xd2 cut (the record's seed; key 1 of 3), in the units of the wheel")
    plan = [("in1unit", "cell any"), ("in1unit", "cell one"), ("in1item", "cell any"), ("in1item", "cell beak"), ("in3sign", ""), ("in2item", ""), ("in4item", "cell one")]
    done = set()
    for vin, want in plan:
        for core_text, rb, index in picked[vin]:
            if want in core_text and core_text not in done:
                done.add(core_text)
                print(f"\n  (record rb {rb})", end="")
                show_core(core_text, index)
                break
    for i in args.plants:
        core, _, name = sp.plants()[i]
        print(f"\n  plant {i}: {name}", end="")
        show_core(str(core), 1000 - sp.SEED * 1_000_003)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("what", choices=("sample", "examples", "control", "measure"))
    p.add_argument("--part", default="0:12")
    p.add_argument("--per", type=int, default=PER_INPUT)
    p.add_argument("--pages", type=int, default=sx.READ_PAGES)
    p.add_argument("--seeds", type=int, default=5)
    p.add_argument("--designed", action="store_true", help="the designer's key (designed_key) instead of the drawn one")
    p.add_argument("--plants", type=lambda s: [int(x) for x in s.split(",")] if s else [], default=[])
    a = p.parse_args()
    {"sample": sample, "examples": examples, "control": control, "measure": measure}[a.what](a)


if __name__ == "__main__":
    main()
