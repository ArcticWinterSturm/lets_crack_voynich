"""
The motion of the wheel between words, learned, not prescribed (RemoteFox 21-22 Oct 2026: describe what is in the
text as constraints and let the setting fall out; the seam is the imprint of the mechanism). solver_kolo.py variant B
fixed the motion to "k places a word" and found k 34 (= the same place on the row of seventeen) on the real and on the
shuffled wheels alike; here the motion is the unknown and the output is the table of it.

Question  How does the position on the wheel move from one word to the next? (M1) one learned distribution of the
          shift, the same after every word; (M2) a learned distribution of the shift for every last unit of the word
          before (RemoteFox: the turn by the last letter of the word before). Which shifts dominate, and does the
          last unit choose them?
Model     the HMM of solver_kolo.py (state: a position on ring 2, 68 = place x quarter, or --states 17 = the place;
          emission B bound to the wheel: the row and ring 1, heads F the first unit of the front frame and S the extra
          sign; imported, not copied). Transition from word i to word i + 1: s -> s + d with weight w_u(d), or a jump to
          a learned pi with weight eps_u; u is the row of the motion table: M1 one row "word", M2 one row per last unit
          of word i (canon_alphabet.unit_readings of the whole word, the a family one unit, a bench all its readings as
          one unit; units written fewer than MIN_UNIT times share the row "other"); both have a row "line" for the
          step from the state before the first word to the first word.
Why this  the shift is circulant (the same at every position): turning a wheel by d clicks is the same act wherever it
support   stands; a motion that depends on where the wheel stands is "go to X", and that is the jump to pi. A free 68 x 68
          matrix would be 4 556 numbers on ~11 000 transitions seen only through the posterior, and the four quarters of
          the row are copies, so most of it would not be identifiable. Regularization: a Dirichlet of PRIOR a shift; in
          M2 every unit's row is pulled toward the pooled motion by SHRINK pseudo-words, so a rare unit says what the
          pooled table says unless its words say otherwise. EM from 17 starts peaked on every place shift and RESTARTS
          random tables, WARMUP passes each, the best likelihood refitted (from random starts alone EM sticks: the
          check of 22 Oct found step 1 with 0.16 of the walk and the real wheel below shuffled ones). --support m keeps
          the m strongest shifts of a row after the warm-up (off by default: it locks a wrong start in).
Readout   the table of motion: per row the shift folded to the place (d mod 17, the row cannot tell the quarters apart;
          with 68 states the quarter split of the top shift, which only ring 1 can tell), the share of standing
          (d = 0 mod 17), of the jump; for M2 per last unit.
Measure   bits per word; gain = bits of the free model (every word a jump, solver_kolo's) - bits of the motion model.
Nulls     solver_kolo's: (d) 19 shuffled wheels (the 17 places permuted alike in every quarter, rings 1, 3, 4 dealt),
          (b) the seam held, (c) the place in the line held, (a) words dealt in the line. A standing wheel is the same
          on a shuffled wheel (a permutation of places keeps "the same place"), so standing can never beat (d). For M2
          null (b) keeps the pair "last unit -> next first unit" exactly: what the seam table alone carries is the same
          on (b), only the accumulation of shifts along the line is broken; so M2's verdict rests on the shuffled wheels
          and (b) says only whether more than the pair is there.
Control   (check) the lines of the manuscript, the first unit of a share F of the words (0.3, 0.5) rewritten by the sign
          of the row at the position of the machine, with slips of the scribe (shift - 1 or + 1, SLIP each; a word left
          out, OMIT; a wrong unit, COPY); the line starts at PLANT_START for START_SHARE of the lines. Mechanisms: step
          (k = 1 a word), table (the shift a random function of the last unit of the word before), stand (k = 0).
          M1 and M2 must read the planted motion off their table, the real wheel must beat the shuffled ones (not
          possible for stand, see Nulls). The prediction is printed before any number.
Merged    nothing beyond the canon (solver_kolo: k and t apart, p and f apart, the a family one unit, q kept).
Reading   only in the alphabet of the wheel, solver_kolo.manuscript over canon_alphabet.unit_readings.

Source of the text: default ZL; --reading remotefox puts RemoteFox's readings of the pages he has read from the scan
(page_readings.READ_BY_REMOTEFOX) in place of ZL (corpus.use_reading).
Run from data/:
  check:  PYTHONPATH=../scripts python ../scripts/solver_kolo_motion.py check --variant M2 --mechanism table --f 0.5 --texts plant wheel0-18 seam0-2 place0-2
          python ../scripts/solver_kolo_motion.py check-summary try/try_solver-kolo-motion_*.txt > solver_kolo_motion_check_run.txt
  pool:   python ../scripts/solver_kolo_motion.py jobs > solverkolo_motion_jobs.txt
          python ../scripts/solver_kolo_motion.py run --variant M2 --form clean --hands 2 --texts manuscript wheel0-18 --job solvermotion_M2_clean_h2_0
          python ../scripts/solver_kolo_motion.py summary > solver_kolo_motion_run.txt
"""

from __future__ import annotations

import re
import sys
import json
import math
import time
import argparse
import functools
from pathlib import Path
from dataclasses import dataclass

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import canon_alphabet as canon  # noqa: E402
import corpus  # noqa: E402
import solver_kolo as sk  # noqa: E402

LINE = "<line>"
WORD = "<word>"
GLYPH = "<glyph>"
OTHER = "<other>"
MIN_UNIT = 60
PRIOR = 0.5
SHRINK = 30.0
SUPPORT = 0
PEAK = 0.6
RESTARTS = 3
UNIT_RESTARTS = 1
UNIT_WARMUP = 4
UNIT_ITERATIONS = 50
WARMUP = 6
ITERATIONS = 40
TOLERANCE = 1e-5
CHECK_SEED = 2210
PREDICTION = """\
Prediction (written before any number, 22 Oct 2026):
  control: M1 puts the top place shift on the planted one (step 1, stand 0) at F 0.5 and F 0.3; for the table plant M1
    shows a mixture and M2 puts the top place shift of most of the frequent last units (y l aiin ar al r ain) on the
    planted shift at F 0.5, fewer at F 0.3. The real wheel beats all 19 shuffled wheels for step and table; for stand
    it cannot (the same place stays the same place on a shuffled wheel), there the gain stands but the wheels tie.
  manuscript: B saw standing (k 34) on every wheel; M1 will put most of its walking mass on place shift 0 on the real
    and the shuffled wheels alike. A mechanism by the last unit shows as M2 rows that disagree with the pooled row
    and a real wheel above the shuffled ones; if M2 only spreads the pooled table, the last unit does not steer it."""

