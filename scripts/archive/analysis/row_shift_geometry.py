"""
Where do the place shifts 1, 3, 6, 10 of the motion solver come from? solver_kolo_motion.py M3a learned the step of
the wheel between neighbouring glyphs of a word always from {1, 3, 6, 10} places of the row of seventeen (top 1 in
hand 1, 6 in hands 2 and 3); its shuffled wheels put the top anywhere in 1-16. 1, 3, 6, 10 are triangular numbers.
Two cheap readings, no HMM:

Question  (A) geometry of the row x the pairs of the text: is the distribution of place(next) - place(this) mod 17
          over neighbouring glyphs inside a word peaked on {1, 3, 6, 10} (or the complements {16, 14, 11, 7}) on the
          real row, above the shuffled rows? Which sign pairs carry each shift?
          (B) a growing step from the start of the word: is place(glyph k) - place(glyph 0) mod 17 = 1, 3, 6, 10 for
          k = 1, 2, 3, 4 (the triangular sequence), above the shuffled rows? B1 counts glyph positions as written
          (pairs with an off-row glyph at 0 or k dropped), B2 drops the off-row glyphs first. Variant from the start
          of the line: L1 the stream of glyphs of the line (the canonical reading of every word), L2 the first on-row
          glyph of word k against that of word 0.
Measure   the share of every shift d in 0..16 (weighted pairs); for (A) the share of the set {1,3,6,10} and of its
          complements; for (B) the share of T_k at k. z = (real - mean of shuffled) / sd of shuffled, rank among them.
Null      19 shuffled rows: one permutation of the 17 places, solver_kolo.text_of("wheel<i>") with solver_kolo.SEED,
          the very wheels of the motion solver. The text stays the same, so the null keeps every pair of the text.
Control   planted texts on the real row, half of the words of the manuscript (hands 1-3, clean) replaced by machine
          words of the same glyph length, scribe errors local (4 % a glyph a wrong sign of the row, 2 % a glyph left
          out): plant_grow (glyph k at start + T_k, start random a word: the step grows +1, +2, +3 ...) must be found
          by (B) at every k and shows (A) as the increments 1, 2, 3, 4, not as 1, 3, 6, 10; plant_pairs (the next
          place = this place + D[sign], D a fixed random table from {2, 4, 5, 9, 12, 13}) must be found by (A) on
          its D values and not by (B) beyond k = 1. An empty place of the row writes an off-row placeholder.
Merged    nothing beyond the canon: canon_alphabet.unit_readings, every reading of a unit an alternative weighted
          1/readings (a bench's 9 readings, the a family one off-row unit); k and t apart; f and p one place (8, as
          the row has f in quarters 1-2 and p in 3-4); r on place 3 only (place 11, the twelfth, is not written, as
          solver_kolo); on-row signs o l d r k m f p t y e, everything else (q, s, the a family, i, n ...) off-row
          and counted apart.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/row_shift_geometry.py > row_shift_geometry_run.txt
"""

from __future__ import annotations

import sys
import itertools
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import canon_alphabet as canon  # noqa: E402
import solver_kolo as sk  # noqa: E402

P = sk.PLACES
SIGNS = ("o", "l", "d", "r", "k", "m", "f", "p", "t", "y", "e")
INDEX = {s: i for i, s in enumerate(SIGNS)}
TRI = (1, 3, 6, 10)
COMP = tuple(P - t for t in TRI)
KMAX = 4
WHEELS = 19
FORMS = ("clean", "careful", "loose", "standing", "bucket")
HANDS = ("1", "2", "3")
PLANT_SHARE = 0.5
WRONG = 0.04
OMIT = 0.02
PAIR_SHIFTS = (2, 4, 5, 9, 12, 13)
OFF = "#"
SEED = 2210

PREDICTION = """\
Prediction (written before any number, 22 Oct 2026):
  plant_grow: (B1) puts T_k = 1, 3, 6, 10 first at k = 1..4 with z > 5 over the shuffled rows; (A) shows the
    increments 1, 2, 3, 4 on top, the set {1,3,6,10} not above the shuffled rows beyond 1 and 3.
  plant_pairs: (A) puts the D values of the table on top, z > 5; (B) only at k = 1 (= A), weak or nothing at k >= 2.
  manuscript: if (A) the shares of 1, 3, 6, 10 come from frequent pairs, mostly o -> l, r, k, t (places 0 -> 1, 3,
    6, 10: o stands at place 0, l, r, k, t at 1, 3, 6, 10), and the set beats the shuffled rows; if (B) T_k at k."""


def readings(word: str) -> list[tuple[float, tuple[str, ...]]]:
    """Every full reading of a word as glyphs (a unit's readings alternatives), its weight."""
    units = canon.unit_readings(word)
    out = []
    for combo in itertools.product(*units):
        w = 1.0
        for u in units:
            w /= len(u)
        out.append((w, tuple(g for reading in combo for g in reading)))
    return out


