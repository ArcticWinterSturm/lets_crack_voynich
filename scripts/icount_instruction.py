"""
Does the inside of the a family (the number of i, the ending n / r) carry an instruction for the wheel?

RemoteFox (26 Oct 2026, TODO P0): "the number of steps of the wheel, when you turn right / left, or which wheel you
read from"; "what follows i? ... it has to be measured per page". I225: after a run of i stands n (85.7 %) or r
(9.7 %), before it a (94.6 %); a + 1-3 i + n / r is one closed build with two knobs. Canon: the a family is ONE sign
of the wheel; here its inside is read as a possible instruction, on purpose.

Words    box.sources.pages(hands=h), hands 1, 2, 3: his reading where he read the page (f49v in hand 1), ZL elsewhere;
         paragraph text; words with ? out. A token is a word whose written EVA has a + i (1-3) + n / r (I225); the
         stem is the word with that run blanked (daiin -> d., qokair -> qok.). rs_hook (canon point 6): the ending r
         and s one class r|s, a + i + s words in (8 / 6 / 10 tokens in hands 1 / 2 / 3); rows beside.

Part 1, by the page (I220 already says the number of i goes by the page given the stem and the ending; not redone):
  E      does the ending go by the page given the stem and the number of i? e_state_mark.measure (I(value; page |
         key), key = (stem, number of i), value = n / r), null: pages permuted inside every key; controls
         e_state_mark.controls (the I220 machine on the manuscript: values dealt in every key, page plants 0.2 / 0.4,
         skeleton 0.4, 0 dealt; 4 % slips).
  K      together or apart: Pearson r over the pages of the page's shift in the number of i (residual inside (stem,
         ending)) and its shift in the ending (residual inside (stem, number of i)), centred in every hand, pages
         weighted by the smaller of their two token counts (the probe on the plants only: unweighted, the plant one
         knob 0.4 had z 2.1-3.1, weighted 2.8-4.5, the negatives under 1); pages with >= MIN_PAGE tokens. Null: the
         pages permuted among whole tokens inside every stem (a token keeps its own i and ending, so the coupling
         inside the unit (I225) stays, the page goes). Plants on the manuscript (pages permuted in the stem, then):
         "one knob s" (one rank per page for both), "two knobs s" (a rank each), "0 dealt"; 4 % slips.
  J      (descriptive, the null of the brief) I(i; ending | page) against the number of i permuted among the
         family's tokens of the same page (N1) and against pages permuted in the stem (N2). N1 keeps every page's
         distribution of i and of the ending, so it cannot see whether they move together over the pages (K does);
         J above N1 says only that i and the ending are tied inside the unit.

Part 2, on the wheel (box.wheel: rings with the measured angle of every unit, discs 12|34, a thread, words of 1-2
pieces of one line, fewest pieces only, as geo_readback / f76r_ruler_line place words; nothing new):
  anchor the word with its a-family unit put back to the wheel's form (any a i+ n -> aiin, a i+ r -> aiir: the
         wheel has the family with i only as aiin / aiir), so where it stands does not depend on the number of i;
         where that does not compose, the stem alone; else the token is out.
  next   the next word of the line (both inner: the token not first in its line, the next word not last).
  pair   of all placements of the anchor and of the next word, the one with the smallest step (box.wheel.step_between:
         |change of theta| + |change of the inner disc's turn|). Features: delta = the move between the middles of
         the two placements' arcs on the disc both use (the inner one first; neither shared: the smallest step's
         move in the inner disc's frame), in clicks of 360/68 = 5.29 degrees, taken mod 17 (the row of
         seventeen stands four times round, so a move of k places and of k + 17 read alike; the power probe on the
         plants with the smallest step's own move (edges of the arcs, items 2-4 clicks wide) gave the plant step z 1.4
         and on a clean step plant the true move in 48 of 496 pairs, before any manuscript number); ring =
         the rings of the next word's pieces in that pair.
  S_step I(number of i; delta), S_ring I(number of i; ring), plug-in bits; S_dir I(ending; delta 0 / 1-8 / 9-16 mod 17; null: the ending permuted in (page, stem, number of i, first unit of the next word)) printed
         beside (no plant for a direction: no verdict).
  Null   (seam-aware) the number of i permuted among the tokens with the same page, ending and first unit of the
         next word: the page's i (I220), the ending and the seam (I90 / I214) stay, only the tie of the count to
         where the next word stands goes; for S_step also the same stem (delta is measured from the anchor, which
         the stem sets, and the stem sets the count too: the probe without it gave the shuffled text z 2.4 on
         S_step). S_ring's stratum leaves the stem out (the ring is the next word's alone; words do not bind beyond
         the seam, I226; with the stem the ring plant had 64 movable tokens and z 2.5). NULL_DRAWS draws; z = (real
         - null mean) / null sd.
         The power probe (plants only) also showed that no stratum holding the seam lets the step plant through
         (z -0.6 to +0.4): in wave 2's machine the next word's first unit is the ring 4 glyph on its line, so a
         step instruction lives in the seam itself. S_step is kept as registered; its plant is expected to fail.

Part 3, control (box.control, registered before anything is measured): plants in the manuscript's shape (the hand's
pages, lines and words per line; Latin letters of geo_readback.PLANT_TEXT over the words, one letter a word), written
by wave 2's machine (geo_readback2.Wheel.written: thread, whole piece, geometry T34, the i count from the state, 1 +
beak mod 3, as wave 2's i:state), every page its own beak and origin (the wheel set per page), 4 % local slips and
F 0.1 foreign units (box.control.plant.scribe). The writer is a short loop over wave 2's cell writer because
geo_readback2.write has no hook for an instruction read off the word just written (and wave 2 is running: not
changed).
  plant step   the number of i k = 1 + beak mod 3 is the instruction: after a word with it the beak moves k places
               (ring 3 output); without it the beak stays.
  plant ring   the number of i says the next word's ring: odd -> ring 1, even -> ring 3; the beak one place a word.
  plant neg    i from the state as above (it varies and goes by the page), no instruction: the beak one place a
               word, the ring by the word's order in its line (wave 2's alternation).
  shuffled     the manuscript's words permuted inside every page.
Checks per measure: its own plant median z >= 3; plant neg and shuffled z >= 3 in at most 0.1 of their texts.

Part 4: tokens and placements printed in the wheel's letters (the a family one sign: d.aiin).

What is merged: nothing beyond the canon (box.sources readings, every alternative); i runs 1-3; the a family's form
put back to aiin / aiir only to place the anchor.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/icount_instruction.py > icount_instruction_run.txt
"""

