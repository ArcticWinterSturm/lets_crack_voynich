"""
The six cores of the sieve l2xd that survive for hand 2 with M11 as a cut (summary of 24 Oct 2026 03:29): do they read
hand 2? Three questions.

1. Readback 0.0 of cores 1-3 (in3sign . out3spoke / out3arc): a perfect readback or an artifact? The numbers of
   sieve_axes.readback (letters read, ambiguous, wrong), the pieces a cell writes over every turn x quarter,
   sieve_axes.rule_blind, the letters of the key folded onto a shared cell (sieve_grammar.key_of gives the
   most frequent letters a cell each and the rest a random cell); the same over every core of
   sieve_pool_survivors.txt.
2. Hand 2 read back without the key (inverse_sieve.Reader, the machine's cells; unchanged, imported) and the link
   of words: the raw excess of the MI of neighbouring words over the in-line permutation (inverse_sieve.link_excess,
   never the z: word_link.py 372-375), whole words and inner parts, on hand 2, on its seam-kept shuffle
   (inverse_sieve.seam_shuffled) and on a planted text; beside them the band of the period languages in the shape
   of hand 2 (plain words as tuples of letters, the level of a perfect reading).
3. Breaking: the key as a map cell -> letter, annealed under an interpolated letter trigram of a language
   (sieve_grammar.language_words, its first 70 %, without word spaces: a line of cells is one stream, the unit C of
   the scribe cuts the plain text across words) plus the bits of the cells given their letters (a homophonic
   cipher's description length; the trigram alone maps every cell onto a few frequent letters), fitted on the
   EVEN pages and scored on the ODD pages (code bits a symbol, held out: a map that only fits noise does not carry
   over). Check: Latin (the last 30 % of its words, never trained on) enciphered by the same machine with the scribe
   setting the core passed with (sieve_pool record: unit, nulls, F, q, marker; local errors 4 %) in the page shape
   of hand 2, read and annealed the same way; it must read (held-out bits near the language's own, the key
   recovered) for a verdict on hand 2 to say anything. The gain: held-out bits of the same reading with its cells
   shuffled inside every line minus those of the reading (what the order of the cells is worth in the language);
   the null of the gain is the same measure by RANDOM random cores of l2x on the same text (hand 2, every plant).

Text: hand 2 = ZL through the canon, coarse (sieve_targets.manuscript, stack bucket; corpus.use_reading("remotefox"),
which changes nothing for hand 2: RemoteFox's readings are f49v (hand 1) and f66r (hand 5); f85r1 (hand 2) is a
template not read yet). What is merged: the coarse alphabet of the sieve (sieve_targets.coarse) on both sides.

What RemoteFox said vs what the agent added: RemoteFox said pour the manuscript into the machine and look, check
every promising candidate by reading another text, errors are local. The agent chose: the trigram (lambdas
0.6/0.3/0.1), the anneal (restarts, steps, temperature), even/odd pages as fit/held out, the reader's marker
(word_last state is not built in inverse_sieve: read with none), Latin as the plant.

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/hand2_survivor_read.py > hand2_survivor_read_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import random
import statistics
from multiprocessing import Pool
from pathlib import Path
from collections import Counter

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus  # noqa: E402
import metrics  # noqa: E402
import sieve_axes as sx  # noqa: E402
import sieve_grammar as sg  # noqa: E402
import sieve_targets as st  # noqa: E402
import inverse_sieve as inv  # noqa: E402

SEED = 2410
TRAIN = 0.7
LAMBDAS = (0.6, 0.3, 0.1)
RESTARTS = 3
STEPS = 20000
T0, T1 = 0.05, 0.0005
SWAP = 0.5
SAMPLE_LINES = 3
RANDOM = 16
WORKERS = 2
CEILING: dict[int, float] = {}
STREAM_WORDS = 10

# core, scribe it passed hand 2 with, language and F of the passing text (checkpoints sieve_pool_l2xd_cut_*)
CORES = (
    ("in3sign . out3spoke | page k0 | cell any | quarters free line input", "group null word state update q prefix_o_next marker word_last state", "me", 0.5),
    ("in3sign . out3spoke | line k0 | cell any | quarters free line input", "group null word state update q prefix_o_next marker word_last state", "me", 0.5),
    ("in3sign . out3arc | line k0 | cell any | quarters free line input", "group null word state update q prefix_o_next marker word_last state", "me", 0.5),
    ("in3item . out1spoke | page k0 | cell beak | quarters views line input", "group null seamword state skip q none marker none state", "occitan", 0.14),
    ("in3item . out1spoke | line k0 | cell one | quarters views char input", "letter null seamword state update q prefix_o_seam marker line_first state", "enhg", 0.5),
    ("in3item . out1arc | line k0 | cell beak | quarters inscriptions line input", "group null seamword state skip q y_to_qo marker none state", "frm", 0.32),
)


def scribe_of(text: str) -> sx.Scribe:
    t = text.split()
    return sx.Scribe(t[0], t[2], t[4], t[6], t[8], t[9])


def reader_marker(scribe: sx.Scribe) -> tuple[str, str]:
    m = (scribe.marker, scribe.marker_mode)
    return m if m in inv.READER_MARKERS else ("none", "state")


class Trigram:
    """Interpolated letter trigram over the letters of a language, word boundaries as a symbol."""

    def __init__(self, words: list[str]) -> None:
        self.letters = sorted({c for w in words for c in w})
        self.index = {c: i for i, c in enumerate(self.letters)}
        n = len(self.letters) + 1
        b = n - 1
        uni, bi, tri = np.ones(n), np.ones((n, n)), np.ones((n, n, n))
        for w in words:
            s = [b, b] + [self.index[c] for c in w] + [b]
            for i in range(2, len(s)):
                uni[s[i]] += 1
                bi[s[i - 1], s[i]] += 1
                tri[s[i - 2], s[i - 1], s[i]] += 1
        p1 = uni / uni.sum()
        p2 = bi / bi.sum(axis=1, keepdims=True)
        p3 = tri / tri.sum(axis=2, keepdims=True)
        l3, l2, l1 = LAMBDAS
        self.logp = np.log2(l3 * p3 + l2 * p2[None, :, :] + l1 * p1[None, None, :])
        self.boundary = b
        self.freq = [self.letters[i] for i in np.argsort(-uni[:-1])]

    def bits(self, words: list[str]) -> float:
        tri = triples([[self.index[c] for c in w if c in self.index] for w in words], self.boundary)
        a, b, c, n = tri
        return float(-(self.logp[a, b, c] * n).sum() / n.sum())


def triples(words: list[list[int]], boundary: int) -> tuple[np.ndarray, ...]:
    counts: Counter = Counter()
    for w in words:
        s = [boundary, boundary] + list(w) + [boundary]
        for i in range(2, len(s)):
            counts[(s[i - 2], s[i - 1], s[i])] += 1
    if not counts:
        z = np.zeros(0, dtype=np.int64)
        return z, z, z, z
    keys = np.array(list(counts), dtype=np.int64)
    return keys[:, 0], keys[:, 1], keys[:, 2], np.array(list(counts.values()), dtype=np.float64)


def cell_words(lines: list[list[tuple[int, ...] | None]]) -> list[list[int]]:
    """One stream of cells a line: the scribe's unit C (group, letter, syllable) cuts the plain text across its words, so a cipher word is not a word of the language and its edges are not word boundaries."""
    return [[x for w in line if w for x in w] for line in lines]


