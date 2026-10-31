"""
Can a layer of the cipher be peeled off? (RemoteFox 26 Oct: "máme nějakou možnost nějak odloupnout kus šifry, nebo
slupky ... něco, co má aspoň vazby slov mezi sebou (v cleartextu, ne rámy a švy v ciphertextu)".) The number of e
and of i in a word moves with the configuration of the wheel for the page, not with the word (I219, I220, I222),
copying the wheel cannot make it (I224), and the shape of the bench / ch / written-out e goes by the page (I216,
I218, I221). Hypothesis: that layer carries the setting, not the content; peeled off, a word -> word link that the
rest of the cipher did not wipe may show. Layers peeled one after another (Fable, handover 26 Oct, section 9), the
link measured after each; the layer after which it shows says where the content sits.

Words    box.sources.pages(hands=h, layers=("noise",)) for hands 1, 2, 3 (his reading where he made it, ZL
         elsewhere), paragraph text, the main written form of every word, the first 10,000 tokens of the hand.
Parse    canon: b -> in, u -> an, g -> m, j -> d; a bench c K h (K in k t p f) = E K E; ch = E E; sh = S (a bench
         with s / r / d, its e implicit); bare e, c, h = E; a run of i one symbol with its length.
Layers   cumulative, in this order (fixed in the registration):
         L1 every run of i -> one i (the a family one class: ain, aiin, aiiin; also air / aiir, oiin / oin);
         L2 + every maximal run of E -> one mark E (e, ee = ch, eee);
         L3 + bench / ch / written-out merged: a high sign (k t p f) touching a mark on either side absorbs it and
            becomes "marked" (ckhy, kchy, keey, chky -> k* y), S absorbs the marks touching it;
         L4 + k / t -> K (k* / t* -> K*);
         L5 + p / f -> P (p* / f* -> P*);
         L6 + the frames off, the core left: from the first to the last bearer (K, K*, P, P*, S) with the marks
            touching it (lamac_ramstav.core_span "he"); no bearer: the mark E if the word has one, else the empty
            core (one class);
         L7 the cores of L6, the link given the page (the page colour off: conditional MI, pairs inside a page);
         D  (the assignment's second variant, beside the chain) L1 + all e material dropped (marks gone, signs not
            marked, S kept).
Measure  on the lines WITHOUT their first and last word (I208), pairs inside a line, plug-in MI in bits per pair:
         wl raw   whole written words, excess over the in-line null (words of every line permuted), z;
         wl in    the peeled tokens, the same; gain = wl in - wl raw;
         jump     wl in minus the same excess of a RANDOM merge of the written types into blocks of the same sizes
                  inside the same edge class (first and last symbol of the peeled token): the null against the trap
                  of collisions (fewer types and repetitions give a higher estimate by themselves; the random merge
                  has as many types per edge class and keeps the seam); PARTITIONS draws, each merge with its own
                  in-line null (PARTITION_DRAWS); jump sd = sd over the merges, jump z = jump / jump sd. THE VERDICT.
         jump !=  the same on pairs of DIFFERENT peeled tokens only (the same skeleton next to itself out, in the
                  peel, the merges and every null): the link that is not repetition.
         wl pg    wl in against the words permuted inside the page instead of the line (Fable's null a).
         seam     wl in against every token swapped for one with the same first and last symbol (word_link_bound
                  seam null): the link beyond the seam of the peeled tokens; edge = last symbol -> first symbol.
         brown    on L3, L6 and D, for the hands and the machine of the first 5 Latin texts only (cost): the peeled
                  types clustered into 17 classes on the even blocks of 20 lines
                  (class_search.exchange, Brown's objective; types seen < 3 times a class of their first and last
                  symbol), the class link on the odd blocks against its in-line null (excess, z).
Null     in-line permutation (in every excess), the random merges (jump), self pairs out (jump !=), in-page
         permutation (wl pg), seam swap (seam); and as rows: the words of every line permuted before the peel.
Control  box.control, one registration per layer, all printed before anything is measured. Latin (all texts of
         box.sources.corpora latin, 17 letters as word_link_bound) enciphered with a fixed state into whole words
         (I208 "A never row hv": the output place = the letter, the words of a place drawn by their counts), the
         words being the hand-2 tokens peeled to the layer (base); then the MACHINE of the layer dresses every word
         with layers 1..k by the setting of its page (the pages of hand 2's lines): the length of every i run, of
         every e run, the form of a marked sign (bench / e before / e after), k or t, p or f, the frames (a pair
         front / back of hand 2), for D e marks inserted at the gaps at the page's rate. Each feature takes the
         page's preferred value (drawn once per page from hand 2's distribution) with the share SHARE of the
         feature, else a draw from hand 2's distribution; the shares calibrated to the manuscript's strength
         (I219 / I220: the normed I(count; page | rest of the word) of the hands, e_state_mark.measure) on plants
         only, before the registration. Rows: "machine" (must recover: jump z >= 3 and wl in z >= 3 in >= 0.9 of
         the texts), "base" (the base words without the layer: the link there is to recover, printed), negatives
         that must not show a jump (z >= 3 in <= 0.1): "letters shuffled" (the plain letters permuted before the
         machine: no link), "e content" (the written hand-2 types dealt to the places, no layer: e and i carry the
         content), "Timm" (self_citation_text: every word a copy of one of the last 20 with 0-2 glyph edits, hand
         2's glyphs: the trap of near twins), "null words in line" (machine text and hands, words permuted in the
         line). Power: half the median jump of "machine" at 0.8 against the hand's jump sd.
Merges   the layers above, nothing else; r and s apart (rule 6), rs_hook beside (r -> s in the peeled token).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/stranka/peel_page_layer.py > peel_page_layer_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import bisect
import random
import argparse
import statistics
import numpy
from box.control import streams
from box.language import word_classes
from box.language import e_state
from box.language import link_bound

from box import result
from box import control
from box import report
from box import sources
from box.control.plant import plain_words
from collections import Counter
from dataclasses import dataclass
from self_citation import self_citation_text

COST = "heavy"
ALPHABET_AWARE = False
SEED = 2630
SIZE = 10_000
READ = 30_000
DRAWS = 20
PARTITIONS = 20
PARTITION_DRAWS = 5
BLOCK = 20
BROWN_K = 17
BROWN_LAYERS = ("L3", "L6", "D")
BROWN_TEXTS = 5
PAIRS = 20
PAIR_DRAWS = 50
HANDS = ("1", "2", "3")
SHAPE = "hand 2"
LAYERS = ("L1", "L2", "L3", "L4", "L5", "L6", "L7", "D")
HIGH = frozenset("ktpf")
CANON = {"b": "in", "u": "an", "g": "m", "j": "d"}
EMPTY = ("∅",)
CAP_E = 4
CAP_I = 4
SHARE = {"i": 0.5, "e": 0.4, "form": 0.4, "kt": 0.4, "pf": 0.4, "frame": 0.4, "insert": 0.4}
INSERT_RATES = (0.1, 0.25, 0.4)
HOLDS = "jump z >= 3"

Symbols = tuple[str, ...]


def parse(written: str) -> Symbols:
    """The written word as symbols: letters, E (one e), S (sh), a run of i as one symbol ("ii"); benches E K E."""
    w = "".join(CANON.get(c, c) for c in written)
    out: list[str] = []
    i = 0
    while i < len(w):
        c = w[i]
        if c == "c" and w[i + 1 : i + 2] in HIGH and w[i + 2 : i + 3] == "h":
            out += ["E", w[i + 1], "E"]
            i += 3
        elif w[i : i + 2] == "ch":
            out += ["E", "E"]
            i += 2
        elif w[i : i + 2] == "sh":
            out.append("S")
            i += 2
        elif c in "ech":
            out.append("E")
            i += 1
        elif c == "i":
            j = i
            while j < len(w) and w[j] == "i":
                j += 1
            out.append(w[i:j])
            i = j
        else:
            out.append(c)
            i += 1
    return tuple(out)


def to_eva(symbols: Symbols) -> str:
    """Symbols back to EVA (E K E as a bench c K h, E E as ch, E as e); parse(to_eva(s)) == s."""
    out, i = [], 0
    while i < len(symbols):
        s = symbols[i]
        if s == "E" and i + 2 < len(symbols) and symbols[i + 1] in HIGH and symbols[i + 2] == "E":
            out.append(f"c{symbols[i + 1]}h")
            i += 3
        elif s == "E" and i + 1 < len(symbols) and symbols[i + 1] == "E":
            out.append("ch")
            i += 2
        elif s == "E":
            out.append("e")
            i += 1
        elif s == "S":
            out.append("sh")
            i += 1
        else:
            out.append(s)
            i += 1
    return "".join(out)


def one_i(symbols: Symbols) -> Symbols:
    return tuple("i" if s.startswith("i") else s for s in symbols)


def one_mark(symbols: Symbols) -> Symbols:
    return tuple(s for k, s in enumerate(symbols) if not (s == "E" and k > 0 and symbols[k - 1] == "E"))


def absorbed(symbols: Symbols) -> Symbols:
    """A high sign or S touching a mark takes it: the sign marked (k*), the touching marks gone."""
    signs = [s in HIGH or s == "S" for s in symbols]
    out = []
    for k, s in enumerate(symbols):
        if s == "E" and ((k > 0 and signs[k - 1]) or (k + 1 < len(symbols) and signs[k + 1])):
            continue
        if s in HIGH and ((k > 0 and symbols[k - 1] == "E") or (k + 1 < len(symbols) and symbols[k + 1] == "E")):
            out.append(s + "*")
        else:
            out.append(s)
    return tuple(out)


def folded(symbols: Symbols, pairs: dict[str, str]) -> Symbols:
    return tuple(pairs.get(s[0], s[0]) + s[1:] if s[0] in pairs else s for s in symbols)


def bearers(symbols: Symbols) -> list[int]:
    return [k for k, s in enumerate(symbols) if s[0] in "KPS" or s[0] in HIGH]


def core_span(symbols: Symbols) -> tuple[int, int] | None:
    """[lo, hi) of the core: first to last bearer with the touching marks; no bearer: the first mark; None: no core."""
    found = bearers(symbols)
    if found:
        lo, hi = found[0], found[-1] + 1
        while lo > 0 and symbols[lo - 1] == "E":
            lo -= 1
        while hi < len(symbols) and symbols[hi] == "E":
            hi += 1
        return lo, hi
    if "E" in symbols:
        lo = symbols.index("E")
        return lo, lo + 1
    return None


def peel(symbols: Symbols, layer: str) -> Symbols:
    """The token of the layer (cumulative); an empty token is EMPTY."""
    s = one_i(symbols)
    if layer == "D":
        s = tuple(x for x in s if x != "E")
    else:
        level = int(layer[1])
        if level >= 2:
            s = one_mark(s)
        if level >= 3:
            s = absorbed(s)
        if level >= 4:
            s = folded(s, {"k": "K", "t": "K"})
        if level >= 5:
            s = folded(s, {"p": "P", "f": "P"})
        if level >= 6:
            span = core_span(s)
            s = s[span[0] : span[1]] if span else ()
    return s or EMPTY


def rs_merged(token: Symbols) -> Symbols:
    return tuple(s.replace("r", "s") if s[0] == "r" else s for s in token)


def level_of(layer: str) -> int:
    """How many layers the machine dresses: D dresses the e runs and the i runs (level 2) after inserting its marks."""
    return 2 if layer == "D" else min(int(layer[1]), 6)


@dataclass
class Inventory:
    """Hand 2's distributions the machine draws from (the preferred value of a page and the other draws)."""

    i_runs: Counter
    e_runs: Counter
    forms: Counter
    kt: Counter
    pf: Counter
    frames_any: Counter
    frames_plain: Counter
    insert: float

    @staticmethod
    def of(words: list[str]) -> Inventory:
        i_runs, e_runs, forms, kt, pf, frames_any, frames_plain = (Counter() for _ in range(7))
        gaps = marked = 0
        for w in words:
            s = parse(w)
            for x in s:
                if x.startswith("i"):
                    i_runs[min(len(x), CAP_I)] += 1
                elif x in "kt":
                    kt[x] += 1
                elif x in "pf":
                    pf[x] += 1
            k = 0
            while k < len(s):
                if s[k] == "E":
                    j = k
                    while j < len(s) and s[j] == "E":
                        j += 1
                    e_runs[min(j - k, CAP_E)] += 1
                    k = j
                else:
                    k += 1
            two = one_mark(one_i(s))
            for k, x in enumerate(two):
                if x in HIGH or x == "S":
                    before = k > 0 and two[k - 1] == "E"
                    after = k + 1 < len(two) and two[k + 1] == "E"
                    if before or after or x == "S":
                        forms["bench" if before and after else "before" if before else "after" if after else "bare"] += 1
            letters = [x for x in two if x != "E"]
            gaps += len(letters) + 1
            marked += sum(1 for x in two if x == "E")
            five = peel(s, "L5")
            span = core_span(five)
            if span and bearers(five):
                pair = (five[: span[0]], five[span[1] :])
                frames_any[pair] += 1
                if "E" not in pair[0] + pair[1]:
                    frames_plain[pair] += 1
        return Inventory(i_runs, e_runs, forms, kt, pf, frames_any, frames_plain, marked / gaps)