from __future__ import annotations

import re
import sys
import math
import time
import random
import argparse
import itertools
import numpy as np
import e_state_mark as esm
from box.plaintext import latin17
from box.wheel import machine_spaces

from box import report
from box import control
from box import sources
from box import wheel
from collections import Counter
from dataclasses import dataclass
from box.control.plant import scribe

SEED = 2651
HANDS = ("1", "2", "3")
FAMILY = re.compile(r"a(i{1,3})([nr])")
FAMILY_RS = re.compile(r"a(i{1,3})([nrs])")
UNIT = re.compile(r"^a(i+)([nr])$")
WHEEL_FORM = {"n": "aiin", "r": "aiir"}
DISCS = "12|34"
CLICK = 360 / 68
CLIP = 17
QUARTER = 17
MOST = 2
NULL_DRAWS = 200
K_NULL_DRAWS = 500
REPLICATES = 4
MIN_PAGE = 5
SHARES = (0.2, 0.4)
SLIPS = 0.04
FOREIGN = 0.1
K_UNITS = {"hands 2+3": ("2", "3"), "hand 1": ("1",), "hand 2": ("2",), "hand 3": ("3",)}
SHOW2 = ("tokens", "placed", "movable", "real", "null mean", "sd", "excess", "z")
SHOW_K = ("pages", "r", "null mean", "sd", "excess", "z")

PREDICTION = """\
RemoteFox (26 Oct): the number of i = steps of the wheel or which wheel is read, n / r = right / left; per page.
Mine (the agent's, before any number of this script; seen only I220, I222, I225 and the counts of ain / aiin /
  aiiin / air / aiir per hand): E (ending by page | stem, i) under 3 in hand 1, holds in at least one of hands 2, 3
  (weakly held); K (together) |z| < 3 in hands 2+3 (two knobs, as e and i in I222); Part 2: S_ring and S_step under
  3 in every hand; the plant ring passes; the plant step fails (the power probe: a step instruction of wave 2's
  machine lives in the seam, which the null holds), so S_step is under resolution whatever the manuscript gives.
Rules (fixed before the run): every measure holds z >= 3 (K: |z| >= 3); checks above (Part 3); power 0.5 x the
  median excess of its own plant, at 0.8. A failed check: under resolution, no word. S_dir, J, rs_hook and all
  pairs (not only inner) are rows beside, no verdict."""


@dataclass(frozen=True)
class Token:
    """A word with a + i + n / r: where it stands, its stem, number of i, ending, and the readings of it and of the next word."""

    page: str
    line: tuple
    pos: int
    first_line: bool
    inner: bool
    stem: str
    count: int
    end: str
    word: tuple
    after: tuple | None


def tokens_of(text, rs_hook: bool = False) -> list[Token]:
    pattern = FAMILY_RS if rs_hook else FAMILY
    out = []
    for page in text:
        for p, paragraph in enumerate(page.paragraphs):
            for k, line in enumerate(paragraph):
                for n, w in enumerate(line):
                    m = pattern.search(w.written)
                    if "?" in w.written or m is None:
                        continue
                    nxt = line[n + 1] if n + 1 < len(line) and "?" not in line[n + 1].written else None
                    end = "r|s" if rs_hook and m.group(2) in "rs" else m.group(2)
                    stem = f"{w.written[: m.start()]}.{w.written[m.end():]}"
                    inner = 0 < n and n + 2 < len(line)
                    out.append(Token(page.name, (page.name, p, k), n, k == 0, inner, stem, len(m.group(1)), end, w.readings(), nxt.readings() if nxt else None))
    return out


