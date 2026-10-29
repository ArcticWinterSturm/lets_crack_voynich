"""
Read other text with the configurations that compose the inscription of f66r (kostra_p4c, device
k2c34copy4proj_above reach next, mode merged, turn char, empty no): RemoteFox's idea (23 Oct 2026) "narvat do toho
voynichštinu a podívat se, co vyleze" - the true configuration should also read text it was not fitted to.

Question  does a configuration of kostra_p4c that composes the inscription with the manuscript's table of pairs
          (rings 1 and 3) read the other lines of f66r and the pages f58r, f49v, f85r1, f85r2 better than the
          configurations that compose it with a relabelled (null) table, and better than random keys?
Recover   the checkpoints hold only the pattern and the number of start settings, so the key is searched again
          (exhaustive, every solution up to SOLUTION_CAP): letter -> item injective, a letter keeps its item, every
          unit of the target may be the piece's unit or its partner in the table; at most 1 error of the scribe
          (wrong piece, left out, slipped turn), as the run that found them; the count at 0 errors is printed too.
          104 hits = 8 distinct (step, pf, rs) x 13 seam variants: in mode merged the target is one group, so the
          seam rule has nothing to act on and every seam variant is the same configuration.
Decrypt   inverse, line by line (the line run together as in mode merged; seam not undone): at the setting of the
          n-th decrypted letter (start + n x step, turn char) the cipher stream is cut into pieces the device writes
          there (any reading of a word, units up to the table); a piece of a keyed item -> its letter, a piece of
          another item -> `?`, a unit no piece covers -> `!` (a local error of the scribe, costs BANG_COST), a letter
          that writes nothing (an item silent there) -> `_` (costs SILENT_COST, at most MAX_SILENT in a row). The
          start of every line is free (68 settings): an extra freedom, taken by every arm alike. The cut maximizes
          the read letters (a dynamic program over the lattice of readings x settings).
Measures  read share (letters of keyed items / all decrypted letters), Latin bits per letter (language_model
          Language('latin'), trigram, over runs of >= RUN_MIN read letters) against the same cut with the key's
          letters permuted (min over the pattern's readings on both sides), longest read runs, and the word -> word
          link (RemoteFox 23 Oct 2026): mutual information between consecutive decrypted words of a line (whole
          words, and their inside: letters of pieces not touching the first or last unit of the cipher word), minus
          the mean over shuffles of the next word within the page; the same on the cipher words (baseline ~0).
Nulls     (a) the configurations that compose the inscription with a null table (same device, same number, drawn
          at random from all such), their keys searched and decrypted with that table; (b) random keys of the same
          size on the true configurations; (c) the key's letters permuted (LM only; the cut stays).
Control   a Latin text of period/ (held-out part of the Latin model) enciphered by the first true configuration in
          the shape of the five pages (one cipher word per Latin word), the key extended to every letter by random
          items, units replaced by partners with p 1/2, local errors of the scribe at ERROR_RATE (wrong piece, left
          out, a unit copied wrong); decrypted with the full key, the inscription's 8-letter key and a key with half
          of the letters on wrong items; must read above the nulls on the same planted text.
Merged    pf / rs folded per configuration on the wheel and the manuscript alike; readings of a word are
          alternatives (fingerprints.read_word, canon of 20 Oct 2026, kostra.ALPHABET); the Latin letter `I` of the
          dictated readings read as `i`.
Limits    the key cell is an item here, not a character (canon rule 5: items of the same glyph share a letter) -
          the kostra_p4c search does it so; only the f66r paragraph text (not labels) is read; seam not undone.

Source of the text: default ZL; --reading remotefox puts RemoteFox's readings of the pages he has read from the scan
(page_readings.READ_BY_REMOTEFOX) in place of ZL (corpus.use_reading).
Randomness (page_seed): every purpose (cipher MI, stats per configuration, random keys, the plant) draws from its own
stream, so the random keys stay the same items whatever the text.
Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/kostra_p4c_readback.py > kostra_p4c_readback_run.txt
"""

from __future__ import annotations

import re
import sys
import glob
import json
import math
import random
import itertools
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from dataclasses import replace

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus  # noqa: E402
import page_seed  # noqa: E402
import kostra  # noqa: E402
import metrics  # noqa: E402
import fingerprints as fp  # noqa: E402
import kostra_inscription as ki  # noqa: E402
import kostra_fingerprints as p1  # noqa: E402
import kostra_inscription_subst as ks  # noqa: E402
import kostra_inscription_variants as kv  # noqa: E402
from language_model import Language  # noqa: E402