def draw(counts: Counter, rng: random.Random):
    keys = list(counts)
    return rng.choices(keys, weights=[counts[k] for k in keys])[0]


class Machine:
    """The page layer of a layer: every page a preferred value per feature; a word takes it with the share, else a draw."""

    def __init__(self, layer: str, inventory: Inventory, shares: dict[str, float], rng: random.Random) -> None:
        self.layer = layer
        self.inv = inventory
        self.shares = shares
        self.rng = rng
        self.pages: dict[str, dict] = {}

    def setting(self, page: str) -> dict:
        if page not in self.pages:
            inv, rng = self.inv, self.rng
            self.pages[page] = {
                "i": draw(inv.i_runs, rng),
                "e": draw(inv.e_runs, rng),
                "form": draw(inv.forms, rng),
                "kt": draw(inv.kt, rng),
                "pf": draw(inv.pf, rng),
                "frame": draw(inv.frames_any, rng),
                "frame plain": draw(inv.frames_plain, rng),
                "insert": rng.choice(INSERT_RATES),
            }
        return self.pages[page]

    def pick(self, feature: str, setting: dict, counts: Counter, key: str | None = None):
        if self.rng.random() < self.shares[feature]:
            return setting[key or feature]
        return draw(counts, self.rng)

    def form(self, x: str, before: str, after: str, st: dict) -> list[str]:
        """A marked sign or S written with its e: bench, e before, e after (S also bare); never an e next to an unmarked high sign."""
        form = self.pick("form", st, self.inv.forms)
        sign = x.rstrip("*")
        if x == "S" and form == "bare":
            return ["S"]
        free_before, free_after = before not in HIGH, after not in HIGH
        e_before = form in ("bench", "before") and free_before
        e_after = form in ("bench", "after", "bare") and free_after
        if x != "S" and not (e_before or e_after):
            e_before, e_after = free_before, not free_before and free_after
        return (["E"] if e_before else []) + [sign] + (["E"] if e_after else [])

    def dress(self, token: Symbols, page: str) -> str:
        """The base token of the layer dressed with layers 1..k by the page's setting, as EVA."""
        st, inv = self.setting(page), self.inv
        s = () if token == EMPTY else token
        level = level_of(self.layer)
        if self.layer == "D":
            out: list[str] = []
            rate = st["insert"] if self.rng.random() < self.shares["insert"] else self.rng.choice(INSERT_RATES)
            for x in s:
                if self.rng.random() < rate:
                    out.append("E")
                out.append(x)
            if s and self.rng.random() < rate:
                out.append("E")
            s = tuple(out)
        if level >= 6:
            plain = s in ((), ("E",))
            front, back = self.pick("frame", st, inv.frames_plain if plain else inv.frames_any, "frame plain" if plain else "frame")
            s = front + s + back
        if level >= 5 and self.layer != "D":
            s = tuple(self.pick("pf", st, inv.pf) + x[1:] if x[0] == "P" else x for x in s)
        if level >= 4 and self.layer != "D":
            s = tuple(self.pick("kt", st, inv.kt) + x[1:] if x[0] == "K" else x for x in s)
        if level >= 3 and self.layer != "D":
            out = []
            for k, x in enumerate(s):
                if x.endswith("*") or x == "S":
                    out += self.form(x, s[k - 1] if k else "", s[k + 1] if k + 1 < len(s) else "", st)
                else:
                    out.append(x)
            s = tuple(out)
        if level >= 2:
            out = []
            for k, x in enumerate(s):
                if x == "E" and k > 0 and s[k - 1] == "E":
                    continue
                out += ["E"] * self.pick("e", st, inv.e_runs) if x == "E" else [x]
            s = tuple(out)
        s = tuple("i" * self.pick("i", st, inv.i_runs) if x.startswith("i") else x for x in s)
        return to_eva(s)