def e_tokens(tokens: list[Token]) -> list[esm.Token]:
    return [esm.Token(t.page, (t.stem, t.count), 0 if t.end == "n" else 1, t.first_line, t.line, t.pos, t.inner) for t in tokens]


def e_rule() -> control.Rule:
    return control.Rule(
        holds="z >= 3",
        checks=(
            control.Check("K1", "page 0.2", "z >= 3"),
            control.Check("K1 0.4", "page 0.4", "z >= 3"),
            control.Check("K2", ("0 dealt", f"skeleton {esm.SKELETON_SHARE}"), "z >= 3", "at most 0.1"),
        ),
        power=control.Power(effect="excess", sd="sd", reference="page 0.2", share=0.5),
        show=esm.SHOW,
        prediction=f"(E) the ending n / r by the page | stem and number of i\n{PREDICTION}",
    )


@dataclass(frozen=True)
class Joint:
    """One hand's tokens as arrays for K and J: page, stem, number of i, ending (0 n, 1 r)."""

    page: np.ndarray
    stem: np.ndarray
    count: np.ndarray
    end: np.ndarray

    @classmethod
    def of(cls, tokens: list[Token]) -> Joint:
        return cls(*(codes([getattr(t, f) for t in tokens]) for f in ("page", "stem")), np.array([t.count for t in tokens]), np.array([0 if t.end == "n" else 1 for t in tokens]))

    def with_pages(self, page: np.ndarray) -> Joint:
        return Joint(page, self.stem, self.count, self.end)

    def with_values(self, count: np.ndarray, end: np.ndarray) -> Joint:
        return Joint(self.page, self.stem, count, end)


def codes(values: list) -> np.ndarray:
    index = {v: k for k, v in enumerate(dict.fromkeys(values))}
    return np.array([index[v] for v in values], dtype=np.int64)


def residuals(value: np.ndarray, key: np.ndarray) -> np.ndarray:
    """The value minus its key's mean, 0 (dropped) where the key has a single value."""
    key = codes(key.tolist())
    n = np.bincount(key)
    mean = np.bincount(key, weights=value) / n
    spread = np.bincount(key, weights=(value - mean[key]) ** 2)
    kept = spread[key] > 0
    return np.where(kept, value - mean[key], 0.0), kept


def shifts(joint: Joint) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    The pages' shifts of i | (stem, ending) and of the ending | (stem, i), over pages with >= MIN_PAGE tokens of both,
    centred with the weights: the smaller of the page's two token counts.
    """
    ri, ki = residuals(joint.count.astype(float), joint.stem * 2 + joint.end)
    re_, ke = residuals(joint.end.astype(float), joint.stem * 4 + joint.count)
    pages = joint.page.max() + 1
    ni, ne = np.bincount(joint.page[ki], minlength=pages), np.bincount(joint.page[ke], minlength=pages)
    si = np.bincount(joint.page[ki], weights=ri[ki], minlength=pages)
    se = np.bincount(joint.page[ke], weights=re_[ke], minlength=pages)
    ok = (ni >= MIN_PAGE) & (ne >= MIN_PAGE)
    x, y, w = si[ok] / ni[ok], se[ok] / ne[ok], np.minimum(ni[ok], ne[ok]).astype(float)
    if not len(x):
        return x, y, w
    return x - np.average(x, weights=w), y - np.average(y, weights=w), w


def pearson(blocks: list[tuple[np.ndarray, np.ndarray, np.ndarray]]) -> float:
    """Weighted Pearson r over the pages of all blocks (each block centred by itself)."""
    x, y, w = (np.concatenate([b[k] for b in blocks]) for k in range(3))
    if len(x) < 3:
        return math.nan
    sx, sy = math.sqrt(np.average(x * x, weights=w)), math.sqrt(np.average(y * y, weights=w))
    return float(np.average(x * y, weights=w) / (sx * sy)) if sx and sy else math.nan


def within(labels: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """An index that permutes the tokens among those with the same label: values[within(labels, rng)]."""
    out = np.empty(len(labels), dtype=np.int64)
    out[np.argsort(labels, kind="stable")] = np.lexsort((rng.random(len(labels)), labels))
    return out


def in_stem(joint: Joint, rng: np.random.Generator) -> Joint:
    """The pages permuted among whole tokens inside every stem."""
    return joint.with_pages(joint.page[within(joint.stem, rng)])


def measure_k(hands: list[Joint], rng: random.Random) -> dict:
    """K: r of the pages' i and ending shifts against pages permuted among whole tokens inside every stem."""
    real = pearson([shifts(j) for j in hands])
    nrng = np.random.default_rng(rng.randrange(2**32))
    nulls = [pearson([shifts(in_stem(j, nrng)) for j in hands]) for _ in range(K_NULL_DRAWS)]
    mean, sd = float(np.nanmean(nulls)), float(np.nanstd(nulls, ddof=1))
    return {"pages": sum(len(shifts(j)[0]) for j in hands), "r": real, "null mean": mean, "sd": sd, "excess": real - mean, "z": (real - mean) / sd if sd else math.nan}