CHECKPOINTS = "checkpoints/kostra_p4c_k2c34copy4proj_abovernext_merged_char_p*of5.json"
BASE = kostra.Skeleton(ring=2, cut="34", family="copy", out=4, emit="proj_above", reach="next", turn="char", empty=False)
PAGES = ("f66r", "f58r", "f49v", "f85r1", "f85r2")
INSCRIPTION = "otcheodaiinchtyykeeschem"
ERRORS = 1
SOLUTION_CAP = 200
BANG_COST = 0.5
SILENT_COST = 0.5
MAX_SILENT = 2
RUN_MIN = 3
PERMUTATIONS = 200
RANDOM_PERMUTATIONS = 20
RANDOM_KEYS = 20
MI_SHUFFLES = 20
ERROR_RATE = 0.04
REPLACE_PROB = 0.5
SEED = 66
SHOW_LINES = 4
SHOW_RUNS = 6
NEG = -1e9


@dataclass
class Config:
    step: int
    pf: str
    rs: str
    table: int  # -1: the manuscript's table, else the null table's index
    seams: int
    patterns: tuple[str, ...]

    @property
    def name(self) -> str:
        return f"char{self.step} pf{self.pf} rs{self.rs} " + ("table manuscript" if self.table < 0 else f"null table {self.table + 1}")


@dataclass
class Solution:
    s0: int
    target: str
    pattern: str
    key: dict[str, int]
    error: str
    subs: tuple[tuple[str, str], ...]
    pieces: tuple


def load_hits() -> tuple[list[Config], list[Config]]:
    """The empty-no configurations composing the inscription: with the manuscript's table, and with a null table."""
    true: dict = {}
    null: dict = {}
    for path in sorted(glob.glob(CHECKPOINTS)):
        state = json.loads(Path(path).read_text())
        for name, r in state["configs"].items():
            if "_e0_" not in name:
                continue
            step = int(re.search(r"_char(\d+)_", name).group(1))
            pf, rs = re.search(r"_pf(\w+?)_rs(\w+?)_", name).groups()
            found = tuple(sorted(k for h in r["manuscript"] for k in h if k not in ("open", "impossible")))
            if found:
                c = true.setdefault((step, pf, rs), Config(step, pf, rs, -1, 0, found))
                c.seams += 1
            for i, x in enumerate(r["null_tables"]):
                if x:
                    c = null.setdefault((step, pf, rs, i), Config(step, pf, rs, i, 0, ()))
                    c.seams += 1
        del state
    return list(true.values()), list(null.values())


class Wheelset:
    """The device of one (pf, rs) with its tables of partners."""

    def __init__(self, pf: str, rs: str):
        self.sk = replace(BASE, pf=pf, rs=rs)
        self.device = kostra.Device(self.sk)
        self.fold = kostra.fold_of(pf, rs)
        self.pairs = ks.mark_pairs()
        self.true_partners = ks.partners_of(self.pairs, self.fold)
        targets = [ki.target_words((INSCRIPTION,), self.fold), ki.target_words(("otcheodaiinchtyykeischem",), self.fold)]
        self.targets = targets
        self.alphabet = ks.alphabet_of(self.device, targets, self.true_partners)
        self.tries = [trie(t) for t in self.device.readings]

    def partners(self, table: int) -> dict[str, frozenset[str]]:
        if table < 0:
            return self.true_partners
        rng = random.Random(p1.hash_seed(f"{self.device.sk.device_name}/{self.sk.pf}/{self.sk.rs}/{table + 1}"))
        return ks.random_table(self.true_partners, self.alphabet, rng)


def trie(readings) -> dict:
    root: dict = {}
    for item, pieces in enumerate(readings):
        for piece in pieces or ():
            node = root
            for u in piece:
                node = node.setdefault(u, {})
            node.setdefault(None, set()).add(item)
    return root


def compat_of(partners: dict[str, frozenset[str]]):
    return lambda t: (t, *partners.get(t, ()))