def streams(words: list[str], per: int = STREAM_WORDS) -> list[str]:
    """The language without word spaces, in runs of `per` words: what a line of cells reads as."""
    return ["".join(words[i : i + per]) for i in range(0, len(words), per)]


def emission(m: np.ndarray, u: np.ndarray, n_cells: int, letters: int) -> float:
    """Bits of the cells given their letters, -sum_c u_c log2(u_c / U_letter(c)): what merging cells onto one letter costs."""
    big = np.bincount(m[:n_cells], weights=u, minlength=letters)
    big = big[big > 0]
    small = u[u > 0]
    return float((big * np.log2(big)).sum() - (small * np.log2(small)).sum())


def code_bits(model: Trigram, m: np.ndarray, tri: tuple[np.ndarray, ...], u: np.ndarray, n_cells: int) -> float:
    """
    Bits a symbol of the cell text under the map: the letter trigram of the reading plus the cells given the letters
    (a homophonic cipher's description length). Without the second term the trigram alone prefers mapping every
    cell onto a few frequent letters (ete ete: fewer bits than the language itself).
    """
    a, b, c, n = tri
    return (-(model.logp[m[a], m[b], m[c]] * n).sum() + emission(m, u, n_cells, len(model.letters))) / n.sum()


def anneal(model: Trigram, words: list[list[int]], n_cells: int, rng: random.Random) -> tuple[np.ndarray, float]:
    """The map cell -> letter index with the fewest code bits a symbol on `words`; the cells' boundary is n_cells."""
    tri = triples(words, n_cells)
    freq = Counter(x for w in words for x in w)
    u = np.array([freq[c] for c in range(n_cells)], dtype=np.float64)
    letters = len(model.letters)
    order = sorted(range(n_cells), key=lambda x: -freq[x])
    by_freq = [model.index[ch] for ch in model.freq]
    best_m, best_s = None, math.inf
    for r in range(RESTARTS):
        m = np.zeros(n_cells + 1, dtype=np.int64)
        for i, cell in enumerate(order):
            m[cell] = by_freq[i % letters] if r == 0 else rng.randrange(letters)
        m[n_cells] = model.boundary
        cur = code_bits(model, m, tri, u, n_cells)
        for step in range(STEPS):
            temp = T0 * (T1 / T0) ** (step / STEPS)
            x = rng.randrange(n_cells)
            if rng.random() < SWAP:
                y = rng.randrange(n_cells)
                m[x], m[y] = m[y], m[x]
                undo = (x, y, None)
            else:
                undo = (x, None, m[x])
                m[x] = rng.randrange(letters)
            s = code_bits(model, m, tri, u, n_cells)
            if s <= cur or rng.random() < math.exp((cur - s) / temp):
                cur = s
            elif undo[1] is not None:
                m[x], m[y] = m[y], m[x]
            else:
                m[x] = undo[2]
        if cur < best_s:
            best_m, best_s = m.copy(), cur
    return best_m, best_s