def k_plant(joint: Joint, candidate: str, rng: random.Random) -> Joint:
    """Pages permuted in the stem, then one rank per page for both values (one knob) or one each (two knobs), then 4 % slips."""
    nrng = np.random.default_rng(rng.randrange(2**32))
    joint = in_stem(joint, nrng)
    count, end = joint.count.copy(), joint.end.copy()
    pairs: dict[int, list[tuple[int, int]]] = {}
    for s, c, e in zip(joint.stem.tolist(), count.tolist(), end.tolist()):
        pairs.setdefault(s, [])
        if (c, e) not in pairs[s]:
            pairs[s].append((c, e))
    if candidate != "0 dealt":
        kind, share = candidate.rsplit(" ", 1)
        pages = np.unique(joint.page)
        rank_i = {p: rng.random() for p in pages.tolist()}
        rank_e = rank_i if kind == "one knob" else {p: rng.random() for p in pages.tolist()}
        for k, (p, s) in enumerate(zip(joint.page.tolist(), joint.stem.tolist())):
            if rng.random() >= float(share):
                continue
            counts = sorted({c for c, _ in pairs[s]})
            ends = sorted({e for _, e in pairs[s]})
            want = (counts[min(int(rank_i[p] * len(counts)), len(counts) - 1)], ends[min(int(rank_e[p] * len(ends)), len(ends) - 1)])
            if want in pairs[s]:
                count[k], end[k] = want
            elif (want[0], end[k]) in pairs[s]:
                count[k] = want[0]
    for k, s in enumerate(joint.stem.tolist()):
        if rng.random() < SLIPS:
            count[k], end[k] = rng.choice(pairs[s])
    return joint.with_values(count, end)


K_CANDIDATES = ("0 dealt", *(f"one knob {s}" for s in SHARES), *(f"two knobs {s}" for s in SHARES))


def k_rule() -> control.Rule:
    return control.Rule(
        holds="|z| >= 3",
        checks=(
            control.Check("K1", "one knob 0.4", "|z| >= 3"),
            control.Check("K2", ("0 dealt", "two knobs 0.4"), "|z| >= 3", "at most 0.1"),
        ),
        power=control.Power(effect="excess", sd="sd", reference="one knob 0.4", share=0.5),
        show=SHOW_K,
        prediction=f"(K) the number of i and the ending move together over the pages\n{PREDICTION}",
    )


def plug_in_mi(x: np.ndarray, y: np.ndarray) -> float:
    """I(x; y) in bits from the counts."""
    if len(x) == 0:
        return math.nan
    nx, ny = x.max() + 1, y.max() + 1
    table = np.bincount(x * ny + y, minlength=nx * ny).reshape(nx, ny).astype(float)
    p = table / table.sum()
    px, py = p.sum(1, keepdims=True), p.sum(0, keepdims=True)
    nz = p > 0
    return float((p[nz] * np.log2(p[nz] / (px @ py)[nz])).sum())


def conditional_mi(x: np.ndarray, y: np.ndarray, z: np.ndarray) -> float:
    """I(x; y | z), the pages weighted by their tokens."""
    return float(sum((z == v).mean() * plug_in_mi(x[z == v], y[z == v]) for v in np.unique(z)))


def describe_j(name: str, joint: Joint, rng: random.Random) -> str:
    """J: I(i; ending | page) against N1 (i permuted inside the page) and N2 (pages permuted inside the stem)."""
    nrng = np.random.default_rng(rng.randrange(2**32))
    real = conditional_mi(joint.count, joint.end, joint.page)
    n1, n2 = [], []
    for _ in range(NULL_DRAWS):
        count = joint.count[within(joint.page, nrng)]
        n1.append(conditional_mi(count, joint.end, joint.page))
        moved = in_stem(joint, nrng)
        n2.append(conditional_mi(moved.count, moved.end, moved.page))
    pooled = plug_in_mi(joint.count, joint.end)
    z1 = (real - np.mean(n1)) / np.std(n1, ddof=1)
    z2 = (real - np.mean(n2)) / np.std(n2, ddof=1)
    return f"  {name:12} I(i; end | page) {real:.4f} bit (pooled I(i; end) {pooled:.4f}); N1 {np.mean(n1):.4f} +- {np.std(n1, ddof=1):.4f} z {z1:+.1f}; N2 {np.mean(n2):.4f} +- {np.std(n2, ddof=1):.4f} z {z2:+.1f}"