def solve(ws: Wheelset, partners, step: int, pattern: str, errors: int) -> list[Solution]:
    """Every key (up to SOLUTION_CAP) under which the pattern writes a target from some start setting."""
    dev = ws.device
    n = dev.n_settings
    offsets = ks.slips(replace(ws.sk, step=step), n) if errors else ()
    out: list[Solution] = []
    seen: set = set()
    for target_word in ws.targets:
        for target in fp.alternatives(target_word[0]):
            tname = "".join(target)
            # per setting and target position: (item, piece, subs) of every piece that fits there
            fits = [[[] for _ in range(len(target) + 1)] for _ in range(n)]
            for s in range(n):
                for item, pieces in enumerate(dev.readings[s]):
                    for piece in pieces or ():
                        for p in range(len(target)):
                            m = match(piece, target, p, partners)
                            if m is not None:
                                fits[s][p].append((item, piece, tuple(m)))
            for s0 in range(n):
                memo: dict = {}

                def can(j, p, off, left):
                    """Key-free: the rest splits with `left` errors."""
                    st = (j, p, off, left)
                    if st in memo:
                        return memo[st]
                    if j == len(pattern):
                        memo[st] = p == len(target)
                        return memo[st]
                    s = (s0 + j * step + off) % n
                    ok = any(can(j + 1, p + len(pc), off, left) for _, pc, _ in fits[s][p])
                    if not ok and left:
                        ok = can(j + 1, p, off, left - 1) or (j > 0 and any(can(j, p, (off + d) % n, left - 1) for d in offsets))
                    memo[st] = ok
                    return ok

                if not can(0, 0, 0, errors):
                    continue

                def go(j, p, off, used, key, items, subs, pieces, error):
                    if len(out) >= SOLUTION_CAP or not can(j, p, off, errors - used):
                        return
                    if j == len(pattern):
                        sig = (s0, tname, tuple(sorted(key.items())), error)
                        if sig not in seen:
                            seen.add(sig)
                            out.append(Solution(s0, tname, pattern, dict(key), error, tuple(subs), tuple(pieces)))
                        return
                    s = (s0 + j * step + off) % n
                    letter = pattern[j]
                    for item, piece, m in fits[s][p]:
                        if (key.get(letter, item) == item) and (letter in key or item not in items):
                            go(j + 1, p + len(piece), off, used, key | {letter: item}, items | {item}, subs + list(m), pieces + [(letter, item, s, piece)], error)
                    if used < errors:
                        for piece, m in {(pc, m) for _, pc, m in fits[s][p]}:
                            go(j + 1, p + len(piece), off, used + 1, key, items, subs + list(m), pieces + [(letter, None, s, piece)], f"wrong piece at letter {j}")
                        go(j + 1, p, off, used + 1, key, items, subs, pieces + [(letter, None, s, ())], f"left out at letter {j}")
                        if j:
                            for d in offsets:
                                go(j, p, (off + d) % n, used + 1, key, items, subs, pieces, f"slip {d} before letter {j}")

                go(0, 0, 0, 0, {}, frozenset(), [], [], "")
    return out


def match(piece, target, p: int, partners):
    if p + len(piece) > len(target):
        return None
    subs = []
    for g, t in zip(piece, target[p:]):
        if t != g:
            if t not in partners.get(g, ()):
                return None
            subs.append((g, t))
    return subs


def page_lines(fold: dict[str, str]) -> dict[str, list[list]]:
    """The paragraph lines of the pages, words with every reading (the canon), folded."""
    layers = metrics.LAYERS[kostra.STACK]
    out: dict[str, list] = {p: [] for p in PAGES}
    for paragraph in corpus.paragraph_tokens(pages=frozenset(PAGES)):
        for line in paragraph:
            words = [fp.read_word(w, "bench", "open", kostra.ALPHABET) for token in line for w in corpus.words_of(token, layers)]
            words = [kostra.manuscript_word(w, "keep", fold) for w in words]
            words = [w for w in words if w]
            if words:
                out[line[0].page].append(words)
    return out


class Lattice:
    """
    One line: boundary nodes B_g before every word g, inner nodes per reading of a word; out[u] = (unit, next node);
    word[u] = the word a unit leaving u belongs to, inner[u] = u is inside a word (not its first unit).
    """

    def __init__(self, words: list):
        self.out: list[list[tuple[str, int]]] = []
        self.word: list[int] = []
        self.inner: list[bool] = []
        self.boundary: list[int] = []
        self.words = words
        nodes = 0

        def new(g, inner):
            nonlocal nodes
            self.out.append([])
            self.word.append(g)
            self.inner.append(inner)
            nodes += 1
            return nodes - 1

        b = new(0, False)
        for g, w in enumerate(words):
            self.boundary.append(b)
            alts = fp.alternatives(w)
            ends = []
            for a in alts:
                prev = b
                for u in a[:-1]:
                    nxt = new(g, True)
                    self.out[prev].append((u, nxt))
                    prev = nxt
                ends.append((prev, a[-1]))
            b = new(g + 1, False)
            for prev, u in ends:
                self.out[prev].append((u, b))
        self.boundary.append(b)
        self.n = nodes