def held_bits(model: Trigram, m: np.ndarray, words: list[list[int]], n_cells: int) -> float:
    tri = triples(words, n_cells)
    if not tri[3].size:
        return math.nan
    freq = Counter(x for w in words for x in w)
    u = np.array([freq[c] for c in range(n_cells)], dtype=np.float64)
    return float(code_bits(model, m, tri, u, n_cells))


def decode(model: Trigram, m: np.ndarray, line: list[tuple[int, ...] | None]) -> str:
    return " ".join("".join(model.letters[m[x]] for x in w) if w else "_" for w in line) + "   [cipher words kept apart]"


def page_shape(pages: list) -> list[list[int]]:
    return [[len(line) for line in page] for page in pages]


def plant(core: sx.Core, scribe: sx.Scribe, group: str, f: float, shape: list[list[int]], heldout: list[str], seed: int) -> tuple[list, dict[str, int]]:
    """The machine's text of `group` (its held-out words only) in `shape`; and the key it used."""
    device = sx.Device(sg.wheel(), core.program)
    saved = sg._LANG[group]
    sg._LANG[group] = heldout
    try:
        key = sg.key_of(device, group, random.Random(seed))
        pages, page, line = [], [], []
        for kind, value in sx.walk(device, core, scribe, group, random.Random(seed), shape, f, sx.ERRORS, clean=False):
            if kind == "word":
                line.append(value)
            elif kind == "line":
                page.append(line)
                line = []
            elif kind == "page":
                pages.append(page)
                page = []
    finally:
        sg._LANG[group] = saved
    return pages, key


def survivors_audit() -> None:
    path = Path("sieve_pool_survivors.txt")
    rows = [line.split(" | ") for line in path.read_text().splitlines() if line.strip()]
    devices: dict[str, sx.Device] = {}
    letters = len(sg.key_of(sx.Device(sg.wheel(), sx.parse_core(CORES[0][0]).program), "latin", random.Random(0)))
    zero = blind = few = blind_few = 0
    for r in rows:
        if "amb2 0.0 " not in r[-1] + " ":
            continue
        zero += 1
        core = sx.parse_core(" | ".join(r[:4]))
        key = str(core.program)
        if key not in devices:
            devices[key] = sx.Device(sg.wheel(), core.program)
        d = devices[key]
        b = sx.rule_blind(d, core)
        k = len(d.cells) < letters
        blind += b
        few += k
        blind_few += b and k
    print(f"  {path}: {len(rows)} cores, readback amb2 0.0 in {zero}; of those rule-blind {blind}, with fewer cells than the {letters} letters of the key {few}, both {blind_few}")