class Fit:
    """Words on the wheel f57v (box.wheel): placements of 1-2 pieces of one thread, fewest pieces only; pairs by the smallest step."""

    def __init__(self) -> None:
        self.state = wheel.Wheel(discs=DISCS)
        self.discs = len(self.state.groups)
        self.pieces = wheel.pieces(self.state, sides=(wheel.FRONT,))
        self._placed: dict[tuple, list] = {}
        self._pairs: dict[tuple, tuple | None] = {}

    def placed(self, readings: tuple) -> list:
        if readings not in self._placed:
            found = wheel.placements(readings, self.pieces, most=MOST)
            fewest = min((len(p.pieces) for p in found), default=0)
            self._placed[readings] = [p for p in found if len(p.pieces) == fewest]
        return self._placed[readings]

    def anchor(self, readings: tuple) -> tuple:
        """The anchor's readings: the a-family unit put back to the wheel's form; where that does not compose, the stem alone."""
        normal = tuple(dict.fromkeys(tuple(WHEEL_FORM[m.group(2)] if (m := UNIT.match(u)) else u for u in r) for r in readings))
        if self.placed(normal):
            return normal
        stem = tuple(dict.fromkeys(s for r in readings if (s := tuple(u for u in r if not UNIT.match(u)))))
        return stem if stem and self.placed(stem) else ()

    def pair(self, word: tuple, after: tuple) -> tuple | None:
        """(delta in clicks, rings of the next word, the two placements) of the smallest step, or None."""
        anchor = self.anchor(word)
        key = (anchor, after)
        if key not in self._pairs:
            first, second = self.placed(anchor) if anchor else [], self.placed(after)
            best = None
            for a, b in itertools.product(first, second):
                total, dtheta, turns = wheel.step_between(a, b, self.discs)
                if best is None or total < best[0]:
                    best = (total, centre_move(a, b, dtheta - (turns[1] if self.discs > 1 else 0.0)), a, b)
            if best is None:
                self._pairs[key] = None
            else:
                delta = int(max(-CLIP, min(CLIP, round(best[1] / CLICK))))
                rings = "+".join(str(r) for r in sorted({p.ring for p in best[3].pieces}))
                self._pairs[key] = (delta, rings, best[2], best[3])
        return self._pairs[key]


def centre_move(a, b, fallback: float) -> float:
    """
    The move between two placements from the middles of their arcs, on the inner disc when both use it, else on
    the outer one; neither shared: the smallest step's own move (fallback).
    """
    for disc in (1, 0):
        x, y = a.arc(disc), b.arc(disc)
        if x is not None and y is not None:
            return ((y[0] + y[1]) / 2 - (x[0] + x[1]) / 2 + 180) % 360 - 180
    return fallback


@dataclass(frozen=True)
class Placed:
    """Part 2's tokens with their features, as arrays: number of i, ending, delta, ring, stratum of the null."""

    total: int
    count: np.ndarray
    end: np.ndarray
    delta: np.ndarray
    ring: np.ndarray
    strata: np.ndarray
    strata_ring: np.ndarray
    strata_end: np.ndarray
    examples: tuple
    ring_names: tuple[str, ...] = ()


def first_unit(readings: tuple) -> str:
    return readings[0][0] if readings and readings[0] else ""