def line_edges(lat: Lattice, ws: Wheelset, partners) -> dict:
    """Every piece edge (u, v, s, items) and every `!` edge of a line, sorted by u."""
    compat = compat_of(partners)
    n = ws.device.n_settings
    rows = []
    for u in range(lat.n):
        for s in range(n):

            def walk(tnode, node, depth):
                for t, nxt in lat.out[node]:
                    for g in compat(t):
                        child = tnode.get(g)
                        if child is None:
                            continue
                        if None in child:
                            rows.append((u, nxt, s, frozenset(child[None]), 0))
                        walk(child, nxt, depth + 1)

            walk(ws.tries[s], u, 0)
            for t, nxt in lat.out[u]:
                rows.append((u, nxt, s, frozenset(), 1))
    rows = sorted(set(rows), key=lambda r: r[0])
    u = np.array([r[0] for r in rows], dtype=np.int64)
    masks = [sum(1 << i for i in r[3]) for r in rows]
    return {
        "u": u,
        "v": np.array([r[1] for r in rows], dtype=np.int64),
        "s": np.array([r[2] for r in rows], dtype=np.int64),
        "lo": np.array([m & ((1 << 64) - 1) for m in masks], dtype=np.uint64),
        "hi": np.array([m >> 64 for m in masks], dtype=np.uint64),
        "bang": np.array([r[4] for r in rows], dtype=bool),
        "starts": np.searchsorted(u, np.arange(lat.n + 1)),
    }


def key_masks(items) -> tuple[np.uint64, np.uint64]:
    m = sum(1 << i for i in items)
    return np.uint64(m & ((1 << 64) - 1)), np.uint64(m >> 64)


def decrypt_line(lat: Lattice, e: dict, keyed: frozenset[int], step: int, n: int, silent_ok: np.ndarray) -> list[tuple]:
    """The best cut of a line: tokens (item or None, kind, word, inner) with kind read / ? / ! / _."""
    lo, hi = key_masks(keyed)
    keymask = sum(1 << i for i in keyed)
    read = ((e["lo"] & lo) | (e["hi"] & hi)) != 0
    w = np.where(e["bang"], -BANG_COST, read.astype(float))
    val = np.full((lat.n, n), NEG)
    ptr = np.full((lat.n, n), -1, dtype=np.int64)
    val[0] = 0.0
    tgt_s = (e["s"] + step) % n
    for u in range(lat.n):
        for _ in range(MAX_SILENT):
            cand = np.roll(val[u] - SILENT_COST, step)
            cand[~np.roll(silent_ok, step)] = NEG
            better = cand > val[u] + 1e-12
            if not better.any():
                break
            val[u][better] = cand[better]
            ptr[u][better] = -2
        a, b = e["starts"][u], e["starts"][u + 1]
        if a == b:
            continue
        cand = val[u, e["s"][a:b]] + w[a:b]
        tv, ts = e["v"][a:b], tgt_s[a:b]
        order = np.lexsort((cand, tv * n + ts))
        flat = (tv * n + ts)[order]
        last = np.r_[flat[1:] != flat[:-1], True]
        sel = order[last]
        cur = val[tv[sel], ts[sel]]
        up = cand[sel] > cur + 1e-12
        sel = sel[up]
        val[tv[sel], ts[sel]] = cand[sel]
        ptr[tv[sel], ts[sel]] = a + sel
    end = lat.boundary[-1]
    s = int(np.argmax(val[end]))
    node, toks = end, []
    while True:
        p = ptr[node, s]
        if p == -1:
            break
        if p == -2:
            s = (s - step) % n
            toks.append((None, "_", lat.word[node] if node < lat.n else 0, lat.inner[node]))
            continue
        u = int(e["u"][p])
        m = (int(e["lo"][p]) | (int(e["hi"][p]) << 64)) & keymask
        kind = "!" if e["bang"][p] else ("read" if m else "?")
        v = int(e["v"][p])
        inner = lat.inner[u] and lat.inner[v]
        toks.append(((m & -m).bit_length() - 1 if m else None, kind, lat.word[u], inner))
        node, s = u, int(e["s"][p])
    toks.reverse()
    return toks


def render(toks, letters: dict[int, str]) -> list[str]:
    """Per cipher word the decrypted string."""
    words: dict[int, str] = {}
    for item, kind, g, _ in toks:
        words[g] = words.get(g, "") + (letters[item] if kind == "read" else kind)
    return [words[g] for g in sorted(words)]


def runs(toks, letters) -> list[str]:
    out, cur = [], ""
    for item, kind, _, _ in toks:
        if kind == "read":
            cur += letters[item]
        else:
            if cur:
                out.append(cur)
            cur = ""
    if cur:
        out.append(cur)
    return out