def audit() -> None:
    print("1. READBACK 0.0: what sieve_axes.readback reads for the six cores (seed 12345, latin) and judge_readback (seed 7)")
    w = sg.wheel()
    for text, *_ in CORES:
        core = sx.parse_core(text)
        d = sx.Device(w, core.program)
        r = sx.readback(d, core, "latin", 12345)
        j = sx.judge_readback(d, core, 7)
        pieces = [len(set().union(*(d.options(c, t, q, core) for t in range(sg.STEPS) for q in range(4)))) for c in range(len(d.cells))]
        key = sg.key_of(d, "latin", random.Random(1))
        folded = len(key) - len(set(key.values()))
        print(f"  {text}")
        print(f"    readback: letters {r['letters']}, ambiguous {round(r['amb2'] * r['letters'])} ({r['amb2']:.3f}), not read exactly {round(r['wrong'] * r['letters'])}; judge amb2 {j['amb2']:.3f} over {j['letters']} letters, passed {j['passed']}")
        print(f"    cells {len(d.cells)}, pieces a cell writes over 17 turns x 4 quarters: min {min(pieces)} max {max(pieces)}; rule-blind {sx.rule_blind(d, core)}; letters of the latin key {len(key)}, folded onto a shared cell {folded}")
        if len(d.cells) <= 12:
            print("    the piece of every cell: " + " ".join("".join(next(iter(d.options(c, 0, 0, core)))) for c in range(len(d.cells))))
    survivors_audit()


def link_band(shape: list[list[int]]) -> dict[str, tuple[float, float]]:
    out: dict[str, list[float]] = {"word": [], "inner": []}
    rng = random.Random(SEED)
    for group in sg.LANGUAGES:
        words = sg.language_words(group)
        i = rng.randrange(len(words))
        lines = []
        for page in shape:
            for n in page:
                lines.append([tuple(map(ord, words[(i + j) % len(words)])) for j in range(n)])
                i += n
        for v, name in enumerate(("word", "inner")):
            x = inv.link_excess(lines, v, inv.DRAWS, SEED)
            if x is not None:
                out[name].append(x)
    return {k: (min(v), max(v)) for k, v in out.items()}


def fmt(x: float | None) -> str:
    return "none" if x is None or x != x else f"{x:+.4f}"


TEXTS: dict[str, list] = {}
MODELS: dict[str, Trigram] = {}


def halves(pages: list, lines: list) -> tuple[list, list]:
    """The reading's lines of the even and of the odd pages."""
    per_page, k = [], 0
    for page in pages:
        per_page.append(lines[k : k + len(page)])
        k += len(page)
    return [l for pg in per_page[0::2] for l in pg], [l for pg in per_page[1::2] for l in pg]


def fit_held(even: list[list[int]], odd: list[list[int]], groups: tuple[str, ...], n_cells: int, rng: random.Random) -> dict:
    """Anneal on the even pages' streams for every language, keep the one with the fewest held-out bits on the odd."""
    best = {"group": None, "fit": math.nan, "held": math.nan, "m": None}
    for group in groups:
        m, fit = anneal(MODELS[group], even, n_cells, rng)
        held = held_bits(MODELS[group], m, odd, n_cells)
        if held == held and (best["group"] is None or held < best["held"]):
            best = {"group": group, "fit": fit, "held": held, "m": m}
    return best


def line_shuffled(streams_: list[list[int]], rng: random.Random) -> list[list[int]]:
    return [rng.sample(x, len(x)) for x in streams_]


