"""
The centre of the wheel as an automaton over the four quarters of the row (RemoteFox, 22 Oct 2026): the state is the
quarter the scribe writes from (input, output or both: open). The row is the same in every quarter except place 9:
quarters 1 and 2 hold `f`, 3 and 4 hold `p`, so `f` / `p` in the text may be the visible half of the state (1-2 vs
3-4). Scope (RemoteFox, 22 Oct): only the pages f66r, f49v, f58r, f85r1, f85r2, each alone and the five together;
the rest of the manuscript is not measured. A page is one hand.

What the tests can see: all four read the WRITTEN text, so they see a quarter that drives the cipher OUTPUT (which
sign of place 9 is written, which items of rings 1, 3, 4 lend their units). A quarter that only selects where the
OPEN text enters the wheel shows in the text only through what the wheel writes there; if the output does not
depend on the quarter (one item per sign whatever the quarter), none of the tests can see it.

Test 1  f / p as the imprint of the half. Occurrences: every unit whose canon readings hold `f` or `p` (bare gallows,
        bench, begun bench), in text order. Pairs of consecutive occurrences: inside a line (in), across a line break
        or a paragraph on the same page (x). D_in = n(f->p in) - n(p->f in); back = share of p->f among the changes
        across lines minus the same share inside lines. Prediction of "the quarter walks the line" (gazes 1 -> 2 ->
        3 -> 4 -> 3): D_in > 0 and back > 0. Shares of `f` by place in the line and in the word, first lines of
        paragraphs apart from the other lines.
Test 2  A hidden Markov model with four states = the four quarters, emissions bound to the wheel: in state q a glyph g
        has probability lam W_q(g) + (1 - lam) B(g), W_q the glyphs of the signs of the row in quarter q and of the
        items of rings 1, 3, 4 on its rays (rings 3, 4 after a turn of the inner wheel), B the glyphs of the text;
        a unit with several canon readings takes its best reading in the state. A, pi, lam learned by EM (Baum-Welch).
        The axis of the transition: per unit (line = piece), per word (line = piece), per line (page = piece).
        Gain = bits per unit of the 4-state model over the 1-state model with the pooled wheel (same lam fitted);
        the statistic is the best gain over the turns (TURNS). Null: 19 shuffled wheels (solver_kolo.Wheel.shuffled:
        the items of rings 1, 3, 4 dealt among all arcs of their ring, so what a quarter holds of them is broken;
        the 17 places of the row permuted with one permutation for all four quarters, so the row of a quarter keeps
        its set of signs and the f / p halves stay; the pooled wheel is identical, only the split into quarters
        differs). A finding = the real wheel first of 20. The learned 4x4 matrix (word axis) against the graphs:
        hands (1->2,4; 2->4; 3->4,2; 4->3), gazes (1->2->3->4->3), rays (opposite) and arcs (neighbours) of the
        inscriptions (the inscription graph is complete: no prediction); m_G = share of the off-diagonal mass on
        the edges of G (uniform: |G| / 12).
Test 3  An inscription as the condition of the transition (Mealy): the letters of the inscription on an edge (table in
        "Přechodový graf středu", wheel alphabet by the canon, `ocfhor` with the bench of `f`) are the glyphs whose
        writing fires it. Weight of a glyph for the down move (1-2 -> 3-4): log of its share in the inscriptions of
        the edges 1->3, 1->4, 2->3, 2->4 over its share in the other eight edges; up likewise (3->1, 3->2, 4->1,
        4->2). Window = the units written between two consecutive occurrences of test 1 (in a line or across one line
        break). M = [down score of f->p windows - of f->f] + [up score of p->f windows - of p->p]. The real split
        {1,2 | 3,4} against the five other splits of the quarters into halves (rank of 6).
Test 4  The tall glyph as the imprint of the position (controller, from E5, P32, I96): the first gallows of a word as
        K (`k`, place 7), FP (`f`/`p`, place 9), T (`t`, place 11). MI(class; cell) with cell = (first line of
        paragraph or not) x (place of the word: 0, 1, 2, 3+, last); order along the row: consecutive gallows words in
        a line as 7/9/11, S = (up - down) / (up + down).
Nulls   label permutations, the text kept: seam = within (page, word length 1-3/4-5/6+ units, gallows at the word's
        start or not, class of the last unit of the word before: y, n, l, r/s, other, line start) - holds the seam
        and the length of the word; place = within (page, first line or not, place bin, last word or not, place in
        the word, bench or bare) - holds the place in the line and the page. Tests 1 and 3 use place (a change of
        f / p beyond what the place gives); test 4 uses seam for MI and both for S. A finding = p < 0.01 (DRAWS).
Control everything on the same pages first, the text of the page itself, labels rewritten (same length and shape):
        test 1 the gaze automaton (each line starts in 1, a word moves along 1->2->3->4->3 with ADVANCE), share
        FOREIGN labels at the page's own rate, SCRIBE flips, TRANSCRIPTION f/p confusions; test 2 the gaze automaton
        per word emitting from the real wheel at PLANT_TURN for a share F2 of the units, 4 % random units, r <-> s at
        25 %; test 3 a Mealy machine driven by the page's own units with the eight inscriptions (RATE per firing
        glyph), FOREIGN and SCRIBE as in test 1; test 4 the position imprint (first line FP, places 0-1 K, last T) on
        a share IMPRINT of the gallows words and, for S beyond the place, a state walking 7 -> 9 -> 11 along the
        line. Every plant also shuffled (labels or units dealt over the whole group): must not be found. REPS plants
        per group; a group whose plant is found in under 80 % of REPS is "indistinguishable" for that test, whatever
        its own number.
Reading the canon: canon_alphabet.unit_readings (f and p apart, k and t apart, benches e+X+e in every order, sh with
        s r d, a family one unit); rs_hook as a variant (tests 2 and 3 on the five pages together). Forms: the five
        stacks of metrics.STACKS but written for tests 1, 3, 4; clean for test 2.
What RemoteFox said vs what the agent added: RemoteFox said the state is the quarter, f/p marks the half, the hands,
gazes and inscriptions of the centre and that the five pages are the scope. The agent chose the emission model
(glyph mixture, best reading), the turn grid (TURNS), the window of test 3, the log-ratio weights, the cells of
test 4, the strata of the nulls and every rate of the plants.

Source of the text: default ZL; --reading remotefox puts RemoteFox's readings of the pages he has read from the scan
(page_readings.READ_BY_REMOTEFOX) in place of ZL (corpus.use_reading).
Randomness (page_seed): tests 1, 3, 4 and their controls draw from streams of their own per group (page, five) and
test; the HMM parts (hmm, ranks, inflow) run one group per job with a seed of their own.
Run from data/ (tests 1, 3, 4, minutes): PYTHONPATH=../scripts timeout -s KILL 1800 ~/voynich_venv/bin/python3 ../scripts/quarter_automaton.py > quarter_automaton_run.txt
Test 2 per group on the pool (about 10 to 35 min each): lamac_api.py try quarter_automaton.py --part hmm --group <f66r|f49v|f58r|f85r1|f85r2|five>;
the six outputs (data/try/) are appended to the run file under "Test 2".
"""