def lm_bits(lang: Language, all_runs: list[list[str]]) -> tuple[float, int]:
    total, n = 0.0, 0
    for rs in all_runs:
        for r in rs:
            if len(r) >= RUN_MIN:
                total += lang.bits(list(r)) * len(r)
                n += len(r)
    return (total / n if n else float("nan")), n


def mutual_info(pairs: list[tuple[str, str]]) -> float:
    if not pairs:
        return float("nan")
    n = len(pairs)
    pxy = Counter(pairs)
    px = Counter(a for a, _ in pairs)
    py = Counter(b for _, b in pairs)
    return sum(c / n * math.log2(c * n / (px[a] * py[b])) for (a, b), c in pxy.items())


def excess_mi(pages_words: list[list[list[str]]], rng: random.Random) -> tuple[float, int]:
    """MI of consecutive non-empty words of a line minus the mean over shuffles of the next word within the page."""
    pairs_by_page = []
    for lines in pages_words:
        pp = []
        for words in lines:
            ws_ = [w for w in words if w]
            pp += list(zip(ws_, ws_[1:]))
        pairs_by_page.append(pp)
    pairs = [p for pp in pairs_by_page for p in pp]
    real = mutual_info(pairs)
    nulls = []
    for _ in range(MI_SHUFFLES):
        sh = []
        for pp in pairs_by_page:
            second = [b for _, b in pp]
            rng.shuffle(second)
            sh += [(a, b) for (a, _), b in zip(pp, second)]
        nulls.append(mutual_info(sh))
    return real - sum(nulls) / len(nulls), len(pairs)


def word_strings(toks, inner_only: bool) -> list[str]:
    words: dict[int, str] = {}
    for item, kind, g, inner in toks:
        words.setdefault(g, "")
        if kind == "read" and (inner or not inner_only):
            words[g] += str(item) + "."
    return [words[g] for g in sorted(words)]


class Arm:
    """One configuration + table with its decrypting machinery over the pages."""

    def __init__(self, ws: Wheelset, cfg: Config, pages: dict[str, list[list]]):
        self.ws, self.cfg = ws, cfg
        self.partners = ws.partners(cfg.table)
        self.pages = pages
        self.lattices = {p: [Lattice(line) for line in lines] for p, lines in pages.items()}
        self.edges = {p: [line_edges(lat, ws, self.partners) for lat in lats] for p, lats in self.lattices.items()}
        self.silent_ok = np.array([bool(x) for x in ws.device.silent])

    def decrypt(self, keyed: frozenset[int]) -> dict[str, list[list[tuple]]]:
        n = self.ws.device.n_settings
        return {p: [decrypt_line(lat, e, keyed, self.cfg.step, n, self.silent_ok) for lat, e in zip(self.lattices[p], self.edges[p])] for p in self.pages}


def stats(dec: dict, readings: list[dict[int, str]], lang: Language, rng: random.Random, perms: int = PERMUTATIONS) -> dict:
    toks = [t for lines in dec.values() for line in lines for t in line]
    kinds = Counter(k for _, k, _, _ in toks)
    keyed = sorted(readings[0])
    best = min(lm_bits(lang, [runs(line, r) for lines in dec.values() for line in lines])[0] for r in readings)
    _, n_lm = lm_bits(lang, [runs(line, readings[0]) for lines in dec.values() for line in lines])
    letters = list(readings[0].values())
    perm = []
    for _ in range(perms):
        trial = []
        for _ in range(len(readings)):
            shuffled = letters[:]
            rng.shuffle(shuffled)
            trial.append(lm_bits(lang, [runs(line, dict(zip(keyed, shuffled))) for lines in dec.values() for line in lines])[0])
        perm.append(min(trial))
    pm = sum(perm) / len(perm)
    psd = (sum((x - pm) ** 2 for x in perm) / len(perm)) ** 0.5
    longest = sorted((r for lines in dec.values() for line in lines for r in runs(line, readings[0])), key=len, reverse=True)
    whole = excess_mi([[word_strings(line, False) for line in lines] for lines in dec.values()], rng)
    inner = excess_mi([[word_strings(line, True) for line in lines] for lines in dec.values()], rng)
    return {
        "read": kinds["read"] / max(1, len(toks)),
        "kinds": kinds,
        "bits": best,
        "lm_letters": n_lm,
        "perm_mean": pm,
        "perm_sd": psd,
        "z": (pm - best) / psd if psd else float("nan"),
        "rank": sum(x <= best for x in perm),
        "perms": perms,
        "longest": [len(r) for r in longest[:3]],
        "mi_whole": whole,
        "mi_inner": inner,
    }