def sign(g: str) -> int:
    return INDEX.get(g, -1)


class Counts:
    """Sign x sign matrices of weighted pairs: A (neighbours in a word), B1/B2 (glyph k vs glyph 0), L1/L2 (line)."""

    def __init__(self) -> None:
        n = len(SIGNS)
        self.A = np.zeros((n, n))
        self.B1 = np.zeros((KMAX, n, n))
        self.B2 = np.zeros((KMAX, n, n))
        self.L1 = np.zeros((KMAX, n, n))
        self.L2 = np.zeros((KMAX, n, n))
        self.pairs = 0.0
        self.off = 0.0

    def word(self, alts: list[tuple[float, tuple[str, ...]]]) -> None:
        for w, glyphs in alts:
            s = [sign(g) for g in glyphs]
            for a, b in zip(s, s[1:]):
                self.pairs += w
                if a < 0 or b < 0:
                    self.off += w
                else:
                    self.A[a, b] += w
            for k in range(1, KMAX + 1):
                if k < len(s) and s[0] >= 0 and s[k] >= 0:
                    self.B1[k - 1, s[0], s[k]] += w
            on = [x for x in s if x >= 0]
            for k in range(1, min(KMAX + 1, len(on))):
                self.B2[k - 1, on[0], on[k]] += w

    def line(self, words: list[tuple[str, ...]]) -> None:
        """words: the canonical reading of every word of the line."""
        stream = [sign(g) for glyphs in words for g in glyphs]
        for k in range(1, min(KMAX + 1, len(stream))):
            if stream[0] >= 0 and stream[k] >= 0:
                self.L1[k - 1, stream[0], stream[k]] += 1
        firsts = [next((sign(g) for g in glyphs if sign(g) >= 0), -1) for glyphs in words]
        for k in range(1, min(KMAX + 1, len(firsts))):
            if firsts[0] >= 0 and firsts[k] >= 0:
                self.L2[k - 1, firsts[0], firsts[k]] += 1


def places(row17: list[str | None]) -> np.ndarray:
    """The place of every sign on a row (f and p one place)."""
    out = np.full(len(SIGNS), -1)
    for p, s in enumerate(row17):
        if s in INDEX:
            out[INDEX[s]] = p
    if out[INDEX["p"]] < 0:
        out[INDEX["p"]] = out[INDEX["f"]]
    if out[INDEX["f"]] < 0:
        out[INDEX["f"]] = out[INDEX["p"]]
    if (out < 0).any():
        raise ValueError(f"a sign without place on {row17}")
    return out


def histogram(M: np.ndarray, pl: np.ndarray) -> np.ndarray:
    d = (pl[None, :] - pl[:, None]) % P
    h = np.bincount(d.ravel(), weights=M.ravel(), minlength=P)
    return h / max(h.sum(), 1e-12)


def rows() -> tuple[np.ndarray, list[np.ndarray]]:
    wheel = sk.load_wheel()
    real = places(wheel.row[:P])
    shuffled = [places(sk.text_of(f"wheel{i}", [], wheel, sk.SEED)[1].row[:P]) for i in range(WHEELS)]
    return real, shuffled


def zscore(x: float, null: np.ndarray) -> tuple[float, int]:
    sd = null.std(ddof=1)
    z = (x - null.mean()) / sd if sd > 1e-12 else 0.0
    return z, int((null >= x - 1e-12).sum())


def report_a(c: Counts, real: np.ndarray, shuffled: list[np.ndarray]) -> list[str]:
    hr = histogram(c.A, real)
    hs = np.array([histogram(c.A, s) for s in shuffled])
    med = np.median(hs, 0)
    out = [f"  (A) {c.A.sum():.0f} on-row pairs, {c.off:.0f} of {c.pairs:.0f} with an off-row glyph ({c.off / max(c.pairs, 1):.0%})"]
    top = np.argsort(-hr)[:6]
    cells = []
    for d in top:
        z, above = zscore(hr[d], hs[:, d])
        cells.append(f"{d:>2}:{hr[d]:.3f}/{med[d]:.3f} z{z:+.1f} r{above}")
    out.append("      top shifts real/median shuffled, z, shuffled >= real (of 19; shift 0 is the same on every row): " + "  ".join(cells))
    for label, group in (("{1,3,6,10}", TRI), ("{16,14,11,7}", COMP)):
        x = hr[list(group)].sum()
        null = hs[:, list(group)].sum(1)
        z, above = zscore(x, null)
        out.append(f"      set {label:<13} real {x:.3f}  shuffled median {np.median(null):.3f} max {null.max():.3f}  z {z:+.1f}  shuffled >= real {above}/{WHEELS}")
    tops = [int(np.argmax(h)) for h in hs]
    out.append("      top shift of the shuffled rows: " + " ".join(map(str, sorted(tops))))
    o = c.A[INDEX["o"]]
    out.append("      after o (share of on-row pairs o -> x): " + "  ".join(f"o{s} {o[INDEX[s]] / max(o.sum(), 1e-12):.2f}" for s in ("l", "r", "k", "t", "d", "e", "y")) + f"   o-pairs {o.sum() / max(c.A.sum(), 1e-12):.0%} of all")
    for d in TRI:
        cells = []
        for a, b in np.argwhere((real[None, :] - real[:, None]) % P == d):
            if c.A[a, b] > 0:
                cells.append((c.A[a, b], f"{SIGNS[a]}{SIGNS[b]}"))
        cells.sort(reverse=True)
        total = sum(v for v, _ in cells)
        out.append(f"      shift {d:>2} carried by " + ", ".join(f"{p} {v / max(total, 1e-12):.0%}" for v, p in cells[:4]))
    return out