VARIANTS = ("M1", "M2", "M3a", "M3b")


@functools.lru_cache(maxsize=None)
def last_unit(written: str, merge_pf: bool = False) -> sk.Key:
    """The last unit of the whole word in the alphabet of the wheel (all its readings)."""
    return canon.unit_readings(written, merge_pf=merge_pf)[-1]


def label(key: sk.Key) -> str:
    return "/".join(sorted({"".join(r) for r in key}))


def motion_rows(pieces: list[sk.Piece], variant: str, merge_pf: bool = False) -> list[str]:
    """The rows of the motion table: line, then word (M1) or the frequent last units by count and other (M2)."""
    if variant == "M1":
        return [LINE, WORD]
    counts: dict[str, int] = {}
    for p in pieces:
        for w in p.words[:-1]:
            name = label(last_unit(w.written, merge_pf))
            counts[name] = counts.get(name, 0) + 1
    frequent = sorted((n for n, c in counts.items() if c >= MIN_UNIT), key=lambda n: (-counts[n], n))
    return [LINE, *frequent, OTHER]


def covariates(pieces: list[sk.Piece], rows: list[str], width: int, merge_pf: bool = False) -> np.ndarray:
    """(pieces, width - 1): the row of the table that moves position t to t + 1 (0 = line where no word moves it)."""
    index = {name: i for i, name in enumerate(rows)}
    out = np.zeros((len(pieces), width - 1), dtype=np.int64)
    for i, p in enumerate(pieces):
        for j, w in enumerate(p.words[:-1]):
            if WORD in index:
                out[i, j + 1] = index[WORD]
            else:
                out[i, j + 1] = index.get(label(last_unit(w.written, merge_pf)), index[OTHER])
    return out


@dataclass
class Motion:
    rows: list[str]
    w: np.ndarray
    eps: np.ndarray
    shrunk: np.ndarray
    mask: np.ndarray | None = None

    def prune(self, support: int) -> None:
        """Keep the `support` strongest shifts of every row (after the warm-up; the walk then refits on them)."""
        if support <= 0:
            return
        keep = np.argsort(-self.w, axis=1)[:, :support]
        self.mask = np.zeros_like(self.w, dtype=bool)
        np.put_along_axis(self.mask, keep, True, axis=1)
        self.w[~self.mask] = 0.0


def start_motion(rows: list[str], states: int, rng: np.random.Generator, peak: int | None = None) -> Motion:
    """A random table, or with peak d every row PEAK on the place shift d and the rest spread (a start per d)."""
    if peak is None:
        w = rng.dirichlet(np.ones(states), size=len(rows)) * 0.75
    else:
        w = np.full((len(rows), states), (0.85 - PEAK) / states)
        w[:, peak] += PEAK
        return Motion(rows, w, np.full(len(rows), 0.15), np.array([name not in (LINE, WORD, GLYPH) for name in rows]))
    shrunk = np.array([name not in (LINE, WORD, GLYPH) for name in rows])
    return Motion(rows, w, np.full(len(rows), 0.25), shrunk)