def placed(tokens: list[Token], fit: Fit, inner: bool = True, rs_hook: bool = False) -> Placed:
    rows = []
    for t in tokens:
        if t.after is None or (inner and not t.inner):
            continue
        found = fit.pair(t.word, t.after)
        if found is not None:
            rows.append((t, found))
    merge = (lambda u: "r|s" if u in ("r", "s") else u) if rs_hook else (lambda u: u)
    end_class = (lambda e: "r|s" if e in ("r", "s", "r|s") else e) if rs_hook else (lambda e: e)
    keys = [(t.page, t.stem, end_class(t.end), merge(first_unit(t.after))) for t, _ in rows]
    keys_ring = [(t.page, end_class(t.end), merge(first_unit(t.after))) for t, _ in rows]
    keys_end = [(t.page, t.stem, t.count, merge(first_unit(t.after))) for t, _ in rows]
    return Placed(
        total=sum(1 for t in tokens if t.after is not None and (t.inner or not inner)),
        count=np.array([t.count for t, _ in rows], dtype=np.int64),
        end=np.array([0 if t.end == "n" else 1 for t, _ in rows], dtype=np.int64),
        delta=np.array([f[0] % QUARTER for _, f in rows], dtype=np.int64),
        ring=codes([f[1] for _, f in rows]) if rows else np.zeros(0, dtype=np.int64),
        strata=groups(keys),
        strata_ring=groups(keys_ring),
        strata_end=groups(keys_end),
        examples=tuple(rows[:: max(1, len(rows) // 8)][:8]),
        ring_names=tuple(dict.fromkeys(f[1] for _, f in rows)),
    )


def groups(keys: list) -> np.ndarray:
    """The stratum of every token as a label."""
    return codes(keys) if keys else np.zeros(0, dtype=np.int64)


def movable(labels: np.ndarray) -> int:
    """Tokens in a stratum with more than one token (the others never move under the null)."""
    n = np.bincount(labels) if len(labels) else np.zeros(0, dtype=np.int64)
    return int(n[labels].__gt__(1).sum()) if len(labels) else 0


def permuted_mi(values: np.ndarray, feature: np.ndarray, strata: np.ndarray, rng: random.Random) -> dict:
    real = plug_in_mi(values, feature)
    nrng = np.random.default_rng(rng.randrange(2**32))
    nulls = []
    for _ in range(NULL_DRAWS):
        nulls.append(plug_in_mi(values[within(strata, nrng)], feature))
    mean, sd = float(np.mean(nulls)), float(np.std(nulls, ddof=1))
    return {"real": real, "null mean": mean, "sd": sd, "excess": real - mean, "z": (real - mean) / sd if sd else math.nan}


def head(data: Placed, values: np.ndarray, strata: np.ndarray) -> dict:
    return {"tokens": data.total, "placed": len(values), "movable": movable(strata)}


def measure_step(data: Placed, rng: random.Random) -> dict:
    """S_step: I(number of i; delta) against i permuted in (page, stem, ending, first unit of the next word)."""
    return head(data, data.count, data.strata) | permuted_mi(data.count, data.delta, data.strata, rng)


def measure_ring(data: Placed, rng: random.Random) -> dict:
    """S_ring: I(number of i; rings of the next word) against i permuted in (page, ending, first unit of the next word)."""
    return head(data, data.count, data.strata_ring) | permuted_mi(data.count, data.ring, data.strata_ring, rng)


def measure_dir(data: Placed, rng: random.Random) -> dict:
    """S_dir: I(ending; delta 0 / 1-8 / 9-16) against the ending permuted in (page, stem, number of i, first unit of the next word)."""
    return head(data, data.end, data.strata_end) | permuted_mi(data.end, (data.delta > QUARTER // 2).astype(np.int64) + (data.delta > 0), data.strata_end, rng)


def two_rule(name: str, plant: str, what: str) -> control.Rule:
    return control.Rule(
        holds="z >= 3",
        checks=(
            control.Check("K1", plant, "z >= 3"),
            control.Check("K2", ("plant neg", "shuffled"), "z >= 3", "at most 0.1"),
        ),
        power=control.Power(effect="excess", sd="sd", reference=plant, share=0.5),
        show=SHOW2,
        prediction=f"({name}) {what}\n{PREDICTION}",
    )


class Shim:
    """What control.plant.scribe takes from a Book, in the wheel's letters: the hand's units by frequency, a start unit for the third slip."""

    def __init__(self, tokens: list[tuple[str, ...]]) -> None:
        counts = Counter(u for w in tokens for u in w)
        self.units = [u for u, _ in counts.most_common()]
        self.weights = [c for _, c in counts.most_common()]
        self.seam = self

    def draw_overall(self, rng: random.Random) -> tuple[str, ...]:
        return (rng.choices(self.units, self.weights)[0],)


BATCHES = {ring: machine_spaces.Batch(unit="verbose", shape="thread", piece="whole", step="none", geometry="T34", output=f"r{ring}", ivalue="state") for ring in (1, 3)}


def family_count(piece: tuple[str, ...]) -> int:
    return next((len(m.group(1)) for u in piece if (m := UNIT.match(u))), 0)


def write_plant(layout: list[tuple[str, list[int]]], kind: str, letters: list[int], shim: Shim, rng: random.Random) -> list[tuple[str, list[list[tuple[str, ...]]]]]:
    """
    Wave 2's machine (verbose, thread, whole, T34, i from the state) over the hand's layout, one Latin letter a
    word; the beak and the origin drawn per page. kind: step (i = places the beak moves after the word), ring
    (i odd -> the next word from ring 1, even -> ring 3), neg (no instruction). Local slips and foreign units after.
    """
    cells = machine_spaces.real_wheel()
    spec = control.PlantSpec(phi=0.0, errors=SLIPS, foreign=FOREIGN)
    out, at = [], 0
    for page, lengths in layout:
        sigma, origin, ring = rng.randrange(machine_spaces.NPOS), rng.randrange(machine_spaces.NPLACE), 3
        lines = []
        for length in lengths:
            line = []
            for n in range(length):
                if kind == "neg":
                    ring = 1 if n % 2 else 3
                place = (origin + letters[at % len(letters)]) % machine_spaces.NPLACE
                at += 1
                piece, _ = cells.written(BATCHES[ring], ring, sigma, (place - sigma) % machine_spaces.NPLACE)
                k = family_count(piece)
                line.append(scribe((), piece, shim, spec, rng))
                if kind == "step":
                    sigma = (sigma + k) % machine_spaces.NPOS
                else:
                    sigma = (sigma + 1) % machine_spaces.NPOS
                    if kind == "ring" and k:
                        ring = 1 if k % 2 else 3
            lines.append(line)
        out.append((page, lines))
    return out


def plant_tokens(pages: list[tuple[str, list[list[tuple[str, ...]]]]]) -> list[Token]:
    out = []
    for page, lines in pages:
        for k, line in enumerate(lines):
            for n, word in enumerate(line):
                count = family_count(word)
                if not count or count > 3:
                    continue
                end = next(UNIT.match(u).group(2) for u in word if UNIT.match(u))
                stem = "".join("." if UNIT.match(u) else u for u in word)
                after = (line[n + 1],) if n + 1 < len(line) else None
                out.append(Token(page, (page, 0, k), n, k == 0, 0 < n and n + 2 < len(line), stem, count, end, (word,), after))
    return out


def layout_of(text) -> list[tuple[str, list[int]]]:
    return [(page.name, [len(line) for paragraph in page.paragraphs for line in paragraph]) for page in text]


def shuffled(text, rng: random.Random) -> list[Token]:
    """The manuscript's words permuted inside every page (lines and their lengths kept), as tokens."""
    out = []
    for page in text:
        lines = [line for paragraph in page.paragraphs for line in paragraph]
        words = [w for line in lines for w in line]
        rng.shuffle(words)
        at = 0
        for k, line in enumerate(lines):
            row = words[at : at + len(line)]
            at += len(line)
            for n, w in enumerate(row):
                m = FAMILY.search(w.written)
                if "?" in w.written or m is None:
                    continue
                nxt = row[n + 1] if n + 1 < len(row) and "?" not in row[n + 1].written else None
                stem = f"{w.written[: m.start()]}.{w.written[m.end():]}"
                out.append(Token(page.name, (page.name, 0, k), n, k == 0, 0 < n and n + 2 < len(row), stem, len(m.group(1)), m.group(2), w.readings(), nxt.readings() if nxt else None))
    return out


def render(readings: tuple) -> str:
    return ".".join(readings[0]) if readings else "-"


def examples(name: str, data: Placed) -> list[str]:
    out = [f"  {name}: number of i x rings of the next word (placed tokens)"]
    rings = Counter()
    table: dict[int, Counter] = {}
    for c, r in zip(data.count.tolist(), data.ring.tolist()):
        table.setdefault(c, Counter())[r] += 1
        rings[r] += 1
    top = [r for r, _ in rings.most_common(6)]
    out.append("    i   " + "  ".join(f"{'r' + data.ring_names[r]:>8}" for r in top))
    for c in sorted(table):
        out.append(f"    {c}   " + "  ".join(f"{table[c][r]:>8}" for r in top))
    for t, (delta, ring, a, b) in data.examples:
        out.append(f"    {render(t.word):24} -> {render(t.after):18} delta {delta:+3d} clicks, next rings {ring}; anchor {a.describe()}; next {b.describe()}")
    return out


def ring_names(tokens_by_hand: dict[str, list[Token]], fit: Fit) -> str:
    seen = Counter()
    for tokens in tokens_by_hand.values():
        for t in tokens:
            if t.after is not None and t.inner and (f := fit.pair(t.word, t.after)) is not None:
                seen[f[1]] += 1
    return "  ".join(f"{r} {n}" for r, n in seen.most_common(10))


def probe() -> None:
    """The power probe before the run: plants and the shuffled text of hand 2 only, one text each, no manuscript number."""
    started = time.time()
    text = sources.pages(hands="2")
    fit = Fit()
    letters = latin17.LatinModel.letters_of(latin17.PLANT_TEXT, 40_000, skip=2000)
    shim = Shim([w.readings()[0] for w in text.words() if w.readings()])
    rng = random.Random(SEED + 999)
    rows = {kind: placed(plant_tokens(write_plant(layout_of(text), kind, letters, shim, rng)), fit) for kind in ("step", "ring", "neg")}
    rows["shuffled"] = placed(shuffled(text, rng), fit)
    for name, data in rows.items():
        cells = []
        for label, fn in (("step", measure_step), ("ring", measure_ring), ("dir", measure_dir)):
            m = fn(data, rng)
            cells.append(f"{label} z {m['z']:+.1f} (excess {m['excess']:.4f})")
        print(f"  {name:9} tokens {data.total} placed {len(data.count)} movable step / ring {movable(data.strata)} / {movable(data.strata_ring)}  " + "  ".join(cells) + f"  [{time.time() - started:.0f} s]", flush=True)


def main() -> None:
    args = parse_args()
    if args.probe:
        probe()
        return
    started = time.time()
    progress = report.Progress(report.job_name(), total=3 + 3 * 4 * REPLICATES + 3, part="icount")
    texts = {h: sources.pages(hands=h) for h in HANDS}
    tokens = {h: tokens_of(t) for h, t in texts.items()}
    tokens_rs = {h: tokens_of(t, rs_hook=True) for h, t in texts.items()}

    runs = {
        "E": control.Control("icount_instruction E", e_rule(), esm.measure, SEED, None, __file__),
        "K": control.Control("icount_instruction K", k_rule(), measure_k, SEED + 1, None, __file__),
        "step": control.Control("icount_instruction step", two_rule("S_step", "plant step", "I(number of i; delta to the next word)"), measure_step, SEED + 2, None, __file__),
        "ring": control.Control("icount_instruction ring", two_rule("S_ring", "plant ring", "I(number of i; rings of the next word)"), measure_ring, SEED + 3, None, __file__),
    }
    print(runs["E"].header(sources.banner(*texts.values())))
    for key in ("K", "step", "ring"):
        print("\n" + runs[key].header())
    sys.stdout.flush()

    print("\n" + "=" * 110 + "\nTHE TOKENS (descriptive, no null): a + i + n / r")
    for h in HANDS:
        c = Counter((t.count, t.end) for t in tokens[h])
        print(f"  hand {h}: {len(tokens[h])} tokens on {len({t.page for t in tokens[h]})} pages; " + "  ".join(f"a{'i' * i}{e} {c[(i, e)]}" for i, e in sorted(c)) + f"; with a next word {sum(t.after is not None for t in tokens[h])}, inner {sum(t.after is not None and t.inner for t in tokens[h])}")

    print("\n" + "=" * 110 + "\nPART 1")
    for h in HANDS:
        runs["E"].manuscript(f"hand {h}", e_tokens(tokens[h]))
        runs["E"].manuscript(f"hand {h} rs_hook", e_tokens(tokens_rs[h]), verdict=False)
    joint = {h: Joint.of(tokens[h]) for h in HANDS}
    joint_rs = {h: Joint.of(tokens_rs[h]) for h in HANDS}
    for unit, members in K_UNITS.items():
        runs["K"].manuscript(unit, [joint[h] for h in members])
        runs["K"].manuscript(f"{unit} rs_hook", [joint_rs[h] for h in members], verdict=False)
    progress.advance(1, "part 1 manuscript")
    for h in HANDS:
        for k in range(REPLICATES):
            esm.controls(runs["E"], e_tokens(tokens[h]), f"hand {h} #{k}")
    for unit, members in K_UNITS.items():
        for k in range(REPLICATES):
            for candidate in K_CANDIDATES:
                runs["K"].candidate(candidate, f"{unit} #{k}", [k_plant(joint[h], candidate, runs["K"].rng) for h in members])
    progress.advance(1, "part 1 controls")
    print(f"  part 1 [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)

    print("J (descriptive, no verdict): within-page tie of i and the ending; N1 = i permuted inside the page, N2 = pages permuted inside the stem")
    jrng = random.Random(SEED + 9)
    for h in HANDS:
        print(describe_j(f"hand {h}", joint[h], jrng))

    print("\n" + "=" * 110 + "\nPART 2, 3: the wheel (box.wheel, discs 12|34, thread, <= 2 pieces of one line, fewest pieces)")
    fit = Fit()
    data = {h: placed(tokens[h], fit) for h in HANDS}
    progress.advance(1, "part 2 manuscript placed")
    print(f"  rings of the next word (inner pairs, all hands): {ring_names(tokens, fit)}  [{time.time() - started:.0f} s]")
    for h in HANDS:
        for key in ("step", "ring"):
            runs[key].manuscript(f"hand {h}", data[h])
            runs[key].manuscript(f"hand {h} all pairs", placed(tokens[h], fit, inner=False), verdict=False)
            runs[key].manuscript(f"hand {h} rs_hook", placed(tokens_rs[h], fit, rs_hook=True), verdict=False)
        runs["ring"].manuscript(f"hand {h} S_dir (ending; sign)", data[h], measure=measure_dir, verdict=False)
        runs["ring"].manuscript(f"hand {h} S_dir rs_hook", placed(tokens_rs[h], fit, rs_hook=True), measure=measure_dir, verdict=False)

    letters = latin17.LatinModel.letters_of(latin17.PLANT_TEXT, 40_000, skip=2000)
    for h in HANDS:
        shim = Shim([w.readings()[0] for w in texts[h].words() if w.readings()])
        layout = layout_of(texts[h])
        for k in range(REPLICATES):
            for kind in ("step", "ring", "neg"):
                prng = random.Random(SEED * 10 + 100 * int(h) + 10 * k + ("step", "ring", "neg").index(kind))
                start = prng.randrange(len(letters))
                ptokens = plant_tokens(write_plant(layout, kind, letters[start:] + letters[:start], shim, prng))
                pdata = placed(ptokens, fit)
                for key in ("step", "ring"):
                    runs[key].candidate(f"plant {kind}", f"hand {h} #{k}", pdata)
                progress.advance(1, f"plant {kind} hand {h} #{k}")
            sdata = placed(shuffled(texts[h], random.Random(SEED + 500 + 10 * int(h) + k)), fit)
            for key in ("step", "ring"):
                runs[key].candidate("shuffled", f"hand {h} #{k}", sdata)
            progress.advance(1, f"shuffled hand {h} #{k}")
        print(f"  plants hand {h} [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)

    verdicts = {}
    for key, run in runs.items():
        verdicts[key] = run.verdict()
        print(run.report(verdicts[key]))
    progress.advance(1, "report")

    print("\n" + "=" * 110 + "\nPART 4: tokens on the wheel, in the wheel's letters (the a family one sign)")
    for h in HANDS:
        for line in examples(f"hand {h}", data[h]):
            print(line)
    pdemo = placed(plant_tokens(write_plant(layout_of(texts["2"]), "ring", letters, Shim([w.readings()[0] for w in texts["2"].words() if w.readings()]), random.Random(SEED + 77))), fit)
    for line in examples("plant ring (hand 2's layout)", pdemo):
        print(line)

    print("\n" + "=" * 110 + "\nDECISION (the rules of the headers)")
    for key, v in verdicts.items():
        words = "  ".join(f"{u.unit}: {u.word}" for u in v.units)
        print(f"  {key}: {'under resolution (checks failed: ' + ', '.join(v.failed) + ')' if v.failed else v.word}  {words}")
    print(f"  [{time.time() - started:.0f} s]")
    progress.finish()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--probe", action="store_true", help="the power probe: plants and the shuffled text of hand 2, no manuscript number, no registration")
    return parser.parse_args()


if __name__ == "__main__":
    main()