@dataclass
class Sample:
    """What one row measures: lines of written words, their pages, the layer and whether r and s are merged."""

    lines: list[list[str]]
    pages: list[str]
    layer: str
    rs: bool = False
    brown: bool = False


class Pairs:
    """The inner lines (edge words out) as codes of the written types, with the peel map and the edge classes of the layer."""

    def __init__(self, sample: Sample) -> None:
        inner, pages = link_bound.trimmed(sample.lines, sample.pages)
        self.inner, self.inner_pages = inner, pages
        types: dict[str, int] = {}
        page_codes: dict[str, int] = {}
        tokens, line, page = [], [], []
        for k, (ln, pg) in enumerate(zip(inner, pages)):
            for w in ln:
                tokens.append(types.setdefault(w, len(types)))
                line.append(k)
                page.append(page_codes.setdefault(pg, len(page_codes)))
        self.types = list(types)
        self.tokens = numpy.array(tokens, dtype=numpy.int64)
        self.line = numpy.array(line, dtype=numpy.int64)
        self.page = numpy.array(page, dtype=numpy.int64)
        self.same = self.line[1:] == self.line[:-1]
        peeled = [peel(parse(w), sample.layer) for w in self.types]
        if sample.rs:
            peeled = [rs_merged(p) for p in peeled]
        self.peeled_types = peeled
        codes: dict[Symbols, int] = {}
        self.peel_map = numpy.array([codes.setdefault(p, len(codes)) for p in peeled], dtype=numpy.int64)
        self.classes = list(codes)
        self.identity = numpy.arange(len(self.types), dtype=numpy.int64)
        by_edge: dict[tuple, dict[int, list[int]]] = {}
        for t, p in enumerate(peeled):
            by_edge.setdefault((p[0], p[-1]), {}).setdefault(int(self.peel_map[t]), []).append(t)
        self.edge_blocks = [[members for members in blocks.values()] for blocks in by_edge.values()]

    def permuted(self, rng: numpy.random.Generator, within: str = "line") -> numpy.ndarray:
        key = self.line if within == "line" else self.page
        return self.tokens[numpy.lexsort((rng.random(len(self.tokens)), key))]

    def mi(self, tokens: numpy.ndarray, mapping: numpy.ndarray, distinct: bool = False, by_page: bool = False) -> float:
        t = mapping[tokens]
        a, b = t[:-1][self.same], t[1:][self.same]
        p = self.page[:-1][self.same]
        if distinct:
            keep = a != b
            a, b, p = a[keep], b[keep], p[keep]
        n = len(a)
        if not n:
            return math.nan
        v = int(mapping.max()) + 1
        if not by_page:
            p = numpy.zeros_like(a)
        pair_keys, c = numpy.unique((p * v + a) * v + b, return_counts=True)
        left_keys, left_counts = numpy.unique(p * v + a, return_counts=True)
        right_keys, right_counts = numpy.unique(p * v + b, return_counts=True)
        per_page = numpy.bincount(p)
        pp = pair_keys // (v * v)
        lc = left_counts[numpy.searchsorted(left_keys, pair_keys // v)]
        rc = right_counts[numpy.searchsorted(right_keys, pp * v + pair_keys % v)]
        return float(numpy.sum(c / n * numpy.log2(c * per_page[pp] / (lc * rc))))

    def excess(self, mapping: numpy.ndarray, rng: numpy.random.Generator, draws: int, within: str = "line", **kwargs) -> tuple[float, float, float]:
        """(excess, null sd, z) of the MI under `mapping` against the permutation `within` line or page."""
        observed = self.mi(self.tokens, mapping, **kwargs)
        nulls = [self.mi(self.permuted(rng, within), mapping, **kwargs) for _ in range(draws)]
        sd = statistics.stdev(nulls)
        e = observed - statistics.fmean(nulls)
        return e, sd, e / sd if sd else math.nan

    def random_merge(self, rng: random.Random) -> numpy.ndarray:
        """Written types merged at random into blocks of the peel's sizes inside every edge class of the peel."""
        out = numpy.empty(len(self.types), dtype=numpy.int64)
        block = 0
        for blocks in self.edge_blocks:
            members = [t for b in blocks for t in b]
            rng.shuffle(members)
            sizes = [len(b) for b in blocks]
            rng.shuffle(sizes)
            at = 0
            for size in sizes:
                out[members[at : at + size]] = block
                block += 1
                at += size
        return out

    def jump(self, observed: float, rng: random.Random, np_rng: numpy.random.Generator, **kwargs) -> tuple[float, float, float]:
        merged = []
        for _ in range(PARTITIONS):
            merged.append(self.excess(self.random_merge(rng), np_rng, PARTITION_DRAWS, **kwargs)[0])
        sd = statistics.stdev(merged)
        j = observed - statistics.fmean(merged)
        return j, sd, j / sd if sd else math.nan


def measure(sample: Sample, rng: random.Random) -> dict[str, float]:
    """The one measure of every row (see the docstring): raw, peeled, jump against the random merges, the other nulls."""
    np_rng = numpy.random.default_rng(rng.randrange(2**63))
    pairs = Pairs(sample)
    by_page = sample.layer == "L7"
    raw = pairs.excess(pairs.identity, np_rng, DRAWS, by_page=by_page)
    wl = pairs.excess(pairs.peel_map, np_rng, DRAWS, by_page=by_page)
    distinct = pairs.excess(pairs.peel_map, np_rng, DRAWS, distinct=True, by_page=by_page)
    jump = pairs.jump(wl[0], rng, np_rng, by_page=by_page)
    jump_distinct = pairs.jump(distinct[0], rng, np_rng, distinct=True, by_page=by_page)
    page_null = pairs.excess(pairs.peel_map, np_rng, DRAWS, within="page", by_page=by_page)
    lookup = dict(zip(pairs.types, pairs.peeled_types))
    peeled_lines = [[lookup[w] for w in line] for line in pairs.inner]
    coded = link_bound.Coded(peeled_lines, pairs.inner_pages, edges=True)
    out = {
        "types raw": len(pairs.types),
        "types": len(pairs.classes),
        "wl raw": raw[0],
        "wl raw z": raw[2],
        "wl in": wl[0],
        "wl in z": wl[2],
        "gain": wl[0] - raw[0],
        "jump": jump[0],
        "jump sd": jump[1],
        "jump z": jump[2],
        "jump !=": jump_distinct[0],
        "jump != z": jump_distinct[2],
        "wl pg": page_null[0],
        "seam": coded.link(np_rng, DRAWS, null="seam")[0],
        "edge": coded.link(np_rng, DRAWS, left_map=coded.last, right_map=coded.first, size=coded.edge_size)[0],
        "brown": math.nan,
        "brown z": math.nan,
    }
    if sample.brown and sample.layer in BROWN_LAYERS:
        out["brown"], out["brown z"] = brown(peeled_lines, rng, np_rng)
    return out


def brown(lines: list[list[Symbols]], rng: random.Random, np_rng: numpy.random.Generator) -> tuple[float, float]:
    """Brown classes (17) fitted on the even blocks of BLOCK lines, the class link on the odd blocks against its in-line null."""
    blocks = [lines[i : i + BLOCK] for i in range(0, len(lines), BLOCK)]
    train = [ln for i, b in enumerate(blocks) if i % 2 == 0 for ln in b]
    test = [ln for i, b in enumerate(blocks) if i % 2 == 1 for ln in b]
    partition, _ = word_classes.exchange(train, rng)
    classes = [[partition.get(w, word_classes.fallback(w)) for w in ln] for ln in test]
    coded = link_bound.Coded(classes, ["p"] * len(classes))
    e, _, z = coded.link(np_rng, DRAWS)
    return e, z


def rule(layer: str, prediction: str, changes: str) -> control.Rule:
    return control.Rule(
        holds=HOLDS,
        checks=(
            control.Check("K machine", "machine", HOLDS, "at least 0.9"),
            control.Check("K above", "machine", "wl in z >= 3", "at least 0.9"),
            control.Check("K letters", "letters shuffled", HOLDS, "at most 0.1"),
            control.Check("K content", "e content", HOLDS, "at most 0.1"),
            control.Check("K Timm", "Timm", HOLDS, "at most 0.1"),
            control.Check("K null", "null words in line", HOLDS, "at most 0.1"),
        ),
        power=control.Power(effect="jump", sd="jump sd", reference="machine", share=0.5),
        show=("types", "wl raw", "wl in", "wl in z", "gain", "jump", "jump z", "jump != z", "wl pg", "seam", "edge", "brown", "brown z"),
        prediction=f"layer {layer}: {LAYER_TEXT[layer]}\n{prediction}",
        changes=changes,
    )


LAYER_TEXT = {
    "L1": "every run of i -> one i",
    "L2": "L1 + every run of e (e, ch = ee, eee, bench e) -> one mark",
    "L3": "L2 + bench / ch / written-out e merged (a high sign or S absorbs the marks touching it)",
    "L4": "L3 + k / t -> one gallows",
    "L5": "L4 + p / f -> one place",
    "L6": "L5 + the frames off, the core left",
    "L7": "the cores of L6, the link given the page (page colour off)",
    "D": "beside the chain: L1 + all e material dropped (the assignment's second variant)",
}
PREDICTION = """\
order of the layers (fixed): L1, L2, L3, L4, L5, L6, L7; D beside.
RemoteFox (26 Oct): "po sloupnutí vazba vyskočí": the link jumps after the peel (holds at some layer).
Fable (handover, section 9): the layer after which the link shows says where the content sits; would welcome it
  after L6 (core -> core), holding against "the same skeleton, another neighbour".
Mine (the agent's, before the run; the I208 numbers known: the written words already hold wl in z 3.4 / 8.9 / 4.3,
  mostly the seam): the checks pass for the machines of L1-L5 (the peel undoes exactly what the machine added); the
  hands: gain > 0 at every layer (fewer types), but jump z < 3 in at least two hands at L1-L5 ('no' or 'weak'): the
  e / i layer moves a few per cent of the type information (normed 0.04-0.14), too little to hide a link the random
  merge would not also uncover; L6 / L7 / D: undecided for me, a jump there more likely from the seam-free core
  vocabulary than from a clear-text link; brown under 0.03 bit beyond its null.
Decision (fixed before the run): a layer is the "first peeled layer" when its checks pass, the verdict word is
  'holds' in >= 2 hands, and in those hands also jump != z >= 3 and gain > 0; the earliest such layer of the chain
  (D reported apart). Then the 20 strongest pairs of its tokens (observed - expected count under the in-line null,
  50 draws, pairs seen >= 5 times) are printed per holding hand in the wheel's alphabet. No such layer: per layer
  'no' where the units say 'no' (power >= 0.8), 'under resolution' where they say 'weak' or the control failed."""


def hand_texts(setting: sources.Sources = sources.using()) -> tuple[dict[str, control.Written], list]:
    """The hands as lines of written words (first SIZE tokens), with pages and paragraphs, and their texts for the banner."""
    out, texts = {}, []
    for hand in HANDS:
        text = setting.pages(hands=hand, layers=("noise",))
        texts.append(text)
        lines, pages, paragraphs = [], [], []
        for page in text:
            for k, paragraph in enumerate(page.paragraphs):
                for line in paragraph:
                    lines.append([w.written for w in line])
                    pages.append(page.name)
                    paragraphs.append(f"{page.name}:{k}")
        out[f"hand {hand}"] = control.Written(f"hand {hand}", lines, pages, paragraphs).first(SIZE)
    return out, texts


def strength(lines: list[list[str]], pages: list[str], rng: random.Random) -> tuple[float, float]:
    """The normed I(count; page | rest) of e (key: the word without its e) and of i (key: the word without its i count)."""
    e_tokens, i_tokens = [], []
    for line, page in zip(lines, pages):
        for w in line:
            s = parse(w)
            n_e = sum(1 for x in s if x == "E") + 2 * sum(1 for x in s if x == "S")
            e_tokens.append(e_state.Token(page, tuple(x for x in s if x != "E"), min(n_e, CAP_E), False, (), 0, False))
            runs = [len(x) for x in s if x.startswith("i")]
            if len(runs) == 1:
                i_tokens.append(e_state.Token(page, one_i(s), min(runs[0], CAP_I), False, (), 0, False))
    return e_state.measure(e_tokens, rng)["normed"], e_state.measure(i_tokens, rng)["normed"]


def latin_letters(name: str) -> list[int]:
    words = plain_words(name, "latin", READ)
    raw = [c for c in "".join(words) if "a" <= c <= "z"]
    return [link_bound.LETTERS17.index(c) for c in "".join(link_bound.FOLD17.get(c, c) for c in raw)]


def encipher(letters: list[int], layout: list, pools: list, write) -> tuple[list[list[str]], list[str]]:
    """Every letter one word of its place (fixed state, I208 'A never row'), written by write(token, page)."""
    lines, pages = [], []
    for slot in layout:
        line = []
        for letter in letters[slot.at : slot.at + slot.length]:
            words, cumulative = pools[letter]
            token = words[bisect.bisect_right(cumulative, write.rng.random() * cumulative[-1])]
            line.append(write(token, slot.page))
        lines.append(line)
        pages.append(slot.page)
    return lines, pages


class Writer:
    """write(token, page): the machine's dressing, or the token as it is (base, e content)."""

    def __init__(self, rng: random.Random, machine: Machine | None = None) -> None:
        self.rng = rng
        self.machine = machine

    def __call__(self, token, page: str) -> str:
        if self.machine is None:
            return token if isinstance(token, str) else to_eva(() if token == EMPTY else token)
        return self.machine.dress(token, page)


def in_line(written: control.Written, rng: random.Random) -> list[list[str]]:
    return control.null_text(written, "words in line", rng).lines


def top_pairs(sample: Sample, rng: random.Random) -> list[tuple[Symbols, Symbols, int, float, float]]:
    """The pairs of peeled tokens with the largest observed - expected count (in-line permutation, PAIR_DRAWS), seen >= 5 times."""
    pairs = Pairs(sample)
    np_rng = numpy.random.default_rng(rng.randrange(2**63))

    def counts(tokens: numpy.ndarray) -> Counter:
        t = pairs.peel_map[tokens]
        return Counter(zip(t[:-1][pairs.same].tolist(), t[1:][pairs.same].tolist()))

    observed = counts(pairs.tokens)
    expected: Counter = Counter()
    for _ in range(PAIR_DRAWS):
        expected.update(counts(pairs.permuted(np_rng)))
    rows = [(a, b, c, expected[(a, b)] / PAIR_DRAWS) for (a, b), c in observed.items() if c >= 5]
    rows.sort(key=lambda r: r[2] - r[3], reverse=True)
    return [(pairs.classes[a], pairs.classes[b], c, e, c - e) for a, b, c, e in rows[:PAIRS]]


def wheel_alphabet(token: Symbols) -> str:
    """A peeled token in the wheel's letters: a marked sign as a bench e K e, S as e s e (s / r / d), K = k|t, P = p|f."""
    out = []
    for x in token:
        sign = x.rstrip("*")
        letter = {"K": "(k|t)", "P": "(p|f)", "S": "s"}.get(sign, sign)
        if x == "E":
            out.append("e")
        elif x.endswith("*") or x == "S":
            out.append(f"e{letter}e")
        else:
            out.append(letter)
    return "".join(out) if token != EMPTY else "∅"


def main(argv: list[str] | None = None) -> None:
    measure_all(sources.using(), parse_args(argv).stride)


def run(setting: sources.Sources) -> result.Result:
    """The battery: jump z per layer and hand; the registered decision (the earliest layer that peels) as the verdict."""
    runs, verdicts, peeled = measure_all(setting, 1)
    numbers = []
    for layer in LAYERS:
        for h in HANDS:
            numbers.append(result.Number(f"{layer} jump z {h}", result.row_value(runs[layer], f"hand {h}", "jump z"), "", f"z skoku vazby po sloupnutí {layer}, ruka {h}"))
    failed = [layer for layer, v in verdicts.items() if v.failed]
    word = "control failed" if len(failed) == len(LAYERS) else "holds" if peeled else "no" if all(sum(u.word == "no" for u in v.units) >= 2 for layer, v in verdicts.items() if layer not in failed) else "undecided"

    def zs(layer: str) -> str:
        return " / ".join(result.czech(result.row_value(runs[layer], f"hand {h}", "jump z")) for h in HANDS)

    return result.Result(
        name="peel_page_layer",
        title="Sloupnutí vrstvy stránky",
        question="Vrátí sloupnutí vrstvy, která se mění se stránkou (běhy `e`, počet `i`, podoby, rámy), vazbu mezi slovy, jakou má šifra s pevným stavem?",
        sentence="z skoku vazby po sloupnutí (ruce 1 / 2 / 3): " + "; ".join(f"{layer} {zs(layer)}" for layer in LAYERS) + f". Registrované rozhodnutí: první sloupnutá vrstva {peeled or 'žádná'}.",
        numbers=tuple(numbers),
        null=f"slova zamíchaná v řádku ({DRAWS} losů)",
        check=result.Check(len(failed) < len(LAYERS), f"latina šifrovaná s pevným stavem a oblečená vrstvou musí skok ukázat, zamíchaná písmena, obsah `e`, Timm a zamíchaná slova ne; kontrola neprošla u {', '.join(failed) or 'žádné'} z {len(LAYERS)} vrstev", tuple(result.Number(f"{layer} control", float(not verdicts[layer].failed), "", f"kontrola vrstvy {layer} prošla") for layer in LAYERS), bounds=tuple(found for layer, registered in runs.items() for found in result.control_bounds(registered, layer, grouped=True))),
        verdict=result.from_control(word),
        facts=("I226",),
        reads="zapsané EVA hlavní podoby slova, 10 000 tokenů na ruku, vrstva noise (profil abecedy se neuplatní); latina z box.sources.corpora",
        banner=sources.banner(*hand_texts(setting)[1]),
    )


def measure_all(setting: sources.Sources, stride: int) -> tuple[dict, dict, str]:
    word_classes.K = BROWN_K  # exchange() reads the module's K
    hands, texts = hand_texts(setting)
    hooked = {f"{name} rs_hook": hand for name, hand in hands.items()}
    shape = hands[SHAPE]
    inventory = Inventory.of([w for line in shape.lines for w in line])
    runs = {layer: control.Control(f"peel_page_layer {layer}", rule(layer, PREDICTION, CHANGES), measure, SEED + k, None, __file__, alphabet=setting.alphabet, streams="row") for k, layer in enumerate(LAYERS)}
    print(sources.banner(*texts))
    for run in runs.values():
        print(run.header())
    print(f"\ntokens per row {SIZE:,}; shape {SHAPE} ({len(shape.lines)} lines, {len(set(shape.pages))} pages); shares {SHARE}")
    print(f"hand 2 inventory: i runs {dict(inventory.i_runs)}; e runs {dict(inventory.e_runs)}; forms {dict(inventory.forms)}; k/t {dict(inventory.kt)}; p/f {dict(inventory.pf)}; e marks per gap {inventory.insert:.3f}; frame pairs {len(inventory.frames_any)} ({len(inventory.frames_plain)} without e)")

    latin = sources.corpora.texts("latin")[::stride]
    layout = control.lay_out(SIZE, shape)
    hand_vocabulary = Counter(w for line in shape.lines for w in line)
    per_layer = 4 * len(latin) + 1 + 3 * len(hands)
    progress = report.Progress(report.job_name(), total=len(LAYERS) * per_layer, part="layer", unit="row")
    calibration = []
    for k, (layer, run) in enumerate(runs.items(), 1):
        base_vocabulary = Counter(peel(parse(w), layer) for line in shape.lines for w in line)
        for t, text in enumerate(latin):
            rng = run.stream("text", text.name)
            letters = latin_letters(text.name)
            pools = link_bound.deal(base_vocabulary, link_bound.ROW_PLACES, "hand", rng)
            machine = Machine(layer, inventory, SHARE, rng)
            lines, pages = encipher(letters, layout, pools, Writer(rng, machine))
            run.candidate("machine", text.name, Sample(lines, pages, layer, brown=t < BROWN_TEXTS))
            if t < BROWN_TEXTS and layer in ("L1", "L2", "L3", "D"):
                calibration.append((layer, text.name, *strength(lines, pages, run.stream("calibration", text.name))))
            base_lines, _ = encipher(letters, layout, pools, Writer(rng))
            run.candidate("base", text.name, Sample(base_lines, pages, layer))
            shuffled = letters[:]
            rng.shuffle(shuffled)
            lines_s, _ = encipher(shuffled, layout, pools, Writer(rng, Machine(layer, inventory, SHARE, rng)))
            run.candidate("letters shuffled", text.name, Sample(lines_s, pages, layer))
            content = link_bound.deal(hand_vocabulary, link_bound.ROW_PLACES, "hand", rng)
            lines_c, _ = encipher(letters, layout, content, Writer(rng))
            run.candidate("e content", text.name, Sample(lines_c, pages, layer))
            written = control.Written("machine", lines, pages, pages)
            run.candidate("null words in line", text.name, Sample(in_line(written, rng), pages, layer))
            progress.advance(4, f"{layer} {text.name}", step=(k, len(LAYERS)))
        seed_words = [tuple(w) for line in shape.lines for w in line][:20]
        glyphs = Counter(c for line in shape.lines for w in line for c in w)
        timm = ["".join(w) for w in self_citation_text(seed_words, glyphs, SIZE, run.stream("timm"))]
        run.candidate("Timm", "self citation", Sample(link_bound.on_lines(timm, layout), [s.page for s in layout], layer))
        for name, hand in hands.items():
            run.candidate("null words in line", name, Sample(in_line(hand, run.stream("null words in line", name)), hand.pages, layer))
        for name, hand in hands.items():
            run.manuscript(name, Sample(hand.lines, hand.pages, layer, brown=True))
        for name, hand in hooked.items():
            run.manuscript(name, Sample(hand.lines, hand.pages, layer, rs=True, brown=True), verdict=False)
        progress.advance(1 + 3 * len(hands), f"{layer} hands", step=(k, len(LAYERS)))
        print(f"  {layer} done [{progress_time(run)}]", file=sys.stderr, flush=True)
    progress.finish()

    side = random.Random(streams.salted_seed(SEED - 1))
    print("\nLAYER STRENGTH of the machines against the hands (normed I(count; page | rest of the word), e_state_mark.measure; printed, not a check)")
    for name, hand in hands.items():
        e, i = strength(hand.lines, hand.pages, side)
        print(f"  {name:10} e {e:.3f}  i {i:.3f}")
    for layer in dict.fromkeys(c[0] for c in calibration):
        es = [c[2] for c in calibration if c[0] == layer]
        is_ = [c[3] for c in calibration if c[0] == layer]
        print(f"  machine {layer:3} e {statistics.median(es):.3f} [{min(es):.3f} {max(es):.3f}]  i {statistics.median(is_):.3f} [{min(is_):.3f} {max(is_):.3f}]")

    verdicts = {}
    for layer, run in runs.items():
        verdicts[layer] = run.verdict()
        print(run.report(verdicts[layer]))
    decision = decide(runs, verdicts, hands)
    print(decision)
    peeled = decision.split("first peeled layer: ", 1)[1].split("\n", 1)[0] if "first peeled layer: " in decision else ""
    return runs, verdicts, peeled


def decide(runs: dict, verdicts: dict, hands: dict) -> str:
    """The registered decision: the earliest layer of the chain that peels, then its pairs; else the word per layer."""
    out = ["", "=" * 110, "DECISION (fixed before the run)"]
    first = None
    for layer in LAYERS:
        v = verdicts[layer]
        rows = {r.name: r.values for r in runs[layer].rows if r.kind == "manuscript"}
        holding = [u.unit for u in v.units if u.word == "holds" and rows[u.unit]["jump != z"] >= 3 and rows[u.unit]["gain"] > 0]
        words = ", ".join(f"{u.unit} {u.word}" for u in v.units)
        if v.failed:
            said = f"control failed ({', '.join(v.failed)}): under resolution"
        elif len(holding) >= 2:
            said = f"PEELED in {', '.join(holding)}"
            if first is None and layer != "D":
                first = (layer, holding)
        elif sum(u.word == "no" for u in v.units) >= 2:
            said = "no (power >= 0.8)"
        else:
            said = "under resolution"
        out.append(f"  {layer:3} {LAYER_TEXT[layer]}: {words} -> {said}")
    if first is None:
        out.append("  no layer of the chain peels a link off")
        return "\n".join(out)

    layer, holding = first
    out.append(f"  first peeled layer: {layer}")
    rng = random.Random(streams.salted_seed(SEED + 99))
    for name in holding:
        hand = hands[name]
        out.append(f"  {name}: the {PAIRS} strongest pairs (observed, expected, excess) in the wheel's alphabet")
        for a, b, c, e, x in top_pairs(Sample(hand.lines, hand.pages, layer), rng):
            out.append(f"    {wheel_alphabet(a):>16} -> {wheel_alphabet(b):<16} {c:5d} {e:8.1f} {x:+8.1f}")
    return "\n".join(out)


def progress_time(run: control.Control) -> str:
    return f"{time.time() - run.started:.0f} s"


CHANGES = """\
first run. Before the registration: (1) the calibration of the shares on plants of L2 (2 Latin texts): normed e / i
of the machine 0.025 / 0.015-0.028 at share 0.3, 0.064-0.076 / 0.077-0.120 at 0.5, against the hands' 0.035 / 0.048 /
0.039 (e) and 0.030 / 0.128 / 0.083 (i) on these 10,000 tokens: e 0.4, i 0.5; form, k/t, p/f, frames and the
insertion rate of D have no strength in I219 / I220 and take 0.4 like e. (2) A timing probe printed the measure of
hand 2 at L3 (by mistake, after the prediction above was written): wl in z 12.4, gain +0.053, jump z 3.27, jump != z
3.57; and of one Latin machine at L3 / L6 / D (jump z 7.0 / 40.2 / 9.2). Nothing else of the manuscript seen.
30 Oct 2026 (battery, phase 3a): the hands from the battery's setting (transcription; the written EVA form, so the
alphabet profile does not reach it); every row, its null and the draws of every layer and Latin text (homophones,
machine, shuffle, Timm, the hands' in-line nulls) from their own stream (box.control streams="row"; before, one
stream per layer through the texts in their order)."""


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--stride", type=int, default=1, help="every k-th Latin text only (a quick probe; the numbers then differ)")
    return parser.parse_args(argv)


if __name__ == "__main__":
    main()