def forward_backward(enc: sk.Encoded, spec: sk.Spec, P: sk.Params, motion: Motion, E: dict, cov: np.ndarray) -> dict:
    """
    One E-step: the transition of a piece at t is the circular convolution with the row cov[t] of the motion table plus
    the jump; as in solver_kolo.forward_backward (FFT along the states, scaled alpha and beta), one config.
    """
    S = spec.states
    N, T = enc.obs[spec.heads[0]].shape
    emit = sk.emitter(enc, spec, E)
    K = np.fft.rfft(motion.w, axis=1)
    pi = P.pi[0]
    alpha = np.empty((T, N, S))
    scale = np.ones((T, N))
    a = P.pi0[0][None, :] * emit(0)[0]
    c = a.sum(1)
    alpha[0] = a / c[:, None]
    scale[0] = c
    for t in range(T - 1):
        u = cov[:, t]
        pred = np.maximum(np.fft.irfft(np.fft.rfft(alpha[t], axis=1) * K[u], n=S, axis=1), 0.0) + motion.eps[u][:, None] * pi[None, :]
        new = pred * emit(t + 1)[0]
        c = new.sum(1)
        alpha[t + 1] = new / c[:, None]
        scale[t + 1] = c
    U = len(motion.rows)
    corr = np.zeros((U, S // 2 + 1), dtype=complex)
    jumped = np.zeros((U, S))
    beta = np.ones((N, S))
    for t in range(T - 2, -1, -1):
        u = cov[:, t]
        eb = emit(t + 1)[0] * beta / scale[t + 1][:, None]
        F_eb = np.fft.rfft(eb, axis=1)
        v = enc.valid[:, t]
        if v.any():
            np.add.at(corr, u[v], np.conj(np.fft.rfft(alpha[t][v], axis=1)) * F_eb[v])
            np.add.at(jumped, u[v], eb[v])
        back = np.maximum(np.fft.irfft(F_eb * np.conj(K[u]), n=S, axis=1), 0.0)
        beta = back + motion.eps[u][:, None] * (pi[None, :] * eb).sum(1, keepdims=True)
        alpha[t] *= beta
    xi = motion.w * np.fft.irfft(corr, n=S, axis=1)
    jumps = motion.eps[:, None] * pi[None, :] * jumped
    return {"loglik": float(np.log(scale).sum()), "xi": np.maximum(xi, 0.0), "jumps": jumps, "gamma0": alpha[0].sum(0), "G": sk.posterior_counts(enc, spec, alpha[:, None])}


def m_step(P: sk.Params, spec: sk.Spec, motion: Motion, stats: dict, E: dict) -> None:
    """The motion table (Dirichlet PRIOR, shrunk rows pulled to the pooled one by SHRINK), pi, pi0 and the emissions."""
    S = spec.states
    seen = np.concatenate([stats["xi"], stats["jumps"].sum(1, keepdims=True)], axis=1)
    pooled = seen[motion.shrunk].sum(0) + PRIOR if motion.shrunk.any() else None
    new = seen + PRIOR
    if pooled is not None:
        new[motion.shrunk] = seen[motion.shrunk] + SHRINK * pooled / pooled.sum()
    new /= new.sum(1, keepdims=True)
    eps = np.maximum(new[:, S], sk.EPS_FLOOR)
    walk = new[:, :S] if motion.mask is None else np.where(motion.mask, new[:, :S], 0.0)
    norm = walk.sum(1) + eps
    motion.w[:] = walk / norm[:, None]
    motion.eps[:] = eps / norm
    sk.m_step(P, spec, {"xi": np.zeros((1, 4)), "jump": stats["jumps"].sum(0)[None], "gamma0": stats["gamma0"][None], "G": stats["G"]}, E)


def starts_of(randoms: int) -> list[int | None]:
    """The EM starts: one peaked on every place shift (EM from a random table sticks: check of 22 Oct, the real
    wheel found step 1 with 0.16 of the walk and gain +0.126 from random starts, 0.87 and +0.222 from the peak on 1),
    then `randoms` random tables."""
    return [*range(sk.PLACES), *([None] * randoms)]


def fit_motion(pieces: list[sk.Piece], variant: str, wheel: sk.Wheel, states: int, seed: int, merge_pf: bool = False, iterations: int = ITERATIONS, progress=None, step: tuple[int, int] = (1, 1), support: int = SUPPORT) -> dict:
    """The free model and the motion model on one text: bits, gain, the fitted table."""
    spec = sk.spec_of("B", states, 1)
    enc = sk.encode(pieces, spec.heads, None)
    free_bits, _, _ = sk.fit(enc, spec, [sk.Config(None)], wheel, np.random.default_rng(seed), merge_pf)
    if progress is not None:
        progress.advance(sk.FREE_PASS * (spec.iterations + 1), *step, "free model")
    rows = motion_rows(pieces, variant, merge_pf)
    cov = covariates(pieces, rows, enc.obs[spec.heads[0]].shape[1], merge_pf)
    rng = np.random.default_rng(seed)
    best = None
    starts = starts_of(RESTARTS)
    for r, peak in enumerate(starts):
        P = sk.initial(enc, spec, [sk.Config(0)], wheel, rng, merge_pf)
        P.free[:] = True
        motion = start_motion(rows, states, rng, peak)
        ll = run_em(enc, spec, P, motion, cov, WARMUP)
        if progress is not None:
            progress.advance(WARMUP, *step, f"start {r + 1}/{len(starts)}")
        if best is None or ll > best[0]:
            best = (ll, P, motion)
    _, P, motion = best
    motion.prune(support)
    ll = run_em(enc, spec, P, motion, cov, iterations - WARMUP)
    if progress is not None:
        progress.advance(iterations - WARMUP, *step, "EM of the best restart")
    bits = -ll / enc.words / math.log(2)
    counts = np.bincount(cov[enc.valid[:, : cov.shape[1]]], minlength=len(rows))
    return {"words": enc.words, "free_bits": float(free_bits[0]), "bits": float(bits), "gain": float(free_bits[0] - bits), "states": states, "rows": rows, "n": counts.tolist(), "w": np.round(motion.w, 5).tolist(), "eps": np.round(motion.eps, 5).tolist()}


def run_em(enc: sk.Encoded, spec: sk.Spec, P: sk.Params, motion: Motion, cov: np.ndarray, passes: int) -> float:
    previous = None
    for _ in range(passes):
        E = sk.emissions(P, spec)
        stats = forward_backward(enc, spec, P, motion, E, cov)
        m_step(P, spec, motion, stats, E)
        if previous is not None and abs(stats["loglik"] - previous) / enc.words / math.log(2) < TOLERANCE:
            break
        previous = stats["loglik"]
    return forward_backward(enc, spec, P, motion, sk.emissions(P, spec), cov)["loglik"]


def fold(w: list[float] | np.ndarray) -> np.ndarray:
    """The shift by place (d mod 17), the walking part of a row."""
    w = np.asarray(w)
    return w.reshape(-1, sk.PLACES).sum(0) if len(w) > sk.PLACES else w


def top_shift(w) -> tuple[int, float]:
    """The top place shift of a row and its share of the walking mass."""
    f = fold(w)
    d = int(np.argmax(f))
    return d, float(f[d] / max(f.sum(), 1e-12))


def motion_table(row: dict, width: int = 6) -> list[str]:
    """The table of motion of one fitted text, a line a row of the table."""
    quartered = row["states"] > sk.PLACES or "quarters" in row
    out = [f"    {'row':<10} {'n':>6} {'jump':>5} {'stand':>6}  top place shifts (share of walking)" + ("   quarters of the top shift" if quartered else "")]
    for i, (name, n, w, eps) in enumerate(zip(row["rows"], row["n"], row["w"], row["eps"])):
        f = fold(w)
        walk = max(f.sum(), 1e-12)
        order = np.argsort(-f)[:width]
        tops = "  ".join(f"{int(d):>2}:{f[d] / walk:.2f}" for d in order)
        quarters = ""
        if quartered:
            q = np.asarray(row["quarters"][i]) if "quarters" in row else np.asarray(w)[[int(order[0]) + sk.PLACES * j for j in range(4)]]
            quarters = "   " + " ".join(f"{x / max(q.sum(), 1e-12):.2f}" for x in q)
        out.append(f"    {name:<10} {n:>6} {eps:>5.2f} {f[0] / walk:>6.2f}  {tops}{quarters}")
    return out


def plant_motion(pieces: list[sk.Piece], wheel: sk.Wheel, share: float, rng: np.random.Generator, mechanism: str, k: int = sk.PLANT_K, start: int = sk.PLANT_START, merge_pf: bool = False) -> tuple[list[sk.Piece], dict]:
    """
    The manuscript's pieces, the first unit of a share of the words rewritten by the sign of the row at the position of
    the machine (step: + k a word; stand: + 0; table: + a random shift of the last unit of the word before).
    """
    firsts: dict[sk.Key, int] = {}
    units: set[str] = set()
    for p in pieces:
        for w in p.words:
            firsts[w.first] = firsts.get(w.first, 0) + 1
            units.add(label(last_unit(w.written, merge_pf)))
    write = sk.writer(firsts, "F")
    keys = list(firsts)
    weights = np.array([firsts[x] for x in keys], dtype=float)
    weights /= weights.sum()
    row = sk.channel_sets(wheel, "row", "F", 0, sk.POSITIONS, merge_pf)
    table = {u: int(rng.integers(sk.POSITIONS)) for u in sorted(units)}
    out = []
    for p in pieces:
        s = start if rng.random() < sk.START_SHARE else int(rng.integers(sk.POSITIONS))
        words = []
        for j, w in enumerate(p.words):
            if j:
                base = k if mechanism == "step" else 0 if mechanism == "stand" else table[label(last_unit(p.words[j - 1].written, merge_pf))]
                roll = rng.random()
                d = base - 1 if roll < sk.SLIP else base + 1 if roll < 2 * sk.SLIP else 2 * base if roll < 2 * sk.SLIP + sk.OMIT else base
                s = (s + d) % sk.POSITIONS
            if rng.random() >= share or not row[s]:
                words.append(w)
                continue
            first = write(row[s], rng) or w.first
            if rng.random() < sk.COPY:
                first = keys[int(rng.choice(len(keys), p=weights))]
            words.append(sk.Word(first, w.last, w.written))
        out.append(sk.Piece(p.page, words, p.letter))
    planted = {"mechanism": mechanism, "f": share, "k": k if mechanism == "step" else 0, "start": start}
    if mechanism == "table":
        planted["table"] = table
    return out, planted


def planted_reading(row: dict, planted: dict) -> list[str]:
    """Did the table read the planted motion: per row the top place shift against the planted one."""
    out = []
    table = planted.get("table")
    hit = total = 0
    hit_n = total_n = 0
    for name, n, w in zip(row["rows"], row["n"], row["w"]):
        if name == LINE:
            continue
        d, share = top_shift(w)
        target = table.get(name) if table else planted["k"]
        if target is None:
            out.append(f"    {name:<10} top {d:>2} ({share:.2f})  planted: mixed")
            continue
        if "readable" in planted and name not in planted["readable"]:
            out.append(f"    {name:<10} top {d:>2} ({share:.2f})  planted {target % sk.PLACES:>2}  unreadable (not a sign of the row, or the shift lands on a blank place)")
            continue
        ok = d == target % sk.PLACES
        hit += ok
        total += 1
        hit_n += ok * n
        total_n += n
        out.append(f"    {name:<10} top {d:>2} ({share:.2f})  planted {target % sk.PLACES:>2}  {'yes' if ok else 'NO'}")
    if total:
        out.append(f"    read {hit}/{total} rows, {hit_n / max(total_n, 1):.0%} of the moves")
    return out


@dataclass
class UWord(sk.Word):
    """A word with its units (each unit its readings, each reading the glyphs the wheel writes step by step)."""

    units: tuple = ()


def units_of(word: sk.Word, merge_pf: bool = False) -> tuple:
    if isinstance(word, UWord) and word.units:
        return word.units
    return tuple(canon.unit_readings(word.written, merge_pf=merge_pf))


@dataclass
class Steps:
    """
    The glyph steps of a block of pieces, (pieces, steps, readings): obs the glyph (or missing), start whether a unit
    starts at the step (the chains of the readings merge before it), prior the share of every reading there, cov the
    row of the motion table moving step t to t + 1 in chain r, valid whether that move is inside the piece.
    """

    obs: np.ndarray
    start: np.ndarray
    prior: np.ndarray
    cov: np.ndarray
    valid: np.ndarray
    words: int


def collapsed(unit: tuple) -> tuple:
    """
    The readings of a unit with those that differ in one place only merged into one reading with a set glyph there
    (a bench with s, r or d: 9 readings -> 3 orders with "d|r|s"); the set shows the mean of its members.
    """
    out = []
    left = list(unit)
    while left:
        r = left.pop(0)
        for i in range(len(r)):
            same = [q for q in left if len(q) == len(r) and all(q[j] == r[j] for j in range(len(r)) if j != i)]
            if same:
                left = [q for q in left if q not in same]
                r = r[:i] + ("|".join(sorted({r[i], *(q[i] for q in same)})),) + r[i + 1:]
                break
        out.append(r)
    return tuple(out)


def glyph_rows(blocks: list[list[list[tuple]]], variant: str) -> list[str]:
    """M3a: one row for a step inside a word and one for the step over the word boundary; M3b: a row per glyph."""
    if variant == "M3a":
        return [GLYPH, WORD]
    counts: dict[str, int] = {}
    for words in blocks:
        for units in words:
            for unit in units:
                for reading in unit:
                    for g in reading:
                        counts[g] = counts.get(g, 0) + 1 / len(unit)
    frequent = sorted((g for g, c in counts.items() if c >= MIN_UNIT), key=lambda g: (-counts[g], g))
    return [*frequent, OTHER, WORD]


def glyph_steps(blocks: list[list[list[tuple]]], rows: list[str], glyphs: dict[str, int]) -> Steps:
    """The steps of a block of pieces (each piece its words, each word its units)."""
    index = {name: i for i, name in enumerate(rows)}
    R = max(len(unit) for words in blocks for units in words for unit in units)
    lengths = [sum(len(unit[0]) for units in words for unit in units) for words in blocks]
    N, T = len(blocks), max(lengths)
    missing = len(glyphs)
    obs = np.full((N, T, R), missing, dtype=np.int64)
    start = np.ones((N, T), dtype=bool)
    prior = np.zeros((N, T, R))
    prior[:, :, 0] = 1.0
    within = index.get(GLYPH, index[WORD])
    cov = np.full((N, T, R), within, dtype=np.int64)
    valid = np.zeros((N, T), dtype=bool)
    for n, words in enumerate(blocks):
        t = 0
        for i, units in enumerate(words):
            for j, unit in enumerate(units):
                L = len(unit[0])
                prior[n, t, :] = 0.0
                prior[n, t, : len(unit)] = 1 / len(unit)
                start[n, t + 1: t + L] = False
                for r, reading in enumerate(unit):
                    for o, g in enumerate(reading):
                        obs[n, t + o, r] = glyphs.get(g, missing)
                        if GLYPH not in index:
                            cov[n, t + o, r] = index.get(g, index[OTHER])
                t += L
            if i + 1 < len(words):
                cov[n, t - 1, :] = index[WORD]
        valid[n, : t - 1] = True
    return Steps(obs, start, prior, cov, valid, sum(len(w) for w in blocks))


def units_forward_backward(steps: Steps, Ept: np.ndarray, pi: np.ndarray, pi0: np.ndarray, motion: Motion) -> dict:
    """
    One E-step on a block: R chains (the readings of the unit) inside a unit, merged by the prior where a unit starts;
    every move the circulant matrix of the row cov of the motion table plus the jump (direct products: the states are
    few and the arrays small, where the FFT costs more in calls than in work). Ept: (glyphs + 1, states), the last row
    ones (missing).
    """
    N, T, R = steps.obs.shape
    S = len(pi)
    U = len(motion.rows)
    lag = (np.arange(S)[None, :] - np.arange(S)[:, None]) % S
    C = motion.w[:, lag]
    alpha = np.empty((T, N, R, S))
    scale = np.ones((T, N))
    a = steps.prior[:, 0, :, None] * pi0[None, None, :] * Ept[steps.obs[:, 0, :]]
    c = a.sum((1, 2))
    alpha[0] = a / c[:, None, None]
    scale[0] = c
    for t in range(T - 1):
        u = steps.cov[:, t, :]
        conv = (alpha[t][..., None, :] @ C[u])[..., 0, :]
        within = conv + motion.eps[u][..., None] * alpha[t].sum(2)[..., None] * pi
        merged = within.sum(1, keepdims=True) * steps.prior[:, t + 1, :, None]
        pred = np.where(steps.start[:, t + 1, None, None], merged, within)
        new = pred * Ept[steps.obs[:, t + 1, :]]
        c = new.sum((1, 2))
        alpha[t + 1] = new / c[:, None, None]
        scale[t + 1] = c
    pair = np.zeros((U, S, S))
    jumped = np.zeros((U, S))
    beta = np.ones((N, R, S))
    for t in range(T - 2, -1, -1):
        u = steps.cov[:, t, :]
        eb = Ept[steps.obs[:, t + 1, :]] * beta / scale[t + 1][:, None, None]
        merged = (steps.prior[:, t + 1, :, None] * eb).sum(1, keepdims=True)
        G = np.where(steps.start[:, t + 1, None, None], merged, eb)
        v = steps.valid[:, t]
        if v.any():
            rows = u[v].ravel()
            X = alpha[t][v].reshape(-1, S)
            Y = G[v].reshape(-1, S)
            for row in np.unique(rows):
                pick = rows == row
                pair[row] += X[pick].T @ Y[pick]
                jumped[row] += (Y[pick] * X[pick].sum(1, keepdims=True)).sum(0)
        beta = (C[u] @ G[..., None])[..., 0] + motion.eps[u][..., None] * (pi * G).sum(2, keepdims=True)
        alpha[t] *= beta
    ahead = (np.arange(S)[:, None] + np.arange(S)[None, :]) % S
    xi = motion.w * pair[:, np.arange(S)[:, None], ahead].sum(1)
    jumps = motion.eps[:, None] * pi[None, :] * jumped
    seen = steps.obs < Ept.shape[0] - 1
    picked = alpha.transpose(1, 0, 2, 3)[seen]
    GT = (steps.obs[seen][:, None] == np.arange(Ept.shape[0] - 1)).astype(float).T @ picked
    return {"loglik": float(np.log(scale).sum()), "xi": xi, "jumps": jumps, "gamma0": alpha[0].sum((0, 1)), "GT": GT}


def unit_blocks(pieces: list[sk.Piece], merge_pf: bool = False) -> list[list[tuple]]:
    return [[units_of(w, merge_pf) for w in p.words] for p in pieces]


def chunked(blocks: list, S: int, budget: int = 80_000_000) -> list[list[int]]:
    """Indices of pieces in blocks of similar length whose alpha fits the budget in bytes."""
    lengths = [sum(len(unit[0]) for units in words for unit in units) for words in blocks]
    order = sorted(range(len(blocks)), key=lambda i: lengths[i])
    out, current = [], []
    for i in order:
        R = 9
        if current and (len(current) + 1) * lengths[i] * R * S * 8 > budget:
            out.append(current)
            current = []
        current.append(i)
    if current:
        out.append(current)
    return out


def fit_units(pieces: list[sk.Piece], variant: str, wheel: sk.Wheel, states: int, seed: int, merge_pf: bool = False, iterations: int = ITERATIONS, progress=None, step: tuple[int, int] = (1, 1), support: int = SUPPORT) -> dict:
    """M3: the free model (every glyph a jump) and the motion between glyphs on one text."""
    blocks = [[tuple(collapsed(unit) for unit in units) for units in words] for words in unit_blocks(pieces, merge_pf)]
    every = {g for words in blocks for units in words for unit in units for reading in unit for g in reading}
    names = sorted({x for g in every for x in g.split("|")})
    sets = sorted(g for g in every if "|" in g)
    glyphs = {g: i for i, g in enumerate(names + sets)}
    members = [[glyphs[x] for x in g.split("|")] for g in sets]
    rows = glyph_rows(blocks, variant)
    parts = [glyph_steps([blocks[i] for i in idx], rows, glyphs) for idx in chunked(blocks, states)]
    words = sum(p.words for p in parts)
    channels = ("row",) if states == sk.PLACES else ("row", "ring1")
    spec = sk.Spec(states, "wheel", ("F",), {"F": channels})
    flat = np.concatenate([p.obs[p.obs < len(glyphs)] for p in parts])
    enc = sk.Encoded({"F": flat}, np.zeros((1, 1), dtype=bool), {"F": [((g,),) for g in names]}, np.array([0]), words)
    rng = np.random.default_rng(seed)
    results = {}
    for kind in ("free", "motion"):
        best = None
        starts = [None] if kind == "free" else starts_of(UNIT_RESTARTS)
        warm = WARMUP if kind == "free" else UNIT_WARMUP
        for r, peak in enumerate(starts):
            P = sk.initial(enc, spec, [sk.Config(0)], wheel, rng, merge_pf)
            P.free[:] = True
            motion = start_motion(rows, states, rng, peak)
            if kind == "free":
                motion.w[:] = 0.0
                motion.eps[:] = 1.0
            ll = units_em(parts, spec, P, motion, warm, kind == "free", words, members)
            if progress is not None:
                progress.advance(warm, *step, f"{kind} start {r + 1}/{len(starts)}")
            if best is None or ll > best[0]:
                best = (ll, P, motion)
        _, P, motion = best
        if kind == "motion":
            motion.prune(support)
        ll = units_em(parts, spec, P, motion, iterations - warm, kind == "free", words, members)
        if progress is not None:
            progress.advance(iterations - warm, *step, f"{kind} EM")
        results[kind] = (-ll / words / math.log(2), motion, parts)
    counts = np.zeros(len(rows))
    for p in parts:
        np.add.at(counts, p.cov[:, :, 0][p.valid], 1)
    free_bits, motion = results["free"][0], results["motion"][1]
    bits = results["motion"][0]
    return {"words": words, "free_bits": float(free_bits), "bits": float(bits), "gain": float(free_bits - bits), "states": states, "rows": rows, "n": counts.astype(int).tolist(), "w": np.round(motion.w, 5).tolist(), "eps": np.round(motion.eps, 5).tolist()}


def units_em(parts: list[Steps], spec: sk.Spec, P: sk.Params, motion: Motion, passes: int, free: bool, words: int, members: list[list[int]] = ()) -> float:
    """EM over the blocks; members: the base glyphs of every set glyph (its row is their mean, its counts split)."""
    previous = None
    for i in range(passes + 1):
        E = sk.emissions(P, spec)
        base = E["F"][0].T
        mean = [base[m].mean(0) for m in members]
        Ept = np.concatenate([base, *(x[None] for x in mean), np.ones((1, spec.states))], axis=0)
        total = {"loglik": 0.0, "xi": 0.0, "jumps": 0.0, "gamma0": 0.0, "GT": 0.0}
        for steps in parts:
            stats = units_forward_backward(steps, Ept, P.pi[0], P.pi0[0], motion)
            for key in total:
                total[key] = total[key] + stats[key]
        if i == passes or (previous is not None and abs(total["loglik"] - previous) / words / math.log(2) < TOLERANCE):
            return total["loglik"]
        previous = total["loglik"]
        GT = total["GT"][: len(base)].copy()
        for z, m in enumerate(members):
            share = base[m] / np.maximum(base[m].sum(0, keepdims=True), 1e-300)
            GT[m] += share * total["GT"][len(base) + z]
        total["G"] = {"F": GT.T[None]}
        if free:
            total["xi"] = np.zeros_like(motion.w)
            sk.m_step(P, spec, {"xi": np.zeros((1, 4)), "jump": total["jumps"].sum(0)[None], "gamma0": total["gamma0"][None], "G": total["G"]}, E)
        else:
            m_step(P, spec, motion, total, E)
    return previous


def plant_units(pieces: list[sk.Piece], wheel: sk.Wheel, share: float, rng: np.random.Generator, mechanism: str, k: int = sk.PLANT_K, start: int = sk.PLANT_START, merge_pf: bool = False) -> tuple[list[sk.Piece], dict]:
    """
    The manuscript's pieces walked glyph by glyph (a unit of several readings in one of them, drawn): ustep moves k
    every glyph, utable by a random shift of the glyph just written; the word boundary moves as any glyph. A share of
    the words is written by the wheel whole: every glyph the sign of the row at its position (where the row has none,
    the glyph stays), so a machine word is a run of single glyphs as long as the word; the other words only move the
    wheel. The slips of solver_kolo.
    """
    row = wheel.row
    names = sorted({g for p in pieces for w in p.words for unit in units_of(w, merge_pf) for reading in unit for g in reading} | {x for x in row if x})
    table = {g: int(rng.integers(sk.POSITIONS)) for g in names}
    pool = [((x,),) for x in names]
    out = []
    for p in pieces:
        s = start if rng.random() < sk.START_SHARE else int(rng.integers(sk.POSITIONS))
        previous = None
        words = []
        for w in p.words:
            machine = rng.random() < share
            units = []
            for unit in units_of(w, merge_pf):
                reading = unit[int(rng.integers(len(unit)))]
                for g in reading:
                    if previous is not None:
                        base = k if mechanism == "ustep" else table[previous]
                        roll = rng.random()
                        d = base - 1 if roll < sk.SLIP else base + 1 if roll < 2 * sk.SLIP else 2 * base if roll < 2 * sk.SLIP + sk.OMIT else base
                        s = (s + d) % sk.POSITIONS
                    if machine:
                        new = ((row[s] or g,),) if rng.random() >= sk.COPY else pool[int(rng.integers(len(pool)))]
                        units.append(new)
                        previous = new[0][0]
                    else:
                        previous = g
                if not machine:
                    units.append(unit)
            words.append(UWord(w.first, w.last, w.written, tuple(units)))
        out.append(sk.Piece(p.page, words, p.letter))
    planted = {"mechanism": mechanism, "f": share, "k": k if mechanism == "ustep" else 0, "start": start}
    if mechanism == "utable":
        planted["table"] = table
        place = {x: row.index(x) for x in row if x}
        planted["readable"] = sorted(g for g, d in table.items() if g in place and row[(place[g] + d) % sk.POSITIONS])
    return out, planted


def run_texts(args: argparse.Namespace, pieces: list[sk.Piece], wheel: sk.Wheel, planted: dict | None, progress=None) -> list[dict]:
    rows = []
    names = sk.expand(args.texts)
    fitter = fit_units if args.variant.startswith("M3") else fit_motion
    for i, name in enumerate(names):
        started = time.time()
        text, w = sk.text_of(name, pieces, wheel, args.seed)
        row = fitter(text, args.variant, w, args.states, args.seed, args.merge_pf, args.iterations, progress, (i + 1, len(names)), args.support)
        row["text"] = name
        row["seconds"] = round(time.time() - started, 1)
        row["pooled_top"] = pooled_top(row)
        if planted:
            row["planted"] = planted
        rows.append(row)
        print("RESULT " + json.dumps(compact(row)), flush=True)
        print_row(row)
    return rows


def pooled_top(row: dict) -> int:
    return top_shift(np.sum([np.asarray(w) * n for w, n, name in zip(row["w"], row["n"], row["rows"]) if name != LINE], axis=0))[0]


def compact(row: dict) -> dict:
    """
    The RESULT line of a text (the output of a try is cut to ~40 kB): a null its gain and pooled top shift, the
    manuscript or the plant its table folded to the place and the quarters of every row's top shift; the full table
    stays in the checkpoint.
    """
    if row["text"] not in ("manuscript", "plant"):
        out = {k: v for k, v in row.items() if k not in ("w", "eps", "n", "rows", "planted")}
        if "planted" in row:
            out["planted"] = {k: row["planted"][k] for k in ("mechanism", "f")}
        return out
    out = {k: v for k, v in row.items() if k != "w"}
    out["w"] = [np.round(fold(w), 4).tolist() for w in row["w"]]
    if row["states"] > sk.PLACES:
        out["quarters"] = [np.round(np.asarray(w)[[top_shift(w)[0] + sk.PLACES * i for i in range(4)]], 4).tolist() for w in row["w"]]
    out["states_folded"] = row["states"]
    out["states"] = sk.PLACES
    return out


def print_row(row: dict) -> None:
    if "w" not in row:
        print(f"  {row['text']:<11} {row['words']:>6} words  free {row['free_bits']:.4f}  gain {row['gain']:+.4f}  pooled top place shift {row['pooled_top']}  [{row['seconds']} s]", flush=True)
        return
    d, share = top_shift(np.sum([np.asarray(w) * n for w, n, name in zip(row["w"], row["n"], row["rows"]) if name != LINE], axis=0))
    print(f"  {row['text']:<11} {row['words']:>6} words  free {row['free_bits']:.4f}  gain {row['gain']:+.4f}  pooled top place shift {d} ({share:.2f})  [{row['seconds']} s]", flush=True)
    if row["text"] in ("manuscript", "plant"):
        print("\n".join(motion_table(row)))
        if "planted" in row:
            print("\n".join(planted_reading(row, row["planted"])))


def work_of(args: argparse.Namespace) -> float:
    if args.variant.startswith("M3"):
        return len(sk.expand(args.texts)) * (WARMUP + len(starts_of(UNIT_RESTARTS)) * UNIT_WARMUP + 2 * args.iterations - WARMUP - UNIT_WARMUP)
    return len(sk.expand(args.texts)) * (sk.FREE_PASS * (sk.ITERATIONS + 1) + len(starts_of(RESTARTS)) * WARMUP + args.iterations - WARMUP)


def main() -> None:
    corpus.reading_from_argv()
    args = parse_args()
    if args.states is None:
        args.states = sk.PLACES if args.variant.startswith("M3") else sk.POSITIONS
    if args.iterations is None:
        args.iterations = UNIT_ITERATIONS if args.variant.startswith("M3") else ITERATIONS
    if args.mode == "check-summary":
        check_summary(args.files)
        return
    if args.mode == "summary":
        summary(args)
        return
    if args.mode == "jobs":
        for line in job_lines(args.forms, args.hand_sets, args.nulls, tuple(args.variants)):
            print(line)
        return
    print(__doc__.split("\n\n")[0].strip())
    print(PREDICTION, flush=True)
    sk.set_unit(args.unit)
    wheel = sk.load_wheel(args.r_twelve, args.merge_pf)
    pieces = sk.manuscript(args.form, args.hands, args.q_strip, args.merge_pf)
    planted = None
    if args.mode == "check":
        rng = np.random.default_rng([CHECK_SEED, int(args.f * 100), sum(map(ord, args.mechanism))])
        planter = plant_units if args.mechanism.startswith("u") else plant_motion
        pieces, planted = planter(pieces, wheel, args.f, rng, args.mechanism, args.plant_k, args.plant_start, args.merge_pf)
    print(f"form {args.form}, hands {args.hands}, variant {args.variant}, states {args.states}, unit {args.unit}, {len(pieces)} pieces" + (f", plant {json.dumps({k: v for k, v in planted.items() if k != 'table'})}" if planted else ""), flush=True)
    if planted and "table" in planted:
        print("  planted table (last unit -> shift, place): " + ", ".join(f"{u} {d} ({d % sk.PLACES})" for u, d in planted["table"].items()))
    name = status_name(args, sys.argv[0])
    progress = sk.Progress(name, args.variant) if name else None
    if progress is not None:
        progress.expect(work_of(args))
    rows = run_texts(args, pieces, wheel, planted, progress)
    if args.checkpoint:
        sk.save(args.checkpoint, {"finished": True, "mode": "motion", "form": args.form, "hands": args.hands, "variant": args.variant, "states": args.states, "unit": args.unit, "rows": rows})
    if progress is not None:
        progress.finish()


def status_name(args: argparse.Namespace, argv0: str) -> str | None:
    """
    The job the status belongs to: --job in the pool, else the checkpoint's name; a try runs its script as
    <try name>.py (lamac_queue.launch_try), so there the script's own name is the job.
    """
    if args.job:
        return args.job
    if args.checkpoint:
        return args.checkpoint.stem
    stem = Path(argv0).stem
    return stem if stem.startswith("try_") else None


def verdict(rows: list[dict], required: tuple[str, ...]) -> dict | None:
    return sk.family_verdict([{**r, "motion": r["gain"]} for r in rows], "motion", required)


def wheel_tops(rows: list[dict]) -> str:
    """The pooled top place shift of every shuffled wheel (does standing come from the text or the wheel)."""
    tops = [r["pooled_top"] if "pooled_top" in r else pooled_top(r) for r in rows if r["text"].startswith("wheel")]
    return " ".join(str(t) for t in sorted(tops))


def report(rows: list[dict], variant: str, head: str) -> None:
    real = next((r for r in rows if r["text"] in ("manuscript", "plant")), None)
    print(f"\n{head}; {len(rows)} texts")
    if real is None:
        print("  no real text yet")
        return
    print_row(real)
    required = ("wheel",) if variant == "M2" else ("wheel", "seam", "place")
    v = verdict(rows, required)
    if v:
        nulls = ", ".join(f"{kind} {g['above']}/{g['n']} below (max {g['max']:+.4f})" for kind, g in v["nulls"].items())
        print(f"  gain {v['value']:+.4f}; {nulls}; {'ABOVE' if v['finding'] else 'not above'} ({'+'.join(required)})")
    tops = wheel_tops(rows)
    if tops:
        print(f"  pooled top place shift of the shuffled wheels: {tops}")


def read_results(files: list[str]) -> dict[tuple, list[dict]]:
    found: dict[tuple, list[dict]] = {}
    for name in files:
        text = Path(name).read_text()
        header = re.search(r"form (\S+), hands (\S+), variant (\w+), states (\d+)", text)
        if not header:
            continue
        for line in text.splitlines():
            if line.startswith("RESULT "):
                row = json.loads(line[7:])
                p = row.get("planted") or {}
                found.setdefault((header.group(3), header.group(1), header.group(2), header.group(4), p.get("mechanism", "-"), p.get("f", "-")), []).append(row)
    return found


def check_summary(files: list[str]) -> None:
    print(__doc__.split("\n\n")[0].strip())
    print(PREDICTION)
    for (variant, form, hands, states, mechanism, f), rows in sorted(read_results(files).items()):
        report(rows, variant, f"{variant} states {states}, {form} h{hands}, plant {mechanism} F {f}")


def summary(args: argparse.Namespace) -> None:
    print(__doc__.split("\n\n")[0].strip())
    print(PREDICTION)
    found: dict[tuple, list[dict]] = {}
    for path in sorted(sk.CHECKPOINTS.glob("solvermotion_*.json")):
        record = json.loads(path.read_text())
        if record.get("mode") != "motion":
            continue
        found.setdefault((record["variant"], record["form"], record["hands"], record["states"]), []).extend(record["rows"])
    for (variant, form, hands, states), rows in sorted(found.items()):
        report(rows, variant, f"{variant} states {states}, {form} h{hands}")


PER_JOB = {"M1": 14, "M2": 14, "M3a": 4, "M3b": 4}


def job_lines(forms: list[str], hand_sets: list[str], nulls: int, variants: tuple[str, ...] = VARIANTS) -> list[str]:
    """
    One queue line per variant, form, hands and a block of texts (the manuscript in the first block); PER_JOB keeps a
    job near 10-15 min on a fast machine (M1, M2: ~40 s a text, M3: ~3.5 min a text), three times that on a Pi.
    """
    texts = ["manuscript", *(f"wheel{i}" for i in range(sk.WHEELS)), *(f"seam{i}" for i in range(nulls)), *(f"place{i}" for i in range(nulls)), *(f"line{i}" for i in range(max(1, nulls // 2)))]
    out = []
    for variant in variants:
        per_job = PER_JOB[variant]
        for form in forms:
            for hands in hand_sets:
                for b in range(0, len(texts), per_job):
                    name = f"solvermotion_{variant}_{form}_h{hands}_{b // per_job}"
                    out.append(" ".join(["solvermotion:", "run", "--variant", variant, "--form", form, "--hands", hands, "--texts", *texts[b: b + per_job], "--job", name]))
    return out


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mode", choices=("run", "check", "check-summary", "summary", "jobs"))
    p.add_argument("files", nargs="*")
    p.add_argument("--variant", choices=VARIANTS, default="M2")
    p.add_argument("--form", default="clean")
    p.add_argument("--hands", default="2")
    p.add_argument("--states", type=int, choices=(sk.PLACES, sk.POSITIONS), default=None, help="68 for M1, M2; 17 (the place on the row) for M3")
    p.add_argument("--texts", nargs="+", default=["manuscript"])
    p.add_argument("--iterations", type=int, default=None, help="EM passes; 40 for M1, M2, 25 for M3")
    p.add_argument("--seed", type=int, default=sk.SEED)
    p.add_argument("--mechanism", choices=("step", "table", "stand", "ustep", "utable"), default="table")
    p.add_argument("--f", type=float, default=0.5)
    p.add_argument("--plant-k", type=int, default=sk.PLANT_K)
    p.add_argument("--plant-start", type=int, default=sk.PLANT_START)
    p.add_argument("--unit", choices=("frame", "word"), default="frame")
    p.add_argument("--q-strip", action="store_true")
    p.add_argument("--merge-pf", action="store_true")
    p.add_argument("--r-twelve", action="store_true")
    p.add_argument("--job", default=None)
    p.add_argument("--forms", nargs="+", default=["written", "clean", "careful", "loose", "standing", "bucket"])
    p.add_argument("--hand-sets", nargs="+", default=["1", "2", "3"])
    p.add_argument("--nulls", type=int, default=9)
    p.add_argument("--support", type=int, default=SUPPORT, help="shifts a row keeps after the warm-up (0: all)")
    p.add_argument("--variants", nargs="+", choices=VARIANTS, default=list(VARIANTS), help="jobs: the variants")
    p.add_argument("--checkpoint", type=Path, default=None)
    return p.parse_args()


if __name__ == "__main__":
    main()