from __future__ import annotations

import sys
import math
import argparse
import random
import dataclasses
from pathlib import Path
from collections import Counter

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus  # noqa: E402
import metrics  # noqa: E402
import canon_alphabet as canon  # noqa: E402
import solver_kolo as sk  # noqa: E402
import page_seed  # noqa: E402

Unit = tuple[tuple[str, ...], ...]

PAGES = ("f66r", "f49v", "f58r", "f85r1", "f85r2")
FORMS = ("clean", "careful", "loose", "standing", "bucket")
SEED = 2210
DRAWS = 1000
P_FOUND = 0.01
REPS = 10
REPS_HMM = 3
POWER = 0.8
WHEELS = 19
TURNS = tuple(range(0, 68, 4))
PLANT_TURN = 8
ITERATIONS = 30
TOLERANCE = 0.01
DIRICHLET = 0.1
ADVANCE = 0.3
FOREIGN = 0.3
SCRIBE = 0.04
TRANSCRIPTION = 0.02
F2 = 0.5
RATE = 0.2
IMPRINT = 0.6
ALPHA = 0.01
RS_SWAP = 0.25

GAZE_NEXT = {0: 1, 1: 2, 2: 3, 3: 2}
INSCRIPTIONS = {
    (0, 1): "otodaram", (1, 0): "otodaram",
    (1, 2): "oparairdly", (2, 1): "oparairdly",
    (2, 3): "olkeedal", (3, 2): "olkeedal",
    (3, 0): "otardaly", (0, 3): "otardaly",
    (0, 2): "arkaldy", (1, 3): "aralarar", (2, 0): "okeely", (3, 1): "ocfhor okear",
}
GRAPHS = {
    "hands": {(0, 1), (0, 3), (1, 3), (2, 3), (2, 1), (3, 2)},
    "gazes": {(0, 1), (1, 2), (2, 3), (3, 2)},
    "rays": {(0, 2), (1, 3), (2, 0), (3, 1)},
    "arcs": {(0, 1), (1, 0), (1, 2), (2, 1), (2, 3), (3, 2), (3, 0), (0, 3)},
}
GALLOWS_CLASS = {"k": 0, "f": 1, "p": 1, "t": 2}
CLASS_PLACE = (7, 9, 11)

PREDICTION = """\
Prediction (written before any number):
  Test 1: the gaze automaton plant is found on the five pages together and on the longer pages (f58r, f85r1, f66r)
    only if they hold enough f/p pairs inside lines; most of the f/p stand in the first lines of paragraphs, so
    the other lines are expected indistinguishable. On the manuscript I expect D_in near the place null: the
    known pull of p/f to the first line and of t to the line's end is place, not state (I95, I96).
  Test 2: the plant is found on the five pages together, maybe on single pages at the word axis. The manuscript:
    the real wheel not first of 20 on any axis (the quarters of rings 1/3/4 are short lists of items, and I88-I89
    say the wheel's words are not the paragraphs' vocabulary).
  Test 3: the plant is found only on the five pages together if at all (the down and up glyph sets overlap almost
    wholly: o, d, l, y, k, ar, al); the manuscript indistinguishable.
  Test 4: the position imprint plant found by MI; on the manuscript MI above the seam null (first line -> p/f is
    E5/P32, t at the end is I96), S above the seam null but not above the place null.
"""


@dataclasses.dataclass
class Line:
    page: str
    hand: str
    par: int
    first: bool
    words: list[tuple[Unit, ...]]


def load(form: str, rs: bool = False, pages: tuple[str, ...] = PAGES) -> list[Line]:
    layers = metrics.STACKS[form]
    out = []
    for p, paragraph in enumerate(corpus.paragraph_tokens(pages=frozenset(pages))):
        for k, line in enumerate(paragraph):
            words = []
            for token in line:
                for glyphs in corpus.words_of(token, layers):
                    text = "".join(glyphs)
                    units = canon.unit_readings(text, rs_hook=rs)
                    if units:
                        words.append(tuple(tuple(tuple(r) for r in u) for u in units))
            if words:
                out.append(Line(line[0].page, line[0].hand, p, k == 0, words))
    return out


def groups(lines: list[Line]) -> dict[str, list[Line]]:
    out = {page: [ln for ln in lines if ln.page == page] for page in PAGES}
    out["five"] = lines
    return out


def glyphs_of(unit: Unit) -> set[str]:
    return {g for r in unit for g in r}


def place_bin(i: int, n: int) -> int:
    return min(i, 3)


def last_class(unit: Unit | None) -> str:
    if unit is None:
        return "start"
    g = unit[0][-1]
    if g.endswith("n"):
        return "n"
    if g in ("r", "s"):
        return "rs"
    return g if g in ("y", "l") else "other"


@dataclasses.dataclass
class Occ:
    line: int
    word: int
    unit: int
    label: int
    first: bool
    page: str
    place: tuple
    seam: tuple


def occurrences(lines: list[Line], letters: dict[str, int]) -> list[Occ]:
    """Every unit carrying one of `letters` (glyph -> label), in text order; a unit with both keeps the first."""
    out = []
    for li, ln in enumerate(lines):
        for wi, word in enumerate(ln.words):
            prev = ln.words[wi - 1][-1] if wi else None
            length = len(word)
            lbin = 0 if length <= 3 else 1 if length <= 5 else 2
            for ui, unit in enumerate(word):
                found = [letters[g] for r in unit for g in r if g in letters]
                if not found:
                    continue
                bench = len(unit[0]) > 1
                wpos = 0 if ui == 0 else 2 if ui == length - 1 else 1
                place = (ln.page, ln.first, place_bin(wi, len(ln.words)), wi == len(ln.words) - 1, wpos, bench)
                seam = (ln.page, lbin, ui == 0, last_class(prev))
                out.append(Occ(li, wi, ui, found[0], ln.first, ln.page, place, seam))
    return out


def strata(occs: list[Occ], key: str) -> list[np.ndarray]:
    g: dict = {}
    for i, o in enumerate(occs):
        g.setdefault(getattr(o, key), []).append(i)
    return [np.array(v) for v in g.values() if len(v) > 1]


def permuted(labels: np.ndarray, groups_: list[np.ndarray], rng: np.random.Generator) -> np.ndarray:
    out = labels.copy()
    for g in groups_:
        out[g] = labels[rng.permutation(g)]
    return out


def null_p(stat, labels: np.ndarray, groups_: list[np.ndarray], rng: np.random.Generator, draws: int = DRAWS) -> tuple[float, float, float]:
    """(observed, z, p) of a scalar statistic of the labels against label permutations within the groups."""
    obs = stat(labels)
    vals = np.array([stat(permuted(labels, groups_, rng)) for _ in range(draws)])
    sd = vals.std()
    z = (obs - vals.mean()) / sd if sd > 0 else 0.0
    p = (1 + np.sum(vals >= obs - 1e-12)) / (draws + 1)
    return obs, z, p