def fmt(st: dict) -> str:
    return (
        f"read {st['read']:.3f}  (? {st['kinds']['?']}, ! {st['kinds']['!']}, _ {st['kinds']['_']}, read {st['kinds']['read']})  "
        f"LM {st['bits']:.3f} b/letter on {st['lm_letters']} letters vs permuted {st['perm_mean']:.3f} +- {st['perm_sd']:.3f} (z {st['z']:+.2f}, {st['rank']}/{st['perms']} permutations as good)  "
        f"longest runs {st['longest']}  MI excess whole {st['mi_whole'][0]:+.4f} ({st['mi_whole'][1]} pairs) inner {st['mi_inner'][0]:+.4f} ({st['mi_inner'][1]} pairs)"
    )


def readings_of(pattern: str, key: dict[str, int]) -> list[dict[int, str]]:
    """Every dictated reading of the pattern as item -> Latin letter."""
    table = kv.patterns("main")
    out = []
    for k, rs in table.items():
        if "".join(k) != pattern:
            continue
        for r in rs:
            plain = r.replace(" ", "").replace("I", "i")
            out.append({key[c]: plain[i] for i, c in enumerate(pattern)})
    return list({tuple(sorted(d.items())): d for d in out}.values())


def cipher_mi(pages: dict[str, list[list]], rng: random.Random) -> str:
    whole = [[["".join(fp.alternatives(w)[0]) for w in line] for line in lines] for lines in pages.values()]
    inner = [[["".join(fp.alternatives(w)[0][1:-1]) for w in line] for line in lines] for lines in pages.values()]
    a, b = excess_mi(whole, rng), excess_mi(inner, rng)
    return f"MI excess on the cipher words: whole {a[0]:+.4f} ({a[1]} pairs), inner (without first and last unit) {b[0]:+.4f} ({b[1]} pairs)"


def show(arm: Arm, dec: dict, letters: dict[int, str], rng: random.Random) -> None:
    for page in PAGES:
        lines = dec[page]
        idx = sorted(rng.sample(range(len(lines)), min(SHOW_LINES, len(lines))))
        for i in idx:
            cipher = " ".join("".join(fp.alternatives(w)[0]) for w in arm.pages[page][i])
            print(f"      {page} line {i + 1}: {cipher}\n        -> {' '.join(render(lines[i], letters))}")
    allruns = sorted({(r, p) for p, lines in dec.items() for line in lines for r in runs(line, letters)}, key=lambda x: -len(x[0]))[:SHOW_RUNS]
    print(f"      longest read runs: {', '.join(f'{r} ({p})' for r, p in allruns)}")