def score(job: tuple) -> dict:
    """
    One machine on one text: the gain = held-out bits of the reading with its cells shuffled inside every line
    minus held-out bits of the reading (same cells, the order taken away), each with its best language of
    `groups`; the link of the reading; optionally the key recovered (truth: cell -> letter) and the decoded first
    lines of the odd pages.
    """
    core_text, marker, name, groups, truth, sample, link_only = job
    t0 = time.time()
    rng = random.Random(f"{SEED}/{core_text}/{name}")
    reader = inv.Reader(sx.parse_core(core_text), marker)
    n_cells = reader.book.cells
    r = reader.read(TEXTS[name])
    even, odd = halves(TEXTS[name], r.lines)
    even_s, odd_s = cell_words(even), cell_words(odd)
    text = fit_held(even_s, odd_s, groups, n_cells, rng)
    shuf = fit_held(line_shuffled(even_s, rng), line_shuffled(odd_s, rng), groups, n_cells, rng)
    out = {"core": core_text, "text": name, "cover": r.coverage, "amb": r.ambiguity, "group": text["group"], "held": text["held"], "held_shuf": shuf["held"],
           "gain": shuf["held"] - text["held"], "word": inv.link_excess(r.lines, 0, inv.DRAWS, SEED), "inner": inv.link_excess(r.lines, 1, inv.DRAWS, SEED)}
    for other in link_only:
        lines = reader.read(TEXTS[other]).lines
        out[f"word {other}"] = inv.link_excess(lines, 0, inv.DRAWS, SEED)
        out[f"inner {other}"] = inv.link_excess(lines, 1, inv.DRAWS, SEED)
    m, model = text["m"], MODELS[text["group"]] if text["group"] else None
    if truth is not None and m is not None:
        cells = Counter(x for w in cell_words(r.lines) for x in w if x in truth)
        out["key"] = sum(v for x, v in cells.items() if model.letters[m[x]] == truth[x]) / max(1, sum(cells.values()))
    if sample and m is not None:
        odd_pages = TEXTS[name][1::2]
        out["sample"] = [(" ".join("".join(w) for w in line), decode(model, m, odd[k])) for k, line in enumerate(odd_pages[0][:SAMPLE_LINES])]
    out["sec"] = time.time() - t0
    return out


def rank_line(x: float, null: list[float]) -> str:
    xs = [v for v in null if v == v]
    if x != x or not xs:
        return "rank none"
    return f"rank {1 + sum(v >= x for v in xs)}/{len(xs) + 1} (random machines: median {statistics.median(xs):+.3f}, max {max(xs):+.3f})"