def pairs_of(lines: list[Line], occs: list[Occ]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Indices (a, b) of consecutive occurrences on one page and kind: 0 in a line, 1 across a line break, 2 across a paragraph."""
    a, b, kind = [], [], []
    for i in range(len(occs) - 1):
        o, n = occs[i], occs[i + 1]
        if o.page != n.page:
            continue
        lo, ln = lines[o.line], lines[n.line]
        k = 0 if o.line == n.line else 1 if lo.par == ln.par else 2
        a.append(i)
        b.append(i + 1)
        kind.append(k)
    return np.array(a, int), np.array(b, int), np.array(kind, int)


def fp_stats(a: np.ndarray, b: np.ndarray, kind: np.ndarray, mask: np.ndarray | None = None):
    """D_in and back as functions of a label array (0 = f, 1 = p)."""
    sel = np.ones(len(a), bool) if mask is None else mask
    inside, across = sel & (kind == 0), sel & (kind > 0)

    def d_in(lab: np.ndarray) -> float:
        la, lb = lab[a[inside]], lab[b[inside]]
        return float(np.sum((la == 0) & (lb == 1)) - np.sum((la == 1) & (lb == 0)))

    def back(lab: np.ndarray) -> float:
        def share(m):
            la, lb = lab[a[m]], lab[b[m]]
            fp, pf = np.sum((la == 0) & (lb == 1)), np.sum((la == 1) & (lb == 0))
            return pf / (fp + pf) if fp + pf else 0.5

        return float(share(across) - share(inside))

    return d_in, back


def gaze_labels(lines: list[Line], occs: list[Occ], rng: random.Random, base: float) -> np.ndarray:
    """Test 1 plant: the gaze automaton per line, a share FOREIGN at the page rate, SCRIBE flips, TRANSCRIPTION f/p swaps."""
    states: dict[int, list[int]] = {}
    for li, ln in enumerate(lines):
        s, walk = 0, []
        for _ in ln.words:
            walk.append(s)
            if rng.random() < ADVANCE:
                s = GAZE_NEXT[s]
        states[li] = walk
    out = []
    for o in occs:
        lab = 0 if states[o.line][o.word] < 2 else 1
        if rng.random() < FOREIGN:
            lab = int(rng.random() < base)
        if rng.random() < SCRIBE + TRANSCRIPTION:
            lab = 1 - lab
        out.append(lab)
    return np.array(out)


def test1(lines: list[Line], labels: np.ndarray | None, rng: np.random.Generator) -> dict:
    occs = occurrences(lines, {"f": 0, "p": 1})
    lab = np.array([o.label for o in occs]) if labels is None else labels
    a, b, kind = pairs_of(lines, occs)
    first = np.array([occs[i].first and occs[j].first for i, j in zip(a, b)], bool)
    out = {"n": len(occs), "f": int(np.sum(lab == 0)), "in": int(np.sum(kind == 0)), "x": int(np.sum(kind > 0))}
    groups_ = strata(occs, "place")
    for name, mask in (("all", None), ("first", first), ("other", ~first if len(first) else None)):
        d_in, back = fp_stats(a, b, kind, mask)
        out[name] = (null_p(d_in, lab, groups_, rng), null_p(back, lab, groups_, rng))
    out["occs"] = occs
    return out


def found1(r: dict) -> bool:
    return r["all"][0][2] < P_FOUND


def describe1(lines: list[Line]) -> list[str]:
    occs = occurrences(lines, {"f": 0, "p": 1})
    rows = []
    for first in (True, False):
        c = Counter((o.place[2], o.label) for o in occs if o.first == first)
        cells = []
        for pb in range(4):
            nf, n = c[pb, 0], c[pb, 0] + c[pb, 1]
            cells.append(f"{pb if pb < 3 else '3+'}: {nf}/{n}")
        rows.append(f"    f/(f+p) by place, {'first lines' if first else 'other lines'}: " + "  ".join(cells))
    c = Counter((o.place[4], o.label) for o in occs)
    rows.append("    f/(f+p) by place in word: " + "  ".join(f"{n}: {c[i, 0]}/{c[i, 0] + c[i, 1]}" for i, n in enumerate(("first", "inner", "last"))))
    a, b, kind = pairs_of(lines, occs)
    lab = np.array([o.label for o in occs])
    t = Counter((int(k), f"{'fp'[lab[i]]}{'fp'[lab[j]]}") for i, j, k in zip(a, b, kind))
    for k, name in enumerate(("in line", "line break", "paragraph")):
        rows.append(f"    pairs {name:11}: " + "  ".join(f"{x} {t[k, x]}" for x in ("ff", "fp", "pf", "pp")))
    return rows


def glyph_weights(down: bool, split: frozenset[int]) -> dict[str, float]:
    """Log ratio of a glyph's share in the inscriptions of the edges leaving the half (down: split -> rest; up: rest -> split) over the others."""
    on, off = Counter(), Counter()
    for (s, t), text in INSCRIPTIONS.items():
        hit = (s in split and t not in split) if down else (s not in split and t in split)
        bag = on if hit else off
        for word in text.split():
            for unit in canon.unit_readings(word):
                for r in unit:
                    for g in r:
                        bag[g] += 1 / len(unit)
    n_on, n_off = sum(on.values()), sum(off.values())
    return {g: math.log((on[g] / n_on + ALPHA) / (off[g] / n_off + ALPHA)) for g in set(on) | set(off)}


SPLITS = [frozenset(s) for s in ((0, 1), (2, 3), (0, 2), (1, 3), (0, 3), (1, 2))]


def unit_weight(unit: Unit, w: dict[str, float]) -> float:
    return sum(sum(w.get(g, 0.0) for g in r) / len(r) for r in unit) / len(unit)


def windows(lines: list[Line], occs: list[Occ], a: np.ndarray, b: np.ndarray, kind: np.ndarray) -> list[list[Unit]]:
    flat: dict[tuple[int, int, int], int] = {}
    seq: list[Unit] = []
    for li, ln in enumerate(lines):
        for wi, word in enumerate(ln.words):
            for ui, unit in enumerate(word):
                flat[li, wi, ui] = len(seq)
                seq.append(unit)
    out = []
    for i, j in zip(a, b):
        x, y = occs[i], occs[j]
        out.append(seq[flat[x.line, x.word, x.unit] + 1 : flat[y.line, y.word, y.unit]])
    return out


def mealy_stat(a, b, scores_down, scores_up):
    def stat(lab: np.ndarray) -> float:
        la, lb = lab[a], lab[b]
        total = 0.0
        for src, scores in ((0, scores_down), (1, scores_up)):
            change = (la == src) & (lb != src)
            stay = (la == src) & (lb == src)
            if change.any() and stay.any():
                total += scores[change].mean() - scores[stay].mean()
        return total

    return stat


def test3(lines: list[Line], labels: np.ndarray | None, rng: np.random.Generator, draws: int = DRAWS) -> dict:
    occs = occurrences(lines, {"f": 0, "p": 1})
    lab = np.array([o.label for o in occs]) if labels is None else labels
    a, b, kind = pairs_of(lines, occs)
    keep = kind < 2
    a, b, kind = a[keep], b[keep], kind[keep]
    wins = windows(lines, occs, a, b, kind)
    groups_ = strata(occs, "place")
    res = {"pairs": len(a)}
    split_stats = []
    for split in SPLITS:
        wd, wu = glyph_weights(True, split), glyph_weights(False, split)
        sd = np.array([np.mean([unit_weight(u, wd) for u in w]) if w else 0.0 for w in wins])
        su = np.array([np.mean([unit_weight(u, wu) for u in w]) if w else 0.0 for w in wins])
        split_stats.append(mealy_stat(a, b, sd, su))
    res["real"] = null_p(split_stats[0], lab, groups_, rng, draws) if len(a) else (0.0, 0.0, 1.0)
    vals = [s(lab) for s in split_stats]
    res["rank"] = 1 + sum(v > vals[0] for v in vals[1:])
    return res


def found3(r: dict) -> bool:
    return r["real"][2] < P_FOUND


def mealy_labels(lines: list[Line], occs: list[Occ], rng: random.Random, base: float) -> np.ndarray:
    """Test 3 plant: the state moves when a glyph of the inscription on an edge leaving it is written (RATE per glyph)."""
    edge_glyphs = {e: {g for w in t.split() for u in canon.unit_readings(w) for r in u for g in r} for e, t in INSCRIPTIONS.items()}
    at = {(o.line, o.word, o.unit): k for k, o in enumerate(occs)}
    out = np.zeros(len(occs), int)
    state, page = 0, None
    for li, ln in enumerate(lines):
        if ln.page != page:
            state, page = 0, ln.page
        for wi, word in enumerate(ln.words):
            for ui, unit in enumerate(word):
                if (li, wi, ui) in at:
                    lab = 0 if state < 2 else 1
                    if rng.random() < FOREIGN:
                        lab = int(rng.random() < base)
                    if rng.random() < SCRIBE + TRANSCRIPTION:
                        lab = 1 - lab
                    out[at[li, wi, ui]] = lab
                for g in unit[0]:
                    fired = [t for (s, t), gs in edge_glyphs.items() if s == state and g in gs and rng.random() < RATE]
                    if fired:
                        state = rng.choice(fired)
    return out


def test4(lines: list[Line], classes: np.ndarray | None, rng: np.random.Generator, draws: int = DRAWS) -> dict:
    occs = first_gallows(lines)
    cls = np.array([o.label for o in occs]) if classes is None else classes
    cells = [(o.first, o.place[2], o.place[3]) for o in occs]
    cell_ids = {c: i for i, c in enumerate(sorted(set(cells)))}
    ci = np.array([cell_ids[c] for c in cells])

    def mi(lab: np.ndarray) -> float:
        t = np.zeros((len(cell_ids), 3))
        np.add.at(t, (ci, lab), 1)
        n = t.sum()
        p = t / n
        px, py = p.sum(1, keepdims=True), p.sum(0, keepdims=True)
        nz = p > 0
        return float((p[nz] * np.log2(p[nz] / (px @ py)[nz])).sum())

    a, b, kind = pairs_of(lines, occs)
    inside = kind == 0
    a, b = a[inside], b[inside]
    val = np.array(CLASS_PLACE)

    def order(lab: np.ndarray) -> float:
        d = val[lab[b]] - val[lab[a]]
        up, down = np.sum(d > 0), np.sum(d < 0)
        return float((up - down) / (up + down)) if up + down else 0.0

    seam, place = strata(occs, "seam"), strata(occs, "place")
    return {"n": len(occs), "pairs": len(a), "counts": np.bincount(cls, minlength=3), "mi": null_p(mi, cls, seam, rng, draws), "s_seam": null_p(order, cls, seam, rng, draws), "s_place": null_p(order, cls, place, rng, draws)}


def first_gallows(lines: list[Line]) -> list[Occ]:
    """One occurrence per word: its first unit carrying k, t, f or p (class K, FP, T)."""
    out, seen = [], set()
    for o in occurrences(lines, GALLOWS_CLASS):
        if (o.line, o.word) not in seen:
            seen.add((o.line, o.word))
            out.append(o)
    return out


def imprint_classes(lines: list[Line], occs: list[Occ], rng: random.Random, walk: bool) -> np.ndarray:
    """Test 4 plants: position imprint (first line FP, places 0-1 K, last T) or a state walking 7 -> 9 -> 11 along the line."""
    own = [o.label for o in occs]
    out = []
    state: dict[int, list[int]] = {}
    if walk:
        for li, ln in enumerate(lines):
            s, seq = 0, []
            for _ in ln.words:
                seq.append(s)
                if rng.random() < ADVANCE:
                    s = min(s + 1, 2)
            state[li] = seq
    for o, c in zip(occs, own):
        if rng.random() < IMPRINT:
            if walk:
                c = state[o.line][o.word]
            elif o.first:
                c = 1
            elif o.place[3]:
                c = 2
            elif o.place[2] <= 1:
                c = 0
        if rng.random() < SCRIBE:
            c = rng.randrange(3)
        out.append(c)
    return np.array(out)


class Alphabet:
    def __init__(self) -> None:
        self.glyphs: dict[str, int] = {}
        self.units: dict[Unit, int] = {}

    def g(self, glyph: str) -> int:
        return self.glyphs.setdefault(glyph, len(self.glyphs))

    def u(self, unit: Unit) -> int:
        if unit not in self.units:
            for r in unit:
                for x in r:
                    self.g(x)
            self.units[unit] = len(self.units)
        return self.units[unit]


def item_counts(text: str, ab: Alphabet) -> Counter:
    c: Counter = Counter()
    for unit in canon.unit_readings(text):
        for r in unit:
            for x in r:
                c[ab.g(x)] += 1 / len(unit)
    return c


def quarter_of(angle: float, mids: np.ndarray) -> int:
    d = np.abs((mids - angle + 180) % 360 - 180)
    return int(np.argmin(d)) // sk.PLACES


def wheel_W(wheel: sk.Wheel, turn: int, ab: Alphabet) -> np.ndarray:
    """4 x glyphs: what each quarter holds (row signs, items of ring 1, items of rings 3 and 4 after the turn)."""
    mids = np.array(wheel.mids)
    counts = [Counter() for _ in range(4)]
    for s, sign in enumerate(wheel.row):
        if sign:
            counts[s // sk.PLACES][ab.g(sign)] += 1
    for ring, items in wheel.rings.items():
        shift = turn * sk.CLICK if ring in (3, 4) else 0.0
        for text, start, end in items:
            mid = (start + (end - start) % 360 / 2 + shift) % 360
            counts[quarter_of(mid, mids)].update(item_counts(text, ab))
    W = np.zeros((4, len(ab.glyphs)))
    for q in range(4):
        for g, v in counts[q].items():
            W[q, g] = v
    return W / W.sum(1, keepdims=True)


@dataclasses.dataclass
class Seq:
    unit_ids: np.ndarray
    starts: np.ndarray
    piece: np.ndarray
    time: np.ndarray
    N: int
    T: int
    units: int


def sequence(lines: list[Line], axis: str, ab: Alphabet) -> Seq:
    pieces: list[list[list[int]]] = []
    if axis == "line":
        page = None
        for ln in lines:
            if ln.page != page:
                pieces.append([])
                page = ln.page
            pieces[-1].append([ab.u(u) for w in ln.words for u in w])
    else:
        for ln in lines:
            if axis == "word":
                pieces.append([[ab.u(u) for u in w] for w in ln.words])
            else:
                pieces.append([[ab.u(u)] for w in ln.words for u in w])
    ids, starts, piece, time = [], [], [], []
    for p, steps in enumerate(pieces):
        for t, step in enumerate(steps):
            starts.append(len(ids))
            ids.extend(step)
            piece.append(p)
            time.append(t)
    return Seq(np.array(ids), np.array(starts), np.array(piece), np.array(time), len(pieces), max(len(s) for s in pieces), len(ids))


def readings_tensor(ab: Alphabet) -> tuple[np.ndarray, np.ndarray]:
    units = sorted(ab.units, key=ab.units.get)
    rmax = max(len(u) for u in units)
    R = np.zeros((len(units), rmax, len(ab.glyphs)))
    valid = np.zeros((len(units), rmax), bool)
    for i, unit in enumerate(units):
        for j, r in enumerate(unit):
            for x in r:
                R[i, j, ab.glyphs[x]] += 1
            valid[i, j] = True
    return R, valid


def fit_hmm(seq: Seq, W: np.ndarray, B: np.ndarray, R: np.ndarray, valid: np.ndarray, iterations: int = ITERATIONS) -> tuple[float, np.ndarray, float, np.ndarray, np.ndarray]:
    """Baum-Welch with emissions lam W_q + (1 - lam) B, the best reading per unit and state; returns (loglik nats, A, lam, pi, occupancy)."""
    K = W.shape[0]
    G = W.shape[1]
    B = B[:G]
    if K == 1:
        return fit_one(seq, W, B, R[:, :, :G], valid)
    A = np.full((K, K), 0.3 / max(K - 1, 1)) + np.eye(K) * (0.7 - 0.3 / max(K - 1, 1)) if K > 1 else np.ones((1, 1))
    pi = np.full(K, 1 / K)
    lam = 0.2
    R = R[:, :, :G]
    step_of = np.repeat(np.arange(len(seq.starts)), np.diff(np.append(seq.starts, len(seq.unit_ids))))
    ll = -np.inf
    for _ in range(iterations):
        logP = np.log(lam * W.T + (1 - lam) * B[:, None])
        Lr = np.einsum("urg,gk->urk", R, logP)
        Lr[~valid] = -np.inf
        best = Lr.argmax(1)
        L = Lr.max(1)
        Es = np.add.reduceat(L[seq.unit_ids], seq.starts, axis=0)
        Ep = np.zeros((seq.N, seq.T, K))
        M = np.zeros((seq.N, seq.T), bool)
        Ep[seq.piece, seq.time] = Es
        M[seq.piece, seq.time] = True
        shift = Ep.max(2, keepdims=True)
        e = np.exp(Ep - shift)
        alpha = np.zeros((seq.N, seq.T, K))
        c = np.ones((seq.N, seq.T))
        a0 = pi * e[:, 0]
        c[:, 0] = a0.sum(1)
        alpha[:, 0] = a0 / c[:, :1]
        for t in range(1, seq.T):
            a = (alpha[:, t - 1] @ A) * e[:, t]
            m = M[:, t]
            c[m, t] = a[m].sum(1)
            alpha[m, t] = a[m] / c[m, t, None]
            alpha[~m, t] = alpha[~m, t - 1]
        new_ll = float(np.log(c[M]).sum() + shift[..., 0][M].sum())
        beta = np.ones((seq.N, seq.T, K))
        for t in range(seq.T - 2, -1, -1):
            m = M[:, t + 1]
            beta[m, t] = ((e[m, t + 1] * beta[m, t + 1]) @ A.T) / c[m, t + 1, None]
            beta[~m, t] = beta[~m, t + 1]
        gamma = alpha * beta
        gamma /= gamma.sum(2, keepdims=True)
        xi = np.zeros((K, K))
        for t in range(1, seq.T):
            m = M[:, t]
            if m.any():
                xi += np.einsum("ni,ij,nj->ij", alpha[m, t - 1], A, e[m, t] * beta[m, t] / c[m, t, None])
        if K > 1:
            A = (xi + DIRICHLET) / (xi + DIRICHLET).sum(1, keepdims=True)
        pi = (gamma[:, 0].sum(0) + DIRICHLET) / (gamma[:, 0].sum() + K * DIRICHLET)
        g_steps = gamma[seq.piece, seq.time]
        Wu = np.zeros((R.shape[0], K))
        np.add.at(Wu, seq.unit_ids, g_steps[step_of])
        Gc = R[np.arange(R.shape[0])[:, None], best]
        C = np.einsum("uk,ukg->kg", Wu, Gc)
        rho = lam * W / (lam * W + (1 - lam) * B[None, :])
        lam = float(np.clip((C * rho).sum() / C.sum(), 1e-4, 0.999))
        if abs(new_ll - ll) < TOLERANCE:
            ll = new_ll
            break
        ll = new_ll
    occ = gamma[M].sum(0)
    return ll, A, lam, pi, occ / occ.sum()


def fit_one(seq: Seq, W: np.ndarray, B: np.ndarray, R: np.ndarray, valid: np.ndarray) -> tuple[float, np.ndarray, float, np.ndarray, np.ndarray]:
    """The 1-state reference: only lam, fitted to convergence (no transitions to walk)."""
    counts = np.bincount(seq.unit_ids, minlength=R.shape[0])
    lam, ll = 0.2, -np.inf
    for _ in range(500):
        logP = np.log(lam * W[0] + (1 - lam) * B)
        Lr = R @ logP
        Lr[~valid] = -np.inf
        best = Lr.argmax(1)
        ll = float(counts @ Lr.max(1))
        C = counts @ R[np.arange(R.shape[0]), best]
        rho = lam * W[0] / (lam * W[0] + (1 - lam) * B)
        new_lam = float(np.clip((C * rho).sum() / C.sum(), 1e-4, 0.999))
        if abs(new_lam - lam) < 1e-7:
            break
        lam = new_lam
    return ll, np.ones((1, 1)), lam, np.ones(1), np.ones(1)


def text_B(seq: Seq, ab: Alphabet, R: np.ndarray, valid: np.ndarray) -> np.ndarray:
    counts = np.zeros(len(ab.glyphs))
    first = R[:, 0, :]
    counts += np.bincount(seq.unit_ids, minlength=R.shape[0]) @ first
    counts += 1e-6
    return counts / counts.sum()


def hmm_wheel(lines: list[Line], wheel: sk.Wheel, axes: tuple[str, ...] = ("unit", "word", "line")) -> dict:
    """For each axis: best gain (bits per unit) over TURNS, its turn, the learned matrix and start distribution."""
    out = {}
    for axis in axes:
        ab = Alphabet()
        seq = sequence(lines, axis, ab)
        Ws = {t: wheel_W(wheel, t, ab) for t in TURNS}
        R, valid = readings_tensor(ab)
        B = text_B(seq, ab, R, valid)
        G = len(ab.glyphs)
        W_all = None
        best = (-np.inf, None, None, None, None, None)
        for t, W in Ws.items():
            W = np.pad(W, ((0, 0), (0, G - W.shape[1])))
            if W_all is None:
                pooled = W.sum(0, keepdims=True)
                W_all = pooled / pooled.sum()
                ll1, *_ = fit_hmm(seq, W_all, B, R, valid)
            ll4, A, lam, pi, occ = fit_hmm(seq, W, B, R, valid)
            gain = (ll4 - ll1) / math.log(2) / seq.units
            if gain > best[0]:
                best = (gain, t, A, pi, occ, worst_quarter(W, B))
        out[axis] = best
    return out


def graph_mass(A: np.ndarray) -> dict[str, float]:
    off = A.sum() - np.trace(A)
    return {name: sum(A[i, j] for i, j in edges) / off for name, edges in GRAPHS.items()}


def plant_units(lines: list[Line], wheel: sk.Wheel, rng: random.Random, shuffled: bool) -> list[Line]:
    """Test 2 plant: per line the gaze automaton per word; a share F2 of units rewritten from the quarter of the state."""
    ab = Alphabet()
    W = wheel_W(wheel, PLANT_TURN, ab)
    glyphs = sorted(ab.glyphs, key=ab.glyphs.get)
    out = []
    for ln in lines:
        s, words = 0, []
        for w in ln.words:
            new = []
            for u in w:
                if rng.random() < F2:
                    u = ((rng.choices(glyphs, weights=W[s])[0],),)
                if rng.random() < SCRIBE:
                    u = ((rng.choice(glyphs),),)
                if u[0] in (("r",), ("s",)) and rng.random() < RS_SWAP:
                    u = (("s",),) if u[0] == ("r",) else (("r",),)
                new.append(u)
            words.append(tuple(new))
            if rng.random() < ADVANCE:
                s = GAZE_NEXT[s]
        out.append(dataclasses.replace(ln, words=words))
    if shuffled:
        flat = [u for ln in out for w in ln.words for u in w]
        rng.shuffle(flat)
        it = iter(flat)
        out = [dataclasses.replace(ln, words=[tuple(next(it) for _ in w) for w in ln.words]) for ln in out]
    return out


def test2_job(label: str, lines: list[Line], seed: int, progress: sk.Progress | None = None) -> dict:
    """One text against the real wheel and WHEELS shuffled wheels: per axis the gain, rank and matrix masses."""
    wheel = sk.load_wheel()
    rng = np.random.default_rng(seed)
    real = hmm_wheel(lines, wheel)
    shuffled = []
    for k in range(WHEELS):
        if progress:
            progress.advance(1, k + 1, WHEELS, f"{label} wheel")
        shuffled.append(hmm_wheel(lines, wheel.shuffled(rng)))
    if progress:
        progress.advance(1, WHEELS, WHEELS, label)
    out = {"label": label}
    for axis in real:
        g, t, A, *_ = real[axis]
        others = [s[axis][0] for s in shuffled]
        out[axis] = {"gain": g, "turn": t, "rank": 1 + sum(o >= g for o in others), "median": float(np.median(others)), "mass": graph_mass(A), "A": A, "null_mass": {k: float(np.median([graph_mass(s[axis][2])[k] for s in shuffled])) for k in GRAPHS}}
    return out


def found2(r: dict, axis: str) -> bool:
    return r[axis]["rank"] == 1


def fmt_p(t: tuple) -> str:
    obs, z, p = t
    return f"{obs:+.3f} z {z:+.1f} p {p:.3f}"


def section_controls(texts: dict[str, list[Line]]) -> dict[str, dict[str, float]]:
    """Plants of tests 1, 3, 4 on every group: detection rate over REPS, false rate of the shuffled plant."""
    power: dict[str, dict[str, float]] = {}
    print("Controls on the pages themselves (plant found in k of REPS; shuffled plant found in k of REPS):")
    for name, lines in texts.items():
        rng, rng_np = page_seed.rng(SEED, name, "check plant"), page_seed.np_rng(SEED, name, "check null")
        occs = occurrences(lines, {"f": 0, "p": 1})
        base = np.mean([o.label for o in occs]) if occs else 0.75
        gocc = first_gallows(lines)
        hits = Counter()
        for _ in range(REPS):
            lab = gaze_labels(lines, occs, rng, base)
            hits["t1"] += found1(test1(lines, lab, rng_np))
            hits["t1s"] += found1(test1(lines, rng_np.permutation(lab), rng_np))
            lab = mealy_labels(lines, occs, rng, base)
            hits["t3"] += found3(test3(lines, lab, rng_np, 300))
            hits["t3s"] += found3(test3(lines, rng_np.permutation(lab), rng_np, 300))
            cl = imprint_classes(lines, gocc, rng, False)
            r = test4(lines, cl, rng_np, 300)
            hits["t4mi"] += r["mi"][2] < P_FOUND
            r = test4(lines, rng_np.permutation(cl), rng_np, 300)
            hits["t4mis"] += r["mi"][2] < P_FOUND
            cl = imprint_classes(lines, gocc, rng, True)
            r = test4(lines, cl, rng_np, 300)
            hits["t4s"] += r["s_place"][2] < P_FOUND
            r = test4(lines, rng_np.permutation(cl), rng_np, 300)
            hits["t4ss"] += r["s_place"][2] < P_FOUND
        words = sum(len(ln.words) for ln in lines)
        print(f"  {name:6} words {words:4} f/p {len(occs):3} gallows words {len(gocc):3}: t1 {hits['t1']}/{REPS} (shuffled {hits['t1s']})  t3 {hits['t3']}/{REPS} ({hits['t3s']})  t4 MI {hits['t4mi']}/{REPS} ({hits['t4mis']})  t4 S beyond place {hits['t4s']}/{REPS} ({hits['t4ss']})")
        power[name] = {k: hits[k] / REPS for k in ("t1", "t3", "t4mi", "t4s")}
    return power


def verdict(found: bool, power: float) -> str:
    if found:
        return "FOUND"
    return "not found" if power >= POWER else "indistinguishable"


def into_one(A: np.ndarray) -> float:
    """Share of the off-diagonal mass of A that goes into quarter 1 (hands: none; inscriptions: three ways)."""
    off = A.sum() - np.trace(A)
    return float(A[1:, 0].sum() / off)


def part_ranks(group: str) -> None:
    """
    The learned matrix of the real wheel against WHEELS shuffled wheels (manuscript only): the mass on the graph of
    the hands, and the mass going into quarter 1. Rank 1 = the real wheel highest of 20 (hands) / lowest (into 1).
    """
    texts = groups(load("clean"))
    lines = texts[group]
    wheel = sk.load_wheel()
    rng = np.random.default_rng(SEED + 100 + PAGES_AND_FIVE.index(group))
    progress = sk.Progress(name=f"try_quarter_automaton_ranks_{group}", stage="r")
    progress.expect(WHEELS + 1)
    real = hmm_wheel(lines, wheel)
    progress.advance(1, 0, WHEELS, "real wheel")
    shuffled = []
    for k in range(WHEELS):
        shuffled.append(hmm_wheel(lines, wheel.shuffled(rng)))
        progress.advance(1, k + 1, WHEELS, "shuffled wheels")
    progress.finish()
    print(f"Ranks of the learned matrix, group {group}: real wheel against {WHEELS} shuffled (hands: rank from the top; into 1: rank from the bottom; ties count against):")
    for axis in ("unit", "word", "line"):
        _, t, A, pi, *_ = real[axis]
        hands = graph_mass(A)["hands"]
        one = into_one(A)
        oh = [graph_mass(s[axis][2])["hands"] for s in shuffled]
        oo = [into_one(s[axis][2]) for s in shuffled]
        pis = [float(s[axis][3][0]) for s in shuffled]
        r_h = 1 + sum(o >= hands for o in oh)
        r_o = 1 + sum(o <= one for o in oo)
        r_pi = 1 + sum(p >= pi[0] for p in pis)
        print(f"  {axis:4} turn {t:2}: hands mass {hands:.3f} rank {r_h:2}/20 (shuffled {min(oh):.3f}..{np.median(oh):.3f}..{max(oh):.3f})   into 1 {one:.3f} rank {r_o:2}/20 (shuffled {min(oo):.3f}..{np.median(oo):.3f}..{max(oo):.3f})   pi(1) {pi[0]:.2f} rank {r_pi:2}/20 (shuffled median {np.median(pis):.2f})   pi " + " ".join(f"{x:.2f}" for x in pi))


def worst_quarter(W: np.ndarray, B: np.ndarray) -> int:
    """The quarter whose glyphs fit the text worst: most excess bits per glyph of B under 0.2 W_q + 0.8 B over B alone."""
    return int(np.argmax([-(B * np.log2(0.2 * W[q] + 0.8 * B)).sum() for q in range(W.shape[0])]))


def norm_into(A: np.ndarray, occ: np.ndarray, q: int) -> float:
    """Share of the off-diagonal flow occ_i A_ij that goes into quarter q, divided by the occupancy of q."""
    F = occ[:, None] * A
    off = F.sum() - np.trace(F)
    return float((F[:, q].sum() - F[q, q]) / off / max(occ[q], 1e-9))


def raw_into(A: np.ndarray, q: int) -> float:
    off = A.sum() - np.trace(A)
    return float((A[:, q].sum() - A[q, q]) / off)


HANDS_NEXT = {0: (1, 3), 1: (3,), 2: (3, 1), 3: (2,)}
STAY = 0.5
START_ONE = 0.85


def plant_automaton(lines: list[Line], wheel: sk.Wheel, rng: random.Random, with_one: bool) -> list[Line]:
    """
    Inflow control: a line starts in quarter 1 (START_ONE), a word stays (STAY) or moves; without 1 along the hands
    (1 -> 2, 4; 2 -> 4; 3 -> 4, 2; 4 -> 3: nothing returns to 1), with 1 to any other quarter. A share F2 of the
    units is written from the quarter of the state (real wheel, PLANT_TURN), SCRIBE random units, r <-> s at RS_SWAP.
    """
    ab = Alphabet()
    W = wheel_W(wheel, PLANT_TURN, ab)
    glyphs = sorted(ab.glyphs, key=ab.glyphs.get)
    out = []
    for ln in lines:
        s = 0 if rng.random() < START_ONE else rng.randrange(4)
        words = []
        for w in ln.words:
            new = []
            for u in w:
                if rng.random() < F2:
                    u = ((rng.choices(glyphs, weights=W[s])[0],),)
                if rng.random() < SCRIBE:
                    u = ((rng.choice(glyphs),),)
                if u[0] in (("r",), ("s",)) and rng.random() < RS_SWAP:
                    u = (("s",),) if u[0] == ("r",) else (("r",),)
                new.append(u)
            words.append(tuple(new))
            if rng.random() >= STAY:
                s = rng.choice(HANDS_NEXT[s] if not with_one else [x for x in range(4) if x != s])
        out.append(dataclasses.replace(ln, words=words))
    return out


def inflow_job(label: str, lines: list[Line], seed: int, progress: sk.Progress) -> dict:
    """Per axis: (a) normalised inflow into 1 of the real wheel, rank from the bottom of 20; (b) raw inflow into 1 against the shuffled wheels' inflow into their worst quarter."""
    wheel = sk.load_wheel()
    rng = np.random.default_rng(seed)
    real = hmm_wheel(lines, wheel)
    progress.advance(1, 0, WHEELS, f"{label} real")
    shuffled = []
    for k in range(WHEELS):
        shuffled.append(hmm_wheel(lines, wheel.shuffled(rng)))
        progress.advance(1, k + 1, WHEELS, f"{label} shuffled")
    out = {}
    for axis in ("unit", "word", "line"):
        _, t, A, pi, occ, worst = real[axis]
        a = norm_into(A, occ, 0)
        b = raw_into(A, 0)
        sa = [norm_into(x[axis][2], x[axis][4], 0) for x in shuffled]
        sb = [raw_into(x[axis][2], x[axis][5]) for x in shuffled]
        sbn = [norm_into(x[axis][2], x[axis][4], x[axis][5]) for x in shuffled]
        out[axis] = {"turn": t, "occ": occ, "worst": worst, "a": a, "rank_a": 1 + sum(v <= a for v in sa), "sa": sa, "b": b, "rank_b": 1 + sum(v <= b for v in sb), "sb": sb, "rank_bn": 1 + sum(v <= a for v in sbn), "sbn": sbn}
    return out


def part_inflow(group: str) -> None:
    """Inflow into quarter 1 freed of the quarter's content: controls (plants without and with returns to 1), then the manuscript."""
    rng = random.Random(SEED + 200 + PAGES_AND_FIVE.index(group))
    lines = groups(load("clean"))[group]
    wheel = sk.load_wheel()
    jobs = []
    for rep in range(REPS_HMM):
        jobs.append((f"plant without 1, {rep}", plant_automaton(lines, wheel, rng, False)))
        jobs.append((f"plant with 1, {rep}", plant_automaton(lines, wheel, rng, True)))
    jobs.append(("manuscript", lines))
    progress = sk.Progress(name=f"try_quarter_automaton_inflow_{group}", stage="i")
    progress.expect(len(jobs) * (WHEELS + 1))
    print(f"Inflow into quarter 1, group {group}: real wheel against {WHEELS} shuffled; rank from the bottom of 20 (1 = least inflow).")
    print("  (a) inflow share of the flow occ_i A_ij into 1 divided by the occupancy of 1, shuffled wheels the same into their quarter 1;")
    print("  (b) raw inflow share into 1 (rows of A) against the shuffled wheels' raw inflow into their worst-fitting quarter; (b') the same normalised as (a).")
    print("Prediction: the plant without returns to 1 ranks 1-3 in (a) and (b) at the word axis on f58r, f85r1, f66r and the five together;")
    print("  the plant with returns to 1 ranks in the middle; on f49v and f85r2 (104-138 words) the two may not separate.")
    for k, (label, text) in enumerate(jobs):
        r = inflow_job(label, text, SEED + 300 + k, progress)
        for axis in ("unit", "word", "line"):
            x = r[axis]
            print(f"  {label:18} {axis:4} turn {x['turn']:2} occ " + " ".join(f"{v:.2f}" for v in x["occ"]) + f" worst q{x['worst'] + 1}"
                  f"  (a) {x['a']:.3f} rank {x['rank_a']:2}/20 (shuffled median {np.median(x['sa']):.3f})"
                  f"  (b) {x['b']:.3f} rank {x['rank_b']:2}/20 (median {np.median(x['sb']):.3f})  (b') rank {x['rank_bn']:2}/20 (median {np.median(x['sbn']):.3f})", flush=True)
    progress.finish()


def header(texts: dict[str, list[Line]]) -> None:
    print(__doc__.split("\n\n")[0])
    print()
    print(PREDICTION)
    for name, lines in texts.items():
        hands = sorted({ln.hand for ln in lines})
        occs = occurrences(lines, {"f": 0, "p": 1})
        print(f"  {name:6} hand {','.join(hands):5} lines {len(lines):3} words {sum(len(ln.words) for ln in lines):4} f {sum(o.label == 0 for o in occs):3} p {sum(o.label == 1 for o in occs):3}")
    print()


def part_hmm(group: str) -> None:
    """Test 2 on one group: REPS_HMM plants and shuffled plants (control), then the manuscript (and rs_hook for five)."""
    rng = random.Random(SEED + PAGES_AND_FIVE.index(group))
    texts = groups(load("clean"))
    lines = texts[group]
    print(f"Test 2, group {group} (gain bits/unit of 4 quarters over the pooled wheel; rank of the real wheel of 20 per axis):")
    print("  Test 2" + PREDICTION.split("  Test 2")[1].split("  Test 3")[0].rstrip())
    jobs = []
    for rep in range(REPS_HMM):
        jobs.append((f"plant {rep}", plant_units(lines, sk.load_wheel(), rng, False)))
        jobs.append((f"shuffled {rep}", plant_units(lines, sk.load_wheel(), rng, True)))
    jobs.append(("manuscript", lines))
    if group == "five":
        jobs.append(("manuscript rs", groups(load("clean", rs=True))["five"]))
    progress = sk.Progress(name=f"try_quarter_automaton_{group}", stage="2")
    progress.expect(len(jobs) * (WHEELS + 1))
    results = {label: test2_job(label, text, SEED + k, progress) for k, (label, text) in enumerate(jobs)}
    progress.finish()
    power2 = {}
    for axis in ("unit", "word", "line"):
        hits = sum(found2(results[f"plant {k}"], axis) for k in range(REPS_HMM))
        false = sum(found2(results[f"shuffled {k}"], axis) for k in range(REPS_HMM))
        gazes = np.mean([results[f"plant {k}"][axis]["mass"]["gazes"] for k in range(REPS_HMM)])
        power2[axis] = hits / REPS_HMM
        print(f"  control {axis:4}: plant first {hits}/{REPS_HMM}, shuffled plant first {false}/{REPS_HMM}, plant gaze mass {gazes:.2f} (uniform 0.33)")
    for label in [j[0] for j in jobs if j[0].startswith("manuscript")]:
        r = results[label]
        for axis in ("unit", "word", "line"):
            x = r[axis]
            masses = "  ".join(f"{k} {x['mass'][k]:.2f} ({x['null_mass'][k]:.2f})" for k in GRAPHS)
            print(f"  {label:13} {axis:4}: gain {x['gain']:+.4f} turn {x['turn']:2} rank {x['rank']:2}/20 (shuffled median {x['median']:+.4f})  {masses}  -> {verdict(found2(r, axis), power2[axis])}")
        print(f"    word-axis A ({label}): " + " | ".join(" ".join(f"{v:.2f}" for v in row) for row in r["word"]["A"]))


def part_local() -> None:
    """Tests 1, 3, 4 with their controls on every group (minutes)."""
    texts = groups(load("clean"))
    header(texts)
    power = section_controls(texts)
    print()
    print("Manuscript, test 1 (f/p; D_in and back against the place null; first lines / other lines apart):")
    for name, lines in texts.items():
        r = test1(lines, None, page_seed.np_rng(SEED, name, "t1 null"))
        print(f"  {name:6} n {r['n']:3} f {r['f']:3} pairs in {r['in']:3} across {r['x']:3}  -> {verdict(found1(r), power[name]['t1'])}")
        for part in ("all", "first", "other"):
            d, bk = r[part]
            print(f"    {part:5} D_in {fmt_p(d)}   back {fmt_p(bk)}")
        for row in describe1(lines):
            print(row)
    print("  five pages, other forms (D_in all):")
    for form in FORMS[1:] + ("written",):
        r = test1(groups(load(form))["five"], None, page_seed.np_rng(SEED, "five", "t1 null", form))
        print(f"    {form:9} n {r['n']:3}  D_in {fmt_p(r['all'][0])}")
    print()

    print("Manuscript, test 3 (Mealy, inscriptions as conditions; M against the place null; rank of the real split of 6):")
    for name, lines in texts.items():
        r = test3(lines, None, page_seed.np_rng(SEED, name, "t3 null"))
        print(f"  {name:6} pairs {r['pairs']:3}  M {fmt_p(r['real'])}  rank {r['rank']}/6  -> {verdict(found3(r), power[name]['t3'])}")
    r = test3(groups(load("clean", rs=True))["five"], None, page_seed.np_rng(SEED, "five", "t3 null", "rs"))
    print(f"  five rs_hook   M {fmt_p(r['real'])}  rank {r['rank']}/6")
    for form in FORMS[1:] + ("written",):
        r = test3(groups(load(form))["five"], None, page_seed.np_rng(SEED, "five", "t3 null", form))
        print(f"  five {form:9} M {fmt_p(r['real'])}  rank {r['rank']}/6")
    print()

    print("Manuscript, test 4 (gallows K / FP / T: MI with the cell against the seam null; order S against the seam and place nulls):")
    for name, lines in texts.items():
        r = test4(lines, None, page_seed.np_rng(SEED, name, "t4 null"))
        k, fp, t = r["counts"]
        print(f"  {name:6} words {r['n']:3} K {k} FP {fp} T {t} pairs {r['pairs']:3}  MI {fmt_p(r['mi'])} -> {verdict(r['mi'][2] < P_FOUND, power[name]['t4mi'])}   S seam {fmt_p(r['s_seam'])}  S place {fmt_p(r['s_place'])} -> {verdict(r['s_place'][2] < P_FOUND, power[name]['t4s'])}")
    for form in FORMS[1:] + ("written",):
        r = test4(groups(load(form))["five"], None, page_seed.np_rng(SEED, "five", "t4 null", form))
        print(f"  five {form:9} MI {fmt_p(r['mi'])}  S seam {fmt_p(r['s_seam'])}  S place {fmt_p(r['s_place'])}")



PAGES_AND_FIVE = PAGES + ("five",)


def main() -> None:
    corpus.reading_from_argv()
    parser = argparse.ArgumentParser(description="The centre of the wheel as an automaton over the quarters.")
    parser.add_argument("--part", choices=("local", "hmm", "ranks", "inflow"), default="local")
    parser.add_argument("--group", choices=PAGES_AND_FIVE, default="five")
    args = parser.parse_args()
    if args.part == "hmm":
        part_hmm(args.group)
    elif args.part == "ranks":
        part_ranks(args.group)
    elif args.part == "inflow":
        part_inflow(args.group)
    else:
        part_local()


if __name__ == "__main__":
    main()