def report_b(label: str, M: np.ndarray, real: np.ndarray, shuffled: list[np.ndarray]) -> list[str]:
    out = []
    for k in range(KMAX):
        if M[k].sum() == 0:
            continue
        hr = histogram(M[k], real)
        hs = np.array([histogram(M[k], s) for s in shuffled])
        t = TRI[k]
        z, above = zscore(hr[t], hs[:, t])
        top = np.argsort(-hr)[:3]
        tz = [zscore(hr[d], hs[:, d])[0] for d in top]
        out.append(f"  ({label}) k={k + 1} n {M[k].sum():>8.0f}  T_k={t:>2}: real {hr[t]:.3f} median {np.median(hs[:, t]):.3f} z {z:+.1f} ({above}/{WHEELS} >=)   top " + "  ".join(f"{d}:{hr[d]:.3f} z{q:+.1f}" for d, q in zip(top, tz)))
    return out


def count_text(pieces_words: list[list[list[tuple[float, tuple[str, ...]]]]]) -> Counts:
    c = Counts()
    for words in pieces_words:
        for alts in words:
            c.word(alts)
        c.line([alts[0][1] for alts in words])
    return c


def manuscript_words(form: str, hands: str) -> list[list[list[tuple[float, tuple[str, ...]]]]]:
    return [[readings(w.written) for w in piece.words] for piece in sk.manuscript(form, hands)]


def scribe(glyphs: list[str], rng: np.random.Generator) -> tuple[str, ...]:
    out = []
    for g in glyphs:
        if rng.random() < OMIT:
            continue
        if rng.random() < WRONG:
            g = SIGNS[rng.integers(len(SIGNS))]
        out.append(g)
    return tuple(out)


def plant(text, row17: list[str | None], kind: str, rng: np.random.Generator):
    table = {s: int(rng.choice(PAIR_SHIFTS)) for s in (*SIGNS, OFF)}
    out = []
    for words in text:
        new = []
        for alts in words:
            if rng.random() >= PLANT_SHARE:
                new.append(alts)
                continue
            n = max(len(alts[0][1]), 2)
            place = int(rng.integers(P))
            glyphs = []
            for k in range(n):
                p = (place + k * (k + 1) // 2) % P if kind == "grow" else place
                s = row17[p] or OFF
                glyphs.append(s)
                if kind == "pairs":
                    place = (place + table[s]) % P
            new.append([(1.0, scribe(glyphs, rng))])
        out.append(new)
    if kind == "pairs":
        return out, "D " + " ".join(f"{s}{table[s]}" for s in (*SIGNS, OFF))
    return out, ""


def block(title: str, c: Counts, real, shuffled, lines: bool = True) -> list[str]:
    out = [title, *report_a(c, real, shuffled), *report_b("B1", c.B1, real, shuffled), *report_b("B2", c.B2, real, shuffled)]
    if lines:
        out += [*report_b("L1", c.L1, real, shuffled), *report_b("L2", c.L2, real, shuffled)]
    return out


def main() -> None:
    print(PREDICTION)
    real, shuffled = rows()
    wheel = sk.load_wheel()
    row17 = wheel.row[:P]
    print(f"\nreal row places: " + " ".join(f"{s}{real[INDEX[s]]}" for s in SIGNS))
    print("shifts are place(next) - place(this) mod 17; 'real/median' = share on the real row / median of 19 shuffled rows")
    print("\n== control (hands 1-3, clean, half the words planted, 4 % wrong sign, 2 % omitted) ==")
    base = manuscript_words("clean", "123")
    for kind in ("grow", "pairs"):
        text, note = plant(base, row17, kind, np.random.default_rng([SEED, len(kind)]))
        print()
        print("\n".join(block(f"plant_{kind} {note}", count_text(text), real, shuffled)))
    print("\n== manuscript ==")
    for form in FORMS:
        for hand in HANDS:
            print()
            print("\n".join(block(f"{form} h{hand}", count_text(manuscript_words(form, hand)), real, shuffled, lines=form == "clean")))
            sys.stdout.flush()


if __name__ == "__main__":
    main()