def plant(ws: Wheelset, cfg: Config, sol: Solution, pages: dict[str, list[list]], lang: Language, rng: random.Random):
    """Latin of the held-out part enciphered in the shape of the pages (see the module); returns pages, full key."""
    dev = ws.device
    n = dev.n_settings
    partners = ws.true_partners
    text = [w for w in lang.held_out if w.isalpha()]
    start = rng.randrange(len(text) // 2)
    letters = sorted({c for w in text for c in w})
    key = {}
    for c, item in sol.key.items():
        key[readings_of(sol.pattern, sol.key)[0][item]] = item
    free = [i for i in dev.writing if i not in key.values()]
    rng.shuffle(free)
    for c in letters:
        if c not in key:
            key[c] = free.pop()
    out, words_used, errors, at = {}, [], Counter(), start
    for page, lines in pages.items():
        out[page] = []
        for line in lines:
            s0 = rng.randrange(n)
            j = 0
            cipher_line = []
            for _ in line:
                word = text[at % len(text)]
                at += 1
                words_used.append(word)
                units = []
                for c in word:
                    s = (s0 + j * cfg.step) % n
                    j += 1
                    piece = dev.tables[s][key[c]] or ()
                    r = rng.random()
                    if r < ERROR_RATE / 3:
                        others = sorted({p for p in dev.tables[s] if p and p != piece})
                        piece = rng.choice(others)
                        errors["wrong piece"] += 1
                    elif r < 2 * ERROR_RATE / 3:
                        piece = ()
                        errors["left out"] += 1
                    elif r < ERROR_RATE and piece:
                        k = rng.randrange(len(piece))
                        piece = piece[:k] + (rng.choice(ws.alphabet),) + piece[k + 1 :]
                        errors["copied wrong"] += 1
                    if not dev.tables[s][key[c]]:
                        errors["silent letter"] += 1
                    for u in piece:
                        if u in partners and rng.random() < REPLACE_PROB:
                            u = rng.choice(sorted(partners[u]))
                        units.append(u)
                if units:
                    cipher_line.append(tuple(units))
            if cipher_line:
                out[page].append(cipher_line)
    return out, key, errors, " ".join(words_used[:30])


def main() -> None:
    corpus.reading_from_argv()
    lang = Language("latin")
    true_cfgs, null_cfgs = load_hits()
    print(f"== kostra_p4c read-back: device {BASE.device_name}, turn char, empty no, mode merged; pages {' '.join(PAGES)}")
    print(f"   hits with the manuscript's table: {sum(c.seams for c in true_cfgs)} rows = {len(true_cfgs)} distinct (step, pf, rs) x seam variants (merged: the seam has nothing to act on)")
    print(f"   hits with a null table: {len(null_cfgs)} distinct (step, pf, rs, table), {sum(c.seams for c in null_cfgs)} rows")
    null_pick = random.Random(SEED).sample(null_cfgs, len(true_cfgs))
    sets = {}
    page_cache = {}

    def wheelset(cfg):
        if (cfg.pf, cfg.rs) not in sets:
            sets[(cfg.pf, cfg.rs)] = Wheelset(cfg.pf, cfg.rs)
            page_cache[(cfg.pf, cfg.rs)] = page_lines(sets[(cfg.pf, cfg.rs)].fold)
        return sets[(cfg.pf, cfg.rs)], page_cache[(cfg.pf, cfg.rs)]

    ws0, pages0 = wheelset(true_cfgs[0])
    print(f"   device: {ws0.device.n_settings} settings, {ws0.device.n_items} items, {len(ws0.device.always)} write at every setting ({' '.join(str(i) for i in ws0.device.always)}), longest piece {ws0.device.longest}")
    print(f"   pages: {', '.join(f'{p} {len(ls)} lines {sum(len(w) for l in ls for w in l)} words' for p, ls in pages0.items())}")
    print(f"   {cipher_mi(pages0, page_seed.rng(SEED, 'five', 'cipher mi'))}")

    print("\n== 1. the configurations and their keys (search again; 'subs' = units replaced by the table)")
    patterns_all = sorted({"".join(k) for k in kv.patterns("main")})
    solved = []
    for cfg in true_cfgs + null_pick:
        ws, _ = wheelset(cfg)
        partners = ws.partners(cfg.table)
        pats = cfg.patterns or tuple(p for p in patterns_all if len(set(p)) <= len(ws.device.always))
        sols0 = [s for p in pats for s in solve(ws, partners, cfg.step, p, 0)]
        sols1 = [s for p in pats for s in solve(ws, partners, cfg.step, p, ERRORS)]
        print(f"\n-- {cfg.name} ({cfg.seams} seam rows): patterns {' '.join(pats) if len(pats) < 4 else f'{len(pats)} fitting'}; keys at 0 errors {len(sols0)}, at <= 1 error {len(sols1)}")
        for sol in (sols0 or sols1)[:3]:
            rd = readings_of(sol.pattern, sol.key)
            print(f"   start {sol.s0}, target {sol.target}, pattern {sol.pattern}, error: {sol.error or 'none'}")
            print(f"   readings: {' / '.join(''.join(r[sol.key[c]] for c in sol.pattern) for r in rd)}")
            print(f"   key (letter of the first reading -> item, its glyph on ring 2): {', '.join(f'{rd[0][i]} -> {i} ({ws.device.wheel.glyphs[2][i]})' for c, i in sorted(sol.key.items()))}")
            print(f"   pieces: {' '.join(f'{rd[0].get(it, c) if it is not None else c.upper() + chr(42)}@{s}:{chr(46).join(pc) or chr(216)}' for c, it, s, pc in sol.pieces)}")
            print(f"   subs: {' '.join(f'{g}>{t}' for g, t in sol.subs) or 'none'}")
        if sols0 or sols1:
            solved.append((cfg, (sols0 or sols1)[0]))

    print("\n== 2-4. decrypting the pages (best start per line: an extra freedom; turn char per letter)")
    print(f"   costs: ! {BANG_COST}, _ {SILENT_COST} (at most {MAX_SILENT} in a row), ? 0, read +1; LM over runs >= {RUN_MIN}; random keys {RANDOM_KEYS} per configuration")
    summary = {"true": [], "null": [], "random": []}
    first_arm = None
    for cfg, sol in solved:
        ws, pages = wheelset(cfg)
        arm = Arm(ws, cfg, pages)
        rd = readings_of(sol.pattern, sol.key)
        keyed = frozenset(sol.key.values())
        dec = arm.decrypt(keyed)
        st = stats(dec, rd, lang, page_seed.rng(SEED, "five", "stats", cfg.name))
        kind = "true" if cfg.table < 0 else "null"
        summary[kind].append(st)
        print(f"\n-- {cfg.name}, key {''.join(rd[0][i] for i in sorted(keyed))} on items {sorted(keyed)}\n   {fmt(st)}")
        if kind == "true":
            show(arm, dec, rd[0], page_seed.rng(SEED, "five", "show", cfg.name))
            if first_arm is None:
                first_arm = (arm, cfg, sol, rd)
            for r in range(RANDOM_KEYS):
                items = frozenset(page_seed.rng(SEED, "five", "random key", cfg.name, r).sample(ws.device.writing, len(keyed)))
                letters = list(rd[0].values())
                rk = [dict(zip(sorted(items), letters))]
                summary["random"].append(stats(arm.decrypt(items), rk, lang, page_seed.rng(SEED, "five", "random key stats", cfg.name, r), RANDOM_PERMUTATIONS))

    print("\n== summary (mean over arms; per arm above)")
    for kind, rows in summary.items():
        if not rows:
            continue
        mean = lambda f: sum(f(r) for r in rows) / len(rows)  # noqa: E731
        print(
            f"   {kind:6} n {len(rows):3}: read {mean(lambda r: r['read']):.3f} [{min(r['read'] for r in rows):.3f}-{max(r['read'] for r in rows):.3f}], LM z {mean(lambda r: r['z']):+.2f}, "
            f"bits {mean(lambda r: r['bits']):.3f}, longest {mean(lambda r: r['longest'][0]):.1f}, MI whole {mean(lambda r: r['mi_whole'][0]):+.4f}, inner {mean(lambda r: r['mi_inner'][0]):+.4f}"
        )

    print("\n== 5. control: planted Latin enciphered by the first true configuration")
    arm0, cfg, sol, rd = first_arm
    rng = page_seed.rng(SEED, "five", "plant")
    planted, full_key, errs, sample = plant(arm0.ws, cfg, sol, page_cache[(cfg.pf, cfg.rs)], lang, rng)
    print(f"   plain: {sample} ...")
    print(f"   errors of the scribe: {dict(errs)}; letters {len(full_key)}")
    parm = Arm(arm0.ws, cfg, planted)
    print(f"   {cipher_mi(planted, page_seed.rng(SEED, 'five', 'plant cipher mi'))}")
    inv = {i: c for c, i in full_key.items()}
    hrng = page_seed.rng(SEED, "five", "half key")
    half_letters = hrng.sample(sorted(full_key), len(full_key) // 2)
    wrong_pool = [i for i in arm0.ws.device.writing if i not in full_key.values()]
    half = {c: (full_key[c] if c in half_letters else wrong_pool.pop(hrng.randrange(len(wrong_pool)))) for c in full_key}
    arms = [("full key", {i: c for c, i in full_key.items()}), ("inscription key (8 letters)", rd[0]), ("half key wrong", {i: c for c, i in half.items()})]
    for label, letters in arms:
        dec = parm.decrypt(frozenset(letters))
        st = stats(dec, [letters], lang, page_seed.rng(SEED, "five", "plant stats", label))
        print(f"   {label}: {fmt(st)}")
        if label == "full key":
            for page in PAGES[:2]:
                for i in range(2):
                    print(f"      {page} {i + 1}: {' '.join(render(dec[page][i], letters))}")
            rand = []
            for r in range(RANDOM_KEYS // 2):
                items = page_seed.rng(SEED, "five", "plant random key", r).sample(arm0.ws.device.writing, len(letters))
                rl = dict(zip(items, letters.values()))
                rand.append(stats(parm.decrypt(frozenset(rl)), [rl], lang, page_seed.rng(SEED, "five", "plant random key stats", r), RANDOM_PERMUTATIONS))
            print(f"   random keys of {len(letters)} items on the plant (n {len(rand)}): read {sum(r['read'] for r in rand) / len(rand):.3f}, LM bits {sum(r['bits'] for r in rand) / len(rand):.3f}, z {sum(r['z'] for r in rand) / len(rand):+.2f}, MI whole {sum(r['mi_whole'][0] for r in rand) / len(rand):+.4f}, inner {sum(r['mi_inner'][0] for r in rand) / len(rand):+.4f}")
    _ = inv


if __name__ == "__main__":
    main()