def main() -> None:
    t_start = time.time()
    corpus.use_reading("remotefox")
    print(__doc__.split("\n\n")[0].strip())
    print()
    audit()
    pages = st.manuscript(metrics.STACKS["bucket"], "2", False)
    shape = page_shape(pages)
    print(f"\n2+3. HAND 2: {len(pages)} pages, {sum(map(len, shape))} lines, {sum(sum(p) for p in shape)} words (ZL through the canon, coarse); anneal fitted on the even pages, scored on the odd")
    band = link_band(shape)
    print(f"  band of the period languages ({len(sg.LANGUAGES)}, plain words, shape of hand 2), raw link excess: word {band['word'][0]:+.4f} to {band['word'][1]:+.4f}, inner {band['inner'][0]:+.4f} to {band['inner'][1]:+.4f}")
    held_words = {}
    for group in sg.LANGUAGES:
        words = sg.language_words(group)
        cut = int(TRAIN * len(words))
        MODELS[group] = Trigram(streams(words[:cut]))
        held_words[group] = words[cut:]
    print(f"  reference: latin held-out plain text under its own trigram {MODELS['latin'].bits(streams(held_words['latin'][:40000])):.3f} bits a letter (runs of {STREAM_WORDS} words without spaces); letters {len(MODELS['latin'].letters)}")
    print("  gain = held-out code bits of the same reading with its cells shuffled inside every line minus those of the reading, best of the languages each")
    print("PREDICTION (written before the numbers): the plant of Latin reads (key recovered, gain the highest among the random machines)")
    print("  for cores 4-6; for cores 1-3 only partly (9 of 19 letters folded onto shared cells). On hand 2 no survivor stands out of the")
    print("  random machines by the gain, and its link of words stays at the seam-kept shuffle's.")
    TEXTS["hand2"] = pages
    TEXTS["seam"] = inv.seam_shuffled(pages, random.Random(SEED))
    space = inv.sx_space()
    rng = random.Random(SEED + 7)
    randoms = [str(space.core_at(rng.randrange(space.size))) for _ in range(RANDOM)]
    none = ("none", "state")
    jobs, distinct, same_as = [], [], {}
    for n_core, (text, scribe_text, lang, f) in enumerate(CORES, 1):
        core = sx.parse_core(text)
        sig = (str(core.program), core.cell, core.graph, core.trigger, core.control)
        if sx.rule_blind(sx.Device(sg.wheel(), core.program), core):
            if sig in same_as:
                same_as[n_core] = same_as[sig]
                continue
            same_as[sig] = n_core
        distinct.append(n_core)
        scribe = scribe_of(scribe_text)
        planted, key = plant(core, scribe, "latin", f, shape, held_words["latin"], SEED + n_core)
        TEXTS[f"plant{n_core}"] = planted
        truth = {}
        for letter, cell in key.items():
            truth.setdefault(cell, letter)
        freq = Counter("".join(held_words["latin"]))
        by_cell: dict[int, list[int]] = {}
        for letter, cell in key.items():
            by_cell.setdefault(cell, []).append(freq[letter])
        ceiling = sum(max(v) for v in by_cell.values()) / sum(sum(v) for v in by_cell.values())
        CEILING[n_core] = ceiling
        marker = reader_marker(scribe)
        jobs.append((text, marker, "hand2", sg.LANGUAGES, None, True, ("seam",)))
        jobs.append((text, marker, f"plant{n_core}", ("latin",), truth, True, ()))
        jobs += [(c, none, f"plant{n_core}", ("latin",), None, False, ()) for c in randoms]
    jobs += [(c, none, "hand2", sg.LANGUAGES, None, False, ()) for c in randoms]
    print(f"  {len(jobs)} readings ({len(distinct)} distinct survivors, {RANDOM} random cores of l2x as the null of hand 2 and of every plant), {WORKERS} processes")
    with Pool(WORKERS) as pool:
        results = pool.map(score, jobs, chunksize=1)
    survivor_texts = {c[0] for c in CORES}
    null_hand2 = [r["gain"] for r in results if r["text"] == "hand2" and r["core"] not in survivor_texts]
    print(f"  {len(results)} readings in {time.time() - t_start:.0f} s; random machines on hand 2 with a reading: {sum(x == x for x in null_hand2)} of {RANDOM}")
    for n_core, (text, scribe_text, lang, f) in enumerate(CORES, 1):
        print(f"\n  CORE {n_core}: {text}\n    scribe {scribe_text}; passed hand 2 with {lang} F {f}")
        if n_core in same_as:
            print(f"    rule-blind with the program, cell rule and automaton of core {same_as[n_core]}: the same text and reading bit for bit, see there")
            continue
        h = next(r for r in results if r["text"] == "hand2" and r["core"] == text)
        pl = next(r for r in results if r["text"] == f"plant{n_core}" and r["core"] == text)
        null_plant = [r["gain"] for r in results if r["text"] == f"plant{n_core}" and r["core"] != text]
        print(f"    link (raw excess) hand 2: word {fmt(h['word'])} inner {fmt(h['inner'])}; seam-kept shuffle: word {fmt(h['word seam'])} inner {fmt(h['inner seam'])}; plant: word {fmt(pl['word'])} inner {fmt(pl['inner'])}")
        print(f"    plant latin : cover {pl['cover']:.3f}, held out {pl['held']:.3f} bits (cells shuffled in the line {pl['held_shuf']:.3f}), gain {pl['gain']:+.3f}, {rank_line(pl['gain'], null_plant)}; key recovered {pl.get('key', math.nan):.0%} of the cell tokens (ceiling of the key's folding {CEILING[n_core]:.0%})")
        print(f"    hand 2      : cover {h['cover']:.3f}, ambiguous words {h['amb']:.2f}, best language {h['group']}, held out {h['held']:.3f} bits (cells shuffled in the line {h['held_shuf']:.3f}), gain {h['gain']:+.3f}, {rank_line(h['gain'], null_hand2)}")
        for name, r in (("hand 2", h), ("plant latin", pl)):
            print(f"    sample, {name}, first lines of the first odd page (cipher, coarse units of the wheel / reading in {r['group']} letters, cipher words kept apart):")
            for cipher, plain in r.get("sample", []):
                print(f"      {cipher}\n      -> {plain.replace('   [cipher words kept apart]', '')}")
    print(f"\n  total {time.time() - t_start:.0f} s")


if __name__ == "__main__":
    main()
